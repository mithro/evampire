"""Timing helpers for the CC line of a USB Type-C port: an input capture
that timestamps each edge of the CC receiver's comparator, and a shift
register that sends the BMC half bits of a prepared message to the CC
driver (docs/power/usb-pd/software.rst, "Hardware helpers").

Neither knows USB Power Delivery: the firmware decodes the edge times
into bits, 4b5b symbols and the CRC, and encodes a message into half bits
before sending it. Both run in the processor's clock, ``sys``; the
comparator's output comes in through two flip-flops.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSRField, CSRStatus, CSRStorage
from migen import READ_FIRST, Cat, If, Memory, Module, Mux, Signal
from migen.genlib.cdc import MultiReg

# The width of a capture entry's time, and of the transmit words, in bits.
TIME_BITS = 16
WORD_BITS = 32


class SyncFifo(Module):
    """A first-in first-out buffer of ``depth`` entries of ``width`` bits in
    one clock, with the oldest entry on ``dout`` while ``readable``. The
    storage is a memory, so that the resource report counts it with the
    chip's other memories; its write port can read too, because Migen's
    simulator cannot lower a port that only writes. ``reset`` empties it."""

    def __init__(self, width, depth, name=None):
        self.din = Signal(width)
        self.we = Signal()
        self.writable = Signal()
        self.dout = Signal(width)
        self.re = Signal()
        self.readable = Signal()
        self.level = Signal(max=depth + 1)
        self.reset = Signal()

        storage = Memory(width, depth, name=name)
        wr = storage.get_port(write_capable=True, mode=READ_FIRST)
        rd = storage.get_port(async_read=True)
        self.specials += storage, wr, rd
        wp = Signal(max=depth)
        rp = Signal(max=depth)
        do_w = Signal()
        do_r = Signal()
        self.comb += [
            self.writable.eq(self.level != depth),
            self.readable.eq(self.level != 0),
            do_w.eq(self.we & self.writable),
            do_r.eq(self.re & self.readable),
            wr.adr.eq(wp), wr.dat_w.eq(self.din), wr.we.eq(do_w),
            rd.adr.eq(rp), self.dout.eq(rd.dat_r),
        ]
        self.sync += If(self.reset,
            wp.eq(0), rp.eq(0), self.level.eq(0),
        ).Else(
            If(do_w, wp.eq(Mux(wp == depth - 1, 0, wp + 1))),
            If(do_r, rp.eq(Mux(rp == depth - 1, 0, rp + 1))),
            self.level.eq(self.level + do_w - do_r),
        )


class InputCapture(LiteXModule):
    """Timestamps of the edges of ``pin`` (the CC comparator's output, not
    synchronised): a free-running counter of the ``sys`` clock is copied,
    with the level after the edge, into a FIFO of ``depth`` entries.

    The firmware reads ``status`` for the number of entries waiting, then
    ``data`` that many times; each read of ``data`` takes one entry. An
    entry stays in ``data`` until it is read, so a read takes exactly the
    entry it shows. An edge that finds the FIFO full is lost, and sets
    ``overflow`` until the firmware writes ``clear``."""

    def __init__(self, pin, depth=16):
        self.counter = CSRStatus(TIME_BITS, description="The free-running counter, in sys "
                                 "clock cycles; it wraps.")
        self.status = CSRStatus(fields=[
            CSRField("count", size=8, description="Entries waiting to be read."),
            CSRField("overflow", size=1, description="An edge was lost: the FIFO was full."),
        ])
        self.data = CSRStatus(32, description="The oldest entry: the time of the edge in bits "
                              "15-0, the level after it in bit 16. A read takes it.")
        self.clear = CSRStorage(1, description="Write 1 to clear the FIFO and overflow.")

        level = Signal()
        last = Signal()
        self.specials += MultiReg(pin, level)
        count = Signal(TIME_BITS)
        self.sync += [count.eq(count + 1), last.eq(level)]
        self.comb += self.counter.status.eq(count)

        self.submodules.fifo = fifo = SyncFifo(TIME_BITS + 1, depth, name="cc_capture")
        edge = Signal()
        self.comb += [
            edge.eq(level != last),
            fifo.din.eq(Cat(count, level)),
            fifo.we.eq(edge),
        ]
        # The entry the firmware sees: loaded from the FIFO while empty,
        # emptied by a read of ``data``.
        shown = Signal(TIME_BITS + 1)
        full = Signal()
        overflow = Signal()
        clear = Signal()
        self.comb += [
            clear.eq(self.clear.re & self.clear.storage[0]),
            fifo.reset.eq(clear),
            fifo.re.eq(~full & fifo.readable),
            self.data.status.eq(shown),
            self.status.fields.count.eq(fifo.level + full),
            self.status.fields.overflow.eq(overflow),
        ]
        self.sync += [
            If(fifo.re, shown.eq(fifo.dout), full.eq(1)),
            # A read takes the shown entry only if there is one: a read while
            # none is shown must not cancel the load of the next.
            If(self.data.we & full, full.eq(0)),
            If(edge & ~fifo.writable, overflow.eq(1)),
            If(clear, full.eq(0), overflow.eq(0)),
        ]


class HalfBitShifter(LiteXModule):
    """Sends ``length`` half bits on ``tx``, bit 0 of each 32-bit word
    first, one every ``divider`` + 1 cycles of the ``sys`` clock, from a
    FIFO of ``depth`` words that the firmware fills through ``data``.
    ``tx_en`` is high while it sends, so that the CC driver drives the
    line only then; ``tx`` is low otherwise.

    The firmware writes ``clear``, ``divider``, the first words, then
    ``length`` and ``start``, and goes on filling the FIFO while ``room``
    shows space. If the FIFO is empty when a word is due, or at the start,
    the message stops there and ``underrun`` is set; from then on words
    are dropped, so that none of them goes out with a later message. A
    word written while the FIFO is full is lost and sets ``overrun``.
    Writing ``clear`` ends any message being sent, empties the FIFO and
    clears both flags; only ``clear`` clears ``underrun``, so the firmware
    writes it before each message.
    """

    def __init__(self, depth=8):
        self.tx = Signal()
        self.tx_en = Signal()
        self.divider = CSRStorage(16, description="Sys clock cycles per half bit, less one.")
        self.data = CSRStorage(WORD_BITS, description="A write adds 32 half bits, bit 0 first.")
        self.length = CSRStorage(16, description="Half bits to send after start.")
        self.start = CSRStorage(1, description="Write 1 to start sending.")
        self.clear = CSRStorage(1, description="Write 1 to empty the FIFO and clear the flags.")
        self.status = CSRStatus(fields=[
            CSRField("busy", size=1, description="Sending."),
            CSRField("room", size=8, description="Words that the FIFO can still take."),
            CSRField("underrun", size=1, description="The FIFO ran dry before the end."),
            CSRField("overrun", size=1, description="A word was written while the FIFO was "
                     "full, and lost."),
        ])

        self.submodules.fifo = fifo = SyncFifo(WORD_BITS, depth, name="cc_tx")
        self.comb += [
            fifo.din.eq(self.data.storage),
            self.status.fields.room.eq(depth - fifo.level),
        ]

        busy = Signal()
        underrun = Signal()
        overrun = Signal()
        clear = Signal()
        self.comb += [
            clear.eq(self.clear.re & self.clear.storage[0]),
            # Words written after an underrun belong to the message that
            # stopped: they are dropped until the next clear.
            fifo.we.eq(self.data.re & ~underrun),
        ]
        word = Signal(WORD_BITS)
        left_in_word = Signal(max=WORD_BITS + 1)  # half bits left in word
        left = Signal(16)                          # half bits left to send
        tick = Signal(16)
        due = Signal()
        self.comb += [
            due.eq(tick == 0),
            self.tx.eq(busy & word[0]),
            self.tx_en.eq(busy),
            self.status.fields.busy.eq(busy),
            self.status.fields.underrun.eq(underrun),
            self.status.fields.overrun.eq(overrun),
        ]
        start = Signal()
        self.comb += start.eq(self.start.re & self.start.storage[0] & ~busy)
        # Each half bit lasts divider + 1 cycles; the next is taken from the
        # word, or a new word from the FIFO, when the count reaches 0.
        self.sync += [
            If(start | clear, overrun.eq(0)).Elif(self.data.re & ~fifo.writable, overrun.eq(1)),
            If(clear, underrun.eq(0)),
            If(clear,
                busy.eq(0),
            ).Elif(start,
                If(self.length.storage == 0,
                    busy.eq(0),
                ).Elif(fifo.readable,
                    busy.eq(1),
                    word.eq(fifo.dout), left_in_word.eq(WORD_BITS - 1),
                    left.eq(self.length.storage - 1), tick.eq(self.divider.storage),
                ).Else(
                    underrun.eq(1),
                ),
            ).Elif(busy,
                If(~due,
                    tick.eq(tick - 1),
                ).Elif(left == 0,
                    busy.eq(0),
                ).Elif(left_in_word != 0,
                    word.eq(word[1:]), left_in_word.eq(left_in_word - 1),
                    left.eq(left - 1), tick.eq(self.divider.storage),
                ).Elif(fifo.readable,
                    word.eq(fifo.dout), left_in_word.eq(WORD_BITS - 1),
                    left.eq(left - 1), tick.eq(self.divider.storage),
                ).Else(
                    busy.eq(0), underrun.eq(1),
                ),
            ),
        ]
        take = Signal()
        self.comb += [
            take.eq((start & fifo.readable & (self.length.storage != 0))
                    | (busy & due & (left != 0) & (left_in_word == 0) & fifo.readable)),
            fifo.re.eq(take),
            fifo.reset.eq(clear),
        ]


class CcHelpers(LiteXModule):
    """The two helpers of one CC line. ``pads`` has ``rx`` (the receiver's
    comparator output), ``tx`` (the BMC driver's data) and ``tx_en`` (its
    enable)."""

    def __init__(self, pads, capture_depth=16, tx_depth=8):
        self.capture = InputCapture(pads.rx, depth=capture_depth)
        self.shifter = HalfBitShifter(depth=tx_depth)
        self.comb += [pads.tx.eq(self.shifter.tx), pads.tx_en.eq(self.shifter.tx_en)]

"""The forwarding path between the two ports: rate matching, the decision
to forward or drop, and the output selector.

docs/architecture/index.rst: each port's received bytes cross from its
receive clock (RXC, the cable's) to evampire's 125 MHz transmit clock
through a small asynchronous buffer (``RateMatch``), and come out on the
other port. The two clocks may differ by up to 200 ppm; the buffer's slack
sets the longest frame that can be forwarded.

``ForwardFramer`` reads a frame from the buffer. It reads the destination
address first, so that LLDP frames (to 01-80-C2-00-00-0E), which are not
forwarded (requirements.rst), are dropped before anything goes out, and so
are all frames while forwarding is off (the speed policy). Otherwise it asks
the other port's ``TxArbiter`` for the line.

``TxArbiter`` is a port's output selector. It sends a full preamble and the
SFD ahead of every frame, whatever arrived, passes the frame on and keeps a
12-byte gap after it. It takes a forwarded frame or a frame from the
processor, never interrupting one that is under way: a processor frame waits
for an idle line, and a forwarded frame that starts while a processor frame
is being sent is dropped (architecture/index.rst).

Every block here runs in the 125 MHz domain and advances on ``byte_ce``,
which is every cycle at 1000 Mbit/s and every 10 or 100 cycles at 100 and
10 Mbit/s (``rgmii.TxTiming``), so the same logic serves every speed.

SPDX-License-Identifier: Apache-2.0
"""

from migen import (Array, Case, Cat, ClockDomainsRenamer, FSM, If, Module, Mux, NextState,
                   NextValue, Record, ResetInserter, Signal, log2_int)
from migen import Memory
from migen.fhdl.specials import READ_FIRST
from migen.genlib.cdc import MultiReg

from evampire_rtl.ethernet.rgmii import PREAMBLE, SFD

# The LLDP destination address (IEEE 802.1AB's nearest-bridge group), which
# is not forwarded.
LLDP_ADDRESS = bytes([0x01, 0x80, 0xC2, 0x00, 0x00, 0x0E])

# Entries of a rate-matching buffer. A frame starts at about 11 bytes (the
# two bytes of slack below, the 8 bytes of the output's preamble and SFD,
# and one), with room for the clocks' drift either way.
DEPTH = 32
# Byte times to wait after a frame's first byte reaches the read side before
# reading it: the slack against the read side running faster. At 200 ppm a
# byte of slack covers 5000 bytes of frame.
SLACK = 2
# Bytes of preamble and SFD before every frame, and the shortest gap.
PREAMBLE_BYTES = 8
GAP_BYTES = 12
# The output gap before a forwarded frame follows the gap it arrived with,
# so that frames that arrive close together do not fill the buffer: the
# input gap (preamble included) less the output's 8 bytes of preamble and
# SFD, between the shortest gap a receiver may see (8 bytes) and 12.
MIN_GAP_BYTES = 8
GAP_FIELD = 6
# A buffer holding more than this while a frame waits to go out sends it
# after the shortest gap instead, so that a receive clock faster than the
# transmit clock cannot fill it over a run of frames: the input's frames
# come at least 20 bytes apart on average (gap and preamble), the output's
# then 16. In step, a frame is granted the line with 5 entries held. With
# the receive clock 200 ppm fast the buffer then peaks at 25 of its 32
# entries over a long run of 1518-byte frames (at 29 with a threshold of
# 10).
LEVEL_HIGH = 6


class GrayFIFO(Module):
    """An asynchronous first-in first-out buffer of ``depth`` (a power of
    two) entries of ``width`` bits, written in ``cd_w`` and read in
    ``cd_r``. The write and read pointers cross between the clocks in Gray
    code through two flip-flops each (port-logic.rst), so a pointer read
    while it changes is either its old or its new value. The storage is a
    memory, written in ``cd_w`` and read without a clock, so that the resource
    report counts it with the chip's other memories. The oldest entry is
    moved into a register, ``dout``, which is valid while ``readable``: the
    read of the memory, a multiplexer over every entry, then ends at a
    flip-flop, and what reads ``dout`` starts from one, so the two do not
    add up in one clock cycle.

    With ``spare``, the buffer holds at most ``depth - 1`` entries, and the
    entry the write pointer names is then always free: the write enable of
    the storage is ``we`` alone, and only the pointer waits for room, so
    that the full flag does not reach every entry."""

    def __init__(self, width, depth, cd_w, cd_r, name=None, spare=False):
        bits = log2_int(depth)
        self.din = Signal(width)
        self.we = Signal()
        self.writable = Signal()
        self.dout = Signal(width)
        self.re = Signal()
        self.readable = Signal()
        # Empty the buffer: clear_w in cd_w and clear_r in cd_r, both held
        # long enough to overlap (core.py holds them while a port's link is
        # down).
        self.clear_w = Signal()
        self.clear_r = Signal()
        # Entries held, in cd_r: those the write side had written a few
        # cd_r clocks ago, less those read, with dout. It is registered, so
        # that the arithmetic from the synchronised pointer does not add to
        # the paths of what reads it.
        self.level = Signal(bits + 2)
        # Entries held as the write side sees it, in cd_w: those written,
        # less those the read side had read two cd_w clocks ago, so never
        # fewer than are held. room2 says two more can be written.
        self.level_w = Signal(bits + 2)
        self.room2 = Signal()

        storage = Memory(width, depth, name=name)
        # The write port can read too: Migen's simulator cannot lower a
        # port that only writes. Synthesis removes the read, which nothing
        # uses.
        wr = storage.get_port(write_capable=True, mode=READ_FIRST, clock_domain=cd_w)
        rd = storage.get_port(async_read=True, clock_domain=cd_r)
        self.specials += storage, wr, rd
        # Pointers with one bit more than the address: full and empty differ
        # in that bit.
        w_bin, r_bin = Signal(bits + 1), Signal(bits + 1)
        w_gray, r_gray = Signal(bits + 1), Signal(bits + 1)
        w_gray_in_r, r_gray_in_w = Signal(bits + 1), Signal(bits + 1)
        self.specials += [
            MultiReg(w_gray, w_gray_in_r, cd_r),
            MultiReg(r_gray, r_gray_in_w, cd_w),
        ]

        def to_gray(b):
            return b ^ (b >> 1)

        # The write side.
        r_bits = [r_gray_in_w[bits]]
        for i in reversed(range(bits)):
            r_bits.insert(0, r_bits[0] ^ r_gray_in_w[i])
        r_bin_in_w = Signal(bits + 1)
        self.comb += [
            r_bin_in_w.eq(Cat(*r_bits)),
            self.level_w.eq((w_bin - r_bin_in_w)[:bits + 1]),
            self.room2.eq(self.level_w <= depth - 2 - spare),
        ]
        # The full flag is a register, worked out a clock ahead from the
        # write pointer it will have, so that the write enable, which
        # reaches every entry, starts at a flip-flop. Its view of the read
        # pointer is a clock older, which can only make it say full when
        # an entry has just been freed, never the other way.
        full = Signal()
        w_next = Signal(bits + 1)
        w_after = Signal(bits + 1)
        self.comb += [
            w_next.eq(w_bin + 1),
            w_after.eq(Mux(self.we & ~full, w_next, w_bin)),
            self.writable.eq(~full),
        ]
        if spare:
            getattr(self.sync, cd_w).__iadd__(full.eq(
                ~self.clear_w & ((w_after - r_bin_in_w)[:bits + 1] >= depth - 1)))
        else:
            getattr(self.sync, cd_w).__iadd__(full.eq(
                ~self.clear_w
                & ((w_after ^ (w_after >> 1)) == (r_gray_in_w ^ (0b11 << (bits - 1))))))
        self.comb += [
            wr.adr.eq(w_bin[:bits]),
            wr.dat_w.eq(self.din),
            wr.we.eq(self.we if spare else self.we & ~full),
        ]
        getattr(self.sync, cd_w).__iadd__(If(self.clear_w,
            w_bin.eq(0),
            w_gray.eq(0),
        ).Elif(self.we & ~full,
            w_bin.eq(w_next),
            w_gray.eq(to_gray(w_next)),
        ))

        # The read side: the oldest entry waits in dout. It is taken with
        # re, and the next entry, if there is one, moves in at once.
        r_next = Signal(bits + 1)
        stored = Signal()
        take = Signal()
        load = Signal()
        self.comb += [
            r_next.eq(r_bin + 1),
            stored.eq(r_gray != w_gray_in_r),
            rd.adr.eq(r_bin[:bits]),
            take.eq(self.re & self.readable),
            load.eq(stored & (~self.readable | take) & ~self.clear_r),
        ]
        # The write pointer in binary, from its Gray code.
        w_bits = [w_gray_in_r[bits]]
        for i in reversed(range(bits)):
            w_bits.insert(0, w_bits[0] ^ w_gray_in_r[i])
        w_bin_in_r = Signal(bits + 1)
        self.comb += w_bin_in_r.eq(Cat(*w_bits))
        getattr(self.sync, cd_r).__iadd__(
            self.level.eq((w_bin_in_r - r_bin)[:bits + 1] + self.readable))
        getattr(self.sync, cd_r).__iadd__(
            If(self.clear_r,
                r_bin.eq(0),
                r_gray.eq(0),
                self.readable.eq(0),
            ).Elif(load,
                self.dout.eq(rd.dat_r),
                self.readable.eq(1),
                r_bin.eq(r_next),
                r_gray.eq(to_gray(r_next)),
            ).Elif(take,
                self.readable.eq(0),
            ))


class RateMatch(Module):
    """The asynchronous buffer from a port's receive clock ``cd_w`` to the
    transmit clock ``cd_r``. ``sink`` is an ``rgmii.RxBytes`` in ``cd_w``;
    a byte that finds the buffer full is lost and the frame's next byte is
    marked as an error."""

    def __init__(self, sink, byte_tick=1, cd_w="eth_rx", cd_r="eth_tx", depth=DEPTH,
                 name=None):
        self.submodules.fifo = fifo = GrayFIFO(8 + 3 + GAP_FIELD, depth, cd_w, cd_r, name)
        lost = Signal()
        # The byte times between the end of one frame and the start of the
        # next (the gap and the preamble, which the receiver removed), kept
        # with the next frame's first byte; saturating.
        idle = Signal(GAP_FIELD)
        in_frame = Signal()
        self.comb += [
            fifo.din.eq(Cat(sink.data, sink.first, sink.last, sink.error | lost, idle)),
            fifo.we.eq(sink.valid),
        ]
        self.clear_w = fifo.clear_w
        self.clear_r = fifo.clear_r
        self.level = fifo.level
        getattr(self.sync, cd_w).__iadd__([
            If(self.clear_w,
                lost.eq(0), in_frame.eq(0), idle.eq(0),
            ).Elif(sink.valid,
                lost.eq(~fifo.writable & ~sink.last),
                in_frame.eq(~sink.last),
                If(sink.last, idle.eq(0)),
            ).Elif(~in_frame & byte_tick & (idle != 2**GAP_FIELD - 1),
                idle.eq(idle + 1),
            ),
        ])
        # The read side, in cd_r.
        self.readable = fifo.readable
        self.re = fifo.re
        self.data = fifo.dout[0:8]
        self.first = fifo.dout[8]
        self.last = fifo.dout[9]
        self.error = fifo.dout[10]
        self.gap = fifo.dout[11:11 + GAP_FIELD]


class TxArbiter(Module):
    """A port's output selector, in ``cd``. Sources ask with ``*_start``;
    once granted they give bytes (``*_valid``, ``*_data``, ``*_error``,
    ``*_last``) whenever ``*_take`` is high, the last with ``*_last``. The
    output (``valid``, ``data``, ``error``) goes to ``rgmii.RGMIITx``.

    A source with no byte when one is taken has its frame ended there, with
    an error, and ``*_abort`` pulses: the source must then drop the rest
    of that frame, not ask for the line again to send it: it would go out
    as a frame without its start, the destination address among it."""

    def __init__(self, byte_ce, cd="eth_tx"):
        self.fwd_gap = Signal(max=GAP_BYTES + 1, reset=GAP_BYTES)
        self.valid = Signal()
        self.data = Signal(8)
        self.error = Signal()

        names = ("fwd", "proc")
        src = {}
        for n in names:
            s = dict(start=Signal(name=f"{n}_start"), grant=Signal(name=f"{n}_grant"),
                     refused=Signal(name=f"{n}_refused"), take=Signal(name=f"{n}_take"),
                     abort=Signal(name=f"{n}_abort"),
                     valid=Signal(name=f"{n}_valid"), data=Signal(8, name=f"{n}_data"),
                     error=Signal(name=f"{n}_error"), last=Signal(name=f"{n}_last"))
            src[n] = s
            for k, v in s.items():
                setattr(self, f"{n}_{k}", v)

        owner = Signal()  # 0 forwarded, 1 processor
        count = Signal(max=PREAMBLE_BYTES + 1)
        # Byte times since the last frame ended, up to GAP_BYTES. The byte
        # time of the grant is itself idle, so a gap of g is granted after
        # g - 1 of them.
        idle = Signal(max=GAP_BYTES + 1, reset=GAP_BYTES)
        sel = {k: Array([src["fwd"][k], src["proc"][k]])[owner]
               for k in ("valid", "data", "error", "last")}

        self.submodules.fsm = fsm = _in(cd, FSM(reset_state="IDLE"))
        getattr(self.sync, cd).__iadd__(
            If(fsm.ongoing("IDLE") & byte_ce & (idle != GAP_BYTES), idle.eq(idle + 1)))
        fsm.act("IDLE",
            If(byte_ce,
                # A forwarded frame takes an idle line first, after the gap
                # it arrived with; a processor frame waits for an idle line
                # and a full gap.
                If(src["fwd"]["start"] & (idle + 1 >= self.fwd_gap),
                    src["fwd"]["grant"].eq(1),
                    NextValue(owner, 0), NextValue(count, 0), NextState("PREAMBLE"),
                ).Elif(src["proc"]["start"] & ~src["fwd"]["start"] & (idle + 1 >= GAP_BYTES),
                    src["proc"]["grant"].eq(1),
                    NextValue(owner, 1), NextValue(count, 0), NextState("PREAMBLE"),
                ),
            ),
        )
        # While a processor frame goes out, a forwarded one is refused.
        self.comb += src["fwd"]["refused"].eq(
            src["fwd"]["start"] & (owner == 1)
            & (fsm.ongoing("PREAMBLE") | fsm.ongoing("DATA")))
        fsm.act("PREAMBLE",
            self.valid.eq(1),
            self.data.eq(PREAMBLE),
            If(count == PREAMBLE_BYTES - 1, self.data.eq(SFD)),
            If(byte_ce,
                NextValue(count, count + 1),
                If(count == PREAMBLE_BYTES - 1, NextState("DATA")),
            ),
        )
        fsm.act("DATA",
            self.valid.eq(1),
            self.data.eq(sel["data"]),
            # A source with no byte ready (it should always have one) sends
            # an error, so the frame is not taken as good.
            self.error.eq(sel["error"] | ~sel["valid"]),
            If(owner == 0, src["fwd"]["take"].eq(byte_ce))
            .Else(src["proc"]["take"].eq(byte_ce)),
            If(byte_ce & sel["valid"] & sel["last"],
                NextValue(idle, 0), NextState("IDLE"),
            ).Elif(byte_ce & ~sel["valid"],
                # The source has no byte (its buffer ran dry, or its frame
                # lost its end): this byte, an error, ends the frame, so
                # that the line is never held by a frame without an end.
                If(owner == 0, src["fwd"]["abort"].eq(1))
                .Else(src["proc"]["abort"].eq(1)),
                NextValue(idle, 0), NextState("IDLE"),
            ),
        )


def _in(cd, module):
    """``module`` with its sys domain renamed ``cd``."""
    return ClockDomainsRenamer(cd)(module)


class ForwardFramer(Module):
    """Takes frames from ``buf`` (a ``RateMatch`` read side) in ``cd`` and
    gives them to ``arb`` (the other port's ``TxArbiter``), or drops them.
    ``enable`` is forwarding on (the speed policy). ``clear`` (in ``cd``)
    holds the framer idle, while its buffer is emptied.

    A frame ends at the entry marked ``last``, or, if that entry was lost
    (a full buffer), at the next frame's first entry; the frame then goes
    out ending with an error, as does one whose buffer runs dry."""

    def __init__(self, buf, arb, byte_ce, enable, cd="eth_tx"):
        self.dropped_lldp = Signal()     # pulses per dropped frame, for tests
        self.dropped_busy = Signal()
        self.dropped_off = Signal()
        self.forwarded = Signal()
        self.clear = Signal()

        # Every byte read from the buffer, for the processor's receive path,
        # which so sees every frame, those dropped here included.
        # Registered, so that the receive path's logic starts at flip-flops
        # rather than at the end of this framer's.
        self.tap = tap = Record([("valid", 1), ("data", 8), ("first", 1), ("last", 1),
                                 ("error", 1)])
        getattr(self.sync, cd).__iadd__([
            tap.valid.eq(buf.re & buf.readable),
            tap.data.eq(buf.data),
            tap.first.eq(buf.first),
            tap.last.eq(buf.last),
            tap.error.eq(buf.error),
        ])

        da = [Signal(8, name=f"da{i}") for i in range(6)]
        da_err = [Signal(name=f"da_err{i}") for i in range(6)]
        gap_in = Signal(GAP_FIELD)
        # The gap the frame came with, less the preamble, between 8 and 12
        # bytes; or the shortest gap while the buffer is fuller than it
        # should be (LEVEL_HIGH).
        # Registered, like the level it compares, to keep the gap's path
        # short; a clock late changes nothing in a gap of 8 byte times.
        over = Signal()
        getattr(self.sync, cd).__iadd__(over.eq(buf.level > LEVEL_HIGH))
        self.comb += arb.fwd_gap.eq(
            Mux(over, MIN_GAP_BYTES,
                Mux(gap_in >= GAP_BYTES + PREAMBLE_BYTES, GAP_BYTES,
                    Mux(gap_in <= MIN_GAP_BYTES + PREAMBLE_BYTES, MIN_GAP_BYTES,
                        gap_in - PREAMBLE_BYTES))))
        n = Signal(max=8)
        is_lldp = Signal()
        self.comb += is_lldp.eq(Cat(*da) == int.from_bytes(LLDP_ADDRESS, "little"))
        # The next entry starts another frame.
        next_frame = Signal()
        self.comb += next_frame.eq(buf.readable & buf.first)

        self.submodules.fsm = fsm = _in(cd, ResetInserter()(FSM(reset_state="IDLE")))
        self.comb += fsm.reset.eq(self.clear)
        # Wait for a frame's first byte, then SLACK byte times.
        # A frame that is already waiting when the last one ends has its
        # bytes behind it, and needs no slack.
        waiting = Signal()
        fsm.act("IDLE",
            NextValue(waiting, 0),
            If(buf.readable & ~buf.first,
                # Not a frame's start: a remnant; throw it away.
                buf.re.eq(1),
            ).Elif(buf.readable & waiting,
                NextValue(gap_in, buf.gap),
                NextValue(n, 0), NextState("ADDRESS"),
            ).Elif(buf.readable & byte_ce,
                NextValue(gap_in, buf.gap),
                NextValue(n, 0), NextState("SLACK"),
            ),
        )
        fsm.act("SLACK",
            If(byte_ce,
                NextValue(n, n + 1),
                If(n == SLACK - 1, NextValue(n, 0), NextState("ADDRESS")),
            ),
        )
        # Read the destination address, and each byte's error flag, as fast
        # as they are in the buffer.
        fsm.act("ADDRESS",
            If(next_frame & (n != 0),
                # Another frame before six bytes: this one lost its end.
                NextValue(waiting, 1), NextState("IDLE"),
            ).Elif(buf.readable,
                buf.re.eq(1),
                Case(n, {i: [NextValue(da[i], buf.data), NextValue(da_err[i], buf.error)]
                         for i in range(6)}),
                NextValue(n, n + 1),
                If(buf.last,
                    # A frame shorter than an address: drop what is left.
                    NextState("IDLE"),
                ).Elif(n == 5, NextState("DECIDE")),
            ),
        )
        fsm.act("DECIDE",
            If(~enable,
                self.dropped_off.eq(1), NextState("DISCARD"),
            ).Elif(is_lldp,
                self.dropped_lldp.eq(1), NextState("DISCARD"),
            ).Else(
                arb.fwd_start.eq(1),
                If(arb.fwd_grant,
                    self.forwarded.eq(1), NextValue(n, 0), NextState("SEND_ADDRESS"),
                ).Elif(arb.fwd_refused,
                    self.dropped_busy.eq(1), NextState("DISCARD"),
                ),
            ),
        )
        # The address bytes, then the rest of the frame from the buffer.
        fsm.act("SEND_ADDRESS",
            arb.fwd_valid.eq(1),
            arb.fwd_data.eq(Array(da)[n]),
            arb.fwd_error.eq(Array(da_err)[n]),
            If(arb.fwd_take,
                NextValue(n, n + 1),
                If(n == 5, NextState("SEND")),
            ),
        )
        # No byte to give (the buffer is empty, or the next frame's first
        # byte is next) makes the output selector end the frame with an
        # error (abort).
        fsm.act("SEND",
            arb.fwd_valid.eq(buf.readable & ~buf.first),
            arb.fwd_data.eq(buf.data),
            arb.fwd_error.eq(buf.error),
            arb.fwd_last.eq(buf.last),
            If(arb.fwd_abort,
                If(next_frame, NextValue(waiting, 1), NextState("IDLE"))
                .Else(NextState("DISCARD")),
            ).Elif(arb.fwd_take & buf.readable,
                buf.re.eq(1),
                If(buf.last, NextValue(waiting, 1), NextState("IDLE")),
            ),
        )
        # A dropped frame is read out at the rate it arrives, up to its last
        # byte or the next frame's first.
        fsm.act("DISCARD",
            If(next_frame,
                NextValue(waiting, 1), NextState("IDLE"),
            ).Elif(byte_ce & buf.readable,
                buf.re.eq(1),
                If(buf.last, NextValue(waiting, 1), NextState("IDLE")),
            ),
        )

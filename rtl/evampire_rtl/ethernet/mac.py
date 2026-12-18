"""The processor's own receive and transmit paths (docs/rtl/ethernet.rst,
requirements.rst: frame delivery to the processor, frame transmission by the
processor, frame storage).

Each direction has one frame slot of 1536 bytes, enough for the longest
normal frame (1522 bytes), in a memory of 512 words of 24 bits: three bytes
a word, so that three of the foundry's 512 x 8 SRAM macros, side by side,
hold it on the chip. The memory runs on the processor's clock (``sys``),
since the macros cannot run at 125 MHz at every corner; three bytes a word
keep up with 1000 Mbit/s (125 Mbyte/s) while that clock is at least
41.7 MHz.

Receive (``ProcessorRx``): on the 125 MHz clock, it watches the bytes that
each port's forwarding framer reads from its rate-matching buffer, so it
sees every frame, LLDP ones included. It takes one frame at a time, from
either port, compares its destination address with an address under a mask,
checks its checksum, and drops it if it is longer than 1522 bytes, shorter
than 64 or carries an error. The bytes cross to the processor's clock three
at a time, through a small buffer, and fill the slot; the slot is given to
the processor only if the frame was good. The processor reads the frame
four bytes at a time from a register, then releases the slot.

Transmit (``ProcessorTx``): the processor writes a frame four bytes at a
time into its slot, then its length and the ports to send it out of, and
starts it. On the 125 MHz clock the frame goes to each chosen port's output
selector (``forward.TxArbiter``) in turn, padded to 60 bytes, with its
checksum added; the output selector adds the preamble.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSR, CSRField, CSRStatus, CSRStorage
from liteeth.mac.crc import LiteEthMACCRCEngine
from migen import (Array, Cat, ClockDomainsRenamer, ClockSignal, FSM, If, Instance, Memory,
                   Module, Mux, NextState, NextValue, Record, Replicate, Signal)
from migen.genlib.cdc import MultiReg

from evampire_rtl.ethernet.cdc import stable
from evampire_rtl.ethernet.forward import GrayFIFO
from evampire_rtl.sram import MACRO

WORD_BYTES = 3
SLOT_WORDS = 512
SLOT_BYTES = WORD_BYTES * SLOT_WORDS     # 1536
MAX_FRAME = 1522                         # bytes, checksum included
MIN_FRAME = 64                           # bytes, checksum included
MIN_PAYLOAD = 60                         # bytes before the checksum
CRC_RESIDUE = 0xC704DD7B                 # the register after a good frame and its checksum
# Words to wait for before asking for the line, so that the transmit path
# never runs dry while its words cross from the processor's clock.
TX_PREFETCH = 8
# Entries of the buffers between the clocks.
CROSS_DEPTH = 16


def tap_layout():
    """The bytes a forwarding framer reads from its buffer: one per cycle
    with ``valid``, in the 125 MHz domain."""
    return [("valid", 1), ("data", 8), ("first", 1), ("last", 1), ("error", 1)]


class Crc(Module):
    """The Ethernet checksum of the bytes given with ``ce``, LiteEth's CRC
    engine with a register. ``first`` marks a byte that starts a frame,
    whatever the register holds. ``next`` is the register with this byte;
    it reads ``CRC_RESIDUE`` after a good frame and its checksum.
    ``value_next`` is the checksum of the bytes so far with this one, as
    sent (its low byte first)."""

    def __init__(self):
        self.data = Signal(8)
        self.ce = Signal()
        self.first = Signal()
        self.submodules.engine = engine = LiteEthMACCRCEngine(8, 32, 0x04C11DB7)
        self.residue = Signal(32, reset=0xFFFFFFFF)
        self.next = Signal(32)
        self.value_next = Signal(32)
        self.comb += [
            engine.data.eq(self.data),
            engine.crc_prev.eq(Mux(self.first, 0xFFFFFFFF, self.residue)),
            self.next.eq(engine.crc_next),
            self.value_next.eq(engine.crc_next[::-1] ^ 0xFFFFFFFF),
        ]
        self.sync += If(self.ce, self.residue.eq(engine.crc_next))


class FrameMemory(Module):
    """One frame slot: ``SLOT_WORDS`` words of 24 bits, one port on the
    ``sys`` clock. ``en`` with ``we`` writes ``dat_w`` at ``adr``; ``en``
    alone reads, and the word is on ``dat_r`` after the next clock edge.
    With ``macros``, three SRAM macros, one byte each (``sram.py``);
    otherwise a Migen memory."""

    def __init__(self, macros=False, name="frame"):
        self.adr = Signal(max=SLOT_WORDS)
        self.dat_w = Signal(8 * WORD_BYTES)
        self.dat_r = Signal(8 * WORD_BYTES)
        self.we = Signal()
        self.en = Signal()
        self.macros = WORD_BYTES if macros else 0
        if macros:
            for lane in range(WORD_BYTES):
                self.specials += Instance(MACRO,
                    name   = f"{name}_b{lane}",
                    i_CLK  = ClockSignal("sys"),
                    i_CEN  = ~self.en,
                    i_GWEN = ~self.we,
                    i_WEN  = Replicate(0, 8),
                    i_A    = self.adr,
                    i_D    = self.dat_w[8 * lane:8 * lane + 8],
                    o_Q    = self.dat_r[8 * lane:8 * lane + 8])
        else:
            mem = Memory(8 * WORD_BYTES, SLOT_WORDS, name=name)
            port = mem.get_port(write_capable=True)
            self.specials += mem, port
            self.comb += [
                port.adr.eq(self.adr),
                port.dat_w.eq(self.dat_w),
                port.we.eq(self.en & self.we),
                self.dat_r.eq(port.dat_r),
            ]


def _entry_layout():
    """What crosses from the 125 MHz clock to the processor's: a word of
    up to three bytes, how many of them count, and flags."""
    return [("data", 24), ("count", 2), ("start", 1), ("end", 1), ("good", 1), ("port", 1)]


class ProcessorRx(LiteXModule):
    """The receive path. ``taps`` holds one ``tap_layout`` record per
    port, in ``cd``; ``clears``, one signal per port in ``cd``, is high
    while that port's framer is emptied (its hold), which ends a frame of
    that port under way as one that lost its end."""

    def __init__(self, taps, cd="eth_tx", macros=False, clears=None):
        self.address = CSRStorage(48, description="The address to receive, first byte in bits 7-0.")
        self.mask = CSRStorage(48, reset=2**48 - 1,
                               description="The address bits that must match.")
        self.status = CSRStatus(fields=[
            CSRField("ready", size=1, description="A frame is in the slot."),
            CSRField("port", size=1, description="The port it came from: 0 is A, 1 is B."),
            CSRField("length", size=11, description="Its length in bytes, without the checksum."),
            CSRField("dropped", size=8, description="Good frames dropped for a full slot (wraps)."),
        ])
        self.data = CSRStatus(32, description="The next four bytes of the frame, the first in "
                                              "bits 7-0; reading moves on by four.")
        self.release = CSR()       # a write empties the slot

        # The 125 MHz side.
        address = stable(self, self.address.storage, cd, "rx_address")
        mask = stable(self, self.mask.storage, cd, "rx_mask", reset=2**48 - 1)
        self.submodules.cross = cross = GrayFIFO(len(Cat(*[Signal(w) for _, w in _entry_layout()])),
                                                 CROSS_DEPTH, cd, "sys", name="rx_cross",
                                                 spare=True)
        entry = Record(_entry_layout())
        sync = getattr(self.sync, cd)
        self.submodules.crc = crc = ClockDomainsRenamer(cd)(Crc())

        # Three stages, each a clock, so that each fits the 125 MHz clock:
        # 0 chooses the port and follows the frame; 1 checks the frame and
        # packs its bytes; 2 writes the entries into the crossing.

        # Stage 0: the byte this cycle, from the frame's port, or the first
        # byte of a frame on either port when none is under way. A first
        # byte while a frame is under way means that frame lost its end:
        # stage 0 then marks it aborted and drops the new frame. So does a
        # clear of the frame's port, whose framer then gives no more of it:
        # without that, the other port's frames would wait for this port's
        # next frame.
        in_frame = Signal()
        port = Signal()
        new_port = Signal()
        self.comb += new_port.eq(~(taps[0].valid & taps[0].first) & taps[1].valid & taps[1].first)
        cur = Record(tap_layout())
        use = Signal()
        self.comb += [
            use.eq(Mux(in_frame, port, new_port)),
            If(use, cur.raw_bits().eq(taps[1].raw_bits())).Else(cur.raw_bits().eq(taps[0].raw_bits())),
        ]
        starting = Signal()
        lost_end = Signal()
        byte = Signal()
        cleared = Signal()
        if clears is not None:
            self.comb += cleared.eq(Array(clears)[port])
        self.comb += [
            starting.eq(~in_frame & cur.valid & cur.first),
            lost_end.eq(in_frame & ((cur.valid & cur.first) | cleared)),
            byte.eq((starting | (in_frame & ~lost_end)) & cur.valid),
        ]
        # What stage 0 hands to stage 1.
        s1 = Record([("byte", 1), ("start", 1), ("abort", 1), ("data", 8), ("last", 1),
                     ("error", 1), ("port", 1)])
        sync += [
            s1.byte.eq(byte), s1.start.eq(starting), s1.abort.eq(lost_end),
            s1.data.eq(cur.data), s1.last.eq(cur.last), s1.error.eq(cur.error),
            s1.port.eq(Mux(starting, use, port)),
            If(lost_end | (byte & cur.last),
                in_frame.eq(0),
            ).Elif(starting,
                in_frame.eq(1), port.eq(use),
            ),
        ]

        # Stage 1: the checks and the packing.
        count = Signal(max=2048)               # bytes so far, saturating
        match = Signal()
        bad = Signal()                         # an error, or a lost entry
        held = Signal(16)                      # bytes waiting for a word
        phase = Signal(2)                      # bytes in held
        started = Signal()                     # the first entry has gone
        first = Signal()
        self.comb += first.eq(s1.byte & s1.start)

        # The address check, byte by byte.
        addr_bytes = Array(address[8 * i:8 * i + 8] for i in range(6))
        mask_bytes = Array(mask[8 * i:8 * i + 8] for i in range(6))
        byte_ok = Signal()
        idx = Signal(3)
        self.comb += [
            idx.eq(Mux(first, 0, Mux(count < 6, count, 0))),
            byte_ok.eq(((s1.data ^ addr_bytes[idx]) & mask_bytes[idx]) == 0),
        ]
        # The length checks as registers, kept with count, so that the
        # verdict starts at flip-flops rather than at 11-bit comparisons:
        # long_enough is count >= MIN_FRAME - 1, short_enough count <=
        # MAX_FRAME - 1, so that with this byte the frame is 64 to 1522
        # bytes long when both are set.
        long_enough = Signal()
        short_enough = Signal(reset=1)
        count_next = Signal(max=2048)
        self.comb += count_next.eq(Mux(count == 2047, 2047, count + 1))
        # The address bytes are the first six; the check counts only there.
        in_address = Signal()
        self.comb += in_address.eq(first | (count < 6))
        # An entry lost in the crossing this cycle (stage 2) makes the frame
        # bad from the next; its end entry, made in this same cycle, must
        # already count it.
        lost_now = Signal()
        # The verdict but for the checksum, which stage 2 adds: there the CRC
        # register holds the value after the frame's last byte.
        good = Signal()
        self.comb += good.eq(
            Mux(first, 1, match) & (byte_ok | ~in_address) & ~bad & ~lost_now & ~s1.error
            & ~first & long_enough & short_enough)

        self.comb += [
            crc.data.eq(s1.data),
            crc.ce.eq(s1.byte),
            crc.first.eq(first),
        ]
        # The entry: a full word of three bytes, or the frame's last bytes
        # with its verdict, or, for a frame that lost its end, its verdict
        # alone (bad).
        push = Signal()
        self.comb += [
            entry.port.eq(s1.port),
            entry.start.eq(~started | first),
            If(s1.abort,
                push.eq(1), entry.end.eq(1), entry.good.eq(0), entry.count.eq(phase),
                entry.data.eq(held), entry.start.eq(~started),
            ).Elif(s1.byte & s1.last,
                push.eq(1), entry.end.eq(1), entry.good.eq(good),
                entry.count.eq(Mux(first, 1, phase + 1)),
                entry.data.eq(Mux(first | (phase == 0), s1.data, Mux(phase == 1,
                              Cat(held[:8], s1.data), Cat(held, s1.data)))),
            ).Elif(s1.byte & ~first & (phase == 2),
                push.eq(1), entry.count.eq(3), entry.data.eq(Cat(held, s1.data)),
            ),
        ]
        # Stage 2: the entry into the crossing. An entry that finds the
        # crossing full is lost, and its frame is bad, unless it was the
        # frame's end (the next frame's start flag then resets the slot).
        # The end entry's verdict gains the checksum here: in this cycle the
        # CRC register holds the value after the frame's last byte (a first
        # byte of the next frame in stage 1 reaches it only at the clock).
        entry2 = Record(_entry_layout())
        push2 = Signal()
        din = Record(_entry_layout())
        sync += [entry2.raw_bits().eq(entry.raw_bits()), push2.eq(push)]
        self.comb += [
            din.raw_bits().eq(entry2.raw_bits()),
            din.good.eq(entry2.good & (crc.residue == CRC_RESIDUE)),
            cross.din.eq(din.raw_bits()), cross.we.eq(push2),
            lost_now.eq(push2 & ~cross.writable & ~entry2.end),
        ]
        sync += [
            If(push, started.eq(1)),
            If(s1.abort | (s1.byte & s1.last),
                started.eq(0), phase.eq(0), count.eq(0), bad.eq(0),
                long_enough.eq(0), short_enough.eq(1),
            ).Elif(s1.byte,
                If(first,
                    count.eq(1), match.eq(byte_ok),
                    long_enough.eq(1 >= MIN_FRAME - 1), short_enough.eq(1),
                    bad.eq(s1.error), held.eq(s1.data), phase.eq(1),
                ).Else(
                    count.eq(count_next),
                    long_enough.eq(count_next >= MIN_FRAME - 1),
                    short_enough.eq(count_next <= MAX_FRAME - 1),
                    If(count < 6, match.eq(match & byte_ok)),
                    If(s1.error, bad.eq(1)),
                    If(phase == 2,
                        phase.eq(0),
                    ).Else(
                        held.eq(Mux(phase == 0, s1.data, Cat(held[:8], s1.data))),
                        phase.eq(phase + 1),
                    ),
                ),
            ),
            If(lost_now, bad.eq(1)),
        ]

        # The processor's side.
        self.submodules.memory = memory = FrameMemory(macros, name="rx_buffer")
        got = Record(_entry_layout())
        self.comb += [got.raw_bits().eq(cross.dout), cross.re.eq(1)]
        full = Signal()                        # the slot holds a frame
        writing = Signal()                     # filling the slot
        waddr = Signal(max=SLOT_WORDS + 1)
        length = Signal(11)
        rx_port = Signal()
        dropped = Signal(8)
        take = Signal()
        self.comb += take.eq(cross.readable)
        # This entry belongs to a frame being stored: a frame's first entry
        # starts one if the slot is free.
        storing = Signal()
        base_addr = Signal(max=SLOT_WORDS + 1)
        base_len = Signal(11)
        self.comb += [
            storing.eq(Mux(got.start, ~full, writing)),
            base_addr.eq(Mux(got.start, 0, waddr)),
            base_len.eq(Mux(got.start, 0, length)),
        ]
        write_now = Signal()
        self.comb += write_now.eq(take & storing & (got.count != 0) & (base_addr != SLOT_WORDS))
        self.sync += [
            If(take,
                writing.eq(storing & ~got.end),
                If(storing,
                    waddr.eq(Mux(write_now, base_addr + 1, base_addr)),
                    length.eq(base_len + got.count),
                ),
                If(got.end & got.good,
                    If(storing,
                        full.eq(1), rx_port.eq(got.port),
                        length.eq(base_len + got.count - 4),
                    ).Else(
                        dropped.eq(dropped + 1),
                    ),
                ),
            ),
            If(self.release.re, full.eq(0)),
        ]

        # Reading: a queue of up to six bytes, filled from the slot a word
        # at a time while it holds fewer than four, and a 32-bit register
        # that the data register shows, loaded from the queue when four
        # bytes are there and emptied by each read. The register changes
        # only between reads, so a read takes exactly the word it shows,
        # whether the read strobe comes with the read or a clock after it.
        queue = Signal(48)
        have = Signal(3)
        raddr = Signal(max=SLOT_WORDS + 1)
        pending = Signal()
        refill = Signal()
        out_word = Signal(32)
        out_full = Signal()
        load = Signal()
        self.comb += [
            refill.eq(full & ~pending & (have <= 3) & (raddr != SLOT_WORDS)),
            load.eq(~out_full & (have >= 4)),
        ]
        after_load = Signal(48)
        have_after = Signal(3)
        self.comb += [
            after_load.eq(Mux(load, queue >> 32, queue)),
            have_after.eq(Mux(load, have - 4, have)),
        ]
        self.sync += [
            pending.eq(refill),
            If(refill, raddr.eq(raddr + 1)),
            If(pending,
                queue.eq(after_load | (memory.dat_r << (8 * have_after))),
                have.eq(have_after + 3),
            ).Else(
                queue.eq(after_load),
                have.eq(have_after),
            ),
            If(load, out_word.eq(queue[:32]), out_full.eq(1)),
            If(self.data.we, out_full.eq(0)),
            If(self.release.re | ~full,
                queue.eq(0), have.eq(0), raddr.eq(0), pending.eq(0),
                out_full.eq(0), out_word.eq(0),
            ),
        ]

        # The slot's one port: the processor's side writes while the slot is
        # empty, and reads while it is full.
        self.comb += [
            If(full,
                memory.adr.eq(raddr), memory.en.eq(refill), memory.we.eq(0),
            ).Else(
                memory.adr.eq(base_addr), memory.en.eq(write_now),
                memory.we.eq(1), memory.dat_w.eq(got.data),
            ),
            self.data.status.eq(out_word),
            self.status.fields.ready.eq(full),
            self.status.fields.port.eq(rx_port),
            self.status.fields.length.eq(length),
            self.status.fields.dropped.eq(dropped),
        ]


class ProcessorTx(LiteXModule):
    """The transmit path. ``arbs`` are the ports' output selectors
    (``forward.TxArbiter``), A then B, in ``cd``; ``byte_ce`` is the
    transmit side's byte enable."""

    def __init__(self, arbs, byte_ce, cd="eth_tx", macros=False):
        self.data = CSRStorage(32, description="Four more bytes of the frame, the first in "
                                               "bits 7-0.")
        self.control = CSRStorage(fields=[
            CSRField("length", size=11, description="The frame's length in bytes, without the "
                                                    "checksum; at most 1518."),
            CSRField("ports", size=2, description="Bit 0: send out of port A; bit 1: port B."),
        ])
        self.start = CSR()          # a write sends the frame
        self.status = CSRStatus(fields=[
            CSRField("busy", size=1, description="The frame is being sent."),
            CSRField("aborted", size=2, description="Ports on which the last frame was cut "
                                                    "short."),
        ])

        # The processor's side: pack bytes into the slot.
        self.submodules.memory = memory = FrameMemory(macros, name="tx_buffer")
        busy = Signal()
        queue = Signal(56)
        have = Signal(3)
        waddr = Signal(max=SLOT_WORDS + 1)
        flush = Signal()
        add = Signal()
        self.comb += add.eq(self.data.re & ~busy)
        write_word = Signal()
        self.comb += write_word.eq(~busy & ((have >= 3) | (flush & (have != 0)))
                                   & (waddr != SLOT_WORDS))
        merged = Signal(56)
        have_m = Signal(3)
        self.comb += [
            merged.eq(Mux(add, queue | (self.data.storage << (8 * have)), queue)),
            have_m.eq(Mux(add, have + 4, have)),
        ]
        self.sync += [
            If(write_word,
                waddr.eq(waddr + 1),
                queue.eq(merged >> 24),
                have.eq(Mux(have_m >= 3, have_m - 3, 0)),
            ).Else(
                queue.eq(merged), have.eq(have_m),
            ),
        ]

        # Starting: the length and ports are latched, the last bytes written,
        # and the 125 MHz side asked for passes.
        length = Signal(11)
        ports = Signal(2)
        words = Signal(max=SLOT_WORDS + 1)   # words written, latched at start
        req = Signal()                 # toggles to start a frame
        done_sync = Signal()
        done = Signal()                # toggles when a frame is sent (cd)
        self.specials += MultiReg(done, done_sync)
        self.sync += [
            If(self.start.re & ~busy,
                length.eq(self.control.fields.length),
                ports.eq(self.control.fields.ports),
                flush.eq(1),
            ),
            If(flush & ~write_word,
                flush.eq(0), busy.eq(1), req.eq(~req), words.eq(waddr),
            ),
            If(busy & (done_sync == req),
                busy.eq(0), waddr.eq(0), queue.eq(0), have.eq(0),
            ),
        ]

        # Streaming the words to the 125 MHz side, once per pass it asks for.
        self.submodules.cross = cross = GrayFIFO(24, CROSS_DEPTH, "sys", cd, name="tx_cross")
        pass_req = Signal()            # toggles, from cd, for each pass
        pass_sync = Signal()
        self.specials += MultiReg(pass_req, pass_sync)
        pass_seen = Signal()
        raddr = Signal(max=SLOT_WORDS + 1)
        streaming = Signal()
        pending = Signal()
        # A word read every clock: the one in flight (pending) needs room
        # too, so a read is issued only while two more fit.
        issue = Signal()
        self.comb += issue.eq(streaming & (raddr != words)
                              & Mux(pending, cross.room2, cross.writable))
        self.sync += [
            If(busy & ~streaming & (pass_sync != pass_seen),
                pass_seen.eq(pass_sync), streaming.eq(1), raddr.eq(0),
            ),
            pending.eq(issue),
            If(issue, raddr.eq(raddr + 1)),
            If(streaming & ~issue & ~pending & (raddr == words), streaming.eq(0)),
        ]
        self.comb += [
            cross.din.eq(memory.dat_r),
            cross.we.eq(pending),
            If(busy,
                memory.adr.eq(raddr), memory.en.eq(issue), memory.we.eq(0),
            ).Else(
                memory.adr.eq(waddr), memory.en.eq(write_word), memory.we.eq(1),
                memory.dat_w.eq(merged[:24]),
            ),
        ]

        # The 125 MHz side.
        req_cd = Signal()
        self.specials += MultiReg(req, req_cd, cd)
        req_seen = Signal()
        len_cd = Signal(11)
        ports_cd = Signal(2)
        words_cd = Signal(max=SLOT_WORDS + 1)
        self.specials += [MultiReg(length, len_cd, cd), MultiReg(ports, ports_cd, cd),
                          MultiReg(words, words_cd, cd)]
        which = Signal()               # the port of this pass
        remaining = Signal(2)          # ports still to send to
        nbytes = Signal(11)            # bytes given
        popped = Signal(max=SLOT_WORDS + 1)
        word = Signal(24)
        in_word = Signal(2)            # bytes of word still to give
        aborted = Signal(2)
        aborted_sync = Signal(2)
        self.specials += MultiReg(aborted, aborted_sync)
        self.comb += self.status.fields.aborted.eq(aborted_sync)
        self.submodules.crc = crc = ClockDomainsRenamer(cd)(Crc())
        fcs = Signal(32)
        fcs_i = Signal(2)
        settle = Signal(2)
        self.comb += self.status.fields.busy.eq(busy)
        arb = {k: Array([getattr(a, f"proc_{k}") for a in arbs])[which]
               for k in ("grant", "take", "abort")}

        self.submodules.fsm = fsm = ClockDomainsRenamer(cd)(FSM(reset_state="IDLE"))
        fsm.act("IDLE",
            If(req_cd != req_seen,
                NextValue(req_seen, req_cd), NextValue(settle, 0), NextState("SETTLE"),
            ),
        )
        # The length and ports cross with the request; two more clocks and
        # their flip-flops hold them.
        fsm.act("SETTLE",
            NextValue(settle, settle + 1),
            If(settle == 3,
                NextValue(remaining, ports_cd), NextValue(aborted, 0), NextState("NEXT"),
            ),
        )
        fsm.act("NEXT",
            If(remaining[0],
                NextValue(which, 0), NextValue(remaining, remaining & 0b10), NextState("ASK"),
            ).Elif(remaining[1],
                NextValue(which, 1), NextValue(remaining, 0), NextState("ASK"),
            ).Else(
                NextValue(done, req_seen), NextState("IDLE"),
            ),
        )
        # Registered comparisons of the byte count, one byte ahead, so that
        # the choice of each byte starts at flip-flops rather than at an
        # 11-bit comparison: "cur" for the byte at nbytes, "nxt" for the
        # byte after it. The length does not change while a frame is sent.
        data_cur = Signal()            # nbytes < length
        data_nxt = Signal()            # nbytes + 1 < length
        short_cur = Signal()           # nbytes < 60
        short_nxt = Signal()           # nbytes + 1 < 60
        first_b = Signal()             # nbytes == 0
        advance = Signal()
        # nbytes + 2, counted beside nbytes (both start in ASK and move on
        # advance), so that its comparisons start at flip-flops, not at
        # an adder.
        nb2 = Signal(12)
        sync = getattr(self.sync, cd)
        sync += [
            If(fsm.ongoing("ASK"),
                data_cur.eq(len_cd != 0), data_nxt.eq(len_cd > 1),
                short_cur.eq(1), short_nxt.eq(1), first_b.eq(1),
                nb2.eq(2),
            ).Elif(advance,
                data_cur.eq(data_nxt), data_nxt.eq(nb2 < len_cd),
                short_cur.eq(short_nxt), short_nxt.eq(nb2 < MIN_PAYLOAD),
                first_b.eq(0), nb2.eq(nb2 + 1),
            ),
        ]
        fsm.act("ASK",
            NextValue(pass_req, ~pass_req), NextValue(popped, 0), NextValue(nbytes, 0),
            NextValue(in_word, 0), NextState("FILL"),
        )
        # Ask for the line once the first words are here.
        fsm.act("FILL",
            If(cross.level >= Mux(words_cd < TX_PREFETCH, words_cd, TX_PREFETCH),
                NextState("START"),
            ),
        )
        for i, a in enumerate(arbs):
            self.comb += a.proc_start.eq(fsm.ongoing("START") & (which == i))
        fsm.act("START",
            If(arb["grant"], NextState("SEND")),
        )
        # One byte each time the output selector takes one: the frame's
        # bytes, zeros up to 60, then the checksum, low byte first.
        out_valid = Signal()
        out_data = Signal(8)
        out_last = Signal()
        in_frame = Signal()
        padding = Signal()
        in_fcs = Signal()
        self.comb += [
            in_frame.eq(fsm.ongoing("SEND") & data_cur),
            padding.eq(fsm.ongoing("SEND") & ~data_cur & short_cur),
            in_fcs.eq(fsm.ongoing("FCS")),
            If(in_frame,
                If(in_word != 0,
                    out_valid.eq(1),
                    out_data.eq(Mux(in_word == 3, word[:8], Mux(in_word == 2, word[8:16],
                                                                word[16:]))),
                ).Else(
                    out_valid.eq(cross.readable),
                    out_data.eq(cross.dout[:8]),
                ),
            ).Elif(padding,
                out_valid.eq(1), out_data.eq(0),
            ).Elif(in_fcs,
                out_valid.eq(1),
                out_data.eq(Array([fcs[0:8], fcs[8:16], fcs[16:24], fcs[24:32]])[fcs_i]),
                out_last.eq(fcs_i == 3),
            ),
        ]
        # Two bytes between this logic and the output selector, so that the
        # selector's take, which depends on the port's speed, reaches only
        # these registers. The selector sends 8 bytes of preamble after its
        # grant, time enough to fill both before it takes the first.
        buf_data = Array(Signal(8, name=f"txbuf{i}_data") for i in range(2))
        buf_last = Array(Signal(name=f"txbuf{i}_last") for i in range(2))
        buf_n = Signal(2)
        room = Signal()
        push = Signal()
        pop = Signal()
        self.comb += [
            room.eq(buf_n != 2),
            push.eq((fsm.ongoing("SEND") | fsm.ongoing("FCS")) & ~arb["abort"]
                    & out_valid & room),
            pop.eq(arb["take"] & (buf_n != 0)),
            crc.data.eq(out_data),
            crc.ce.eq(push & (in_frame | padding)),
            crc.first.eq(first_b),
            advance.eq(fsm.ongoing("SEND") & push),
        ]
        sync += [
            If(arb["abort"],
                buf_n.eq(0),
            ).Elif(push & ~pop,
                buf_data[buf_n[0]].eq(out_data), buf_last[buf_n[0]].eq(out_last),
                buf_n.eq(buf_n + 1),
            ).Elif(pop & ~push,
                buf_data[0].eq(buf_data[1]), buf_last[0].eq(buf_last[1]),
                buf_n.eq(buf_n - 1),
            ).Elif(pop & push,
                If(buf_n == 1,
                    buf_data[0].eq(out_data), buf_last[0].eq(out_last),
                ).Else(
                    buf_data[0].eq(buf_data[1]), buf_last[0].eq(buf_last[1]),
                    buf_data[1].eq(out_data), buf_last[1].eq(out_last),
                ),
            ),
        ]
        for i, a in enumerate(arbs):
            self.comb += [
                a.proc_valid.eq((buf_n != 0) & (which == i)),
                a.proc_data.eq(buf_data[0]),
                a.proc_last.eq(buf_last[0]),
            ]
        fsm.act("SEND",
            If(arb["abort"],
                NextValue(aborted, aborted | Mux(which, 0b10, 0b01)), NextState("DRAIN"),
            ).Elif(push,
                NextValue(nbytes, nbytes + 1),
                If(in_frame,
                    If(in_word != 0,
                        NextValue(in_word, in_word - 1),
                    ).Else(
                        cross.re.eq(1), NextValue(popped, popped + 1),
                        NextValue(word, cross.dout), NextValue(in_word, 2),
                    ),
                ),
                If(~data_nxt & ~short_nxt,
                    NextValue(fcs, crc.value_next), NextValue(fcs_i, 0), NextState("FCS"),
                ),
            ),
        )
        fsm.act("FCS",
            If(arb["abort"],
                NextValue(aborted, aborted | Mux(which, 0b10, 0b01)), NextState("DRAIN"),
            ).Elif(push,
                NextValue(fcs_i, fcs_i + 1),
                If(fcs_i == 3, NextState("DRAIN")),
            ),
        )
        # The rest of this pass's words, which the frame did not use or an
        # abort left.
        # The pass ends once the two bytes have gone, too, since they are
        # routed to this pass's port.
        fsm.act("DRAIN",
            If(popped == words_cd,
                If(buf_n == 0, NextState("NEXT")),
            ).Elif(cross.readable,
                cross.re.eq(1), NextValue(popped, popped + 1),
            ),
        )

"""RGMII receive and transmit, to and from a byte stream.

The structure is that of docs/ethernet/rgmii/port-logic.rst: a pair of
flip-flops per pin, one clocked on the rising edge and one on the falling
edge, and a byte register on the next rising edge on receive; on transmit a
byte register, a falling-edge and a rising-edge flip-flop, and a
multiplexer that the clock itself switches. The falling edge is a clock
domain of its own, whose clock is the inverse of the port's; the caller
creates both domains.

Receive gives frame bytes only, with the preamble and the start frame
delimiter (SFD) removed: ``first`` marks a frame's first byte (its
destination address), ``last`` its last (the end of its checksum) and
``error`` a byte that the transceiver flagged. Between frames the
transceiver's in-band status (link, speed, duplex) is decoded.

At 100 and 10 Mbit/s RGMII carries one nibble per receive clock, on the
rising edge; bytes are made of two nibbles, low first, and the byte
boundary comes from the SFD, because the preamble may hold an odd number
of nibbles (data.rst).

SPDX-License-Identifier: Apache-2.0
"""

from migen import Cat, ClockSignal, If, Module, Mux, Signal

PREAMBLE = 0x55
SFD = 0xD5

# The speed codes, as RGMII's in-band status gives them (RXD[2:1]).
SPEED_10, SPEED_100, SPEED_1000 = 0, 1, 2


class RxBytes:
    """The fields of one received byte (all in the receive clock domain)."""

    def __init__(self):
        self.valid = Signal()   # a frame byte is here this cycle
        self.data = Signal(8)
        self.first = Signal()
        self.last = Signal()
        self.error = Signal()


class RGMIIRx(Module):
    """``pads`` has ``rx_ctl`` and ``rx_data`` (4 bits). ``cd`` is the
    receive clock's domain (the transceiver's RXC) and ``cd_n`` the domain of
    its falling edge. ``speed`` (in ``cd``) selects the nibble mode at 100
    and 10 Mbit/s."""

    def __init__(self, pads, cd="eth_rx", cd_n="eth_rx_n", speed=None):
        self.source = out = RxBytes()
        self.link = Signal()
        self.status_speed = Signal(2)
        self.full_duplex = Signal()
        if speed is None:
            speed = Signal(2, reset=SPEED_1000)
        self.speed = speed

        sync, sync_n = getattr(self.sync, cd), getattr(self.sync, cd_n)

        # The pins, sampled at both edges (flip-flops R and F).
        d_r, c_r = Signal(4), Signal()
        d_f, c_f = Signal(4), Signal()
        sync += [d_r.eq(pads.rx_data), c_r.eq(pads.rx_ctl)]
        sync_n += [d_f.eq(pads.rx_data), c_f.eq(pads.rx_ctl)]

        # The byte register: both halves on the next rising edge. RX_CTL's
        # rising-edge level is "data valid", its two levels differing
        # "error" (data.rst).
        byte, dv, er = Signal(8), Signal(), Signal()
        status = Signal(4)
        sync += [
            byte.eq(Cat(d_r, d_f)),
            dv.eq(c_r),
            er.eq(c_r ^ c_f),
        ]
        # In-band status: between frames (RX_CTL low on both edges) RXD
        # holds the link, speed and duplex.
        sync += If(~c_r & ~c_f,
            status.eq(d_r),
        )
        self.comb += [
            self.link.eq(status[0]),
            self.status_speed.eq(status[1:3]),
            self.full_duplex.eq(status[3]),
        ]

        # 10 and 100 Mbit/s: one nibble per cycle (the rising-edge one); two
        # make a byte, aligned on the SFD.
        nibble_byte = Signal(8)
        nibble_dv, nibble_er = Signal(), Signal()
        half = Signal()          # the low nibble of a byte is held
        low = Signal(4)
        low_er = Signal()
        in_frame_n = Signal()     # after the SFD's high nibble
        seen_5 = Signal()
        nibble_valid = Signal()
        sync += [
            nibble_valid.eq(0),
            If(~c_r,
                half.eq(0), in_frame_n.eq(0), seen_5.eq(0),
            ).Elif(~in_frame_n,
                # Find the SFD: the first nibble D after a run of 5s.
                If(d_r == 0x5,
                    seen_5.eq(1),
                ).Elif((d_r == 0xD) & seen_5,
                    in_frame_n.eq(1), half.eq(0),
                ).Else(
                    seen_5.eq(0),
                ),
            ).Elif(~half,
                low.eq(d_r), low_er.eq(c_r ^ c_f), half.eq(1),
            ).Else(
                nibble_byte.eq(Cat(low, d_r)),
                nibble_er.eq(low_er | (c_r ^ c_f)),
                nibble_valid.eq(1),
                half.eq(0),
            ),
        ]
        self.comb += nibble_dv.eq(in_frame_n)
        # A frame that ends on half a byte: the half is dropped, and the
        # frame's last byte carries an error.
        odd_end = Signal()
        sync += If(~c_r & in_frame_n & half, odd_end.eq(1)).Elif(c_r & ~in_frame_n, odd_end.eq(0))

        # A pulse per byte time: every cycle at 1000 Mbit/s, every second
        # cycle at 100 and 10 Mbit/s, for counting the gaps between frames.
        self.byte_tick = Signal()
        tick = Signal()
        sync += tick.eq(~tick)
        self.comb += self.byte_tick.eq((speed == SPEED_1000) | tick)

        # One byte stream for every speed: frame bytes after the SFD.
        gig = Signal()
        self.comb += gig.eq(speed == SPEED_1000)
        b_valid, b_data, b_er, b_dv = Signal(), Signal(8), Signal(), Signal()
        self.comb += [
            b_valid.eq(Mux(gig, dv, nibble_valid)),
            b_data.eq(Mux(gig, byte, nibble_byte)),
            b_er.eq(Mux(gig, er, nibble_er)),
            b_dv.eq(Mux(gig, dv, nibble_dv)),
        ]

        # At 1000 Mbit/s the stream still holds the preamble.
        frame_bytes(self, sync, out, b_valid, b_data, b_er, b_dv,
                    strip=gig, end_error=odd_end & ~gig)


def frame_bytes(module, sync, out, b_valid, b_data, b_er, b_dv, strip, end_error):
    """The frame's bytes from a byte stream in ``sync``'s domain, into
    ``out`` (``RxBytes``). ``b_valid`` marks a byte (``b_data``, with
    ``b_er``), ``b_dv`` is high through the frame. While ``strip`` is high
    the bytes up to and including the SFD are dropped. The last byte
    carries an error if ``end_error`` is high when the frame ends."""
    after_sfd = Signal()
    sync += If(~b_dv,
        after_sfd.eq(0),
    ).Elif(b_valid & ~after_sfd & (b_data == SFD) & strip,
        after_sfd.eq(1),
    )
    frame_byte = Signal()
    module.comb += frame_byte.eq(b_valid & Mux(strip, after_sfd, 1))

    # Hold each byte one step, so that the last one is marked when the
    # frame ends (data valid falls).
    held, held_er, held_first, have = Signal(8), Signal(), Signal(), Signal()
    started = Signal()
    sync += [
        out.valid.eq(0),
        If(frame_byte,
            If(have,
                out.valid.eq(1), out.data.eq(held), out.error.eq(held_er),
                out.first.eq(held_first), out.last.eq(0),
            ),
            held.eq(b_data), held_er.eq(b_er),
            held_first.eq(~started), started.eq(1), have.eq(1),
        ).Elif(~b_dv & have,
            out.valid.eq(1), out.data.eq(held), out.error.eq(held_er | end_error),
            out.first.eq(held_first), out.last.eq(1),
            have.eq(0),
        ),
        If(~b_dv, started.eq(0)),
    ]


class DDROutput(Module):
    """One pin of RGMII transmit: ``first`` goes out while the clock is
    high and ``second`` while it is low, in the cycle after they are given.

    A falling-edge flip-flop (A) takes ``first`` half a cycle before it is
    needed, a rising-edge flip-flop (B) takes ``second``, and a multiplexer
    switched by the clock passes A while the clock is high and B while it
    is low (port-logic.rst). Neither input of the multiplexer changes while
    it passes it, so the pin does not glitch."""

    def __init__(self, first, second, pin, cd="eth_tx", cd_n="eth_tx_n", level=None):
        a, b = Signal.like(pin), Signal.like(pin)
        # The byte register (rising edge), then A on the falling edge and B
        # on the next rising edge, both from it.
        r_first, r_second = Signal.like(pin), Signal.like(pin)
        getattr(self.sync, cd).__iadd__([r_first.eq(first), r_second.eq(second),
                                         b.eq(r_second)])
        getattr(self.sync, cd_n).__iadd__(a.eq(r_first))
        # The clock's level switches the multiplexer. Migen's simulator does
        # not give a clock a level that logic can read, so its tests pass a
        # signal that follows the clock instead.
        self.comb += pin.eq(Mux(ClockSignal(cd) if level is None else level, a, b))


class RGMIITx(Module):
    """RGMII transmit in the 125 MHz domain ``cd``. The byte given is taken
    in each cycle in which ``byte_ce`` is high: every cycle at 1000 Mbit/s,
    every 10 or 100 cycles at 100 and 10 Mbit/s. ``sink`` is ``valid`` (a frame byte, the
    preamble and SFD included), ``data`` and ``error``. ``byte_ce`` and
    ``nibble`` come from ``TxTiming``."""

    def __init__(self, pads, timing, cd="eth_tx", cd_n="eth_tx_n", level=None):
        self.valid = Signal()
        self.data = Signal(8)
        self.error = Signal()

        # Per cycle: the clock's and each pin's value for the first and the
        # second half of the cycle.
        clk_1, clk_2 = Signal(), Signal()
        d_1, d_2 = Signal(4), Signal(4)
        c_1, c_2 = Signal(), Signal()
        gig = timing.gig
        # The byte being sent, taken at the byte boundary, so that a frame
        # always starts with a byte's low nibble whenever its first byte is
        # given (one cycle of delay at 1000 Mbit/s).
        cur, en, er = Signal(8), Signal(), Signal()
        getattr(self.sync, cd).__iadd__(If(timing.byte_ce,
            cur.eq(self.data), en.eq(self.valid), er.eq(self.error),
        ))
        nibble = Signal(4)
        self.comb += [
            nibble.eq(Mux(timing.high_nibble, cur[4:8], cur[0:4])),
            If(gig,
                clk_1.eq(1), clk_2.eq(0),
                d_1.eq(cur[0:4]), d_2.eq(cur[4:8]),
                # TX_CTL: TX_EN on the rising edge, TX_EN xor TX_ER on the
                # falling edge.
                c_1.eq(en), c_2.eq(en ^ er),
            ).Else(
                clk_1.eq(timing.clk_1), clk_2.eq(timing.clk_2),
                d_1.eq(nibble), d_2.eq(nibble),
                c_1.eq(en), c_2.eq(en ^ er),
            ),
        ]
        self.submodules += [
            DDROutput(clk_1, clk_2, pads.tx_clk, cd, cd_n, level),
            DDROutput(d_1, d_2, pads.tx_data, cd, cd_n, level),
            DDROutput(c_1, c_2, pads.tx_ctl, cd, cd_n, level),
        ]


class TxTiming(Module):
    """The transmit clock enables in the 125 MHz domain ``cd``.

    At 1000 Mbit/s a byte goes out every cycle. At 100 and 10 Mbit/s a
    nibble goes out every 5 or 50 cycles and TXC is high for the first half
    of that and low for the second (25 or 2.5 MHz at 50 % duty,
    port-logic.rst); a byte is two nibbles, low first. ``byte_ce`` is high
    in the cycle in which the next byte is taken."""

    def __init__(self, speed, cd="eth_tx"):
        self.gig = Signal()
        self.byte_ce = Signal()
        self.high_nibble = Signal()
        self.clk_1, self.clk_2 = Signal(), Signal()
        sync = getattr(self.sync, cd)

        # The speed's decodes are registers, a clock behind speed, which
        # changes only while nothing is sent.
        is_100 = Signal()
        # Cycles per nibble, minus one: 4 (100 Mbit/s) or 49 (10 Mbit/s).
        last = Signal(6, reset=49)
        sync += [
            self.gig.eq(speed == SPEED_1000),
            is_100.eq(speed == SPEED_100),
            last.eq(Mux(speed == SPEED_100, 4, 49)),
        ]
        count = Signal(6)
        nib = Signal()
        count_n = Signal(6)
        nib_n = Signal()
        self.comb += If(self.gig,
            count_n.eq(0), nib_n.eq(0),
        ).Elif(count == last,
            count_n.eq(0), nib_n.eq(~nib),
        ).Else(
            count_n.eq(count + 1), nib_n.eq(nib),
        )
        # byte_ce is a register too, set a clock ahead to what
        # gig | (count == last & nib) will be, since it reaches every block
        # of the 125 MHz domain.
        sync += [
            count.eq(count_n), nib.eq(nib_n),
            self.byte_ce.eq((speed == SPEED_1000)
                            | ((count_n == Mux(speed == SPEED_100, 4, 49)) & nib_n)),
        ]
        self.comb += self.high_nibble.eq(nib)
        # TXC: high for the first half of each nibble's cycles. With 5
        # cycles per nibble the edge falls in the middle of cycle 2 (10 half
        # cycles: 5 high, 5 low); with 50, between cycles 24 and 25.
        self.comb += If(is_100,
            self.clk_1.eq(count <= 2),
            self.clk_2.eq(count <= 1),
        ).Else(
            self.clk_1.eq(count <= 24),
            self.clk_2.eq(count <= 24),
        )

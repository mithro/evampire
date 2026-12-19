"""The bit-level helpers of the USB serial port at full speed: a receive
deserialiser and a transmit serialiser, with the CRC checks
(docs/usb-serial/software-cost.rst, "Hardware helpers").

Both run in the 48 MHz clock domain ``usb``, four cycles per bit, and pass
bytes to and from the processor's clock, ``sys``, through Gray-coded
buffers. The firmware does everything above the packet: the PIDs, the
handshakes, the descriptors and the CDC-ACM requests.

Receive: D+ and D- come in through two flip-flops. The line state (J, K or
SE0) is sampled once per bit, two cycles after the last change between J
and K, so in the middle of the bit whatever the sender's clock error
(docs/usb-serial/timing.rst). After SYNC, the bits are NRZI decoded, the
stuffed 0 after six 1s is dropped, and the bytes go out least significant
bit first. An SE0 of two cycles or more (41.7 ns) ends the packet: one of
14 ns is shorter than a cycle and is not seen. Each packet ends with an
entry that carries its flags: an error (a seventh 1, or bits that do not
make whole bytes), and whether the CRC5 and the CRC16 over the bytes after
the PID leave their residuals (docs/usb-serial/signalling.rst).

Transmit: the firmware writes the packet's bytes, the PID first, marking
the last. The serialiser sends SYNC, the bytes with a 0 stuffed after six
1s, NRZI coded, then SE0 for two bits and J for one, driving the line
only meanwhile. If the buffer runs dry before the last byte, the packet
ends there and ``underrun`` is set.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSRField, CSRStatus, CSRStorage
from migen import Cat, If, Module, Signal
from migen.genlib.cdc import MultiReg

from evampire_rtl.ethernet.forward import GrayFIFO

# Line states, as (D+, D-).
SE0, J, K = 0b00, 0b10, 0b01
# CRC residuals, in the registers below (docs/usb-serial/signalling.rst).
CRC5_RESIDUAL = 0b01100
CRC16_RESIDUAL = 0b1000000000001101
# Cycles of the 48 MHz clock per bit.
CYCLES_PER_BIT = 4


def crc_step(reg, bit, width, poly):
    """The next value of a CRC register that shifts left, for one bit."""
    top = reg[width - 1]
    shifted = Cat(0, reg[:width - 1])
    return shifted ^ ((top ^ bit) * poly)


class UsbRx(Module):
    """The receive deserialiser, in the domain ``cd``. ``dp`` and ``dn`` are
    the receivers' outputs. ``valid`` is high for one cycle with each byte
    (``data``) and with the end of each packet (``end``, with ``error``,
    ``crc5_ok`` and ``crc16_ok``)."""

    def __init__(self, dp, dn, cd="usb"):
        self.valid = Signal()
        self.data = Signal(8)
        self.end = Signal()
        self.error = Signal()
        self.crc5_ok = Signal()
        self.crc16_ok = Signal()
        self.active = Signal()     # inside a packet, after SYNC
        sync = getattr(self.sync, cd)

        line, last = Signal(2), Signal(2)
        dp_s, dn_s = Signal(), Signal()
        self.specials += [MultiReg(dp, dp_s, cd), MultiReg(dn, dn_s, cd)]
        self.comb += line.eq(Cat(dn_s, dp_s))
        sync += last.eq(line)

        # SE0 held for two cycles or more.
        se0_run = Signal(2)
        se0 = Signal()
        sync += If(line == SE0, If(se0_run != 3, se0_run.eq(se0_run + 1))).Else(se0_run.eq(0))
        self.comb += se0.eq(se0_run >= 2)

        # One sample per bit, two cycles after the last change between J
        # and K.
        phase = Signal(2)
        sample = Signal()
        data_edge = Signal()
        self.comb += [
            data_edge.eq((line != last) & ((line == J) | (line == K))
                         & ((last == J) | (last == K))),
            sample.eq(phase == 1),
        ]
        sync += If(data_edge, phase.eq(0)).Else(phase.eq(phase + 1))

        level = Signal(2, reset=J)    # the line state at the previous sample
        bit = Signal()
        self.comb += bit.eq(line == level)    # NRZI: no change is a 1
        zeros = Signal(3)
        ones = Signal(3)
        nbits = Signal(3)              # bits of the byte being built
        byte = Signal(8)
        error = Signal()
        pid_done = Signal()
        crc5 = Signal(5)
        crc16 = Signal(16)

        sync += [
            self.valid.eq(0),
            If(~self.active,
                If(sample,
                    level.eq(line),
                    # SYNC: at least three 0s (changes) then a 1.
                    If((line == J) | (line == K),
                        If(~bit,
                            If(zeros != 7, zeros.eq(zeros + 1)),
                        ).Elif(zeros >= 3,
                            self.active.eq(1), zeros.eq(0), ones.eq(1), nbits.eq(0),
                            error.eq(0), pid_done.eq(0),
                            crc5.eq(0x1F), crc16.eq(0xFFFF),
                        ).Else(
                            zeros.eq(0),
                        ),
                    ).Else(
                        zeros.eq(0),
                    ),
                ),
            ).Elif(se0,
                # The end of the packet.
                self.active.eq(0), level.eq(J), zeros.eq(0),
                self.valid.eq(1), self.end.eq(1),
                self.error.eq(error | (nbits != 0)),
                self.crc5_ok.eq(crc5 == CRC5_RESIDUAL),
                self.crc16_ok.eq(crc16 == CRC16_RESIDUAL),
            ).Elif(sample,
                level.eq(line),
                If(ones == 6,
                    # The stuffed bit: it must be a 0.
                    If(bit, error.eq(1)),
                    ones.eq(0),
                ).Else(
                    If(bit, ones.eq(ones + 1)).Else(ones.eq(0)),
                    byte.eq(Cat(byte[1:], bit)),
                    nbits.eq(nbits + 1),
                    If(pid_done,
                        crc5.eq(crc_step(crc5, bit, 5, 0b00101)),
                        crc16.eq(crc_step(crc16, bit, 16, 0x8005)),
                    ),
                    If(nbits == 7,
                        self.valid.eq(1), self.end.eq(0),
                        self.data.eq(Cat(byte[1:], bit)),
                        pid_done.eq(1),
                    ),
                ),
            ),
        ]


class UsbTx(Module):
    """The transmit serialiser, in the domain ``cd``. It takes 9-bit
    entries, a byte and a last flag in bit 8, from ``readable``/``dout``,
    reading each with ``re``, and drives ``dp``, ``dn`` and ``oe``."""

    def __init__(self, cd="usb"):
        self.readable = Signal()
        self.dout = Signal(9)
        self.re = Signal()
        self.dp = Signal()
        self.dn = Signal()
        self.oe = Signal()
        self.busy = Signal()
        self.underrun = Signal()     # sticky until the next packet starts
        sync = getattr(self.sync, cd)

        tick_count = Signal(2)
        tick = Signal()
        self.comb += tick.eq(tick_count == CYCLES_PER_BIT - 1)
        sync += If(~self.busy, tick_count.eq(0)).Else(tick_count.eq(tick_count + 1))

        shift = Signal(8)
        left = Signal(4)               # bits of shift still to send
        last = Signal()                # shift holds the packet's last byte
        ones = Signal(3)               # 1s sent in a row, SYNC's last bit included
        level = Signal(2, reset=J)     # the level of the last data bit
        eop = Signal(2)                # bit times of the end of packet still to send
        line = Signal(2, reset=J)
        sending = Signal()             # SYNC and data, before the end of packet
        next_byte = Signal()
        self.comb += [
            self.dp.eq(line[1]), self.dn.eq(line[0]),
            # The next byte is taken as the last bit of this one goes out.
            next_byte.eq(sending & tick & (ones != 6) & (left == 1) & ~last & self.readable),
            self.re.eq(next_byte),
        ]

        # The line is driven from SYNC's first bit to the end of packet's J.
        sync += [
            If(~self.busy | (tick & ~sending & (eop == 0) & (line != SE0)),
                self.oe.eq(0),
            ).Elif(tick,
                self.oe.eq(1),
            ),
            If(~self.busy,
                line.eq(J), level.eq(J),
                If(self.readable,
                    # SYNC first: 00000001, least significant bit first.
                    self.busy.eq(1), sending.eq(1), self.underrun.eq(0),
                    shift.eq(0x80), left.eq(8), last.eq(0), ones.eq(0),
                ),
            ).Elif(tick,
                If(~sending,
                    # The end of packet: SE0 for two bits, then J for one.
                    If(eop != 0,
                        line.eq(SE0), eop.eq(eop - 1),
                    ).Elif(line == SE0,
                        line.eq(J),
                    ).Else(
                        self.busy.eq(0),
                    ),
                ).Elif(ones == 6,
                    # A stuffed 0: a change of level.
                    level.eq(level ^ 0b11), line.eq(level ^ 0b11), ones.eq(0),
                ).Elif(left != 0,
                    If(shift[0],
                        line.eq(level), ones.eq(ones + 1),
                    ).Else(
                        level.eq(level ^ 0b11), line.eq(level ^ 0b11), ones.eq(0),
                    ),
                    shift.eq(shift[1:]), left.eq(left - 1),
                    If(next_byte,
                        shift.eq(self.dout[:8]), last.eq(self.dout[8]), left.eq(8),
                    ),
                ).Else(
                    # Every bit sent, and no stuffed bit due: the end of
                    # packet starts here. Without the last byte, the buffer
                    # ran dry.
                    sending.eq(0), line.eq(SE0), eop.eq(1),
                    If(~last, self.underrun.eq(1)),
                ),
            ),
        ]

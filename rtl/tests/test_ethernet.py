"""Both ports, through their pins, in Migen's simulator.

A model of port A's transceiver (an RGMII transmitter in its own clock
domain, up to 200 ppm from evampire's) sends frames into port A's pins; a
model of port B's transceiver (an RGMII receiver) reads port B's pins. The
frames must come out of port B unchanged. The registers are set as the
firmware would set them.

Time is in tenths of a picosecond, so that 200 ppm of 8 ns is a whole number.

SPDX-License-Identifier: Apache-2.0
"""

import random
import struct
import zlib

import pytest
from migen import ClockDomain, Module, Record, Signal, passive, run_simulation

from evampire_rtl.ethernet.core import EthernetPorts
from evampire_rtl.ethernet.forward import LLDP_ADDRESS
from evampire_rtl.ethernet.rgmii import (PREAMBLE, SFD, SPEED_100, SPEED_1000,
                                         RGMIIRx, RGMIITx, TxTiming)

T = 80000          # 8 ns
SKEW = T // 4      # the transceiver's clock delay, in the middle of each half cycle


def _pins():
    return Record([("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4),
                   ("rx_ctl", 1), ("rx_data", 4)])


class _Bench(Module):
    def __init__(self, speed):
        for name in ("sys", "eth_tx", "eth_tx_n", "eth_rx_a", "eth_rx_a_n",
                     "eth_rx_b", "eth_rx_b_n", "phy_a", "phy_a_n", "phy_b", "phy_b_n"):
            setattr(self.clock_domains, f"cd_{name}", ClockDomain(name))
        self.pins = {"a": _pins(), "b": _pins()}
        self.level = Signal()       # evampire's transmit clock level
        self.phy_level = Signal()   # port A's transceiver's
        self.submodules.eth = EthernetPorts(self.pins, tx_level=self.level)

        # Port A's transceiver sends into port A.
        self.phy_speed = Signal(2, reset=speed)
        self.submodules.phy_timing = TxTiming(self.phy_speed, cd="phy_a")
        phy_pins = Record([("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4)])
        self.submodules.phy_tx = RGMIITx(phy_pins, self.phy_timing, cd="phy_a",
                                         cd_n="phy_a_n", level=self.phy_level)
        self.comb += [
            self.pins["a"].rx_ctl.eq(phy_pins.tx_ctl),
            self.pins["a"].rx_data.eq(phy_pins.tx_data),
        ]
        # Port B's transceiver reads port B.
        rx_pads = Record([("rx_ctl", 1), ("rx_data", 4)])
        self.comb += [rx_pads.rx_ctl.eq(self.pins["b"].tx_ctl),
                      rx_pads.rx_data.eq(self.pins["b"].tx_data)]
        self.phy_rx_speed = Signal(2, reset=speed)
        self.submodules.phy_rx = RGMIIRx(rx_pads, cd="phy_b", cd_n="phy_b_n",
                                         speed=self.phy_rx_speed)


def _clocks(t_phy, speed):
    """A clock's first rising edge comes half a period less its phase from
    the start (Migen), so a negative phase delays it."""
    t_rxc = {SPEED_1000: 1, SPEED_100: 5}[speed]
    return {
        "sys": (T * 2, 0),
        "eth_tx": (T, 0), "eth_tx_n": (T, T // 2),
        "phy_a": (t_phy, 0), "phy_a_n": (t_phy, t_phy // 2),
        # Port A's receive clock is its transceiver's, delayed; port B's
        # transceiver samples evampire's output the same way.
        "eth_rx_a": (t_phy * t_rxc, -SKEW), "eth_rx_a_n": (t_phy * t_rxc, -SKEW - t_phy * t_rxc // 2),
        "phy_b": (T * t_rxc, -SKEW), "phy_b_n": (T * t_rxc, -SKEW - T * t_rxc // 2),
    }


def _run(frames, t_phy=T, speed=SPEED_1000, forward=1, hold_a=0, writes=(), cpu=None,
         tail=None):
    """Frames from port A's transceiver, as port B's transceiver receives
    them. ``writes`` are later writes of the control register, each
    ``(sys cycle, value)``. ``_run.errors`` holds, for each frame received,
    the indices of its bytes received with an error."""
    dut = _Bench(speed)
    got, errors, done = [], [], {"tx": False}

    def firmware():
        # Port B's hold is released; port A's as given (bits 3 and 4).
        yield dut.eth.control.storage.eq(forward | (speed << 1) | (hold_a << 3))
        now = 0
        for cycle, value in writes:
            while now < cycle:
                yield
                now += 1
            yield dut.eth.control.storage.eq(value)
        for _ in range(4):
            yield
        if cpu is not None:
            yield from cpu(dut)

    def transceiver_a():
        for _ in range(40):
            yield
        for frame in frames:
            for byte in [PREAMBLE] * 7 + [SFD] + frame:
                yield dut.phy_tx.valid.eq(1)
                yield dut.phy_tx.data.eq(byte)
                while not (yield dut.phy_timing.byte_ce):
                    yield
                yield
            yield dut.phy_tx.valid.eq(0)
            for _ in range(12):
                while not (yield dut.phy_timing.byte_ce):
                    yield
                yield
        for _ in range(tail or (60 if speed == SPEED_1000 else 600)):
            yield
        done["tx"] = True

    def transceiver_b():
        current, current_errors = [], []
        while not done["tx"]:
            if (yield dut.phy_rx.source.valid):
                if (yield dut.phy_rx.source.error):
                    current_errors.append(len(current))
                current.append((yield dut.phy_rx.source.data))
                if (yield dut.phy_rx.source.last):
                    got.append(current)
                    errors.append(current_errors)
                    current, current_errors = [], []
            yield

    def level(sig, value):
        @passive
        def gen():
            while True:
                yield sig.eq(value)
                yield
        return gen()

    run_simulation(dut, {
        "sys": firmware(),
        "phy_a": [transceiver_a(), level(dut.phy_level, 1)], "phy_a_n": level(dut.phy_level, 0),
        "eth_tx": level(dut.level, 1), "eth_tx_n": level(dut.level, 0),
        "phy_b": transceiver_b(),
    }, clocks=_clocks(t_phy, speed), vcd_name=None)
    _run.errors = errors
    return got


def _frame(rng, n, dest=None):
    dest = list(dest or [0x02, 0, 0, 0, 0, 1])
    return dest + [rng.randrange(256) for _ in range(n - 6)]


@pytest.mark.parametrize("t_phy", [T, T - T // 5000, T + T // 5000])
def test_frames_cross_from_a_to_b(t_phy):
    """At 1000 Mbit/s, with port A's transceiver at 125 MHz or 200 ppm
    either side of it."""
    rng = random.Random(1)
    frames = [_frame(rng, 64), _frame(rng, 300)]
    assert _run(frames, t_phy=t_phy) == frames


def test_lldp_stays_off_port_b():
    rng = random.Random(2)
    keep, lldp = _frame(rng, 64), _frame(rng, 64, LLDP_ADDRESS)
    assert _run([lldp, keep]) == [keep]


def test_nothing_crosses_with_forwarding_off():
    rng = random.Random(3)
    assert _run([_frame(rng, 64)], forward=0) == []


def test_frames_cross_at_100_mbits():
    rng = random.Random(4)
    frames = [_frame(rng, 64)]
    assert _run(frames, speed=SPEED_100) == frames


def test_a_held_port_forwards_nothing():
    """While port A is held (its link down, for the firmware), its buffer
    stays empty and none of its frames reach port B."""
    rng = random.Random(5)
    assert _run([_frame(rng, 64)], hold_a=1) == []


def test_a_hold_during_a_frame_ends_it_with_an_error():
    """Port A held for a moment while one of its frames crosses (its link
    dropping and coming back): that frame reaches B cut short and ending
    with an error, and the next frame crosses whole."""
    rng = random.Random(6)
    frames = [_frame(rng, 300), _frame(rng, 64)]
    on = 1 | (SPEED_1000 << 1)
    # The first frame crosses from about system cycle 25 to 180; the second
    # starts after 185.
    out = _run(frames, writes=[(100, on | (1 << 3)), (110, on)])
    assert len(out) == 2
    assert out[0] == frames[0][:len(out[0]) - 1] + out[0][-1:]
    assert len(out[0]) < len(frames[0])
    assert _run.errors[0] == [len(out[0]) - 1]
    assert out[1] == frames[1] and _run.errors[1] == []


def test_speed_is_taken_only_once_stable():
    """A speed that reads differently for one clock (two bits caught half
    changed) is never passed on; a new speed is, two clocks after it
    settles."""
    class _Dut(Module):
        def __init__(self):
            self.clock_domains.cd_sys = ClockDomain("sys")
            self.clock_domains.cd_eth_tx = ClockDomain("eth_tx")
            self.value = Signal(2, reset=SPEED_1000)
            self.out = EthernetPorts._stable(self, self.value, "eth_tx", "speed_test")

    dut = _Dut()
    seen = []

    def drive():
        for value in [SPEED_1000] * 4 + [3] + [SPEED_1000] * 6 + [SPEED_100] * 8:
            yield dut.value.eq(value)
            seen.append((yield dut.out))
            yield
        for _ in range(4):
            seen.append((yield dut.out))
            yield

    run_simulation(dut, drive(), clocks={"sys": 10, "eth_tx": 10}, vcd_name=None)
    assert 3 not in seen
    assert seen[-1] == SPEED_100


def _with_fcs(frame):
    return list(frame) + list(struct.pack("<I", zlib.crc32(bytes(frame))))


DEST = [0x02, 0, 0, 0, 0, 1]


def test_a_frame_to_the_processor_reaches_it_and_crosses():
    """A frame to the processor's address, from port A's transceiver, is
    both forwarded to port B and given to the processor, which reads it
    through its registers."""
    rng = random.Random(8)
    frame = _with_fcs(_frame(rng, 80))
    seen = {}

    def cpu(dut):
        rx = dut.eth.cpu_rx
        yield from rx.address.write(int.from_bytes(bytes(DEST), "little"))
        for _ in range(4000):
            status = yield from rx.status.read()
            if status & 1:
                break
        length = (status >> 2) & 0x7FF
        data = b""
        while len(data) < length:
            for _ in range(4):
                yield
            data += struct.pack("<I", (yield from rx.data.read()))
        seen["port"] = (status >> 1) & 1
        seen["frame"] = list(data[:length])

    out = _run([frame], cpu=cpu, tail=400)
    assert out == [frame]
    assert seen == {"port": 0, "frame": frame[:-4]}


def test_the_processor_sends_a_frame_out_of_port_b():
    """A frame the processor writes and sends out of port B reaches port B's
    transceiver, padded to 60 bytes, with its checksum."""
    rng = random.Random(9)
    frame = _frame(rng, 50)

    def cpu(dut):
        tx = dut.eth.cpu_tx
        padded = bytes(frame) + bytes(-len(frame) % 4)
        for i in range(0, len(padded), 4):
            yield from tx.data.write(int.from_bytes(padded[i:i + 4], "little"))
            for _ in range(3):
                yield
        yield from tx.control.write(len(frame) | (0b10 << 11))
        yield tx.start.re.eq(1)
        yield
        yield tx.start.re.eq(0)

    out = _run([], cpu=cpu, tail=600)
    assert out == [_with_fcs(frame + [0] * 10)]

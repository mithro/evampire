"""The byte interface to an integrated transceiver, in Migen's simulator.

A model of port A's integrated transceiver sends frames into port A's byte
pins, from its receive clock, up to 200 ppm from evampire's; the frames
must come out of port B unchanged, behind the preamble and SFD that the
output selector adds, both when port B is a byte port and when it is
RGMII. Time is in tenths of a picosecond.

SPDX-License-Identifier: Apache-2.0
"""

import random

import pytest
from migen import ClockDomain, Module, Record, Signal, passive, run_simulation

from evampire_rtl.ethernet.byteport import byte_pins
from evampire_rtl.ethernet.core import BYTE, RGMII, EthernetPorts
from evampire_rtl.ethernet.rgmii import PREAMBLE, SFD, SPEED_10, SPEED_100, SPEED_1000, RGMIIRx

T = 80000          # 8 ns
SKEW = T // 4
# Cycles of the 125 MHz clock per byte time: 1 at 1000 Mbit/s, 10 at 100
# and 100 at 10.
CYCLES = {SPEED_1000: 1, SPEED_100: 10, SPEED_10: 100}


def _rgmii_pins():
    return Record([("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4),
                   ("rx_ctl", 1), ("rx_data", 4)])


class _Bench(Module):
    def __init__(self, b_interface):
        for name in ("sys", "eth_tx", "eth_tx_n", "eth_rx_a", "eth_rx_a_n",
                     "eth_rx_b", "eth_rx_b_n", "phy_b", "phy_b_n"):
            setattr(self.clock_domains, f"cd_{name}", ClockDomain(name))
        self.pins = {"a": Record(byte_pins()),
                     "b": Record(byte_pins()) if b_interface == BYTE else _rgmii_pins()}
        self.level = Signal()
        self.submodules.eth = EthernetPorts(self.pins, tx_level=self.level, processor=False,
                                            interfaces={"a": BYTE, "b": b_interface})
        if b_interface == RGMII:
            # Port B's external transceiver reads port B's RGMII pins.
            rx_pads = Record([("rx_ctl", 1), ("rx_data", 4)])
            self.comb += [rx_pads.rx_ctl.eq(self.pins["b"].tx_ctl),
                          rx_pads.rx_data.eq(self.pins["b"].tx_data)]
            self.submodules.phy_rx = RGMIIRx(rx_pads, cd="phy_b", cd_n="phy_b_n",
                                             speed=Signal(2, reset=SPEED_1000))


def _run(frames, t_phy=T, speed=SPEED_1000, b_interface=BYTE, error_at=None, link=1,
         hold=True, sfd=None):
    """Frames from port A's transceiver, as they leave port B. ``error_at``
    marks one byte of the first frame with RX_ER. With ``hold`` the
    transceiver holds its byte pins between strobes, otherwise it drives
    them to 0. ``sfd`` lists, per frame, whether it has an SFD (all do by
    default). The link pin is high until the last frame has gone, then
    ``link``. ``_run.errors`` holds, for each frame out, the indices of
    its bytes sent with an error, and ``_run.links`` port A's link bit
    while the frames go and at the end."""
    dut = _Bench(b_interface)
    a = dut.pins["a"]
    got, errors, done = [], [], {"tx": False}

    def firmware():
        # Forwarding on, the speed, both holds released.
        yield dut.eth.control.storage.eq(1 | (speed << 1))
        # The field, which drives the register's bit in a SoC's register
        # bank.
        link_a = dut.eth.status.fields.link_a
        # Early in the run, while the transceiver holds the link up.
        for _ in range(20):
            yield
        _run.links = [(yield link_a)]
        while not done["tx"]:
            yield
        for _ in range(8):
            yield
        _run.links.append((yield link_a))

    def transceiver_a():
        # One byte time is CYCLES[speed] cycles of the receive clock.
        yield a.link.eq(1)

        def byte_time(data, dv, er=0):
            yield a.rx_ce.eq(1)
            yield a.rx_data.eq(data)
            yield a.rx_dv.eq(dv)
            yield a.rx_er.eq(er)
            yield
            yield a.rx_ce.eq(0)
            if not hold:
                yield a.rx_data.eq(0)
                yield a.rx_dv.eq(0)
                yield a.rx_er.eq(0)
            for _ in range(CYCLES[speed] - 1):
                yield

        for _ in range(20):
            yield from byte_time(0, 0)
        for n, frame in enumerate(frames):
            start = [PREAMBLE] * 7 + [SFD] if (sfd is None or sfd[n]) else [PREAMBLE] * 8
            for i, byte in enumerate(start + frame):
                er = 1 if (n == 0 and error_at is not None and i - 8 == error_at) else 0
                yield from byte_time(byte, 1, er)
            for _ in range(12):
                yield from byte_time(0, 0)
        yield a.link.eq(link)
        for _ in range(40 if speed == SPEED_1000 else 400 // CYCLES[speed] + 4):
            yield from byte_time(0, 0)
        done["tx"] = True

    def port_b_byte():
        b = dut.pins["b"]
        current, current_errors, in_frame = [], [], False
        while not done["tx"]:
            if (yield b.tx_ce):
                if (yield b.tx_en):
                    if (yield b.tx_er):
                        current_errors.append(len(current))
                    current.append((yield b.tx_data))
                    in_frame = True
                elif in_frame:
                    got.append(current)
                    errors.append(current_errors)
                    current, current_errors, in_frame = [], [], False
            yield

    def port_b_rgmii():
        current, current_errors = [], []
        while not done["tx"]:
            src = dut.phy_rx.source
            if (yield src.valid):
                if (yield src.error):
                    current_errors.append(len(current))
                current.append((yield src.data))
                if (yield src.last):
                    # The external transceiver's receiver drops the preamble
                    # and SFD; put them back to compare alike.
                    got.append([PREAMBLE] * 7 + [SFD] + current)
                    errors.append([e + 8 for e in current_errors])
                    current, current_errors = [], []
            yield

    def level(sig, value):
        @passive
        def gen():
            while True:
                yield sig.eq(value)
                yield
        return gen()

    gens = {
        "sys": firmware(),
        "eth_rx_a": transceiver_a(),
        "eth_tx": level(dut.level, 1), "eth_tx_n": level(dut.level, 0),
    }
    clocks = {
        "sys": (T * 2, 0),
        "eth_tx": (T, 0), "eth_tx_n": (T, T // 2),
        "eth_rx_a": (t_phy, 0), "eth_rx_a_n": (t_phy, t_phy // 2),
        "eth_rx_b": (T, 0), "eth_rx_b_n": (T, T // 2),
        "phy_b": (T, -SKEW), "phy_b_n": (T, -SKEW - T // 2),
    }
    if b_interface == BYTE:
        gens["eth_tx"] = [port_b_byte(), level(dut.level, 1)]
    else:
        gens["phy_b"] = port_b_rgmii()
    run_simulation(dut, gens, clocks=clocks, vcd_name=None)
    _run.errors = errors
    return got


def _frames(seed, count, n=64):
    rng = random.Random(seed)
    return [[0x02, 0, 0, 0, 0, 1] + [rng.randrange(256) for _ in range(n - 6)]
            for _ in range(count)]


def _expected(frames):
    return [[PREAMBLE] * 7 + [SFD] + f for f in frames]


@pytest.mark.parametrize("t_phy", [T, T - T // 5000, T + T // 5000])
def test_frames_cross_between_byte_ports(t_phy):
    """At 1000 Mbit/s, with port A's transceiver at 125 MHz or 200 ppm
    either side of it."""
    frames = _frames(1, 3)
    assert _run(frames, t_phy=t_phy) == _expected(frames)


@pytest.mark.parametrize("t_phy", [T, T - T // 5000, T + T // 5000])
def test_frames_cross_at_100_mbits(t_phy):
    """One byte every ten cycles on both byte interfaces, with port A's
    transceiver at 125 MHz or 200 ppm either side of it."""
    frames = _frames(2, 2)
    assert _run(frames, t_phy=t_phy, speed=SPEED_100) == _expected(frames)


def test_frames_cross_at_10_mbits():
    """One byte every hundred cycles."""
    frames = _frames(6, 1)
    assert _run(frames, speed=SPEED_10) == _expected(frames)


@pytest.mark.parametrize("speed", [SPEED_100, SPEED_10])
def test_pins_driven_only_with_the_strobe(speed):
    """A transceiver that drives its byte pins only in the strobe's cycle
    and 0 between strobes: the bytes are taken with the strobe, so the
    frames still cross whole."""
    frames = _frames(7, 2)
    assert _run(frames, speed=speed, hold=False) == _expected(frames)


def test_a_frame_without_an_sfd_is_dropped():
    """A frame with no SFD gives no frame bytes, and the next frame
    crosses whole."""
    frames = _frames(8, 2)
    assert _run(frames, sfd=[False, True]) == _expected(frames[1:])


def test_an_error_at_100_mbits_goes_out_with_its_byte():
    frames = _frames(9, 1)
    assert _run(frames, speed=SPEED_100, error_at=30) == _expected(frames)
    assert _run.errors == [[8 + 30]]


def test_a_byte_port_forwards_to_an_rgmii_port():
    """Everything behind the port is the same: frames from a byte port
    leave an RGMII port unchanged."""
    frames = _frames(3, 2)
    assert _run(frames, b_interface=RGMII) == _expected(frames)


def test_an_error_on_a_received_byte_goes_out_with_it():
    frames = _frames(4, 1)
    assert _run(frames, error_at=20) == _expected(frames)
    assert _run.errors == [[8 + 20]]


@pytest.mark.parametrize("link", [0, 1])
def test_the_link_pin_reaches_the_status_register(link):
    """The link pin is high while the frame goes, then ``link``."""
    _run(_frames(5, 1), link=link)
    assert _run.links == [1, link]


def test_an_unknown_interface_is_refused():
    with pytest.raises(ValueError):
        EthernetPorts({"a": Record(byte_pins()), "b": Record(byte_pins())},
                      processor=False, interfaces={"a": "sgmii"})

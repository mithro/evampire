"""RGMII transmit and receive, through the pins, in Migen's simulator.

The transmitter's pins are wired to the receiver's, and the receive clock
lags the transmit clock by a quarter of a period, as a transceiver's clock
delay places the sampling edge in the middle of each half cycle. A frame
goes in as bytes with its preamble and SFD, and must come out as the frame's
bytes only, with its first, last and error bytes marked.

SPDX-License-Identifier: Apache-2.0
"""

import random

import pytest
from migen import ClockDomain, Module, Record, Signal, passive, run_simulation

from evampire_rtl.ethernet.rgmii import (PREAMBLE, SFD, SPEED_10, SPEED_100,
                                         SPEED_1000, RGMIIRx, RGMIITx, TxTiming)

# Transmit clock 125 MHz: 8 ns, in picoseconds.
T_TX = 8000
# The receive clock at each speed: the transmit clock's rate, or TXC's.
T_RX = {SPEED_1000: 8000, SPEED_100: 40000, SPEED_10: 400000}


class _Loop(Module):
    def __init__(self, speed):
        for name in ("eth_tx", "eth_tx_n", "eth_rx", "eth_rx_n"):
            setattr(self.clock_domains, f"cd_{name}", ClockDomain(name))
        pins = Record([("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4)])
        self.speed = Signal(2, reset=speed)
        self.submodules.timing = TxTiming(self.speed)
        # The transmit clock's level, which the generators below keep.
        self.level = Signal()
        self.submodules.tx = RGMIITx(pins, self.timing, level=self.level)
        rx_pads = Record([("rx_ctl", 1), ("rx_data", 4)])
        self.comb += [rx_pads.rx_ctl.eq(pins.tx_ctl), rx_pads.rx_data.eq(pins.tx_data)]
        self.submodules.rx = RGMIIRx(rx_pads, speed=self.speed)
        self.pins = pins


def _clocks(speed):
    """Migen's simulator puts a clock's first rising edge half a period
    minus its phase from the start, so a negative phase delays it. The
    receive clock's rising edge comes a quarter of a transmit period after
    the transmit clock's, in the middle of the first half of each cycle; each
    falling-edge domain rises when its clock falls."""
    t_rx = T_RX[speed]
    return {
        "eth_tx": (T_TX, 0),
        "eth_tx_n": (T_TX, T_TX // 2),
        "eth_rx": (t_rx, -(T_TX // 4)),
        "eth_rx_n": (t_rx, -(T_TX // 4) - t_rx // 2),
    }


def _frames(seed=1):
    rng = random.Random(seed)
    return [
        [rng.randrange(256) for _ in range(64)],
        [rng.randrange(256) for _ in range(70)],
    ]


def _run(speed, frames, error_at=None, preamble=7):
    dut = _Loop(speed)
    sent, got = [], []
    done = {"tx": False}

    def transmit():
        for _ in range(4):
            yield
        for n, frame in enumerate(frames):
            wire = [PREAMBLE] * preamble + [SFD] + frame
            for i, byte in enumerate(wire):
                yield dut.tx.valid.eq(1)
                yield dut.tx.data.eq(byte)
                frame_i = i - preamble - 1
                yield dut.tx.error.eq(int(error_at is not None and n == 0
                                          and frame_i == error_at))
                # Hold the byte until it is taken.
                while not (yield dut.timing.byte_ce):
                    yield
                yield
            yield dut.tx.valid.eq(0)
            yield dut.tx.error.eq(0)
            # The gap between frames: 12 byte times.
            for _ in range(12):
                while not (yield dut.timing.byte_ce):
                    yield
                yield
            sent.append(frame)
        for _ in range(40):
            yield
        done["tx"] = True

    def receive():
        current = []
        while not done["tx"]:
            if (yield dut.rx.source.valid):
                byte = yield dut.rx.source.data
                current.append((byte, (yield dut.rx.source.first),
                                (yield dut.rx.source.last), (yield dut.rx.source.error)))
                if (yield dut.rx.source.last):
                    got.append(current)
                    current = []
            yield

    @passive
    def level_high():
        while True:
            yield dut.level.eq(1)
            yield

    @passive
    def level_low():
        while True:
            yield dut.level.eq(0)
            yield

    run_simulation(dut, {"eth_tx": [transmit(), level_high()], "eth_tx_n": level_low(),
                         "eth_rx": receive()},
                   clocks=_clocks(speed), vcd_name=None)
    return got


@pytest.mark.parametrize("speed", [SPEED_1000, SPEED_100, SPEED_10])
def test_frames_pass_through_the_pins(speed):
    frames = _frames()[:1] if speed == SPEED_10 else _frames()
    got = _run(speed, frames)
    assert [[b for b, *_ in f] for f in got] == frames
    for f in got:
        assert [first for _, first, _, _ in f] == [1] + [0] * (len(f) - 1)
        assert [last for _, _, last, _ in f] == [0] * (len(f) - 1) + [1]
        assert not any(err for *_, err in f)


@pytest.mark.parametrize("speed", [SPEED_1000, SPEED_100])
def test_error_flag_marks_its_byte(speed):
    got = _run(speed, _frames()[:1], error_at=10)
    assert [i for i, (*_, err) in enumerate(got[0]) if err] == [10]


@pytest.mark.parametrize("speed", [SPEED_1000, SPEED_100])
@pytest.mark.parametrize("preamble", [0, 1, 3])
def test_short_preambles(speed, preamble):
    """A frame is found by its SFD, whatever the preamble's length."""
    frames = _frames()[:1]
    got = _run(speed, frames, preamble=preamble)
    assert [[b for b, *_ in f] for f in got] == frames

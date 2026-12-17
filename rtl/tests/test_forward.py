"""The forwarding path at byte level, in Migen's simulator: the rate-matching
buffer, the forwarding decision and the output selector.

Frames go into a port's receive side as bytes in its own clock domain and
come out of the other port's output selector in the 125 MHz domain. The
receive clock runs up to 200 ppm either side of the transmit clock (time is
in tenths of a picosecond, so that 200 ppm of 8 ns is a whole number).

SPDX-License-Identifier: Apache-2.0
"""

import random

import pytest
from migen import (Array, ClockDomain, Constant, If, Module, Signal, passive,
                   run_simulation)

from evampire_rtl.ethernet.forward import (GAP_BYTES, LLDP_ADDRESS, ForwardFramer,
                                           RateMatch, TxArbiter)
from evampire_rtl.ethernet.rgmii import PREAMBLE, SFD, RxBytes

T_TX = 80000                          # 8 ns
PPM_200 = T_TX * 200 // 1_000_000     # 16 units: 1.6 ps


class _ProcSource(Module):
    """A processor frame source: one frame, sent byte by byte as the
    output selector takes it."""

    def __init__(self, arb, frame):
        self.start = arb.proc_start
        rom = Array(Constant(b, 8) for b in (frame or [0]))
        idx = Signal(max=len(frame) + 2)
        self.comb += [
            arb.proc_valid.eq(idx < len(frame)),
            arb.proc_data.eq(rom[idx]),
            arb.proc_last.eq(idx == len(frame) - 1),
        ]
        self.sync.eth_tx += If(arb.proc_take & (idx < len(frame)), idx.eq(idx + 1))


class _Path(Module):
    def __init__(self, proc_frame=()):
        self.clock_domains.cd_eth_rx = ClockDomain("eth_rx")
        self.clock_domains.cd_eth_tx = ClockDomain("eth_tx")
        self.sink = RxBytes()
        self.enable = Signal(reset=1)
        byte_ce = Signal(reset=1)     # 1000 Mbit/s: a byte every cycle
        self.submodules.buf = RateMatch(self.sink)
        self.submodules.arb = TxArbiter(byte_ce)
        self.submodules.framer = ForwardFramer(self.buf, self.arb, byte_ce, self.enable)
        self.submodules.proc = _ProcSource(self.arb, list(proc_frame))


def _frame(rng, n, dest=None):
    dest = list(dest or [0x02, 0, 0, 0, 0, rng.randrange(256)])
    return dest + [rng.randrange(256) for _ in range(n - 6)]


# Bytes between two frames' bytes at a receiver: the 12-byte gap and the
# 8-byte preamble and SFD that a sender puts between them (the receiver
# removes the preamble), and the least it may shrink to on the way: a gap of
# 8 bytes (frames.rst).
GAP = 20
SHORTEST_GAP = 16


def _run(frames, t_rx=T_TX, gap=GAP, enable=1, proc_frame=(), proc_at=None):
    """Send ``frames`` into the receive side (``gap`` bytes apart) and return
    what the output selector sends: a list of frames, each the bytes from
    the first preamble byte to the end. ``proc_frame`` is a processor frame
    asked for at cycle ``proc_at``."""
    dut = _Path(proc_frame)
    out, gaps, done = [], [], {"rx": False}

    def receive_side():
        yield dut.enable.eq(enable)
        for _ in range(8):
            yield
        for frame in frames:
            for i, byte in enumerate(frame):
                yield dut.sink.valid.eq(1)
                yield dut.sink.data.eq(byte)
                yield dut.sink.first.eq(i == 0)
                yield dut.sink.last.eq(i == len(frame) - 1)
                yield
            yield dut.sink.valid.eq(0)
            for _ in range(gap):
                yield
        for _ in range(200):
            yield
        done["rx"] = True

    def output():
        current, idle = None, None
        while not done["rx"]:
            if (yield dut.arb.valid):
                if current is None:
                    current = []
                    if idle is not None:
                        gaps.append(idle)
                current.append((yield dut.arb.data))
            else:
                if current is not None:
                    out.append(current)
                    current, idle = None, 1     # this cycle is the gap's first
                elif idle is not None:
                    idle += 1
            yield

    @passive
    def processor():
        if proc_at is None:
            return
        for _ in range(proc_at):
            yield
        yield dut.proc.start.eq(1)
        while not (yield dut.arb.proc_grant):
            yield
        yield
        yield dut.proc.start.eq(0)

    run_simulation(dut, {"eth_rx": receive_side(),
                         "eth_tx": [output(), processor()]},
                   clocks={"eth_rx": t_rx, "eth_tx": T_TX}, vcd_name=None)
    _run.gaps = gaps
    return out


def _wire(frame):
    return [PREAMBLE] * 7 + [SFD] + list(frame)


def test_frames_forwarded_unchanged_with_full_preamble():
    rng = random.Random(1)
    frames = [_frame(rng, 64), _frame(rng, 100), _frame(rng, 64)]
    assert _run(frames) == [_wire(f) for f in frames]


def test_lldp_is_not_forwarded():
    rng = random.Random(2)
    keep1, lldp, keep2 = _frame(rng, 64), _frame(rng, 80, LLDP_ADDRESS), _frame(rng, 70)
    assert _run([keep1, lldp, keep2]) == [_wire(keep1), _wire(keep2)]


def test_nothing_forwarded_while_off():
    rng = random.Random(3)
    assert _run([_frame(rng, 64), _frame(rng, 64)], enable=0) == []


@pytest.mark.parametrize("t_rx", [T_TX - PPM_200, T_TX + PPM_200])
def test_jumbo_frame_at_200_ppm(t_rx):
    """A 9000-byte frame with the receive clock 200 ppm fast or slow: the
    buffer's slack covers the drift (about 1.8 bytes)."""
    rng = random.Random(4)
    frame = _frame(rng, 9000)
    assert _run([frame], t_rx=t_rx) == [_wire(frame)]


def test_minimum_gap_between_forwarded_frames():
    """Frames that arrive with the shortest gap (8 bytes of gap and the
    preamble) still go out whole, with a 12-byte gap and a full preamble:
    the buffer takes up the 4 bytes a frame."""
    rng = random.Random(5)
    frames = [_frame(rng, 64) for _ in range(4)]
    assert _run(frames, gap=SHORTEST_GAP) == [_wire(f) for f in frames]


def test_forwarded_frame_dropped_while_processor_sends():
    """A forwarded frame that starts while a processor frame is being sent
    is dropped; the next one is forwarded."""
    rng = random.Random(6)
    proc = _frame(rng, 600)
    first, second = _frame(rng, 64), _frame(rng, 64)
    out = _run([first, second], gap=700, proc_frame=proc, proc_at=1)
    assert out == [_wire(proc), _wire(second)]


def test_processor_frame_waits_for_forwarded_frame():
    rng = random.Random(7)
    fwd, proc = _frame(rng, 200), _frame(rng, 64)
    # The processor asks while the forwarded frame is under way.
    out = _run([fwd], proc_frame=proc, proc_at=60)
    assert out == [_wire(fwd), _wire(proc)]


@pytest.mark.parametrize("gap_in, gap_out", [(GAP, 12), (SHORTEST_GAP, 8)])
def test_output_gap_follows_the_input_gap(gap_in, gap_out):
    """The gap after a forwarded frame is the one it arrived with, less the
    output's 8 bytes of preamble and SFD, between 8 and 12 bytes."""
    rng = random.Random(8)
    frames = [_frame(rng, 64) for _ in range(3)]
    assert _run(frames, gap=gap_in) == [_wire(f) for f in frames]
    assert _run.gaps == [gap_out, gap_out]


def test_output_gap_never_below_12_after_a_long_gap():
    """Frames that arrive far apart go out as far apart, never closer than
    12 bytes."""
    rng = random.Random(8)
    frames = [_frame(rng, 64) for _ in range(3)]
    assert _run(frames, gap=30) == [_wire(f) for f in frames]
    assert all(g >= 12 for g in _run.gaps)


def test_long_run_at_the_shortest_gap():
    """Twenty frames in a row at the shortest gap: the buffer does not grow,
    because the output keeps the shorter gap."""
    rng = random.Random(9)
    frames = [_frame(rng, 64) for _ in range(20)]
    assert _run(frames, gap=SHORTEST_GAP) == [_wire(f) for f in frames]

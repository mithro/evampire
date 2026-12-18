"""The Gray-coded crossing between two clocks, with and without a spare entry."""

import random

import pytest
from migen import ClockDomain, Module, run_simulation

from evampire_rtl.ethernet.forward import GrayFIFO

DEPTH = 16


class _Top(Module):
    def __init__(self, spare):
        self.clock_domains.cd_w = ClockDomain("w")
        self.clock_domains.cd_r = ClockDomain("r")
        self.submodules.fifo = GrayFIFO(16, DEPTH, "w", "r", spare=spare)


def _take(f):
    """Take dout: re for one clock. A process sees what it set only a clock
    later, so it waits that clock out before it looks at dout again."""
    yield f.re.eq(1)
    yield
    yield f.re.eq(0)
    yield


def _run(spare, writes, reads, clocks):
    """Write the values of ``writes`` (an iterator of (value or None)) and
    read when ``reads`` says so; return the values read, in order."""
    top = _Top(spare)
    f = top.fifo
    got = []

    def writer():
        for v in writes:
            if v is None:
                yield f.we.eq(0)
            else:
                yield f.din.eq(v)
                yield f.we.eq(1)
            yield
        yield f.we.eq(0)

    def reader():
        for r in reads:
            if r and (yield f.readable):
                got.append((yield f.dout))
                yield from _take(f)
            else:
                yield

    run_simulation(top, {"w": writer(), "r": reader()}, clocks=clocks)
    return got


@pytest.mark.parametrize("spare", [False, True])
def test_overfill_keeps_the_oldest_entries(spare):
    # Write 3 * DEPTH values with nothing read, then read: the buffer keeps
    # the first ones it had room for (one more is waiting in dout), intact
    # although it was written while full.
    n = 3 * DEPTH
    writes = list(range(1, n + 1)) + [None] * 200
    reads = [0] * (n + 20) + [1] * 400
    got = _run(spare, iter(writes), iter(reads), {"w": 8, "r": 10})
    held = DEPTH - 1 if spare else DEPTH
    # dout holds one entry beyond the memory's.
    assert got == list(range(1, held + 2))


@pytest.mark.parametrize("spare", [False, True])
@pytest.mark.parametrize("clocks", [{"w": 8, "r": 10}, {"w": 10, "r": 7}])
def test_random_traffic_arrives_in_order(spare, clocks):
    # Write only when writable says so: every value then arrives, in order.
    rng = random.Random(1)
    top = _Top(spare)
    f = top.fifo
    sent, got = [], []
    n = 600

    def writer():
        v = 1
        for _ in range(n):
            if rng.random() < 0.6 and (yield f.writable):
                # we for one clock, then a clock for writable to catch up.
                yield f.din.eq(v)
                yield f.we.eq(1)
                yield
                yield f.we.eq(0)
                yield
                sent.append(v)
                v += 1
            else:
                yield

    def reader():
        for _ in range(n + 200):
            if rng.random() < 0.5 and (yield f.readable):
                got.append((yield f.dout))
                yield from _take(f)
            else:
                yield
        # Drain what is left.
        for _ in range(4000):
            if (yield f.readable):
                got.append((yield f.dout))
                yield from _take(f)
            else:
                yield

    run_simulation(top, {"w": writer(), "r": reader()}, clocks=clocks)
    assert len(sent) > 100
    assert got == sent

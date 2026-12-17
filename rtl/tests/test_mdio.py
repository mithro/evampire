"""MDC and MDIO, bit-banged by firmware, with two transceiver models on the
bus (docs/ethernet/rgmii/mdio.rst).

The firmware here is the LiteX BIOS's ``libliteeth/mdio.c`` written in
Python: the same register writes in the same order, so a pass means the
BIOS's ``mdio_read`` and ``mdio_write`` work with ``MdioBitbang``.

SPDX-License-Identifier: Apache-2.0
"""

from migen import Module, Record, Signal, run_simulation

from evampire_rtl.ethernet.mdio import MdioBitbang, MdioTransceiverModel

MDIO_CLK, MDIO_OE, MDIO_DO = 1, 2, 4
DELAY = 3          # cycles for the BIOS's delay() loop


class _Bench(Module):
    def __init__(self, transceivers):
        self.pads = Record([("mdc", 1), ("mdio_o", 1), ("mdio_oe", 1), ("mdio_i", 1)])
        self.submodules.mdio = MdioBitbang(self.pads)
        self.line = Signal(reset=1)
        self.models = [MdioTransceiverModel(self.pads.mdc, self.line, a, r)
                       for a, r in transceivers]
        self.submodules += self.models
        # Three-state drivers and a pull-up: the line is low if anyone drives
        # it low.
        low = self.pads.mdio_oe & ~self.pads.mdio_o
        for m in self.models:
            low = low | (m.drive_oe & ~m.drive_o)
        self.comb += [self.line.eq(~low), self.pads.mdio_i.eq(self.line)]


def _w(dut, v):
    yield from dut.mdio._w.write(v)
    for _ in range(DELAY):
        yield


def _raw_write(dut, word, count):
    for i in reversed(range(count)):
        do = MDIO_DO if (word >> i) & 1 else 0
        yield from _w(dut, do | MDIO_OE)
        yield from _w(dut, MDIO_CLK | do | MDIO_OE)
        yield from _w(dut, do | MDIO_OE)


def _turnaround(dut):
    for _ in range(2):
        yield from _w(dut, MDIO_CLK)
        yield from _w(dut, 0)


def mdio_read(dut, phy, reg, out):
    yield from _w(dut, MDIO_OE)
    yield from _raw_write(dut, 0xFFFFFFFF, 32)
    yield from _raw_write(dut, 1, 2)
    yield from _raw_write(dut, 2, 2)
    yield from _raw_write(dut, phy, 5)
    yield from _raw_write(dut, reg, 5)
    yield from _turnaround(dut)
    word = 0
    for _ in range(16):
        word = (word << 1) | ((yield from dut.mdio._r.read()) & 1)
        yield from _w(dut, MDIO_CLK)
        yield from _w(dut, 0)
    yield from _turnaround(dut)
    out.append(word)


def mdio_write(dut, phy, reg, value):
    yield from _w(dut, MDIO_OE)
    yield from _raw_write(dut, 0xFFFFFFFF, 32)
    yield from _raw_write(dut, 1, 2)
    yield from _raw_write(dut, 1, 2)
    yield from _raw_write(dut, phy, 5)
    yield from _raw_write(dut, reg, 5)
    yield from _raw_write(dut, 2, 2)
    yield from _raw_write(dut, value, 16)
    yield from _turnaround(dut)


A = (1, {2: 0x2000, 3: 0xA231, 1: 0x796D})    # a DP83867-like identity
B = (2, {2: 0x0022, 3: 0x1622, 1: 0x7949})    # a KSZ9031-like identity


def _run(script):
    dut = _Bench([A, B])
    run_simulation(dut, script(dut))
    return dut


def test_reads_reach_each_transceiver_by_address():
    got = []

    def script(dut):
        for phy, reg in [(1, 2), (1, 3), (2, 2), (2, 3), (2, 1)]:
            yield from mdio_read(dut, phy, reg, got)

    _run(script)
    assert got == [0x2000, 0xA231, 0x0022, 0x1622, 0x7949]


def test_an_absent_address_reads_all_ones():
    """No transceiver drives the line, so the pull-up gives 0xFFFF."""
    got = []

    def script(dut):
        yield from mdio_read(dut, 7, 2, got)

    _run(script)
    assert got == [0xFFFF]


def test_a_write_goes_to_its_transceiver_only():
    got = []

    def script(dut):
        yield from mdio_write(dut, 2, 0, 0x1140)
        yield from mdio_read(dut, 2, 0, got)
        yield from mdio_read(dut, 1, 0, got)

        assert (yield dut.models[1].writes) == 1
        assert (yield dut.models[0].writes) == 0

    _run(script)
    assert got == [0x1140, 0xFFFF]


def test_mdc_stays_low_between_accesses():
    def script(dut):
        yield from mdio_read(dut, 1, 2, [])
        for _ in range(4):
            yield
        assert (yield dut.pads.mdc) == 0
        assert (yield dut.pads.mdio_oe) == 0

    _run(script)

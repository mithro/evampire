"""The processor's receive and transmit paths, in Migen's simulator, with
the 125 MHz side and the processor's clock at different rates.

Receive frames are given byte by byte as a forwarding framer reads them
from its buffer; the processor's side is driven through the registers, as
the firmware does. Transmit frames go through real output selectors, whose
output bytes are compared with the frame, padding and checksum expected.

SPDX-License-Identifier: Apache-2.0
"""

import random
import struct
import zlib

from migen import ClockDomain, Module, Record, Signal, passive, run_simulation

from evampire_rtl.ethernet.forward import TxArbiter
from evampire_rtl.ethernet.mac import (MAX_FRAME, ProcessorRx, ProcessorTx, tap_layout)
from evampire_rtl.ethernet.rgmii import PREAMBLE, SFD

# The 125 MHz side, 8 ns, and the processor's clock, 20 ns (50 MHz).
T_ETH = 8
T_SYS = 20
OUR = bytes([0x02, 0x11, 0x22, 0x33, 0x44, 0x55])


def _with_fcs(frame):
    return bytes(frame) + struct.pack("<I", zlib.crc32(bytes(frame)))


def _frame(rng, n, dest=OUR):
    return bytes(dest) + bytes(rng.randrange(256) for _ in range(n - 6))


class _RxBench(Module):
    def __init__(self):
        self.clock_domains.cd_sys = ClockDomain("sys")
        self.clock_domains.cd_eth_tx = ClockDomain("eth_tx")
        self.taps = [Record(tap_layout()), Record(tap_layout())]
        self.clears = [Signal(), Signal()]
        self.submodules.rx = ProcessorRx(self.taps, clears=self.clears)


def _rx(arrivals, address=OUR, mask=2**48 - 1, read_after=None, release=True):
    """``arrivals`` are ``(port, bytes, error_at)`` given in turn, each
    followed by a gap. The processor sets the address and mask, then after
    each frame reads whatever is in the slot and releases it (unless
    ``release`` is false). Returns the frames read, as (port, bytes), and
    the status's dropped count at the end."""
    dut = _RxBench()
    got = []
    done = {"line": False, "cpu": False}
    state = {"dropped": 0}

    def line():
        for _ in range(40):
            yield
        for port, data, error_at in arrivals:
            tap = dut.taps[port]
            for i, b in enumerate(data):
                yield tap.valid.eq(1)
                yield tap.data.eq(b)
                yield tap.first.eq(i == 0)
                yield tap.last.eq(i == len(data) - 1)
                yield tap.error.eq(i == error_at)
                yield
            yield tap.valid.eq(0)
            yield tap.error.eq(0)
            # Room for the processor to read each frame before the next.
            for _ in range(300 + (len(data) * 8 if release else 20)):
                yield
        done["line"] = True

    def cpu():
        yield from dut.rx.address.write(int.from_bytes(address, "little"))
        yield from dut.rx.mask.write(mask)
        while not done["line"]:
            status = yield from dut.rx.status.read()
            ready, port, length = status & 1, (status >> 1) & 1, (status >> 2) & 0x7FF
            state["dropped"] = status >> 13
            if ready and release:
                data = b""
                while len(data) < length:
                    for _ in range(4):
                        yield
                    word = yield from dut.rx.data.read()
                    data += struct.pack("<I", word)
                got.append((port, data[:length]))
                yield dut.rx.release.re.eq(1)
                yield
                yield dut.rx.release.re.eq(0)
            for _ in range(8):
                yield
        status = yield from dut.rx.status.read()
        state["dropped"] = status >> 13
        state["ready"] = status & 1

    run_simulation(dut, {"eth_tx": line(), "sys": cpu()},
                   clocks={"eth_tx": T_ETH, "sys": T_SYS}, vcd_name=None)
    _rx.state = state
    return got


def test_a_frame_to_our_address_reaches_the_processor():
    rng = random.Random(1)
    f = _frame(rng, 64)
    assert _rx([(0, _with_fcs(f), None)]) == [(0, f)]


def test_frames_from_both_ports_with_their_port():
    rng = random.Random(2)
    a, b = _frame(rng, 100), _frame(rng, 61)
    assert _rx([(0, _with_fcs(a), None), (1, _with_fcs(b), None)]) == [(0, a), (1, b)]


def test_every_length_from_the_shortest_to_the_longest():
    """Lengths that leave 0, 1 and 2 bytes in the last word, and the
    longest normal frame."""
    rng = random.Random(3)
    frames = [_frame(rng, n) for n in (60, 61, 62, 63, MAX_FRAME - 4)]
    assert _rx([(0, _with_fcs(f), None) for f in frames]) == [(0, f) for f in frames]


def test_other_addresses_are_not_received():
    rng = random.Random(4)
    other = _frame(rng, 64, dest=bytes([0x02, 0x11, 0x22, 0x33, 0x44, 0x56]))
    mine = _frame(rng, 64)
    assert _rx([(0, _with_fcs(other), None), (0, _with_fcs(mine), None)]) == [(0, mine)]


def test_the_mask_selects_the_bits_compared():
    """With the low bit of the first byte alone compared, every group
    address (broadcast, LLDP) is received, and no single one."""
    rng = random.Random(5)
    lldp = _frame(rng, 64, dest=bytes([0x01, 0x80, 0xC2, 0x00, 0x00, 0x0E]))
    single = _frame(rng, 64)
    got = _rx([(0, _with_fcs(lldp), None), (0, _with_fcs(single), None)],
              address=bytes([0x01, 0, 0, 0, 0, 0]), mask=0x01)
    assert got == [(0, lldp)]


def test_bad_frames_are_dropped():
    """A bad checksum, a byte received with an error, a frame too short and
    one too long: none reaches the processor; a good one after them does."""
    rng = random.Random(6)
    good = _frame(rng, 64)
    bad_fcs = bytearray(_with_fcs(_frame(rng, 64)))
    bad_fcs[-1] ^= 1
    errored = _with_fcs(_frame(rng, 64))
    short = _with_fcs(_frame(rng, 59))
    long = _with_fcs(_frame(rng, MAX_FRAME - 3))
    got = _rx([(0, bytes(bad_fcs), None), (0, errored, 20), (0, short, None),
               (0, long, None), (0, _with_fcs(good), None)])
    assert got == [(0, good)]


def test_a_full_slot_drops_and_counts():
    """With the slot never released, the second good frame is dropped and
    counted."""
    rng = random.Random(7)
    frames = [_frame(rng, 64), _frame(rng, 64)]
    _rx([(0, _with_fcs(f), None) for f in frames], release=False)
    assert _rx.state["ready"] == 1
    assert _rx.state["dropped"] == 1


class _TxBench(Module):
    def __init__(self):
        self.clock_domains.cd_sys = ClockDomain("sys")
        self.clock_domains.cd_eth_tx = ClockDomain("eth_tx")
        byte_ce = Signal(reset=1)
        self.arbs = [TxArbiter(byte_ce), TxArbiter(byte_ce)]
        self.submodules += self.arbs
        self.submodules.tx = ProcessorTx(self.arbs, byte_ce)


def _tx(frame, ports):
    """The processor writes ``frame`` and sends it out of ``ports`` (bit 0
    A, bit 1 B). Returns what each output selector sent, preamble included,
    and the busy flag's history."""
    dut = _TxBench()
    out = {0: [], 1: []}
    done = {"cpu": False}

    def cpu():
        for _ in range(4):
            yield
        padded = frame + bytes(-len(frame) % 4)
        for i in range(0, len(padded), 4):
            yield from dut.tx.data.write(int.from_bytes(padded[i:i + 4], "little"))
            for _ in range(3):
                yield
        yield from dut.tx.control.write(len(frame) | (ports << 11))
        yield dut.tx.start.re.eq(1)
        yield
        yield dut.tx.start.re.eq(0)
        for _ in range(6):
            yield
        while (yield from dut.tx.status.read()) & 1:
            for _ in range(8):
                yield
        for _ in range(40):
            yield
        done["cpu"] = True

    @passive
    def watch():
        current = {0: [], 1: []}
        while True:
            for p in (0, 1):
                if (yield dut.arbs[p].valid):
                    current[p].append((yield dut.arbs[p].data))
                elif current[p]:
                    out[p].append(current[p])
                    current[p] = []
            yield

    run_simulation(dut, {"sys": cpu(), "eth_tx": watch()},
                   clocks={"eth_tx": T_ETH, "sys": T_SYS}, vcd_name=None)
    return out


def _on_wire(frame):
    body = bytes(frame) + bytes(max(0, 60 - len(frame)))
    return [PREAMBLE] * 7 + [SFD] + list(_with_fcs(body))


def test_a_short_frame_goes_out_padded_with_its_checksum():
    rng = random.Random(10)
    f = _frame(rng, 42)
    assert _tx(f, 0b01) == {0: [_on_wire(f)], 1: []}


def test_a_long_frame_goes_out_whole():
    rng = random.Random(11)
    f = _frame(rng, 1514)
    assert _tx(f, 0b10) == {0: [], 1: [_on_wire(f)]}


def test_a_frame_goes_out_of_both_ports():
    rng = random.Random(12)
    f = _frame(rng, 100)
    assert _tx(f, 0b11) == {0: [_on_wire(f)], 1: [_on_wire(f)]}


def _rx_raw(line_gen, t_sys, cycles_after=4000):
    """Run the receive bench with ``line_gen(dut)`` driving the 125 MHz
    side, the processor's clock at ``t_sys`` ns. The processor reads each
    frame that becomes ready, then releases it. Returns the frames read and
    the dropped count at the end."""
    dut = _RxBench()
    got = []
    done = {"line": False}

    def line():
        yield from line_gen(dut)
        for _ in range(cycles_after):
            yield
        done["line"] = True

    def cpu():
        yield from dut.rx.address.write(int.from_bytes(OUR, "little"))
        while not done["line"]:
            status = yield from dut.rx.status.read()
            ready, port, length = status & 1, (status >> 1) & 1, (status >> 2) & 0x7FF
            if ready:
                data = b""
                while len(data) < length:
                    for _ in range(4):
                        yield
                    word = yield from dut.rx.data.read()
                    data += struct.pack("<I", word)
                got.append((port, data[:length]))
                yield dut.rx.release.re.eq(1)
                yield
                yield dut.rx.release.re.eq(0)
            for _ in range(4):
                yield
        status = yield from dut.rx.status.read()
        got.append(("dropped", status >> 13))

    run_simulation(dut, {"eth_tx": line(), "sys": cpu()},
                   clocks={"eth_tx": T_ETH, "sys": t_sys}, vcd_name=None)
    return got


def _give(tap, data, gaps=None, last=True):
    """Give ``data`` on ``tap``, one byte a clock, or with ``gaps[i]``
    idle clocks before byte i; ``last`` false leaves the frame without its
    end."""
    for i, b in enumerate(data):
        for _ in range((gaps or {}).get(i, 0)):
            yield tap.valid.eq(0)
            yield
        yield tap.valid.eq(1)
        yield tap.data.eq(b)
        yield tap.first.eq(i == 0)
        yield tap.last.eq(last and i == len(data) - 1)
        yield tap.error.eq(0)
        yield
    yield tap.valid.eq(0)


def _lost_word_run(burst, delay):
    """A 64-byte frame (60 and its checksum, so its last byte starts a
    word) whose first bytes come one every 61 clocks and whose last
    ``burst`` come back to back, into a processor clock of 400 ns, so slow
    that the crossing fills near the frame's end. The processor polls the
    status with one clock between polls, and reads a ready frame. Returns
    the frame sent and the frames read."""
    f = _frame(random.Random(burst), 60)
    data = _with_fcs(f)
    dut = _RxBench()
    got = []
    done = {"line": False}

    def line():
        for _ in range(40 + delay):
            yield
        tap = dut.taps[0]
        for i, b in enumerate(data):
            yield tap.valid.eq(1)
            yield tap.data.eq(b)
            yield tap.first.eq(i == 0)
            yield tap.last.eq(i == len(data) - 1)
            yield
            if i < len(data) - burst:
                yield tap.valid.eq(0)
                for _ in range(60):
                    yield
        yield tap.valid.eq(0)
        for _ in range(6000):
            yield
        done["line"] = True

    def cpu():
        yield from dut.rx.address.write(int.from_bytes(OUR, "little"))
        while not done["line"]:
            status = yield from dut.rx.status.read()
            ready, length = status & 1, (status >> 2) & 0x7FF
            if ready:
                d = b""
                while len(d) < length:
                    for _ in range(4):
                        yield
                    word = yield from dut.rx.data.read()
                    d += struct.pack("<I", word)
                got.append(d[:length])
                yield dut.rx.release.re.eq(1)
                yield
                yield dut.rx.release.re.eq(0)
            yield

    run_simulation(dut, {"eth_tx": line(), "sys": cpu()},
                   clocks={"eth_tx": T_ETH, "sys": 400}, vcd_name=None)
    return f, got


def test_a_frame_that_loses_a_word_in_a_full_crossing_is_never_good():
    """The crossing to a slow processor fills as the frame ends. Whatever
    the phase of the two clocks, the processor gets the frame whole or not
    at all: a frame that lost a word, even the one just before its end
    entry, is bad. (At a delay of 42 clocks that word was lost and the
    frame was once handed over three bytes short.)"""
    dropped = 0
    for delay in range(0, 50, 2):
        f, got = _lost_word_run(46, delay)
        assert got in ([], [f]), (delay, [g.hex() for g in got])
        dropped += not got
    # The crossing did fill: at some phases the frame was lost.
    assert dropped > 0


def test_a_cleared_port_ends_its_frame_for_the_other_port():
    """Port A's framer gives part of a frame, then its port is held, which
    empties the framer without the frame's end. Port B's frames must still
    reach the processor."""
    rng = random.Random(12)
    a = _with_fcs(_frame(rng, 100))
    b1, b2 = _frame(rng, 64), _frame(rng, 70)

    def line(dut):
        for _ in range(40):
            yield
        yield from _give(dut.taps[0], a[:40], last=False)
        for _ in range(20):
            yield
        yield dut.clears[0].eq(1)
        for _ in range(10):
            yield
        yield dut.clears[0].eq(0)
        for _ in range(20):
            yield
        yield from _give(dut.taps[1], _with_fcs(b1))
        for _ in range(1500):
            yield
        yield from _give(dut.taps[1], _with_fcs(b2))

    got = _rx_raw(line, t_sys=T_SYS)
    assert [g for g in got if g[0] != "dropped"] == [(1, b1), (1, b2)]

"""The CC line helpers (input capture and half-bit shift register) and the
USB Power Delivery packet model, in Migen's simulator.

SPDX-License-Identifier: Apache-2.0
"""

from migen import ClockDomain, Module, Record, Signal, run_simulation

from evampire_rtl.power import pdmodel
from evampire_rtl.power.cc import TIME_BITS, CcHelpers

# The processor's clock, 20 ns (50 MHz). A half bit of 83 cycles is
# 1.66 µs: 301.2 kbit/s, inside 270 to 330 kbit/s.
T_SYS = 20
HALF = 83
GOODCRC = bytes([0x41, 0x02])


def test_the_model_gives_the_crc_of_the_pd_example():
    """docs/power/usb-pd/packets.rst: the GoodCRC message 41h 02h has the
    checksum 46B5 0D97h."""
    assert pdmodel.crc32(GOODCRC) == 0x46B50D97


def test_a_packet_survives_the_model_both_ways():
    for data, ordered_set in ((GOODCRC, pdmodel.SOP), (bytes(range(30)), pdmodel.SOP_PRIME)):
        bits = pdmodel.packet_bits(data, ordered_set)
        assert pdmodel.parse(bits) == (ordered_set, data)
        halves = pdmodel.bmc_half_bits(bits)
        edges = [i for i in range(1, len(halves)) if halves[i] != halves[i - 1]]
        # The first edge is at the start of the first bit, from the idle level.
        assert pdmodel.decode_intervals([0] + edges, 2)[: len(bits) - 1] == bits[: len(bits) - 1]


def test_a_bad_crc_is_found():
    bits = pdmodel.packet_bits(GOODCRC)
    # Flip one data bit: the symbol after the ordered set's 20 bits.
    bits[pdmodel.PREAMBLE_BITS + 20] ^= 1
    try:
        pdmodel.parse(bits)
    except ValueError:
        return
    raise AssertionError("a corrupted packet parsed")


class _Bench(Module):
    def __init__(self, capture_depth=16, tx_depth=8):
        self.clock_domains.cd_sys = ClockDomain("sys")
        self.pads = Record([("rx", 1), ("tx", 1), ("tx_en", 1)])
        self.submodules.cc = CcHelpers(self.pads, capture_depth=capture_depth,
                                       tx_depth=tx_depth)
        # The line: the driver's output when it drives, or the far end's
        # (``far``, while ``far_en``), low otherwise.
        self.far = Signal()
        self.far_en = Signal()
        self.comb += self.pads.rx.eq((self.pads.tx & self.pads.tx_en) | (self.far & self.far_en))


def _send_words(sh, queue):
    """Write words while the FIFO has room. Migen's simulator shows a
    register read a clock behind a write just made, so the room is read
    again only some clocks after the last write."""
    room = ((yield from sh.status.read()) >> 1) & 0xFF
    for _ in range(min(room, len(queue))):
        yield from sh.data.write(queue.pop(0))
    for _ in range(4):
        yield


def test_a_message_sent_is_captured_and_decoded():
    """The firmware sends the GoodCRC packet through the shift register; its
    output, looped to the comparator, is captured and decodes back to the
    message, with every edge on the half-bit grid."""
    dut = _Bench()
    sh, cap = dut.cc.shifter, dut.cc.capture
    halves = pdmodel.bmc_half_bits(pdmodel.packet_bits(GOODCRC))
    queue = pdmodel.words(halves)
    times = []
    en_seen = []

    def firmware():
        yield from sh.divider.write(HALF - 1)
        yield from _send_words(sh, queue)
        yield from sh.length.write(len(halves))
        yield from sh.start.write(1)
        while True:
            yield from _send_words(sh, queue)
            status = yield from sh.status.read()
            n = (yield from cap.status.read()) & 0xFF
            for _ in range(n):
                times.append((yield from cap.data.read()))
            if not status & 1 and not queue:
                break
        for _ in range(20):
            yield
        n = (yield from cap.status.read()) & 0xFF
        for _ in range(n):
            times.append((yield from cap.data.read()))
        status = yield from sh.status.read()
        assert not (status >> 9) & 3, "underrun or overrun"

    def watch():
        for _ in range(len(halves) * HALF + 5000):
            en_seen.append((yield dut.pads.tx_en))
            yield

    run_simulation(dut, {"sys": [firmware(), watch()]}, clocks={"sys": T_SYS})

    mask = (1 << TIME_BITS) - 1
    stamps = [t & mask for t in times]
    levels = [(t >> TIME_BITS) & 1 for t in times]
    # Unwrap the 16-bit counter.
    abs_times = [0]
    for a, b in zip(stamps, stamps[1:]):
        abs_times.append(abs_times[-1] + ((b - a) & mask))
    # Every edge is a whole number of half bits after the first.
    assert all(t % HALF == 0 for t in abs_times), abs_times[:10]
    # The levels alternate, starting high from the idle low line.
    assert levels == [(i + 1) % 2 for i in range(len(levels))]
    bits = pdmodel.decode_intervals(abs_times, 2 * HALF)
    assert pdmodel.parse(bits + [0] * 5) == (pdmodel.SOP, GOODCRC)
    # The driver was enabled for exactly the message.
    assert sum(en_seen) == len(halves) * HALF


def test_a_message_that_runs_out_of_words_stops_with_underrun():
    dut = _Bench()
    sh = dut.cc.shifter
    state = {}

    def firmware():
        yield from sh.divider.write(3)
        yield from sh.data.write(0x55555555)
        yield from sh.length.write(100)
        yield from sh.start.write(1)
        for _ in range(400):
            yield
        state["status"] = yield from sh.status.read()

    run_simulation(dut, {"sys": firmware()}, clocks={"sys": T_SYS})
    assert state["status"] & 1 == 0, "still busy"
    assert (state["status"] >> 9) & 1, "no underrun"


def test_edges_beyond_the_fifo_set_overflow_until_cleared():
    depth = 4
    dut = _Bench(capture_depth=depth)
    cap = dut.cc.capture
    state = {}

    def line():
        for _ in range(20):
            yield
        for i in range(2 * depth + 4):
            yield dut.far.eq(i % 2 == 0)
            yield dut.far_en.eq(1)
            for _ in range(10):
                yield
        yield dut.far_en.eq(0)

    def firmware():
        for _ in range(400):
            yield
        state["before"] = yield from cap.status.read()
        yield from cap.clear.write(1)
        for _ in range(4):
            yield
        state["after"] = yield from cap.status.read()

    run_simulation(dut, {"sys": [line(), firmware()]}, clocks={"sys": T_SYS})
    # The FIFO and the shown entry are full, and an edge was lost.
    assert state["before"] & 0xFF == depth + 1
    assert (state["before"] >> 8) & 1
    assert state["after"] == 0


def test_a_word_written_to_a_full_fifo_sets_overrun_until_cleared():
    depth = 4
    dut = _Bench(tx_depth=depth)
    sh = dut.cc.shifter
    state = {}

    def firmware():
        for i in range(depth + 1):
            yield from sh.data.write(i)
            for _ in range(3):
                yield
        for _ in range(3):
            yield
        state["full"] = yield from sh.status.read()
        yield from sh.clear.write(1)
        for _ in range(3):
            yield
        state["cleared"] = yield from sh.status.read()

    run_simulation(dut, {"sys": firmware()}, clocks={"sys": T_SYS})
    assert (state["full"] >> 10) & 1, "no overrun"
    assert (state["full"] >> 1) & 0xFF == 0, "the FIFO is not full"
    assert not (state["cleared"] >> 10) & 1
    assert (state["cleared"] >> 1) & 0xFF == depth, "clear did not empty the FIFO"


def test_no_word_of_a_stopped_message_is_sent_with_the_next():
    """A message that underran, and a word the firmware wrote after it: the
    word is dropped, and after clear the next message sends exactly its own
    half bits. tx is low whenever the shift register is not busy."""
    dut = _Bench()
    sh = dut.cc.shifter
    sent = []
    state = {}

    def firmware():
        yield from sh.divider.write(1)
        yield from sh.data.write(0x00000000)
        yield from sh.length.write(40)
        yield from sh.start.write(1)
        for _ in range(200):
            yield
        yield from sh.data.write(0xAAAAAAAA)      # too late: dropped
        for _ in range(4):
            yield
        state["after"] = yield from sh.status.read()
        yield from sh.clear.write(1)
        yield from sh.data.write(0xFFFFFFFF)
        yield from sh.length.write(8)
        for _ in range(4):
            yield
        state["mark"] = len(sent)
        yield from sh.start.write(1)
        for _ in range(60):
            yield

    def line():
        for _ in range(800):
            busy = yield dut.pads.tx_en
            tx = yield dut.pads.tx
            if not busy:
                assert tx == 0, "tx high while idle"
            sent.append((busy, tx))
            yield

    run_simulation(dut, {"sys": [firmware(), line()]}, clocks={"sys": T_SYS})
    assert (state["after"] >> 1) & 0xFF == 8, "the late word was queued"
    # The second message: its 8 half bits, each 2 cycles, all 1.
    second = [tx for busy, tx in sent[state["mark"]:] if busy]
    assert second == [1] * 16, second


def test_a_read_strobe_at_the_load_does_not_lose_the_entry():
    """A read of data in any cycle near the one that loads a new entry into
    it must not take that entry unread."""
    for delay in range(0, 8):
        dut = _Bench()
        cap = dut.cc.capture
        state = {}

        def bench(delay=delay):
            for _ in range(10):
                yield
            yield dut.far_en.eq(1)
            yield dut.far.eq(1)
            for _ in range(delay):
                yield
            yield cap.data.we.eq(1)
            yield
            yield cap.data.we.eq(0)
            for _ in range(10):
                yield
            state["status"] = yield from cap.status.read()

        run_simulation(dut, {"sys": bench()}, clocks={"sys": T_SYS})
        count = state["status"] & 0xFF
        # The strobe either came before the edge reached the FIFO, or took a
        # shown entry; it never empties data while one is waiting to show.
        assert count in (0, 1), (delay, count)
        if count == 0:
            assert delay >= 4, (delay, "entry lost before it was shown")


def test_clear_ends_a_message_being_sent():
    """clear in the middle of a message ends it, and the next message sends
    exactly its own half bits, none of the first's."""
    dut = _Bench()
    sh = dut.cc.shifter
    sent = []
    state = {}

    def firmware():
        yield from sh.divider.write(1)
        yield from sh.data.write(0x00000000)
        yield from sh.data.write(0x00000000)
        yield from sh.length.write(64)
        yield from sh.start.write(1)
        for _ in range(10):
            yield
        state["clear"] = len(sent)
        yield from sh.clear.write(1)
        for _ in range(4):
            yield
        state["idle"] = len(sent)
        yield from sh.data.write(0xFFFFFFFF)
        yield from sh.length.write(8)
        for _ in range(4):
            yield
        state["mark"] = len(sent)
        yield from sh.start.write(1)
        for _ in range(60):
            yield

    def line():
        for _ in range(400):
            sent.append(((yield dut.pads.tx_en), (yield dut.pads.tx)))
            yield

    run_simulation(dut, {"sys": [firmware(), line()]}, clocks={"sys": T_SYS})
    # The first message stopped at clear: the driver is off before the next.
    assert not any(busy for busy, _ in sent[state["idle"]:state["mark"]])
    second = [tx for busy, tx in sent[state["mark"]:] if busy]
    assert second == [1] * 16, second

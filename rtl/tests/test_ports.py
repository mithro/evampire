"""The power port helpers (measurements, switches, the Power over Ethernet
start-up sequencer), in Migen's simulator.

SPDX-License-Identifier: Apache-2.0
"""

import pytest
from migen import ClockDomain, Module, run_simulation

from evampire_rtl.power.ports import EVENT_LIMIT, SIGNATURES, PowerPorts, ports_record

PORTS = 3
# A slow clock for the sequencer, so that a millisecond is 10 cycles.
CLK_FREQ = 10_000
MS = CLK_FREQ // 1000


class _Bench(Module):
    def __init__(self):
        self.clock_domains.cd_sys = ClockDomain("sys")
        self.pads = ports_record(PORTS, 1)
        self.submodules.ports = PowerPorts(self.pads, CLK_FREQ)


def _sample(pads, channel, value):
    yield pads.samples.channel.eq(channel)
    yield pads.samples.data.eq(value)
    yield pads.samples.valid.eq(1)
    yield
    yield pads.samples.valid.eq(0)
    yield


def _settle(n=4):
    for _ in range(n):
        yield


def test_each_channel_keeps_its_latest_sample():
    dut = _Bench()
    m = dut.ports.measure
    seen = {}

    def bench():
        for channel, value in ((0, 0x123), (5, 0xABC), (0, 0x456), (7, 0xFFF)):
            yield from _sample(dut.pads, channel, value)
        yield from _settle()
        for k in range(2 * (PORTS + 1)):
            seen[k] = yield from m.values[k].read()
        seen["count"] = yield from m.count.read()

    run_simulation(dut, bench())
    assert seen[0] == 0x456
    assert seen[5] == 0xABC
    assert seen[7] == 0xFFF
    assert seen[1] == 0
    assert seen["count"] == 4


def test_a_fault_turns_the_switch_off_at_once_and_trips_it():
    """``on`` falls in the same clock as ``fault`` rises, through gates
    alone, and stays low after the fault ends until the firmware clears
    the trip."""
    dut = _Bench()
    sw = dut.ports.switch1
    pad = dut.pads.switches[1]
    log = {}

    def bench():
        for i in range(PORTS):
            yield from getattr(dut.ports, f"switch{i}").enable.write(1)
        yield from _settle()
        log["on"] = yield pad.on
        yield pad.fault.eq(1)
        yield  # the fault reaches the output before the next clock edge
        log["during"] = yield pad.on
        yield from _settle()
        yield pad.fault.eq(0)
        yield from _settle()
        log["after"] = yield pad.on
        log["status"] = yield from sw.status.read()
        yield from sw.clear.write(1)
        yield from _settle()
        log["cleared"] = yield pad.on
        log["others"] = []
        for i in (0, 2):
            log["others"].append((yield dut.pads.switches[i].on))

    run_simulation(dut, bench())
    assert log["on"] == 1
    assert log["during"] == 0
    assert log["after"] == 0
    # status: on, fault, by_fault, by_limit.
    assert log["status"] == 0b0100
    assert log["cleared"] == 1
    assert log["others"] == [1, 1]


def test_a_fault_while_off_does_not_trip():
    dut = _Bench()
    sw = dut.ports.switch0
    log = {}

    def bench():
        yield dut.pads.switches[0].fault.eq(1)
        yield from _settle()
        yield dut.pads.switches[0].fault.eq(0)
        yield from _settle()
        yield from sw.enable.write(1)
        yield from _settle()
        log["on"] = yield dut.pads.switches[0].on

    run_simulation(dut, bench())
    assert log["on"] == 1


def test_the_current_limit_trips_after_samples_in_a_row():
    """With a limit of 100 and three samples: two above and one at the
    limit do not trip; three above in a row do. Samples of other channels
    do not count."""
    dut = _Bench()
    sw = dut.ports.switch2
    current = 2 * 2 + 1
    log = []

    def bench():
        yield from sw.limit.write(100)
        yield from sw.limit_samples.write(3)
        yield from sw.enable.write(1)
        for channel, value in ((current, 101), (current, 200), (current, 100),
                               (current, 150), (current, 150), (4, 0), (1, 0)):
            yield from _sample(dut.pads, channel, value)
            log.append((yield dut.pads.switches[2].on))
        yield from _sample(dut.pads, current, 101)
        log.append((yield dut.pads.switches[2].on))
        yield from _settle()
        log.append((yield from sw.status.read()))

    run_simulation(dut, bench())
    assert log[:7] == [1, 1, 1, 1, 1, 1, 1]
    assert log[7] == 0
    # status: off, no fault, tripped by the limit.
    assert log[8] == 0b1000


def test_the_largest_limit_never_trips():
    dut = _Bench()
    sw = dut.ports.switch0
    log = {}

    def bench():
        yield from sw.enable.write(1)
        for _ in range(3):
            yield from _sample(dut.pads, 1, 4095)
        log["on"] = yield dut.pads.switches[0].on

    run_simulation(dut, bench())
    assert log["on"] == 1


def _pd_run(request, events, first_ms=90, mark_ms=8, event_ms=10):
    """Drive the sequencer's comparators through detection, ``events``
    class events with mark events between them, and turn-on; return what
    it showed in each step and its status."""
    dut = _Bench()
    pd = dut.ports.pd0
    pad = dut.pads.classifiers[0]
    seen = {"det": [], "sig": [], "mark": []}

    def wait(ms):
        for _ in range(ms * MS):
            yield

    def bench():
        yield from pd.request.write(request)
        # Detection: above the reset threshold, below the class threshold.
        yield pad.above_reset.eq(1)
        yield from wait(5)
        seen["det"].append((yield pad.det_en))
        for n in range(events):
            yield pad.above_class.eq(1)
            yield from wait(first_ms if n == 0 else event_ms)
            seen["sig"].append(((yield pad.cls_en), (yield pad.sig)))
            yield pad.above_class.eq(0)
            yield from wait(mark_ms)
            seen["mark"].append(((yield pad.mark_en), (yield pad.det_en)))
        yield pad.above_class.eq(1)
        yield pad.above_on.eq(1)
        yield from wait(2)
        seen["iso"] = yield pad.iso_on
        seen["cls_on"] = yield pad.cls_en
        seen["status"] = yield from pd.status.read()

    run_simulation(dut, bench())
    s = seen["status"]
    seen["events"] = s & 7
    seen["powered"] = (s >> 3) & 1
    seen["assigned"] = (s >> 4) & 0xF
    seen["first_ms"] = (s >> 8) & 0xFF
    return seen


@pytest.mark.parametrize("request_class", range(9))
@pytest.mark.parametrize("events", range(6))
def test_the_sequencer_shows_the_signatures_and_assigns_the_class(request_class, events):
    """docs/power/poe/powered-device.rst (tab-poe-request) and
    docs/power/poe/sequence.rst (tab-poe-events): the signature of the
    requested class in events 1 and 2 and from event 3 on, and the lower
    of the request and the events' limit."""
    seen = _pd_run(request_class, events)
    first, later = SIGNATURES[request_class]
    assert seen["det"] == [1]
    assert seen["sig"] == [(1, first if n < 2 else later) for n in range(events)]
    assert seen["mark"] == [(1, 0)] * events
    assert seen["iso"] == 1
    assert seen["cls_on"] == 0
    assert seen["events"] == events
    assert seen["powered"] == 1
    assert seen["assigned"] == min(request_class, EVENT_LIMIT[events])


@pytest.mark.parametrize("first_ms", (6, 30, 75, 88, 105, 300))
def test_the_first_class_event_is_timed(first_ms):
    """docs/power/poe/sequence.rst: the first class event is 6 ms to 75 ms
    long from Type 1 and Type 2 power sourcing equipment and 88 ms to
    105 ms from Types 3 and 4; the count stops at 255."""
    seen = _pd_run(4, 2, first_ms=first_ms)
    assert seen["first_ms"] == min(first_ms, 255)


@pytest.mark.parametrize("cycles, counted", ((10 * MS, True), (6 * MS - 2, True),
                                            (3 * MS + 3, True), (3 * MS - 3, False),
                                            (1, False)))
def test_a_class_event_that_ends_at_turn_on(cycles, counted):
    """docs/power/poe/powered-device.rst: Type 1 and Type 2 equipment may
    power up straight after its last class event. That event counts if it
    lasted 3 ms, half the shortest class event, so that one a little
    shorter than 6 ms still counts; a shorter one is the rise to the
    operating voltage through the class range."""
    dut = _Bench()
    pd = dut.ports.pd0
    pad = dut.pads.classifiers[0]
    log = {}

    def bench():
        yield from pd.request.write(1)
        yield pad.above_reset.eq(1)
        yield from _settle(5 * MS)
        yield pad.above_class.eq(1)
        yield from _settle(cycles)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        log["status"] = yield from pd.status.read()

    run_simulation(dut, bench())
    s = log["status"]
    assert s & 7 == (1 if counted else 0)
    assert (s >> 4) & 0xF == (1 if counted else 0)


def test_a_reset_forgets_the_events():
    dut = _Bench()
    pd = dut.ports.pd0
    pad = dut.pads.classifiers[0]
    log = {}

    def bench():
        yield pad.above_reset.eq(1)
        for _ in range(2):
            yield pad.above_class.eq(1)
            yield from _settle(4 * MS)
            yield pad.above_class.eq(0)
            yield from _settle(4 * MS)
        log["before"] = (yield from pd.status.read()) & 7
        yield pad.above_reset.eq(0)
        yield from _settle()
        yield pad.above_reset.eq(1)
        yield from _settle()
        log["after"] = (yield from pd.status.read()) & 7
        log["det"] = yield pad.det_en

    run_simulation(dut, bench())
    assert log["before"] == 2
    assert log["after"] == 0
    assert log["det"] == 1


def test_the_sample_count_wraps():
    """``measure_count`` wraps after 65 535 samples rather than stopping."""
    dut = _Bench()
    log = {}

    def bench():
        yield dut.pads.samples.valid.eq(1)
        for _ in range(65536 + 3):
            yield
        yield dut.pads.samples.valid.eq(0)
        yield from _settle()
        log["count"] = yield from dut.ports.measure.count.read()

    run_simulation(dut, bench())
    assert log["count"] == 3


def test_writing_0_to_clear_does_not_clear():
    dut = _Bench()
    sw = dut.ports.switch0
    log = {}

    def bench():
        yield from sw.enable.write(1)
        yield dut.pads.switches[0].fault.eq(1)
        yield from _settle()
        yield dut.pads.switches[0].fault.eq(0)
        yield from _settle()
        yield from sw.clear.write(0)
        yield from _settle()
        log["after 0"] = yield dut.pads.switches[0].on
        yield from sw.clear.write(1)
        yield from _settle()
        log["after 1"] = yield dut.pads.switches[0].on

    run_simulation(dut, bench())
    assert log == {"after 0": 0, "after 1": 1}


def test_the_current_limit_does_not_trip_a_switch_that_is_off():
    dut = _Bench()
    sw = dut.ports.switch0
    log = {}

    def bench():
        yield from sw.limit.write(10)
        for _ in range(3):
            yield from _sample(dut.pads, 1, 20)
        yield from sw.enable.write(1)
        yield from _settle()
        log["on"] = yield dut.pads.switches[0].on
        log["status"] = yield from sw.status.read()

    run_simulation(dut, bench())
    assert log["on"] == 1
    assert log["status"] == 0b0001


def _pd_bench():
    dut = _Bench()
    return dut, dut.ports.pd0, dut.pads.classifiers[0]


def test_the_detection_signature_is_shown_below_the_reset_threshold():
    """docs/power/poe/powered-device.rst: the detection range starts at
    2.7 V, below the highest reset threshold, 6.9 V."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield from _settle()
        log["det"] = yield pad.det_en

    run_simulation(dut, bench())
    assert log["det"] == 1


def test_a_fall_below_the_turn_off_voltage_turns_the_switch_off():
    """docs/power/poe/powered-device.rst (fig-poe-pd-states): from powered,
    a fall below the turn-off voltage returns to idle."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield pad.above_reset.eq(1)
        yield pad.above_class.eq(1)
        yield from _settle(10 * MS)
        yield pad.above_class.eq(0)
        yield from _settle(8 * MS)
        yield pad.above_class.eq(1)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        log["on"] = yield pad.iso_on
        log["before"] = yield from pd.status.read()
        # Below the turn-off voltage, still above the class range.
        yield pad.above_on.eq(0)
        yield from _settle(4)
        log["off"] = yield pad.iso_on
        log["after"] = yield from pd.status.read()

    run_simulation(dut, bench())
    assert log["on"] == 1
    # powered, one event, class 3 assigned for a request of 4, 10 ms.
    assert log["before"] == (10 << 8) | (3 << 4) | 0b1001
    assert log["off"] == 0
    # Everything forgotten, first_ms too.
    assert log["after"] == 0


def test_the_class_regulator_is_off_above_the_class_range():
    """docs/power/poe/pd-controller.rst: the class current regulator is off
    above the class range."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield pad.above_reset.eq(1)
        yield pad.above_class.eq(1)
        yield from _settle(2 * MS)
        log["in range"] = yield pad.cls_en
        yield pad.above_class_top.eq(1)
        yield from _settle(4)
        log["above"] = yield pad.cls_en

    run_simulation(dut, bench())
    assert log == {"in range": 1, "above": 0}


def test_a_glitch_into_the_class_range_is_not_an_event():
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield pad.above_reset.eq(1)
        yield pad.above_class.eq(1)
        yield from _settle(10 * MS)
        yield pad.above_class.eq(0)
        yield from _settle(4 * MS)
        for _ in range(3):
            yield pad.above_class.eq(1)
            yield
            yield pad.above_class.eq(0)
            yield from _settle(2 * MS)
        log["events"] = (yield from pd.status.read()) & 7

    run_simulation(dut, bench())
    assert log["events"] == 1


@pytest.mark.parametrize("request_value", (9, 12, 15))
def test_a_request_above_8_requests_8(request_value):
    seen = _pd_run(request_value, 5)
    assert seen["sig"] == [(1, 4), (1, 4), (1, 3), (1, 3), (1, 3)]
    assert seen["assigned"] == 8


@pytest.mark.parametrize("rise_ms", (1, 4, 8))
def test_a_slow_rise_from_the_last_mark_is_not_an_event(rise_ms):
    """After four class events, a rise through the class range to the
    turn-on voltage, however slow, adds no event: the class stays the 6 that
    four events assign, never 8."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield from pd.request.write(8)
        yield pad.above_reset.eq(1)
        for n in range(4):
            yield pad.above_class.eq(1)
            yield from _settle((90 if n == 0 else 10) * MS)
            yield pad.above_class.eq(0)
            yield from _settle(8 * MS)
        yield pad.above_class.eq(1)
        yield from _settle(rise_ms * MS)
        yield pad.above_class_top.eq(1)
        yield from _settle(MS)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        log["status"] = yield from pd.status.read()

    run_simulation(dut, bench())
    assert log["status"] & 7 == 4
    assert (log["status"] >> 4) & 0xF == 6


def test_time_above_the_class_range_is_not_a_class_event():
    """A sag below the turn-off voltage that stays above the class range
    returns to idle, and counts no class event when the voltage recovers."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield pad.above_reset.eq(1)
        for _ in range(2):
            yield pad.above_class.eq(1)
            yield from _settle(10 * MS)
            yield pad.above_class.eq(0)
            yield from _settle(8 * MS)
        yield pad.above_class.eq(1)
        yield pad.above_class_top.eq(1)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        yield pad.above_on.eq(0)
        yield from _settle(20 * MS)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        log["status"] = yield from pd.status.read()
        log["iso"] = yield pad.iso_on

    run_simulation(dut, bench())
    assert log["iso"] == 1
    # powered, no events, class 0, first_ms 0.
    assert log["status"] == 0b1000


def test_disabling_the_switch_forgets_the_count_above_the_limit():
    dut = _Bench()
    sw = dut.ports.switch0
    log = {}

    def bench():
        yield from sw.limit.write(100)
        yield from sw.limit_samples.write(3)
        yield from sw.enable.write(1)
        for _ in range(2):
            yield from _sample(dut.pads, 1, 200)
        yield from sw.enable.write(0)
        yield from _settle()
        yield from sw.enable.write(1)
        yield from _sample(dut.pads, 1, 200)
        yield from _settle()
        log["on"] = yield dut.pads.switches[0].on

    run_simulation(dut, bench())
    assert log["on"] == 1


@pytest.mark.parametrize("event, spike_ms, length_ms", ((0, 40, 90), (1, 10, 12)))
def test_a_spike_above_the_class_range_does_not_split_an_event(event, spike_ms, length_ms):
    """A one-clock spike above the top of the class range, in the first
    class event or near the end of the second, neither splits the event
    nor loses it: two events assign class 4 for a request of 8, and the
    first event's length is read whole."""
    dut, pd, pad = _pd_bench()
    log = {}

    def bench():
        yield from pd.request.write(8)
        yield pad.above_reset.eq(1)
        for n in range(2):
            ms = 90 if n == 0 else 12
            yield pad.above_class.eq(1)
            if n == event:
                yield from _settle(spike_ms * MS)
                yield pad.above_class_top.eq(1)
                yield
                yield pad.above_class_top.eq(0)
                yield from _settle((ms - spike_ms) * MS)
            else:
                yield from _settle(ms * MS)
            yield pad.above_class.eq(0)
            yield from _settle(8 * MS)
        yield pad.above_class.eq(1)
        yield pad.above_on.eq(1)
        yield from _settle(2 * MS)
        log["status"] = yield from pd.status.read()

    run_simulation(dut, bench())
    s = log["status"]
    assert s & 7 == 2
    assert (s >> 4) & 0xF == 4
    assert (s >> 8) & 0xFF in (89, 90)

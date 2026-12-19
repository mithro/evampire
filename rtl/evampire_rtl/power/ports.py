"""Power port helpers: the registers of the measurements, the switches with
their fast trip, and the Power over Ethernet start-up sequencer
(docs/architecture/index.rst, "Power negotiation interface";
docs/power/poe/startup.rst; docs/power/poe/monitoring.rst).

The measurements come from an analogue-to-digital converter that is not
designed yet, as a stream of samples, each with its channel number. The
switches and the comparators of the sequencer are analogue too: these
modules hold only their logic. Everything runs in the processor's clock,
``sys``; the comparators' outputs come in through two flip-flops.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSRField, CSRStatus, CSRStorage
from migen import If, Mux, Record, Signal
from migen.genlib.cdc import MultiReg

# The width of a measurement, in bits.
SAMPLE_BITS = 12
# The highest class a powered device can request (docs/power/poe/types-classes.rst).
MAX_CLASS = 8
# The most class events a power sourcing equipment issues (Type 4).
MAX_EVENTS = 5

# The class signatures shown for each requested class: in class events 1
# and 2, and from event 3 on (docs/power/poe/powered-device.rst,
# tab-poe-request). Class 0 shows signature 0 in every event.
SIGNATURES = [(0, 0), (1, 1), (2, 2), (3, 3), (4, 4), (4, 0), (4, 1), (4, 2), (4, 3)]
# The highest class that each number of class events can assign
# (docs/power/poe/sequence.rst, tab-poe-events); no class event gives
# class 0.
EVENT_LIMIT = [0, 3, 4, 4, 6, 8]
# The shortest time above the class threshold, in milliseconds, that
# counts as a class event: half the shortest class event, 6 ms
# (docs/power/poe/sequence.rst), so that an event of 6 ms counts with
# margin, while a glitch, or the rise through the class range to the
# operating voltage, does not.
MIN_EVENT_MS = 3


def sample_layout(channels):
    """The stream of measurements from the converter: a sample of
    ``SAMPLE_BITS`` for ``channel``, taken while ``valid``."""
    return [("valid", 1), ("channel", max(1, (channels - 1).bit_length())),
            ("data", SAMPLE_BITS)]


class Measurements(LiteXModule):
    """The latest sample of each of ``channels`` channels, from the stream
    ``samples`` (``sample_layout``), in registers ``value0`` onwards, and a
    count of the samples taken, which wraps, so that the firmware can tell a
    new sample from an old one. A sample for a channel number past the last
    is ignored."""

    def __init__(self, samples, channels):
        self.count = CSRStatus(16, description="Samples taken; wraps.")
        self.values = []
        for k in range(channels):
            value = CSRStatus(SAMPLE_BITS, name=f"value{k}",
                              description=f"The latest sample of channel {k}.")
            setattr(self, f"value{k}", value)
            self.values.append(value)
            self.sync += If(samples.valid & (samples.channel == k),
                            value.status.eq(samples.data))
        self.sync += If(samples.valid & (samples.channel < channels),
                        self.count.status.eq(self.count.status + 1))


class PowerSwitch(LiteXModule):
    """The logic of one port's power switch.

    ``on`` drives the switch. It is high while the firmware has set
    ``enable``, the switch has not tripped, and ``fault`` is low:
    ``fault`` is the fast fault comparator's output, which turns the switch
    off through gates alone, with no clock, and then trips it. The switch
    also trips when ``limit_samples`` current samples in a row are above
    ``limit``. Neither trips the switch while ``enable`` is low. Once
    tripped it stays off until the firmware writes ``clear``; ``status``
    says which trip it was. A fault shorter than a clock cycle turns the
    switch off while it lasts, but may not trip it.

    ``current`` is the stream of samples and ``channel`` the channel of
    this port's current.
    """

    def __init__(self, fault, current, channel):
        self.on = Signal()
        self.enable = CSRStorage(1, description="Turn the switch on.")
        self.limit = CSRStorage(SAMPLE_BITS, reset=2**SAMPLE_BITS - 1,
                                description="The current limit, in samples of the current "
                                "channel; the largest value never trips.")
        self.limit_samples = CSRStorage(8, reset=1, description="Current samples in a row "
                                        "above the limit that trip the switch; 0 counts as 1.")
        self.clear = CSRStorage(1, description="Write 1 to clear a trip.")
        self.status = CSRStatus(fields=[
            CSRField("on", size=1, description="The switch is on."),
            CSRField("fault", size=1, description="The fault comparator's output now."),
            CSRField("by_fault", size=1, description="Tripped by the fault comparator."),
            CSRField("by_limit", size=1, description="Tripped by the current limit."),
        ])

        fault_now = Signal()
        self.specials += MultiReg(fault, fault_now)
        by_fault = Signal()
        by_limit = Signal()
        tripped = Signal()
        over = Signal(8)  # current samples in a row above the limit
        sample = Signal()
        above = Signal()
        clear = Signal()
        self.comb += [
            tripped.eq(by_fault | by_limit),
            self.on.eq(self.enable.storage & ~tripped & ~fault),
            sample.eq(current.valid & (current.channel == channel)),
            above.eq(current.data > self.limit.storage),
            clear.eq(self.clear.re & self.clear.storage[0]),
            self.status.fields.on.eq(self.on),
            self.status.fields.fault.eq(fault_now),
            self.status.fields.by_fault.eq(by_fault),
            self.status.fields.by_limit.eq(by_limit),
        ]
        self.sync += [
            If(clear,
                by_fault.eq(0), by_limit.eq(0), over.eq(0),
            ).Else(
                If(fault_now & self.enable.storage, by_fault.eq(1)),
                # The count stops mattering once the switch trips, at 255
                # at the latest, so it needs no limit of its own.
                If(~self.enable.storage,
                    over.eq(0),
                ).Elif(sample,
                    If(above,
                        over.eq(over + 1),
                        If(over + 1 >= self.limit_samples.storage, by_limit.eq(1)),
                    ).Else(
                        over.eq(0),
                    ),
                ),
            ),
        ]


def classifier_layout():
    """The comparators and outputs of a powered-device port.

    Inputs, from comparators on the port's input voltage: ``above_reset``
    (above the reset threshold, 2.81 V to 6.9 V), ``above_class`` (above the
    class event threshold, 10.1 V to 14.5 V), ``above_class_top`` (above
    the top of the class range, 20.5 V) and ``above_on`` (high above the
    turn-on voltage, low again below the turn-off voltage: one comparator
    with hysteresis). Outputs: ``det_en`` (the detection signature),
    ``cls_en`` and ``sig`` (the class current regulator and the class
    signature, 0 to 4, it draws), ``mark_en`` (the mark load) and ``iso_on``
    (the isolation switch)."""
    return [("above_reset", 1), ("above_class", 1), ("above_class_top", 1), ("above_on", 1),
            ("det_en", 1), ("cls_en", 1), ("sig", 3), ("mark_en", 1), ("iso_on", 1)]


class PdClassifier(LiteXModule):
    """The start-up sequencer of a powered-device port: it answers
    detection and classification without the processor, and keeps what it
    learnt for the firmware (docs/power/poe/startup.rst).

    It shows the detection signature until the first class event. In each
    class event it shows the signature for the class in ``request`` and the
    event's number (``SIGNATURES``), with the class current regulator off
    above the class range. Time above the range neither ends a class event
    nor counts towards its length, so that a spike above the range does
    not split one. An event counts when it ends, if it lasted
    ``MIN_EVENT_MS``: always when the voltage falls back to the mark range,
    but when it rises out of the class range, towards the turn-on voltage,
    only if it is the first. Only equipment that issues a single class
    event powers up straight from it; after more, the last mark event comes
    first, so a rise from it is not taken for an event. The sequencer shows
    the mark load between events. At the turn-on voltage it
    turns the isolation switch on and holds the count. Below the turn-off
    voltage, or below the reset threshold, it turns the switch off and
    forgets everything, as in idle. ``status`` gives the
    number of class events, the class they assign (the lower of the
    request and ``EVENT_LIMIT``), and the length of the first class event in
    milliseconds, from which the firmware can tell the type of the power
    sourcing equipment (docs/power/poe/sequence.rst).

    ``clk_freq`` is the frequency of ``sys``, for the millisecond count.
    """

    def __init__(self, pads, clk_freq, request=4):
        self.request = CSRStorage(4, reset=request, description="The class to request, 0 to 8.")
        self.status = CSRStatus(fields=[
            CSRField("events", size=3, description="Class events counted."),
            CSRField("powered", size=1, description="The isolation switch is on."),
            CSRField("assigned", size=4, description="The class that the events assign."),
            CSRField("first_ms", size=8, description="The length of the first class event, "
                     "in milliseconds; 255 or more reads 255."),
        ])

        above_reset = Signal()
        above_class = Signal()
        above_top = Signal()
        above_on = Signal()
        self.specials += [
            MultiReg(pads.above_reset, above_reset),
            MultiReg(pads.above_class, above_class),
            MultiReg(pads.above_class_top, above_top),
            MultiReg(pads.above_on, above_on),
        ]

        events = Signal(max=MAX_EVENTS + 1)
        powered = Signal()
        was_class = Signal()
        first_ms = Signal(8)
        event_ms = Signal(8)  # the length of the class event so far
        ms_cycles = max(1, round(clk_freq / 1000))
        prescale = Signal(max=ms_cycles)
        in_class = Signal()
        counted = Signal()
        idle = Signal()
        self.comb += [
            in_class.eq(above_class & ~powered),
            # A class event ends back in the mark range, or, if it is the
            # first, above the class range on the way to the turn-on
            # voltage.
            counted.eq(was_class & ~in_class & (event_ms >= MIN_EVENT_MS)
                       & (~above_class | (events == 0))),
            # Below the reset threshold, or below the turn-off voltage once
            # on.
            idle.eq(~above_reset | (powered & ~above_on)),
        ]

        self.sync += [
            was_class.eq(in_class),
            If(idle,
                events.eq(0), powered.eq(0), first_ms.eq(0), event_ms.eq(0),
                prescale.eq(0), was_class.eq(0),
            ).Else(
                If(above_on, powered.eq(1)),
                If(counted & (events != MAX_EVENTS),
                    events.eq(events + 1),
                    If(events == 0, first_ms.eq(event_ms)),
                ),
                If(~in_class,
                    event_ms.eq(0), prescale.eq(0),
                ).Elif(above_top,
                    # Above the class range: the count waits.
                ).Elif(prescale == ms_cycles - 1,
                    prescale.eq(0),
                    If(event_ms != 255, event_ms.eq(event_ms + 1)),
                ).Else(
                    prescale.eq(prescale + 1),
                ),
            ),
        ]

        request_now = Signal(4)
        self.comb += request_now.eq(Mux(self.request.storage > MAX_CLASS, MAX_CLASS,
                                        self.request.storage))
        # SIGNATURES and EVENT_LIMIT, as comparisons rather than tables, so
        # that synthesis builds them from logic, not read-only memories.
        first = Signal(3)
        later = Signal(3)
        limit = Signal(4)
        assigned = Signal(4)
        self.comb += [
            first.eq(Mux(request_now >= 4, 4, request_now)),
            later.eq(Mux(request_now >= 5, request_now - 5, first)),
            limit.eq(Mux(events >= 5, 8, Mux(events == 4, 6, Mux(events >= 2, 4,
                     Mux(events == 1, 3, 0))))),
            assigned.eq(Mux(request_now < limit, request_now, limit)),
            pads.det_en.eq(~above_class & (events == 0) & ~powered),
            pads.cls_en.eq(in_class & ~above_top),
            pads.sig.eq(Mux(events < 2, first, later)),
            pads.mark_en.eq(above_reset & ~above_class & (events != 0) & ~powered),
            pads.iso_on.eq(powered),
            self.status.fields.events.eq(events),
            self.status.fields.powered.eq(powered),
            self.status.fields.assigned.eq(assigned),
            self.status.fields.first_ms.eq(first_ms),
        ]


class PowerPorts(LiteXModule):
    """The power helpers of the chip: ``Measurements`` of the voltage and
    current of each power port and of the power bus, a ``PowerSwitch`` for
    each port, and a ``PdClassifier`` for each powered-device port.

    ``pads`` has ``samples`` (``sample_layout``), ``switches`` (a list with
    each port's ``on`` and ``fault``) and ``classifiers`` (a list of
    ``classifier_layout`` records). Channel ``2 * i`` is the voltage of port
    ``i`` and ``2 * i + 1`` its current; the last two are the bus.
    """

    def __init__(self, pads, clk_freq):
        ports = len(pads.switches)
        channels = 2 * (ports + 1)
        self.measure = Measurements(pads.samples, channels)
        for i, sw in enumerate(pads.switches):
            switch = PowerSwitch(sw.fault, pads.samples, 2 * i + 1)
            setattr(self, f"switch{i}", switch)
            self.comb += sw.on.eq(switch.on)
        for i, cls in enumerate(pads.classifiers):
            setattr(self, f"pd{i}", PdClassifier(cls, clk_freq))


def ports_record(ports, classifiers):
    """Signals in the shape ``PowerPorts`` takes, for a simulation."""
    class _Pads:
        pass
    pads = _Pads()
    pads.samples = Record(sample_layout(2 * (ports + 1)))
    pads.switches = [Record([("on", 1), ("fault", 1)]) for _ in range(ports)]
    pads.classifiers = [Record(classifier_layout()) for _ in range(classifiers)]
    return pads

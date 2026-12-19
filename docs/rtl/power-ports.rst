Power port helpers
==================

The power ports have three helpers in the processor's clock. Registers
hold the latest measurement of each channel; each port's power switch
trips by itself on a fault or an overcurrent; and each Ethernet port that
can be a :term:`powered device` has a start-up sequencer. They hold only the logic of the
:ref:`power negotiation interface <arch-power-negotiation>`: the
converter that measures, the comparators and the switches are analogue
circuits outside them. The code is ``rtl/evampire_rtl/power/ports.py``,
and its registers are named ``power_``.

Measurements
------------

The voltage and current of each power port and of the power bus come from
an analogue-to-digital converter (:term:`ADC`) whose design is still open
(:doc:`/power/poe/monitoring`). It delivers a stream of samples, each of
12 bits with its channel number, while ``valid`` is high. Channel 2\ *i* is
the voltage of port *i* and channel 2\ *i* + 1 its current; the last two are
the bus. With three power ports, Ethernet A and B and the USB Type-C port,
there are eight channels. ``Measurements`` keeps the latest sample of each
channel in ``measure_value0`` to ``measure_value7``, and counts every sample
in ``measure_count``, which wraps, so that the firmware can tell a new
sample from one it has read already (:numref:`fig-rtl-power-ports`).

.. graphviz:: power-ports.dot
   :name: fig-rtl-power-ports
   :caption: The measurements and the logic of one power switch, between
             the analogue circuits and the processor.
   :alt: Block diagram. The analogue-to-digital converter sends samples to
         the measurement registers, which the processor reads, and the
         current samples to a current limit, which trips a latch after N
         samples in a row above the limit that the processor sets. The fast
         fault comparator sets the same latch through two flip-flops, and
         also reaches the switch's gate directly, with no clock. The gate
         turns the power switch on when the processor enables it, the latch
         has not tripped and there is no fault. The processor clears the
         latch.
   :align: center

Power switches
--------------

Each port's ``on`` output drives its power switch. It is high while the
firmware has set ``enable``, the switch has not tripped, and the fast fault
comparator's output, ``fault``, is low. ``fault`` reaches ``on`` through
gates alone, so the switch turns off within a few gate delays of the
comparator, whatever the processor's clock; the response the switch needs
is on :doc:`/power/poe/monitoring`. The same signal, after two flip-flops,
trips the switch, which then stays off after the fault has gone until the
firmware writes ``clear`` (:numref:`fig-rtl-power-trip`). A fault while
the switch is off does not trip it. A fault shorter than a clock cycle
turns the switch off while it lasts, but the flip-flops may miss it, so it
may leave no trip and no record.

.. wavedrom::
   :caption: A fault turns the switch off at once and trips it; the switch
             stays off until the firmware clears the trip, schematic.
   :name: fig-rtl-power-trip
   :alt: Timing diagram. enable is high throughout. on is high until fault
         rises, and falls with it, before the next clock edge. Three clocks
         later by_fault rises. fault falls again, but on stays low until a
         write of clear, after which by_fault falls and on rises.

   {"signal": [
     {"name": "clk", "wave": "p.............."},
     {"name": "enable", "wave": "1.............."},
     {"name": "fault", "wave": "0.1...0........"},
     {"name": "by_fault", "wave": "0....1.....0..."},
     {"name": "clear", "wave": "0.........10..."},
     {"name": "on", "wave": "1.0........1..."}
   ],
   "config": {"hscale": 1}}

The switch also trips when ``limit_samples`` current samples in a row are
above ``limit``, which the firmware sets for the port's class or contract;
a sample at or below the limit starts the count again, and the count
runs only while the switch is enabled. The largest limit,
4095, never trips, and is the value after reset. ``status`` says whether
the fault or the limit tripped the switch. The time to trip on an
overcurrent follows from the sample rate of the current channel:

.. math::

   t_\text{trip} = \frac{N}{f_\text{ch}}

.. list-table::
   :header-rows: 1
   :widths: 22 58 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`t_\text{trip}`
     - Time from the first sample above the limit to the trip
     - s
   * - :math:`N`
     - Value of ``limit_samples``
     - (none)
   * - :math:`f_\text{ch}`
     - Samples per second of the port's current channel
     - Hz

For :math:`N` = 50 and a current sampled at 1 kHz:

.. math::

   t_\text{trip} = \frac{50}{1000\ \text{Hz}} = 50\ \text{ms}

That is inside the 75 ms that a switch rated as on
:doc:`/power/poe/monitoring` may stay in current limit. The sample rate is
open with the converter.

Start-up sequencer
------------------

``PdClassifier`` is the state logic of a powered-device controller
(:doc:`/power/poe/pd-controller`): it answers detection and classification
before the processor runs (:doc:`/power/poe/startup`). Four comparators
on the port's input voltage drive it: ``above_reset`` (2.81 V to 6.9 V),
``above_class`` (10.1 V to 14.5 V), ``above_class_top`` (the top of the
class range, 20.5 V) and ``above_on``. The last rises at the turn-on
voltage and, through its hysteresis, falls at the turn-off voltage. Each crosses
into the processor's clock through two flip-flops. It drives
``det_en``, the detection signature; ``cls_en`` and ``sig``, the class
current regulator and the class signature, 0 to 4; ``mark_en``, the mark
load; and ``iso_on``, the isolation switch (:numref:`fig-rtl-pd-sequence`).

.. wavedrom::
   :caption: The sequencer through detection, two class events, turn-on
             and a fall below the turn-off voltage, for a requested class
             of 6, schematic.
   :name: fig-rtl-pd-sequence
   :alt: Timing diagram. The input goes through detection, class event 1,
         mark, class event 2, mark, turn-on, and a fall below the turn-off
         voltage into the class range. det_en is high in detection only.
         cls_en is high in each class event, with sig 4 in both. mark_en is
         high in each mark. The event count goes 0, 1, 2 at the end of each
         class event. iso_on rises at turn-on. Below the turn-off voltage
         iso_on falls, the count returns to 0, and cls_en rises again with
         sig 4.

   {"signal": [
     {"name": "input", "wave": "=.=..=.=.=.=..=.", "data": ["detection", "class 1", "mark", "class 2", "mark", "on", "off"]},
     {"name": "det_en", "wave": "1.0............."},
     {"name": "cls_en", "wave": "0.1..0.1.0....1."},
     {"name": "sig", "wave": "x.=..x.=.x....=.", "data": ["4", "4", "4"]},
     {"name": "mark_en", "wave": "0....1.0.1.0...."},
     {"name": "events", "wave": "=....=...=....=.", "data": ["0", "1", "2", "0"]},
     {"name": "iso_on", "wave": "0..........1..0."}
   ],
   "config": {"hscale": 1}}

It shows the detection signature from 0 V until the first class event,
since the detection range starts at 2.7 V, below the highest reset
threshold. In each class event it shows the signature for the class in
``request`` and the event's number, from :numref:`tab-poe-request`, with
the class current regulator off above the class range. Between events it
shows the mark load. At the turn-on voltage it turns the isolation switch
on and keeps the count. Below the turn-off voltage, or below the reset
threshold, it turns the switch off and forgets the count, as in idle
(:doc:`/power/poe/powered-device`).

A class event lasts from the rise above the class threshold to the fall
back below it, or to the turn-on voltage. Time above the class range
neither ends it nor counts towards its length, so a spike above the range
does not split it. It counts when it ends if it lasted 3 ms, half the
shortest class event of 6 ms (:doc:`/power/poe/sequence`), so that an
event of 6 ms counts with margin for the comparators and the clock, while
a glitch does not.

An event that ends back in the mark range always counts. One that ends by
rising out of the class range, towards the turn-on voltage, counts only if
it is the first. Equipment that issues one class event may power up
straight after it (:doc:`/power/poe/powered-device`); with two or more,
the last class event is followed by a mark event (:numref:`fig-poe-states`,
:numref:`tab-poe-step-times`).
So however slowly the voltage rises from the last mark event to the
turn-on voltage, it adds no event and cannot raise the assigned class. At
worst, a slow rise with no classification at all counts as one event,
which assigns at most class 3, 13 W, the same power as class 0
at the powered device (:numref:`tab-poe-classes`).

``status`` gives the firmware what the sequencer learnt. ``assigned`` is
the lower of the request and the highest class that the number of events
can assign (:numref:`tab-poe-events`); no class event gives class 0.
``first_ms`` is the length of the first class event in milliseconds, from
which the firmware tells Type 3 and Type 4 equipment, whose first event is
longer than 75.5 ms to 87.5 ms (:doc:`/power/poe/powered-device`). The
millisecond comes from the processor's clock:

.. math::

   N_\text{ms} = \operatorname{round}\left(\frac{f_\text{sys}}{1000\ \text{Hz}}\right)

.. list-table::
   :header-rows: 1
   :widths: 22 58 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`N_\text{ms}`
     - Cycles of the processor's clock in one millisecond
     - (none)
   * - :math:`f_\text{sys}`
     - Processor's clock
     - Hz

For :math:`f_\text{sys}` = 50 MHz, :math:`N_\text{ms}` = 50 000.

Registers
---------

:numref:`tab-rtl-power-registers` lists the registers. Their full names
begin with ``power_``; *i* is the port, 0 to 2, and *j* the powered-device
port, 0 for Ethernet A and 1 for B.

.. list-table:: Registers of the power port helpers
   :name: tab-rtl-power-registers
   :header-rows: 1
   :widths: 32 68

   * - Register
     - Meaning
   * - ``measure_count``
     - Samples taken; wraps after 65 535.
   * - ``measure_value0`` to ``measure_value7``
     - The latest sample of each channel.
   * - ``switch``\ *i*\ ``_enable``
     - 1 turns the switch on.
   * - ``switch``\ *i*\ ``_limit``
     - The current limit, in units of the current channel; 4095 after
       reset, which never trips.
   * - ``switch``\ *i*\ ``_limit_samples``
     - Samples in a row above the limit that trip the switch; 0 counts as
       1; 1 after reset.
   * - ``switch``\ *i*\ ``_clear``
     - Writing 1 clears a trip.
   * - ``switch``\ *i*\ ``_status``
     - ``on`` (bit 0); ``fault`` (bit 1), the comparator now; ``by_fault``
       (bit 2) and ``by_limit`` (bit 3), what tripped it.
   * - ``pd``\ *j*\ ``_request``
     - The class to request, 0 to 8; a larger value requests 8.
   * - ``pd``\ *j*\ ``_status``
     - ``events`` (bits 2 to 0); ``powered`` (bit 3); ``assigned`` (bits 7
       to 4); ``first_ms`` (bits 15 to 8), up to 255.

Tests
-----

:numref:`tab-rtl-power-tests` lists the tests, in
``rtl/tests/test_ports.py``, which run in Migen's simulator. The sequencer
tests use a 10 kHz clock, so that a millisecond is ten cycles.

.. list-table:: Tests of the power port helpers
   :name: tab-rtl-power-tests
   :header-rows: 1
   :widths: 35 65

   * - Test
     - What it checks
   * - The latest sample
     - Each channel keeps its latest sample, and the count counts them.
   * - A fault
     - ``on`` falls in the same clock as ``fault`` rises, stays low after
       the fault ends, and rises again after ``clear``; the other ports'
       switches are not touched.
   * - A fault while off
     - A fault while the switch is off does not trip it.
   * - The current limit
     - With a limit of 100 and three samples, two samples above and one at
       the limit do not trip, three in a row do, and samples of other
       channels do not count.
   * - The largest limit
     - A limit of 4095 never trips.
   * - Signatures and the class
     - For each requested class, 0 to 8, and each number of class events,
       0 to 5: the signatures of :numref:`tab-poe-request`, the mark load
       between events, the count, and the class of
       :numref:`tab-poe-events`; 54 cases.
   * - The first event's length
     - 6, 30, 75, 88, 105 and 300 ms read as themselves, up to 255.
   * - An event ending at turn-on
     - An event of 10 ms, 5.8 ms or 3.3 ms that ends at the turn-on
       voltage counts; one of 2.7 ms or one clock does not.
   * - A glitch
     - Rises of one clock into the class range during a mark event are not
       counted.
   * - A request above 8
     - Requests of 9, 12 and 15 show the signatures of class 8 and are
       assigned class 8.
   * - Detection below the reset threshold
     - The detection signature is shown at 0 V.
   * - The class range's top
     - The class current regulator turns off above the class range.
   * - Turn-off
     - A fall below the turn-off voltage turns the isolation switch off
       and forgets the count and ``first_ms``.
   * - A slow rise to turn-on
     - After four class events, a rise of 1, 4 or 8 ms through the class
       range to the turn-on voltage adds no event, and class 6 stays
       assigned for a request of 8.
   * - A spike above the class range
     - A spike of one clock above the class range, 40 ms into a first
       class event of 90 ms or 10 ms into a second of 12 ms, neither
       splits nor loses the event: two events, class 4, and the first
       event's whole length.
   * - A sag above the class range
     - A fall below the turn-off voltage that stays above the class range
       counts no class event when the voltage recovers.
   * - The limit count while off
     - Disabling the switch forgets the count of samples above the
       limit.
   * - A reset
     - A fall below the reset threshold forgets the events and shows the
       detection signature again.
   * - The sample count
     - ``measure_count`` wraps after 65 535.
   * - Clear and the limit while off
     - Writing 0 to ``clear`` clears nothing; current samples above the
       limit do not trip a switch that is off.

Cost on gf180mcu
----------------

The helpers hold no memory. They add 331 flip-flops and about 0.043 mm²
of logic to each core (:doc:`resources`). The sequencer's signatures and
class limits are comparisons, not tables, so that synthesis builds them
from logic rather than read-only memories.

Alternatives
------------

* **Trip in firmware only.** The processor would read the fault comparator
  and turn the switch off. Its response then depends on the core, its clock
  and its interrupt latency, all still open, while the reference switch
  turns off within 0.9 µs (:doc:`/power/poe/monitoring`); the gate path
  does not depend on any of them.
* **A sequencer in firmware.** The processor is not running during
  detection and classification on a board powered only from Ethernet
  (:doc:`/power/poe/startup`), so the sequencer is logic.
* **An external powered-device controller**, such as the TPS2372, which
  holds the comparators, the regulator and the state logic
  (:doc:`/power/poe/pd-controller`). It serves the powered-device role
  only, so a port that can also be power sourcing equipment needs a second
  controller (:doc:`/power/poe/dual-role`), and its state logic is not
  open to the firmware.
* **A current limit on an energy template** rather than samples in a row,
  following the curve on :doc:`/power/poe/monitoring`. It needs the sample
  rate of the converter, which is open; samples in a row is the simplest
  rule that the firmware can set to sit inside the template.

Open questions
--------------

* The converter: built-in or external, its resolution, its sample rate and
  its interface. The stream of 12-bit samples with a channel number stands
  in for it.
* The clock and supply of the sequencer before the processor runs; here it
  runs in the processor's clock (:doc:`/power/poe/startup`).
* The class requested after reset, 4 here, until the software can
  negotiate (:doc:`/power/poe/startup`).
* Whether to build Autoclass, which drops to class signature 0 during the
  first class event (:doc:`/power/poe/powered-device`).
* How fast the input falls through the class range after the power is
  removed. A fall that takes 3 ms or more counts as a class event, which
  stays counted until the voltage falls below the reset threshold; until
  then the sequencer shows the mark load, not the detection signature, so
  a detection that stays above the reset threshold fails.
* Whether the comparators need a digital filter as well as their
  hysteresis. A dip out of the class range during a class event splits it
  in two: the count rises by one, and ``first_ms`` holds the length of the
  first part only, so that the firmware can take Type 3 or Type 4
  equipment for Type 1 or Type 2.

.. _hv-test-method:

Measurement method
==================

Six procedures measure the test die: a breakdown sweep on every
structure, capacitance against voltage on the large wells, three
procedures on the structures that have a second pad, and a last sweep of
the oxide under each separate plate. Their results select
one of the assumptions about the process, and are then compared with the
simulated values (:ref:`hv-test-predictions`). The structures and their pad
positions are listed on :ref:`hv-test-structures`.

Equipment and conditions
------------------------

The procedures need a probe station or wire-bonded dies, and the
instruments in :numref:`tab-hvt-equipment`. Every measurement is made in
the dark, because light generates carriers in a depletion region and adds
a current that hides leakage. The die sits in a shielded enclosure at
25 °C unless a procedure says otherwise.

All eight substrate pads are one net. Two of them are probed where the
station has the needles, and the resistance between the two is measured
before anything else. The pads
are joined by Metal1 buses 6 µm wide: one up each of the six columns,
4.2 mm long, one along the south edge and one under each band of large
wells. At the published 90 mΩ per square [HV-GF180-EP-5-1]_ the network
gives 14 Ω between the two ends of the south row, and 49 Ω from SUB1 to
SUB8 at the far corner (:download:`calc.py <calc.py>`, section 6). Two
probes in good contact therefore read a few tens of ohms.
The back of the die also connects to the substrate, so the chuck is a
second path to it. In P1, P3, P4 and P5 the chuck is therefore joined to
the same channel as the substrate pads, so that this channel measures all
the current that leaves by the substrate.

One substrate needle with the chuck is an acceptable return. The buses
carry at most the current limit of 10 µA, which drops 0.5 mV across their
49 Ω, so one seated needle holds the whole substrate net at 0 V. The
chuck is not relied on: the back of the die is bare P-type silicon, and
its contact to the chuck may be resistive or rectifying. Two conditions
are checked on each die, since one needle gives no resistance between
pads.

#. The needle is seated. Before anything else on the die, with the chuck
   disconnected, the well needle is on NT1 and forces 10 µA out of the
   well, which forward-biases its junction. The current returns only
   through the substrate needle. The well voltage is recorded: about
   −0.6 V with a good contact, and each further 0.1 V is 10 kΩ in the
   contact. Beyond −0.8 V the needle is reseated. The voltage limit of
   the channel is 2 V, so a needle that is not seated puts no more than
   −2 V on the pad. OPEN has no junction and cannot serve.
#. The chuck adds no current of its own. With the well needle on OPEN and
   the chuck joined, the substrate channel reads less than 1 pA at every
   10 V up to 150 V, as it does with the chuck disconnected
   (:numref:`tab-hvt-instrument`). The chuck stays at 0 V throughout, so
   this checks the offset and the pick-up that the chuck adds to the
   channel, not the chuck's insulation. With a larger reading the chuck
   is left floating.

Each procedure needs the needles and measuring channels of
:numref:`tab-hvt-channels`. Three needles, three source-measure channels
and the capacitance meter make every measurement and every check. Two
channels and an electrometer are the least that make every measurement,
and lose the checks the last column names.

.. list-table:: Needles and measuring channels of each procedure
   :name: tab-hvt-channels
   :header-rows: 1
   :widths: 10 26 30 34

   * - Procedure
     - Needles
     - Measuring channels
     - With fewer
   * - P1
     - Two: the well pad and a substrate pad. A third on a second
       substrate pad gives the contact resistance. On a gated diode a
       third joins the plate pad to the well pad
     - Two: the well, and the substrate pads with the chuck
     - One channel, with the substrate needle on its low terminal: the
       substrate current is not recorded and the current balance is not
       checked
   * - P2
     - Two: the well pad and a substrate pad
     - The capacitance meter and its bias source
     - –
   * - P3
     - Three: well, ring 1 and substrate
     - Two, and the electrometer on the ring pad
     - A third channel forcing 0 A serves as the electrometer if its
       input current is below 100 fA
   * - P4
     - Three: well, plate and substrate
     - Two: the well and the plate. The substrate needle and the chuck
       return to the common low terminal of the two, at 0 V
     - A third channel on the substrate adds the current balance to the
       second part
   * - P5
     - Three: well, ring 1 and substrate
     - Three: the well, the ring, and the substrate pads with the chuck.
       The ring channel forces 0 V and measures current; the electrometer
       is not used
     - Two, on the well and the ring, with the substrate on their common
       low terminal. The substrate current is then the well current less
       the ring current. The balance is not checked, and a leak by
       another path counts as avalanche
   * - P6
     - Three: plate, well and substrate
     - One, on the plate. The well needle, the substrate needle and the
       chuck return to its low terminal, at 0 V
     - –

A record made without the substrate channel leaves its substrate current
empty (:numref:`tab-hvt-record`). A value computed from the other two
currents is never written there, because the balance would then pass
whatever the die did.

.. list-table:: Instruments
   :name: tab-hvt-equipment
   :header-rows: 1
   :widths: 30 40 30

   * - Instrument
     - Requirement
     - Used in
   * - :term:`Source-measure unit`, three channels; two at least
       (:numref:`tab-hvt-channels`)
     - One channel to 150 V. Current resolution of 1 pA or finer for P1
       and P5, and of 1 fA or finer for the first part of P4
     - P1, P3, P4, P5, P6
   * - :term:`Electrometer`, or a third channel forcing 0 A
     - Input current below 100 fA, voltage range to 150 V, guarded input
     - P3
   * - :term:`LCR meter`
     - 100 kHz and 1 MHz, resolution of 10 fF, DC bias to 60 V from its
       own source or through a bias tee (`Capacitance against voltage
       (P2)`_)
     - P2
   * - Probe station
     - Dark and shielded, three or more needles, guarded cables, chuck
       heated to 85 °C
     - All

The instrument settings that the procedures do not state are in
:numref:`tab-hvt-instrument`. Each is a choice, set by the smallest
current or capacitance that the procedure reads.

.. list-table:: Instrument settings
   :name: tab-hvt-instrument
   :header-rows: 1
   :widths: 22 28 50

   * - Procedure
     - Setting
     - Value
   * - P1, P5, P6 and the second part of P4
     - Integration time
     - One power-line cycle, 20 ms at 50 Hz, after the 100 ms of settling
   * - P1, P5, P6 and the second part of P4
     - Current range
     - Automatic, from a lowest range of 1 nA up to the range of the
       10 µA limit, with a further 100 ms after each change of range
   * - P3
     - Electrometer
     - Ten power-line cycles per reading, on the fixed range that holds
       150 V, 3 s after each step. No wait at a step whose well current
       is 100 nA or more
   * - P4, first part
     - Well current
     - The lowest fixed range that holds the reading, with a resolution of
       1 fA or finer: 10 pA at 25 °C and 100 pA at 85 °C. The mean of
       three readings of ten power-line cycles each, 1 s per step in all.
       The offset with the needle lifted is recorded once per die and
       subtracted
   * - Chuck check on OPEN
     - Substrate current
     - Fixed range of 100 pA, the mean of five readings of ten power-line
       cycles each, 2 s after each step of 10 V
   * - P2
     - Signal and mode
     - 30 mV, parallel capacitance and dissipation factor, at the meter's
       longest integration time
   * - P2
     - Averaging
     - 16 readings on the wells 100 µm across or less and on OPEN and
       OPENb, which lowers the noise fourfold; 4 readings on the wells
       200 µm across
   * - P2
     - Open and short correction
     - Open with both needles raised 50 µm above their pads, at their
       measuring positions. Short with both needles on one substrate pad.
       Both at 100 kHz and 1 MHz, with any bias tee in place, at the
       start of a session and after any move of a needle arm or cable
   * - P2
     - Settling
     - 1 s after each bias step

.. _hvt-p1:

Breakdown sweep (P1)
--------------------

The breakdown sweep raises the well's voltage until the junction conducts
(:numref:`fig-hvt-conn-p1`), with the settings of :numref:`tab-hvt-p1`.
It applies to every structure and to OPEN. On a gated diode the plate pad
is shorted to the well pad at the probes for this procedure, so that the
plate acts as a field plate.

On a structure with a pad on ring 1, the ring floats in every breakdown
sweep, as a ring without a pad does. The first of its three sweeps is the
sweep of P3, with the ring pad on the electrometer, and the ring pad is
unprobed in the other two (`Floating-ring potential (P3)`_). A ring held
at 0 V would lower the result. NR1S2 under BL is predicted at 94.0 V
at its edge and 89.8 V at its corner section with the ring floating
(:numref:`tab-hvt-pred-b`), and at 63.9 V with the ring at 0 V
(:numref:`tab-hvt-p5`).

.. figure:: hvt-conn-p1.svg
   :name: fig-hvt-conn-p1
   :alt: Connection diagram on a cross-section of structure NT20. Channel
         A of the source-measure unit connects to the well pad, forces 0 V
         to 150 V in 0.5 V steps and measures current with a limit of
         10 µA. Channel B connects to the substrate pads, forces 0 V and
         measures current. The probe station is dark and shielded, and the
         chuck is at 0 V through channel B.

   Connections for the breakdown sweep.

.. list-table:: Settings of the breakdown sweep
   :name: tab-hvt-p1
   :header-rows: 1
   :widths: 35 65

   * - Setting
     - Value
   * - Well pad
     - 0 V to +150 V in steps of 0.5 V, with 100 ms of settling at each
       step
   * - Substrate pads and chuck
     - 0 V from channel B, which records the substrate current of both
   * - Current limit
     - 10 µA. The sweep ends when the well current reaches it
   * - Repeats
     - Three sweeps in succession on the same structure
   * - Temperature
     - 25 °C on every structure. 85 °C as well on NT20, NC0, NW0, NA0p6,
       DT20, NM1_6 and NR3_2, one structure of each of the main groups

The current limit keeps the junction from damage. At the end of the sweep
the junction dissipates at most 150 V × 10 µA = 1.5 mW, spread along an
edge of about 109 µm on a standard well
(:download:`calc.py <calc.py>`, section 4).

A polysilicon plate joined to the well stresses its oxide more than the
junction. The trench oxide under the plate sees the voltage between plate
and silicon surface, which is the full applied voltage where the surface
under the plate is not depleted. At the breakdown voltage predicted for
these plates under BL (:numref:`tab-hvt-pred-b`), that is up to about
3 MV/cm across the 0.31 µm that the extraction capacitance gives
[HV-OPENPDKS-EXTRACT]_. Every structure with a polysilicon plate, NGP4
with its two pads joined, is therefore swept after every other P1 sweep on
each die: NP1, NP2, NP4, NP4b, NP6, NPM12, NPM12b, DPM12 and NGP4. Their
sweep stops at the current limit as usual, and a failure that looks like a
hard short is recorded apart from avalanche.

The breakdown voltage is the well voltage at which the well current first
reaches 1 µA. It is interpolated between the two steps either side,
linearly in voltage against the logarithm of the current. The voltage at
100 nA is found in the same way and recorded too. A junction in
:term:`avalanche breakdown` passes both levels within a volt or two of each
other. A spacing of more than 2 V means the current rose gradually, which
is leakage and not avalanche (:numref:`fig-hvt-iv`). A sweep that is
already at 1 µA at its first step above 0 V is recorded as a short or a
leak, and one that reaches 150 V below 1 µA as no breakdown below 150 V.

.. figure:: hvt-iv.svg
   :name: fig-hvt-iv
   :alt: Schematic graph of well current on a logarithmic axis from 0.1 pA
         to 100 µA against well voltage. Dashed lines mark 100 nA, 1 µA
         and the current limit of 10 µA. An avalanche curve stays near
         1 pA and then rises almost vertically through all three lines. A
         dashed copy, the third sweep after walk-out, has its knee at a
         slightly higher voltage. A surface-leakage curve rises steadily
         from the start with no knee and crosses the lines far apart.

   Shapes of the reverse current: avalanche, the same after walk-out, and
   surface leakage.

Three sweeps detect :term:`walk-out`. Carriers from the avalanche lodge in
the oxide beside the junction, change the field there, and move the
breakdown voltage on the next sweep. The first and third values are both
recorded. A difference larger than one step of 0.5 V counts as walk-out.

Where a structure breaks down can be seen as well as measured. A junction
in avalanche emits light, and a microscope with a sensitive camera shows
it with the well held at the current limit of 10 µA. Light along the
whole edge, at the vertices or under the Metal5 lead names the weakest
place. The step uses the P1 connections. It is required on the plain
well, the square corner and the corner of 15 µm, because nothing else
separates a breakdown set at a vertex from a simulation whose ionisation
coefficients are off. It is optional elsewhere, and most useful on NH35,
whose long straight edges show whether the light leaves the vertices on a
larger well.

The photographs are taken on copies, so that no reference structure is
held in avalanche: NT20c or NT20d, NC0b or NC0c, and NC15b. They come
after the three sweeps of the copy and after the sweeps at 85 °C
(`Order of work`_). Each exposure holds the well at 10 µA for 60 s at
most, and one structure for 300 s in all. If the camera shows nothing,
the exposure is lengthened within those limits, and the current is not
raised. A structure that still shows no light is recorded as ``none
seen``, which decides nothing. A sweep passes 10 µA for a
fraction of a second, so the hold puts several hundred times more charge
through the junction than the three sweeps do. One more sweep after the
last exposure records how far the hold moved the breakdown voltage.

The light also shows whether a deep layer caps a well
(:numref:`tab-hvt-deep`). A deep N-well breaks down at its flat bottom
under every assumption, so DT20c gives the picture of that case: light
spread across the whole well. The same picture on an N-well shows a cap by
a layer under the well. Light along the edge or at the corner vertices
shows that the edge limits the structure.

The step is therefore required on two more copies: DT20c, and one ring
structure that a deep layer would cap. That is NR3_2b, or NAR3_2b when
the first pass selects An. A ring structure is used because a plate would
hide the edge under its metal. The record of the sweep after the last
exposure carries what was seen in an optional column ``light``: ``bottom``,
``edge`` or ``none seen`` (:numref:`tab-hvt-record`).

A copy that is shorted, or does not break down, on every die cannot be
photographed. The next copy of a capped ring design then takes its place.
Under B the order is NR3_2b, NAR3_2b, NAR1_2b and NR1_2b, and under An it
is NAR3_2b and NAR1_2b. The originals are not used.

The second temperature separates the mechanisms. The avalanche breakdown
voltage rises with temperature, because hotter carriers lose more energy
to the lattice between collisions [HV-SZE-NG]_. A current
from tunnelling changes little, and a leakage current along the surface
rises steeply and has no knee. A knee that moves up at 85 °C is therefore
avalanche.

The hot knee is compared with the last sweep at 25 °C made before it, not
with the first. The rise from 25 °C to 85 °C is a few per cent, and
walk-out over three sweeps can be as large, in the same direction. Against
the first sweep, walk-out alone would pass for the rise. If no sweep at
25 °C precedes the hot one, the last sweep at 25 °C made after it is
used, and the report says so.

The well current and the substrate current are equal and opposite when the
junction is the only path. Channel B returns both the substrate pads and
the chuck, so a well current that exceeds its current flows somewhere
else: through a probe, the second pad, or a leak across the surface. If
the chuck is left floating instead, the same check holds; a grounded
chuck on another channel would make the well current exceed channel B's
current on every structure.

The check is numerical. At every step where the well current is 100 nA or
more, the substrate current must equal it within 10 %. The record of
P3 is checked in the same way, since it is a breakdown sweep. In P5 the
ring current is added to the substrate current. A larger difference marks
the
sweep inconclusive (:numref:`tab-hvt-inconclusive`). The 10 % is the
same fraction as the OPEN check: a leak as large as OPEN's current, a
tenth of the reading, moves the balance by 10 %. Below 100 nA an offset
of either channel, or a leak of a few picoamperes, can be a large
fraction of the current, so the check starts at the second level that the
sweep already records. A record without the substrate current, in P1,
P3 or P5, is not checked, and the report says so.

.. _hvt-p2:

Capacitance against voltage (P2)
--------------------------------

The capacitance of a reverse-biased junction gives the doping on its
lightly doped side, here the substrate under the well. The procedure
applies to the eleven large wells and to OPEN and OPENb
(:numref:`fig-hvt-conn-p2`, :numref:`tab-hvt-large`).

.. figure:: hvt-conn-p2.svg
   :name: fig-hvt-conn-p2
   :alt: Connection diagram on a cross-section of a large well. The low
         terminal of the LCR meter connects to the well pad. The high
         terminal connects to the substrate pads and the chuck and
         carries a DC bias down to minus 60 V, which reverse-biases the
         junction. The measuring signal is 30 mV at 100 kHz and at 1 MHz.
         The chuck is never grounded. The same measurement is repeated on
         OPEN and subtracted.

   Connections for capacitance against voltage.

The meter's low terminal, which senses the current, goes to the well
pad, because that node has the least stray capacitance. The high terminal
drives the substrate pads and carries the DC bias. The back of the die is
the same node as the substrate pads, so the chuck carries the bias too.
It is joined to the substrate needle or left floating. It is never
grounded and never joined to a guard, which is at 0 V: either would short
the bias. That is the one condition that differs from the other
procedures.

The bias makes the substrate negative of the well, from 0 V upwards in
steps of 0.25 V. It stays within a limit taken from the breakdown sweeps
of the same die, which come first (`Order of work`_). The limit is 80 %
of the lowest breakdown voltage among the small wells that share the
large well's kind of edge (:numref:`tab-hvt-p2-limit`), and never more
than 60 V. A small well without breakdown counts at the voltage its sweep
reached, and a shorted one is left out. If none of them gives a value,
the large well has no limit and is not measured on that die.

As a worked example, on a die where NW0 breaks down at 18 V and every
other well of its row at 70 V or more, CVN is biased to
:math:`0.8 \times 18 = 14.4` V at most. Under assumption An the limit is
about 50 V for the wells under NAT, from the prediction for NA0p6
(:numref:`tab-hvt-pred-a`).

.. list-table:: Small wells that set the bias limit of each large well
   :name: tab-hvt-p2-limit
   :header-rows: 1
   :widths: 30 70

   * - Large wells
     - Small wells, each with its copies, on the same die
   * - CVN, CVNb, CVN2 and CVN3
     - NW0 and NT20, and NT5, because the P+ ring of these large wells is
       6 µm from the well
   * - CVNV
     - The same, and NT20V
   * - CVNA, CVNAb, CVNA2 and CVNA3
     - NA0p6, and NA0p6T10, because the P+ ring of CVNA2 is 11 µm from
       the well
   * - CVD and CVD2
     - DT20 and DT5

The bias comes from the meter's own source where that reaches the limit
of the die. The drive and the sense of the high terminal then meet at the
substrate needle, and the capacitance of the chuck to the enclosure loads
the drive alone. Above the range of that source, the external bias
fixture that the meter's maker supplies for the voltage is preferred,
because its protection is matched to the meter's inputs. Without one, a
source-measure channel supplies the bias through a bias tee built from
the parts of :numref:`tab-hvt-tee` (:numref:`fig-hvt-bias-tee`). The low
terminal stays at 0 V and returns the direct current.

.. graphviz:: hvt-bias-tee.dot
   :name: fig-hvt-bias-tee
   :caption: Bias tee between the meter's high terminal, the bias channel
             and the substrate needle.
   :alt: Connection diagram. The meter's high current lead passes through
         a 1 µF capacitor and then a 1 kΩ resistor to the substrate
         needle. The bias channel joins through 100 kΩ between that
         capacitor and that resistor. The meter's high potential lead
         joins the substrate needle directly through 10 nF, on the needle
         side of the 1 kΩ resistor, and 100 Ω follows that
         capacitor on the meter side. A diode pair to 0 V clamps the high
         potential input, and another the low terminal. The back of the
         die and the chuck hang on the substrate needle's node, with a
         capacitance to the enclosure. The junction of the large well
         lies between the substrate pads and the well pad, which goes to
         the meter's low terminal at 0 V.
   :align: center

The tee keeps the four-terminal-pair arrangement of the meter. The
protection resistor lies in the high current lead only. The high
potential lead senses the voltage on the needle side of that resistor, at
the substrate needle itself. The meter therefore divides the junction's
current by the voltage that is on the substrate, and the voltage across
the resistor is not part of the reading. A chuck that is joined is joined
at the substrate needle too. Joined on the meter side of the resistor, it
would bypass the resistor through the back of the die.

.. list-table:: Parts of the bias tee
   :name: tab-hvt-tee
   :header-rows: 1
   :widths: 30 20 50

   * - Part
     - Value
     - Reason
   * - Blocking capacitor in the high current lead
     - 1 µF film, 100 V
     - 1.6 Ω at 100 kHz. Film has no voltage coefficient and little
       leakage
   * - Series resistor in the high current lead, from that capacitor to
       the substrate needle
     - 1 kΩ
     - Limits the discharge of the 1 µF into a shorted junction to 60 mA
   * - Feed resistor, from the channel to the point between that
       capacitor and the series resistor
     - 100 kΩ
     - Loads only the meter's source, because it lies on the drive side
       of the point where the meter senses the voltage
   * - Blocking capacitor in the high potential lead, from the substrate
       needle
     - 10 nF film, 100 V
     - 159 Ω at 100 kHz, 0.2 % of an input resistance of 100 kΩ. With an
       input of 1 MΩ its time constant is 10 ms. A bias step of 0.25 V
       falls to 0.1 % of the 30 mV signal in nine time constants, 90 ms,
       inside the 1 s of settling; 1 µF there would need 9 s
   * - Clamp resistor in the high potential lead, at the meter end,
       between the 10 nF and the input
     - 100 Ω
     - Limits the discharge of the 10 nF into the clamp to 0.6 A, for
       1 µs. Fitted with the diodes only
   * - Clamp diodes: one anti-parallel pair from the high potential input
       to the outer conductor of its lead, one from the low current
       terminal to the outer conductor of its lead
     - Small-signal silicon diodes that withstand 1 A for 1 µs and 60 mA
       for 1 ms
     - Hold each input within about 1 V of 0 V while a shorted junction
       discharges the capacitors. Fitted where the meter's own ratings do
       not cover the bias
   * - Limits of the channel
     - 10 µA; the bias limit of the die
     - As in P1

The charged capacitors hold :math:`\tfrac{1}{2} C V^2` at 60 V: 1.8 mJ
in the 1 µF and 18 µJ in the 10 nF, which the current limit of the
channel does not bound. A junction that shorts takes the substrate needle
from −60 V to about 0 V at once, and both capacitors pass that step on to
the meter. The bias stays at 80 % of breakdown, so a short is not
expected; the protection is there for a structure that is already
damaged.

Through the series resistor the 1 µF drives at most 60 V / 1 kΩ = 60 mA,
for a time constant of 1 ms, and the resistor takes the energy. That
current leaves the meter's high current terminal and returns into its low
terminal. The 10 nF has no resistor on its needle side, since one there
would lie in the sensed path. It therefore puts the whole step of 60 V on
the meter's high potential input. One of three arrangements protects the
meter.

#. The meter's own ratings cover the bias. Its manual gives the maximum
   voltage at the high current and high potential terminals, which must
   exceed the bias used, and a low terminal that withstands 60 mA.
   Nothing is added.
#. A clamp is fitted on the meter side of the 10 nF: the clamp resistor
   and the two diode pairs of :numref:`tab-hvt-tee`.
#. The maker's fixture is used.

With the clamp a short drives 60 V / 100 Ω = 0.6 A through the diodes for
a time constant of 100 Ω × 10 nF = 1 µs. That is a charge of 0.6 µC, and
the input stays within about 1 V of 0 V. The charge returns through the pair
on the low terminal, which also carries the 60 mA of the 1 µF. That
terminal is held at 0 V by the meter, so its pair sees no signal.

The clamp changes the reading a little. The 100 Ω and the capacitance
behind it, that of the input and the diodes, shift the phase of the
sensed voltage by :math:`\omega R C`. With 30 pF that is 0.002 at
100 kHz and 0.019 at 1 MHz. The meter reads the dissipation factor low by
that amount, and the capacitance high by that amount times the
dissipation factor, 0.19 % at most.

Against an input resistance of 100 kΩ, the 100 Ω also lowers the sensed
voltage by 0.1 %, so the capacitance reads 0.1 % high; with 1 MΩ it is
0.01 % (:download:`calc.py <calc.py>`, section 2). Each is far inside
the 2.5 % that the layer test allows a reading. With the clamp fitted,
the limit on the dissipation factor at 1 MHz is 0.08 in place of 0.1. The
clamp sits at the meter end of the lead, so that the capacitance of the
lead lies ahead of the 100 Ω. At the 30 mV of the signal the diodes pass
nanoamperes.

The substrate node carries more than the junction. The back of the die
and the chuck have a capacitance to the grounded enclosure, some hundreds
of picofarads on a typical station. The series resistor and that
capacitance divide the meter's signal:

.. math::

   \frac{V_\text{sub}}{V_\text{h}}
     = \frac{1}{\sqrt{1 + (\omega R C_\text{s})^2}}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`V_\text{sub}`
     - Signal on the substrate needle, which the potential lead senses
     - V
   * - :math:`V_\text{h}`
     - Signal that the meter drives into the current lead, 30 mV
     - V
   * - :math:`\omega`
     - :math:`2\pi` times the measuring frequency
     - rad/s
   * - :math:`R`
     - Series resistor, 1 kΩ
     - Ω
   * - :math:`C_\text{s}`
     - Capacitance of the substrate node to the enclosure: the back of
       the die and the chuck, with the junction's few picofarads
     - F

With :math:`C_\text{s} = 300` pF, :math:`\omega R C_\text{s}` is 0.19
at 100 kHz and 1.88 at 1 MHz, so 30 mV become 29.5 mV and 14.1 mV. With
1 nF they become 25.4 mV and 4.7 mV (:download:`calc.py <calc.py>`,
section 2). The meter senses the divided signal itself, so the division
raises the noise of the reading at 1 MHz and does not move it. The
capacitance of the station's chuck to the enclosure is measured once and
recorded with the session. The reading at 1 MHz only checks the series
resistance, so a noisier one is averaged for longer.

Sensing the voltage on the meter side of the resistor was discarded. The
meter would then take the undivided signal for the one on the substrate.
It would read :math:`C / (1 + (\omega R C_\text{s})^2)` with a
dissipation factor of :math:`\omega R C_\text{s}`. With 300 pF that is
3.4 % low with 0.19 at 100 kHz, and 78 % low at 1 MHz. The short
correction would not remove it: that correction takes out an impedance in
series with the junction, and this error is a division of the voltage
ahead of it.

The feed resistor and the capacitors have a time constant of
:math:`100\ \text{kΩ} \times 1.01\ \text{µF} = 0.1` s, a tenth of the
settling time. After a sweep the bias returns to 0 V at 5 V/s or slower.
The needles stay down for a further 0.5 s, five time constants, and until
the channel has left its current limit and reads less than 1 nA.

The sweep reaches at least 10 V on the wells without NAT where the limit
allows, because the layer test below needs 5 V or more, and is firm from
7 V. The capacitance is read at
100 kHz and at 1 MHz. The two readings agree, and the dissipation factor
is below 0.1, when the series resistance of the well and substrate is
negligible.

The two conditions are one. A series resistance :math:`R` makes a meter
in parallel mode read :math:`C / (1 + D^2)`, with :math:`D = \omega R C`,
so a dissipation factor of 0.1 lowers the reading by 1 %. The readings at
the two frequencies therefore agree within 1 %, and a larger difference
marks the sweep inconclusive. The reduction uses the 100 kHz readings,
where :math:`D` is ten times smaller.

The same sweep on OPEN and OPENb, on the same die, gives the capacitance
of a pad, its lead and the probe. Their mean is subtracted at each bias,
interpolated linearly between their own steps, and their difference is
reported as the uncertainty of the subtraction. OPEN stands among the
southern sites and OPENb among the northern ones, 1.8 mm apart. A Metal5 pad of 100 µm by 100 µm
directly over the substrate would have about 58 fF. Dummy Metal4 fill lies
under every pad, which raises that value by an amount the layout does not
fix. OPEN carries the same fill, so the subtraction removes it. The three
N-wells are expected to have 0.98 pF, 1.7 pF and 6.4 pF
(:download:`calc.py <calc.py>`, section 2).

A well's capacitance has a part from its flat bottom, in proportion to its
area, and a part from its edge, in proportion to its perimeter. Wells of
three sizes give three equations for the two parts. They are solved by
least squares, each well weighted by its own capacitance so that each
counts by its relative error, and what is left over checks the
separation:

.. math::

   C_i &= C_\text{a} A_i + C_\text{p} P_i + r_i \, C_i \\
   \textstyle\sum_i r_i^2 &\ \text{least} \\
   r_\text{max} &= \max_i |r_i|

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`C_i`
     - Capacitance of the wells of size :math:`i` at one bias, after the
       open references are subtracted; a well and its copy are averaged
     - F
   * - :math:`A_i`, :math:`P_i`
     - Area and perimeter of size :math:`i`, from :numref:`tab-hvt-large`
     - µm\ :sup:`2`, µm
   * - :math:`C_\text{a}`
     - Capacitance per area of the flat bottom
     - F/µm\ :sup:`2`
   * - :math:`C_\text{p}`
     - Capacitance per length of the edge
     - F/µm
   * - :math:`r_i`, :math:`r_\text{max}`
     - Part of :math:`C_i` that the fit leaves over, as a fraction, and
       the largest of them
     - None

The N-wells without NAT are one set: CVN with its copy CVNb, CVN2 and
CVN3, 200 µm, 100 µm and 76 µm across. The wells under NAT are another:
CVNA2, CVNA with its copy CVNAb, and CVNA3. With two sizes the equations
are solved exactly and leave no residual, which is the case of the deep
N-wells CVD and CVD2.

As a worked example, the published N-well model has
:math:`1.4914 \times 10^{-4}` F/m² and :math:`5.8719 \times 10^{-10}` F/m
at zero bias [HV-GF180-MODELS]_. Those values predict 6.378 pF for CVN,
1.669 pF for CVN2 and 0.983 pF for CVN3, and the fit of the three gives
back the model with no residual. If CVN3 alone reads 5 % high, the fit
gives :math:`1.432 \times 10^{-4}` F/m², 4 % low, and
:math:`8.33 \times 10^{-10}` F/m, with a largest residual of only 2.0 %
(:download:`calc.py <calc.py>`, section 2). A fit with two free parts
absorbs most of an error on one size.

The residual therefore detects a gross error, not a small one. A set
whose largest residual exceeds 2.5 % gives no layer call, and the report
names the call it would have given. The 2.5 % is the error of a reading
that the layer test below allows. The edge supplies 7 % of the capacitance
of CVN, 13 % of CVN2 and 17 % of CVN3, so the separation matters most on
the smallest well. CVN3 has 0.98 pF at 0 V and about 0.4 pF at 10 V, so
the meter's resolution of 10 fF is 1 % to 2.5 % of it, and its readings
are averaged over 16 measurements (:numref:`tab-hvt-instrument`). CVNA2 has its P+ ring at 11 µm
and the other wells under NAT at 20 µm, so the fit under NAT mixes two
edges, and its residual includes that difference.

The doping follows from how the area capacitance changes with bias. For a
junction far more heavily doped on one side, each bias gives the doping at
the edge of the depletion region and the depth of that edge
[HV-SZE-NG]_:

.. math::

   N(W) &= \frac{2}{q \, \varepsilon_\text{Si} \, A^2 \,
           \dfrac{d(1/C^2)}{dV}} \\
   W &= \frac{\varepsilon_\text{Si} \, A}{C}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`N(W)`
     - Doping of the lightly doped side at depth :math:`W`
     - cm\ :sup:`-3`
   * - :math:`W`
     - Width of the depletion region, measured from the junction
     - cm
   * - :math:`C`
     - Capacitance of the flat bottom alone, :math:`C_\text{a} A`
     - F
   * - :math:`A`
     - Area of the well
     - cm\ :sup:`2`
   * - :math:`V`
     - Reverse voltage
     - V
   * - :math:`q`
     - Electron charge, :math:`1.602 \times 10^{-19}`
     - C
   * - :math:`\varepsilon_\text{Si}`
     - Permittivity of silicon, :math:`1.035 \times 10^{-12}`
     - F/cm

For CVN, :math:`A = 39725\ \text{µm}^2 = 3.9725 \times 10^{-4}\
\text{cm}^2`. The published model gives its flat bottom 3.510 pF at 2 V
and 2.252 pF at 10 V, so :math:`1/C^2` rises by
:math:`1.450 \times 10^{22}\ \text{F}^{-2}` per volt:

.. math::

   q \, \varepsilon_\text{Si} \, A^2
     &= 1.602 \times 10^{-19} \times 1.035 \times 10^{-12} \\
     &\quad \times (3.9725 \times 10^{-4})^2 \\
     &= 2.617 \times 10^{-38} \\
   N &= \frac{2}{2.617 \times 10^{-38} \times 1.450 \times 10^{22}} \\
     &= 5.3 \times 10^{15}\ \text{cm}^{-3} \\
   W(10\ \text{V}) &= \frac{1.035 \times 10^{-12} \times
        3.9725 \times 10^{-4}}{2.252 \times 10^{-12}} \\
     &= 1.83 \times 10^{-4}\ \text{cm} = 1.83\ \text{µm}

That is the estimate already drawn from the model on :ref:`hv-junctions`,
where :numref:`fig-hv-cv-doping` plots :math:`1/C^2` against voltage. The
measurement replaces the model with silicon, and gives the doping at each
depth instead of one value. The profile reaches only as deep as the bias
can push the depletion region, about 1.8 µm at 10 V in this example. A
large well that breaks down early limits the bias, and so the depth. CVNA
and its copy have NAT round them for that reason: if NAT clears the P-well
from their edges, their bias can go several times higher. Their area and
perimeter equal those of CVN2, so the ratio of their mean to CVN2 also
shows what the NAT layer changes.

The measured profile is reduced in three steps, on each die and for each
of the two sets of N-wells.

#. The slope of :math:`1/C^2` is fitted by least squares over a window of
   1 V round each bias, five readings at 0.25 V steps. Neighbouring
   readings differ by only tens of femtofarads at 10 V, so a slope from
   two readings alone would carry the meter's 10 fF resolution several
   times over.
#. The substrate doping is the lowest doping of the profile at biases of
   1 V and more. Nearer 0 V the depletion region also spreads into the
   graded edge of the N-well, which makes the profile read low: the
   published model gives :math:`1.9 \times 10^{15}` cm\ :sup:`-3` at
   0 V on its own.
#. The median over the dies is compared with the substrate doping of the
   simulated processes (:numref:`tab-hvt-processes`): nominally
   :math:`3.56 \times 10^{15}` cm\ :sup:`-3`
   (:numref:`tab-hvt-profiles`), with members at
   :math:`2 \times 10^{15}` and :math:`5 \times 10^{15}`. A value
   inside that range agrees. A value outside it means that no simulated
   process has the doping of the silicon, and the report gives the
   factor.

The same reduction applied to the published model, and to the simulated
curves under L and under D, gives :math:`3.8` to
:math:`5.1 \times 10^{15}`, :math:`2.9` to :math:`3.0 \times 10^{15}`
and :math:`3.2` to :math:`4.5 \times 10^{15}` cm\ :sup:`-3` between 2 V
and 5 V (:download:`calc.py <calc.py>`, section 5). All lie inside the
range, so the substrate doping alone does not answer the question of the
deep layer.

The sweep also shows whether a heavily doped P layer lies a few
micrometres under the N-well. Such a layer stops the depletion region from
spreading, so the capacitance falls more slowly with voltage than over
light substrate alone. The simulation gives that difference against the
published model (:numref:`tab-hvt-mc-cap`): under D within 4 % of it at
every bias, and under L 10 % low at 5 V and 17 % low at 10 V. The test
compares the shape of the measured area capacitance with that of the
model, so that an error in the area or in the model's zero-bias value
cancels:

.. math::

   s(V) &= \frac{C_\text{a}(V) / C_\text{m}(V)}
               {C_\text{a}(0) / C_\text{m}(0)} \\
   C_\text{m}(V) &= \frac{C_\text{m0}}
                        {(1 + V / V_\text{bi})^{M}}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`s(V)`
     - Measured capacitance at bias :math:`V` relative to the model,
       divided by the same at 0 V
     - None
   * - :math:`C_\text{a}(V)`
     - Measured capacitance per area of the flat bottom, from the wells
       of a set
     - F/µm\ :sup:`2`
   * - :math:`C_\text{m}(V)`
     - Published model of the same, with :math:`C_\text{m0} = 1.4914
       \times 10^{-4}` F/m², :math:`V_\text{bi} = 0.43905` V and
       :math:`M = 0.30525` [HV-GF180-MODELS]_
     - F/µm\ :sup:`2`
   * - :math:`V`
     - Reverse bias
     - V

Both simulated curves come from the record capacitance.json of
gf180-tcad (:numref:`tab-hvt-mc-source`). Divided by their values at
0 V, 1.0043 under both, they give :math:`s(10\ \text{V}) = 0.8301 /
1.0043 = 0.827` under L and :math:`1.0278 / 1.0043 = 1.023` under D. The
threshold lies half-way:

.. math::

   s_\text{t}(10\ \text{V}) = \frac{0.827 + 1.023}{2} = 0.925

A set whose :math:`s` is at or above the threshold selects D, and one
below it selects L (:numref:`tab-hvt-layer-rule`). An error of 2.5 % in
the reading, the OPEN subtraction or the separation of the area moves
:math:`s` by up to 0.05. A bias gives a call only where the two values
lie at least 0.05 apart. The test uses the highest such bias that the
sweep reached.

That is 10 V, 7 V or 5 V, where the two lie 0.197, 0.119 and 0.061 apart.
At 3 V they lie 0.012 apart, so 3 V gives no call. At 5 V each value lies
only 0.030 from the threshold, less than the error, so a call at 5 V is
the weakest and stands only when the sweep stops below 7 V. When both
sets give a call and the two differ, the result is undecided.

The same 0.05 bounds each call. L holds from 0.05 below its simulated
value up to the threshold, and D from the threshold up to 0.05 above its
simulated value. At 10 V that is 0.777 to 0.925 for L and 0.925 to 1.073
for D (:download:`calc.py <calc.py>`, section 5). The record holds one
depth of the deep P layer, so the D side carries no allowance for that
depth. A set outside both selects neither. Its capacitance then
falls in a way that no simulated profile gives, such as that of an abrupt
junction, 0.673 at 10 V, and the capacitance then confirms nothing
(:numref:`tab-hvt-deep-rule`).

.. list-table:: Thresholds of the capacitance test for the deep P layer
   :name: tab-hvt-layer-rule
   :header-rows: 1
   :widths: 16 16 20 20 28

   * - Bias (V)
     - :math:`s` under L
     - :math:`s` under D
     - Threshold
     - Neither below or above
   * - 3
     - 0.946
     - 0.958
     - None: too close
     - –
   * - 5
     - 0.900
     - 0.961
     - 0.930
     - 0.850 or 1.011
   * - 7
     - 0.866
     - 0.985
     - 0.925
     - 0.816 or 1.035
   * - 10
     - 0.827
     - 1.023
     - 0.925
     - 0.777 or 1.073

The wells without NAT therefore answer the question by 10 V, even if
P-well surrounds them and they break down early. The wells under NAT
extend the profile to higher voltages if NAT clears their edges. Beyond
10 V there is no simulated capacitance, so their deeper profile is
reported without a verdict. The edge part :math:`C_\text{p}` is reported
beside the published model's value, since no simulation gives it.

CVD and CVD2 give the area and edge parts of the deep N-well, which are
reported beside the published deep N-well model,
:math:`2.2998 \times 10^{-4}` F/m² and :math:`7.2369 \times 10^{-10}` F/m
[HV-GF180-MODELS]_, with no verdict, since no simulation gives its curve.
CVNV, an N-well in the 6 V area, is divided bias by bias by CVN2, which
has the same size in the 3.3 V area. The PDK models give the two areas
the same N-well capacitance (:ref:`hv-test-structures`), so a ratio
within 2.5 % of 1 at every bias agrees with them.

.. _hvt-p3:

Floating-ring potential (P3)
----------------------------

A floating ring stays near 0 V until the depletion region of the well
reaches it, and then follows the well at a fixed step below it
(:ref:`hv-grading`). The well voltage at which the ring starts to follow is
the :term:`punch-through` voltage of the gap. The procedure applies to
the 14 structures with a pad on ring 1 (:numref:`fig-hvt-conn-p3`), six
of them under NAT. On the rings at 4 µm, 5 µm, 6.5 µm and 8 µm, plain
and under NAT, the ring is reached late or not at all, so P5 is their main
procedure. Their floating potential is recorded all the same.

.. figure:: hvt-conn-p3.svg
   :name: fig-hvt-conn-p3
   :alt: Connection diagram on a cross-section of structure NR1S2, an
         N-well with one floating ring. Channel A of the source-measure
         unit connects to the well pad and forces 0 V to 150 V, and the
         sweep ends at 1 µA. An electrometer connects to the pad of ring 1
         through a guarded cable, forces zero current and reads the
         voltage. The substrate pads are at 0 V.

   Connections for the floating-ring potential.

The well is swept in the steps of P1, and the sweep ends at the first
step whose well current reaches 1 µA, the level that defines breakdown.
The ring pad goes to an electrometer, or to a source-measure channel that
forces 0 A and reads voltage. Before the sweep the ring is grounded
through its pad, so that it starts at 0 V. A source-measure channel
forces 0 V for 1 s and then changes to forcing 0 A. A separate
electrometer uses its zero check, which joins its input to its low
terminal, with that terminal on the substrate's 0 V; the zero check is
released before the first step. The ring voltage is then recorded at each
step of a sweep upwards.

The wait of 3 s per step would hold a junction in avalanche far longer
than a sweep of P1 does. The well current is therefore read 100 ms after
each step, as in P1. At 100 nA or more the step is recorded at once,
without the wait, and the sweep moves on. The ring voltage recorded at
such a step has not settled and is not used. A step below 100 nA
passes at most 100 nA for 3.2 s, 0.3 µC. The steps above it pass no more
than the same steps of a P1 sweep, whose last step alone passes 10 µA for
0.12 s, 1.2 µC (:download:`calc.py <calc.py>`, section 4). The sweep of
P3 thus puts no more charge through the junction than a sweep of P1, and
the walk-out of these structures is compared like that of the others.

Few instruments have such a sweep built in, so it is programmed step by
step:

#. Ground the ring: force 0 V on the ring pad for 1 s and change to
   forcing 0 A, or apply and release the zero check of the electrometer.
#. Set the current limit of the well channel to 10 µA and the well to
   0 V.
#. Wait 100 ms and read the well current.
#. If the well current is below 100 nA, wait a further 3 s. Then read the
   ring voltage over ten power-line cycles.
#. If it is 100 nA or more, read the ring voltage at once.
#. Record the row: the well voltage, the well current, the substrate
   current and the ring voltage.
#. If the well current is 1 µA or more, or the well is at 150 V, return
   the well to 0 V and end.
#. Raise the well by 0.5 V and continue at step 3.

That sweep is the first breakdown sweep of the structure. P5 before it
stays below avalanche (`Punch-through to a contacted ring (P5)`_), and
the electrometer leaves the ring floating to within its input current of
100 fA, ten thousand times less than the 1 nA of the punch-through level.
The record of P3 therefore holds the well current as well, and the
breakdown voltage of the structure is read from it by the criterion of
P1. Sweeps two and three follow as P1, with the ring pad unprobed. The
slow steps of P3 do not change the criterion, which is a current level,
and the last step of the record is the first at or above 1 µA.

The meter must draw almost nothing. The ring's own junction leaks about
0.4 fA, from the published saturation current of the N-well junction and
the ring's area of 258 µm² (:download:`calc.py <calc.py>`, section 4). Any
meter draws more than that, so the reading below punch-through is set by
the meter and has no meaning (:numref:`fig-hvt-ring-follow`). Above
punch-through the well supplies the ring through the depleted gap, with a
current that P5 measures. The reading is valid once that current is far
above the meter's input current, which is why the input current must stay
below 100 fA.

.. figure:: hvt-ring-follow.svg
   :name: fig-hvt-ring-follow
   :alt: Schematic graph of ring 1 voltage against well voltage. A dashed
         diagonal marks ring voltage equal to well voltage. The ring's
         curve lies on zero up to the punch-through voltage, then bends
         and rises parallel to the diagonal, a fixed step below it. Below
         the punch-through voltage the reading is set by the meter and by
         leakage.

   Ring potential against well voltage: flat, then following the well.

The ring and its cable are a capacitance that this small current must
charge. A cable of 10 pF charged through 0.5 V by 1 pA takes 5 s, so each
step needs seconds, and a guarded cable cuts the capacitance that counts.
Only the sweep upwards is used. On the way down the ring discharges into
the well through the same gap, once the well has fallen far enough below
it, so the ring follows at another offset. When the well reaches 0 V the
ring is left above it, at a voltage the gap still holds. From there only
its leakage and the meter pull it back: 0.4 fA into about 1 pF moves the
ring by a volt in about 40 minutes
(:download:`calc.py <calc.py>`, section 4). The ring is grounded before
each sweep for that reason.

The punch-through voltage is the well voltage at which the ring reaches
1 V. The step is the well voltage minus the ring voltage at the last
step whose well current is below 100 nA. Above that level the junction is
entering avalanche, the wait is dropped, and the ring reading has not
settled. Both are compared with the simulated ring potential
(:numref:`fig-hvt-pred-ring`). The median over the dies is used. A die
without an onset counts at the highest well voltage of its sweep. Where
such a die sets the median, by the condition given for a ratio in
`Comparison with predictions`_, the median is known between two ends. The
lower end is that median. The upper end is the median with those dies
taken as high as any voltage, and it exists while they are fewer than
half. Ends within 0.1 V of each other count as the median. Otherwise the
result agrees only if both ends lie in the agreement range. When no die
shows an onset, the result is "none" up to the median of those voltages.

The punch-through voltage rises with the square of the gap, so the same
error in micrometres is a small error in volts at a wide gap and a large
one at a narrow gap. The simulated values follow

.. math::

   V_\text{pt} &= k \, (g - g_0)^2 \\
   \Delta g &= \frac{\sqrt{V_\text{m}} - \sqrt{V_\text{p}}}{\sqrt{k}}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`V_\text{pt}`
     - Punch-through voltage of a ring at gap :math:`g`
     - V
   * - :math:`g`, :math:`g_0`
     - Drawn gap from the well to ring 1, and the gap at which the two
       depletion regions already touch at 0 V
     - µm
   * - :math:`k`
     - Fitted coefficient
     - V/µm\ :sup:`2`
   * - :math:`V_\text{m}`, :math:`V_\text{p}`
     - Measured and predicted punch-through voltage
     - V
   * - :math:`\Delta g`
     - Equivalent error of the gap
     - µm

The fit is a least-squares line of :math:`\sqrt{V}` against the gap,
under B, where every gap is bare substrate. Under BL it gives
:math:`k = 3.42` V/µm² and :math:`g_0 = 0.93` µm for the ring onsets of
P3, and :math:`k = 3.33` V/µm² and :math:`g_0 = 0.97` µm for the values
of P5 (:download:`calc.py <calc.py>`, section 5). NAT gives the same values
under An, and under A only gaps of 1.6 µm or less punch through before
breakdown, so each family uses the fit of B with its own deep layer.

A measured punch-through voltage agrees when its equivalent gap lies
within 0.6 µm of the predicted band. The band runs over the processes of
the family on the nominal substrate, so it includes oxide charge where it
was simulated, and is then moved to the substrate doping of the dies
(`Substrate doping of the gap`_). The gap has two N-well edges, the
well's and the ring's. Each has a lateral spread of 0.29 µm
(:numref:`tab-hvt-profiles`) that no published value fixes.

Both edges come from one implant and one anneal, so an error in the
spread moves both alike, and the gap by twice the error. Independent
errors would add to :math:`0.29 \sqrt{2} = 0.41` µm, but nothing makes
two edges of one layer independent, so the tolerance is
:math:`2 \times 0.29`, rounded to 0.6 µm. As a worked example, P5 on
NR1S2 under BL predicts 3.8 V:

.. math::

   \sqrt{3.8 / 3.33} &= 1.068\ \text{µm} \\
   V_\text{low} &= 3.33 \times (1.068 - 0.6)^2 = 0.7\ \text{V} \\
   V_\text{high} &= 3.33 \times (1.068 + 0.6)^2 = 9.3\ \text{V}

The same 0.6 µm is 0 V to 5.2 V at 1.6 µm, but 40.0 V to 72.6 V at 5 µm,
27 % below and 32 % above (:download:`calc.py <calc.py>`, section 5). A
rule in volts would therefore be too strict at the narrow gaps or too
loose at the wide ones.
:numref:`tab-hvt-pt-range` gives every range. Where the simulation shows
no punch-through before breakdown, the prediction is a lower bound: a die
with none agrees, and one with an onset agrees if the onset lies above the
lower end. A die with none whose sweep ended inside the range is
inconclusive.

A predicted onset can lie above the breakdown voltage of the same
structure. For NR1S5 under BD the onset is 63.5 V, and the structure
breaks down at 62.9 V (:numref:`tab-hvt-pred-b`). The sweep of P3
ends at the breakdown voltage, so that onset cannot be observed. The report
then gives "inconclusive", with the voltage at which the sweep ended.

.. csv-table:: Predicted punch-through voltages of P3 and P5 and their
               agreement ranges
   :name: tab-hvt-pt-range
   :file: hvt-tab-pt-range.csv
   :header-rows: 1

The step is compared at the well voltage at which it was read. Its band
is the step of every process of the family at that voltage,
widened at each end by 15 % or 1 V, whichever is larger. The 15 % is the
tolerance of a ratio of breakdown voltages; the 1 V covers the 0.8 V by
which the second simulator's ring differs from the first
(:numref:`tab-hvt-crosscheck-ring`). Above the end of the simulated sweep
the step has no prediction.

Substrate doping of the gap
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The punch-through voltage of a gap depends on the substrate doping, and
the ring-sense structures were simulated on the nominal substrate only.
For a uniform substrate the two depletion regions meet when
:math:`V = q N g_\text{e}^2 / 2 \varepsilon_\text{Si}`, so at a fixed
effective gap :math:`g_\text{e}` the voltage is in proportion to the
doping :math:`N`. The effective gap changes as well, because each edge
lies where the graded N-well falls to the substrate doping.

One gap was simulated at three dopings: NR3_2, at 2 µm, under BLlo, BL
and BLhi, with :math:`2`, :math:`3.56` and
:math:`5 \times 10^{15}` cm\ :sup:`-3`. Its onset is 1.55 V, 4.00 V and
6.88 V. Proportion alone gives 2.25 V and 5.62 V, 45 % high and 18 % low.
Moving the effective gap by a fixed amount per e-fold of doping fits both
(:numref:`fig-hvt-pt-doping`):

.. math::

   V(f) &= k \, f \left(\sqrt{V_0 / k} + S \ln f\right)^2 \\
   f &= N / N_0

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`V(f)`, :math:`V_0`
     - Predicted punch-through voltage at doping :math:`N` and on the
       nominal substrate
     - V
   * - :math:`N`, :math:`N_0`
     - Substrate doping of the dies, and the nominal
       :math:`3.56 \times 10^{15}`
     - cm\ :sup:`-3`
   * - :math:`f`
     - Doping relative to the nominal
     - None
   * - :math:`k`
     - Coefficient of the fit of `Floating-ring potential (P3)`_
     - V/µm\ :sup:`2`
   * - :math:`S`
     - Change of the effective gap per e-fold of doping, 0.324 µm, by
       least squares to NR3_2
     - µm

It gives 1.54 V and 6.82 V, within 1 % of the simulation
(:download:`calc.py <calc.py>`, section 5). The shift rests on one
structure, because no other gap was simulated at other dopings. As a
worked example, P5 on NR1S5, at 5 µm, predicts 55.1 V on the nominal
substrate. At :math:`2 \times 10^{15}` cm\ :sup:`-3`:

.. math::

   f &= 2 / 3.56 = 0.562 \\
   \sqrt{V_0 / k} &= \sqrt{55.1 / 3.33} = 4.068\ \text{µm} \\
   S \ln f &= 0.324 \ln 0.562 = -0.187\ \text{µm} \\
   V &= 3.33 \times 0.562 \times (4.068 - 0.187)^2 \\
     &= 28.2\ \text{V}

.. figure:: hvt-pt-doping.svg
   :name: fig-hvt-pt-doping
   :alt: Graph of the onset voltage of NR3_2 against substrate doping
         from 2e15 to 5e15 per cubic centimetre. Three simulated points
         at 1.55 V, 4.00 V and 6.88 V. A dashed straight line through the
         nominal point, proportion alone, passes above the low point and
         below the high one. A solid curve with the effective gap moving
         0.324 µm per e-fold passes through all three.

   Ring onset of NR3_2 against substrate doping: proportion alone and with
   the moving edge.

The doping :math:`f` comes from P2: the substrate doping it measures,
divided by the doping that the same reduction finds on the simulated
curve of the selected deep layer. That is
:math:`2.82 \times 10^{15}` cm\ :sup:`-3` under L and
:math:`2.87 \times 10^{15}` under D, against the
:math:`3.56 \times 10^{15}` simulated. Dividing cancels the error of the
reduction, which reads low where the depletion region spreads into the
graded N-well.

The simulated curves are known at 0 V, 1 V, 2 V, 3 V, 5 V, 7 V and 10 V
only (:numref:`tab-hvt-mc-cap`), and are taken as linear between them.
When P2 gives no doping, the band runs over
the simulated range, :math:`f` from 0.562 to 1.404. The last column of
:numref:`tab-hvt-pt-range` gives that range for P5. A prediction of no
punch-through is a bound and is moved in the same way.

.. _hvt-p4:

Gated diode (P4)
----------------

In a gated diode the plate's voltage sets the state of the silicon surface
beside the well, and the well's current and breakdown voltage report that
state [HV-GROVE-FITZGERALD]_. The procedure applies to the eight gated
diodes: NGP4, NGM1 and NGM2 on an N-well, NAGM1 and NAGM2 over NAT, DGM1
on a deep N-well, and the copies NGM1b and NAGM1b
(:numref:`fig-hvt-conn-p4`).

.. figure:: hvt-conn-p4.svg
   :name: fig-hvt-conn-p4
   :alt: Connection diagram on a cross-section of structure NGM1, an
         N-well with a separate Metal1 plate over its edge. Channel A of
         the source-measure unit holds the well pad at a fixed reverse
         voltage and measures current. Channel B sweeps the plate pad
         from negative to positive with a current limit of 100 nA. The
         substrate pads are at 0 V.

   Connections for the gated diode.

The first part holds the well at a fixed reverse voltage and sweeps the
plate from negative to positive (:numref:`tab-hvt-p4`). With the plate
negative, holes gather at the surface under it, and the well passes only
the leakage of its junction. Above the :term:`flat-band voltage` the
surface is depleted, and carriers generated at the depleted surface add to
the well current. At the field threshold an inversion layer of electrons
forms and joins the well. The surface generation stops, and the current
falls to a level between the two (:numref:`fig-hvt-gated-iv`).

.. figure:: hvt-gated-iv.svg
   :name: fig-hvt-gated-iv
   :alt: Schematic graph of well current against plate voltage. With the
         plate negative, in accumulation, the current is low: junction
         leakage only. At the flat-band voltage it steps up, as generation
         at the depleted surface adds to it. At the field threshold it
         falls to an intermediate level, in inversion. A dashed curve for
         a higher well voltage has the same step up but falls at a much
         higher plate voltage.

   Well current of a gated diode against plate voltage, at two well
   voltages.

.. list-table:: Settings of the gated-diode procedure
   :name: tab-hvt-p4
   :header-rows: 1
   :widths: 35 65

   * - Setting
     - Value
   * - Well pad, first part
     - Held at 2 V, then at 5 V, under a metal plate; at 0 V, then at
       2 V, under the polysilicon plate. The current is recorded at 1 fA
       resolution
   * - Plate pad, Metal1 or Metal2
     - −20 V to +60 V in steps of 0.25 V
   * - Plate pad, polysilicon
     - −10 V to +60 V in steps of 0.25 V. The range reaches the threshold
       over P-well, about 31 V with the well at 0 V and about 58 V with it
       at 2 V
   * - Plate current limit
     - 100 nA. Any plate current means the oxide conducts, and ends the
       sweep
   * - Voltage between well and plate
     - At most 80 V in either direction, in both parts; 60 V on the
       polysilicon plate
   * - Well pad, second part
     - P1, repeated with the plate at −10 V, 0 V, +10 V and +20 V. Each
       sweep ends when the well is 80 V above the plate
       (60 V with a polysilicon plate). A sweep without breakdown by
       then gives a lower bound, as in P1

The field threshold rises with the well voltage, because the inversion
layer sits at the well's potential and the plate must deplete the silicon
further to reach it. The threshold equation of :ref:`hv-metal-gate`
becomes:

.. math::

   V_\text{T}(V_\text{R}) &= V_\text{FB} + 2\phi_\text{F} + V_\text{R}
       + \frac{Q_\text{dep}}{C_\text{ox}} \\
   Q_\text{dep} &= \sqrt{2 \, \varepsilon_\text{Si} \, q \, N \,
       (2\phi_\text{F} + V_\text{R})}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`V_\text{T}(V_\text{R})`
     - Plate voltage, measured to the substrate, at which the surface
       inverts
     - V
   * - :math:`V_\text{R}`
     - Reverse voltage on the well
     - V
   * - :math:`V_\text{FB}`
     - Flat-band voltage, where the current steps up
     - V
   * - :math:`\phi_\text{F}`
     - :math:`(kT/q) \ln(N/n_\text{i})`, as on :ref:`hv-metal-gate`
     - V
   * - :math:`Q_\text{dep}`
     - Charge per area in the depleted silicon at the threshold
     - C/cm\ :sup:`2`
   * - :math:`N`
     - Doping of the P-type silicon under the plate
     - cm\ :sup:`-3`
   * - :math:`C_\text{ox}`
     - Capacitance per area under the plate: :math:`2.93 \times 10^{-9}`
       for Metal1, :math:`1.50 \times 10^{-9}` for Metal2 and
       :math:`1.107 \times 10^{-8}` for polysilicon
       [HV-OPENPDKS-EXTRACT]_
     - F/cm\ :sup:`2`
   * - :math:`q`, :math:`\varepsilon_\text{Si}`
     - As in the doping equation above
     - C, F/cm

For a Metal1 plate over silicon doped at :math:`3.0 \times 10^{15}`
cm\ :sup:`-3`, with :math:`V_\text{FB} = -0.9` V as on
:ref:`hv-metal-gate`, :math:`2\phi_\text{F}` is 0.652 V. At
:math:`V_\text{R} = 5` V:

.. math::

   Q_\text{dep}^2 &= 2 \times 1.035 \times 10^{-12}
       \times 1.602 \times 10^{-19} \\
     &\quad \times 3.0 \times 10^{15} \times 5.652 \\
     &= 5.62 \times 10^{-15} \\
   Q_\text{dep} &= 7.50 \times 10^{-8}\ \text{C/cm}^2 \\
   V_\text{T} &= -0.9 + 0.652 + 5
       + \frac{7.50 \times 10^{-8}}{2.93 \times 10^{-9}} \\
     &= 4.75 + 25.6 = 30.3\ \text{V}

At :math:`V_\text{R} = 0` the same equation gives 8.4 V
(:download:`calc.py <calc.py>`, section 3). The flat-band voltage is common
to both, so the difference between the thresholds at two well voltages
depends on the doping alone, and gives it. The flat-band voltage then gives
the charge in the oxide: each :math:`10^{11}` charges per cm² moves it by
5.5 V under Metal1, 10.7 V under Metal2 and 1.4 V under polysilicon
(:download:`calc.py <calc.py>`, section 3). The flat-band voltage is the
work-function difference minus the charge over :math:`C_\text{ox}`, so
two plates of different oxide over the same surface, NGM1 and NGM2,
separate the two. The separation is approximate, because charge in the
dielectric between Metal1 and Metal2 acts on NGM2 alone.

The current step is small. Surface generation supplies
:math:`q \, n_\text{i} \, s_0` per area of depleted surface, where the
surface generation velocity :math:`s_0` is not known for this oxide. For
the 773 µm² of the NGM1 plate beyond the well, 1 cm/s gives 12 fA and
100 cm/s gives 1.2 pA (:download:`calc.py <calc.py>`, section 4). The
first part therefore needs a resolution of 1 fA or finer, a twelfth of
the smallest step, and long integration
(:numref:`tab-hvt-instrument`). It is made before any sweep takes the
structure to breakdown, since avalanche can charge the oxide that it
reads. It is repeated at 85 °C, where the intrinsic carrier density, and
the step with it, is about forty times larger. On the seven gated diodes
with a metal plate that repeat follows the structure's breakdown sweeps
(`Order of work`_). On NGP4 it precedes them, because the polysilicon
plates are swept last. The oxide charge is taken from the reading at
25 °C on all eight.

The flat-band voltage and the field threshold are read from each plate
sweep by levels, not by eye. The accumulation level is the median current
of the first tenth of the sweep, the inversion level that of the last
tenth, and the peak the largest of a running median over five readings.
The flat-band voltage is the plate voltage at which that running median
first reaches the geometric mean of the accumulation level and the peak.
The field threshold is the plate voltage after the peak at which it falls
to the geometric mean of the peak and the inversion level. A step smaller
than a factor of 2 counts as not resolved, and a current that never falls
gives no threshold in the range. The doping under the plate is the value
that makes the threshold equation give the measured difference between
the thresholds at the two well voltages, and it is compared with the
substrate dopings of the simulated processes by the rule of P2.

No simulation gives the flat-band voltage, the field threshold or the
current step. The report prints, beside each threshold, the estimate of
the equation above with the nominal substrate doping and the flat-band
voltage of :ref:`hv-metal-gate`, and gives no verdict on it. Where P-well
lies beside the well under the family, there is no estimate.

The second part does not depend on small currents. It repeats the
breakdown sweep at several plate voltages. A negative plate strengthens
the field at the well edge and lowers the breakdown voltage, and a
positive plate relieves it. Only two of these voltages have a simulated
counterpart. With the plate joined to the well, the P1 sweep is compared
as for any structure. With the plate at 0 V, the G processes of the
family give the prediction (:numref:`tab-hvt-pred-g`), compared in two
ways as in `Comparison with predictions`_. The breakdown voltage at 0 V
divided by that with the plate joined, on the same die, agrees within
15 % of the predicted ratio. The median breakdown voltage lies in the
agreement range of the G band. At −10 V, +10 V and +20 V the report says
"no prediction".

The voltage between the well and a metal plate stays within 80 V. The
plate starts 0.5 µm inside the well edge. A Metal1 plate lies 1.2 µm from
the Metal1 of the well's via stack and 1.5 µm from the well's Metal1
ring, and a Metal2 plate 1.2 µm from the Metal2 of the via stack. 80 V
across the 1.2 µm gap is a field of 0.67 MV/cm. Where
the plate overlaps the well, 70 V is 0.6 MV/cm across the oxide between
them. On the polysilicon plate the
limit is 60 V, which is 1.92 MV/cm across the 0.312 µm of trench oxide
between that plate and the well. Both limits are choices: no strength is
published for either oxide. A sweep with a Metal1 plate at 0 V therefore
ends at 80 V on the well, above the breakdown voltage predicted for that
case (:numref:`tab-hvt-pred-g`). The sweep with the plate joined to the
well has no such limit, because plate and well are shorted at the probes
and stay at one voltage.

If P-well lies under the plate, the first part gives the flat-band
voltage only. The threshold over silicon as heavily doped as P-well is
above 100 V under Metal1, outside the plate's range, so no fall of the
current is seen.

.. _hvt-p5:

Punch-through to a contacted ring (P5)
--------------------------------------

With ring 1 held at 0 V, the ring is a second N-well at the substrate's
potential, a known gap from the well. The well voltage at which current
flows between them is the punch-through voltage of two N-wells at that
gap. The procedure applies to the 14 structures with a pad on ring 1
(:numref:`fig-hvt-conn-p5`).

.. figure:: hvt-conn-p5.svg
   :name: fig-hvt-conn-p5
   :alt: Connection diagram on a cross-section of structure NR1S2.
         Channel A of the source-measure unit connects to the well pad
         and forces a rising voltage with a limit of 10 µA. Channel B
         holds the pad of ring 1 at 0 V and measures its current. The
         substrate pads are at 0 V and their current is measured too.
         Current into the ring pad is punch-through, and current into the
         substrate pads is avalanche.

   Connections for punch-through to a contacted ring.

A source-measure channel holds the ring pad at 0 V and measures its
current; the electrometer of P3 is not used. The well is swept in the
steps of P1, with the ring current and the substrate current both
recorded. The punch-through voltage is the well voltage at which the ring
current reaches 1 nA.

The sweep stays below avalanche, so that the surface the ring reads in P3
has seen none. It ends at the first of three events: a ring current of
100 nA, a substrate current of 100 nA, or a well voltage of 90 % of the
lowest breakdown voltage of NT20 and its copies on the same die. For the
structures under NAT the wells are NA0p6 and its copies. Both sets are
swept in the first pass. The 100 nA of ring current is a hundred times
the level that is read, which leaves two decades of the rise on record.
The current limit of the well alone would not do: at gaps of 6.5 µm and
8 µm nothing reaches the ring, and 10 µA is reached only in avalanche.

The voltage limit follows the rule of P2. A copy without breakdown counts
at the voltage its sweep reached, so with none below 150 V the limit is
135 V. A shorted copy is left out. If every copy is shorted or lost, the
first row of stand-ins of :numref:`tab-hvt-stand-ins` that was swept on
the die sets the limit: NT10 or NT5 for NT20, and NA0p6T10 for NA0p6.
With none of those, the die gives no limit, and P5 is not run on it.

The sweep is programmed step by step, like that of P3:

#. Take the voltage limit of the structure on that die from the table the
   script prints (`Order of work`_).
#. Force 0 V on the ring pad and on the substrate channel. Set the
   current limit of the well channel to 10 µA and the well to 0 V.
#. Wait 100 ms and read the well, ring and substrate currents. Record the
   row.
#. If the ring current is 100 nA or more, or the substrate current is
   100 nA or more, or the well has reached the voltage limit, return the
   well to 0 V and end.
#. Raise the well by 0.5 V and continue at step 3.

A sweep that ends on the substrate current with less current in the ring
has entered avalanche. The report lists it as inconclusive for the sweep
of P3 that follows, which is then not the first avalanche of the
structure (:numref:`tab-hvt-inconclusive`).

The 90 % is closer to breakdown than the 80 % of P2, because the sweep
also ends on the substrate current, at a tenth of the level that defines
breakdown. A punch-through voltage above the limit is not read in this
sweep: under BD that is the 58.6 V of the gap of 5 µm, against a limit
near 57 V (:numref:`tab-hvt-p5`). The report then gives "none" up to the
end of the sweep, and the last sweep of the procedure reads it. Where the
current goes names the
mechanism: punch-through current leaves by the ring pad, and avalanche
current leaves by the substrate pads. A sweep that ends at its voltage
limit with neither is recorded as neither. The ring current against well
voltage also gives the current available to the meter in P3 at each
voltage. The median over the dies is compared with the prediction by the
rule of P3, through the equivalent gap (:numref:`tab-hvt-pt-range`), and a
die that reaches no 1 nA counts as a die without an onset does there. The
predictions of P5 come from the nominal process of each family alone,
because p5.json holds no other member. They are moved to the substrate
doping of the dies as in P3 (`Substrate doping of the gap`_), or span the
simulated range of dopings when P2 gives none.

The result is the spacing rule for wells at different voltages. Rule NW.2b
allows 1.4 µm, for circuits at 6 V or less (:numref:`tab-hvt-rules`). The
rings at 1.6 µm, 2 µm and 3 µm are reached at low voltages. NR1S4, NR1S5,
NR1S6p5 and NR1S8, with a ring at 4 µm, 5 µm, 6.5 µm and 8 µm, show what
spacing a well at the working voltage needs from a neighbour at another
voltage. NR1S4 lies where the punch-through voltage rises most steeply
with the gap. Under BL the simulation gives 13.2 V at 3 µm, 29.5 V at
4 µm and 55.1 V at 5 µm (:numref:`tab-hvt-p5`), the last just under the
57 V working voltage, and no punch-through before breakdown from 6.5 µm.
Their gaps have no NAT, so under assumption An they are limited by P-well
as under A. NAR1S2 to NAR1S8 repeat the six gaps under NAT, and give the
spacing where NAT is what clears the edge.

The onset in P3 and the punch-through voltage here are not the same
number. P3 responds to femtoamperes and this procedure to 1 nA, six
decades more, so the two differ by more than a volt. P3 gives the voltage
at which the ring starts to move, and P5 the voltage at which a
neighbouring well would draw a current that matters.

A last sweep of P5 follows the three breakdown sweeps of the structure
(:numref:`tab-hvt-order`). Ring 1 is again held at 0 V. The program is
the same without the two stops at 100 nA and without the voltage limit:
the sweep ends when the well current reaches the limit of 10 µA, or at
150 V. It is the record of P5 with index 2, and reads two values that
the first sweep cannot.

The first is a punch-through voltage above the limit of the first sweep.
It is compared as in the first sweep.

The second is the breakdown voltage with the ring at 0 V, the second
value of each cell of :numref:`tab-hvt-p5`. It is the well voltage at
which the substrate current reaches 1 µA, since avalanche current leaves
by the substrate. The median over the dies is compared with the simulated
value in the agreement range of a breakdown voltage
(`Comparison with predictions`_).

That breakdown is reached only where avalanche comes before the ring
takes the current limit. At the gaps of 6.5 µm and 8 µm no punch-through
precedes it, and the prediction is 75.2 V under BL and 62.6 V under BD.
At the narrower gaps the ring current rises to 10 µA within a few volts
of the punch-through voltage. In the simulation behind
:numref:`tab-hvt-p5` it does so at 5.2 V for the gap of 2 µm and at
63.7 V for the gap of 5 µm, under BL. The sweep ends there, and the
report gives "not reached" with that voltage.

A higher current limit was discarded. The same simulation gives the gap
of 2 µm a ring current of 0.4 A before it reaches its breakdown voltage
of 63.9 V. At 60 V that is 24 W in a structure some 60 µm across, so
the limit stays at 10 µA. The breakdown
voltages with the ring at 0 V of the gaps of 2 µm to 4 µm therefore stay
unmeasured, and that of 5 µm is measured only if its punch-through
current stays low.

.. _hvt-p6:

Oxide under a plate (P6)
------------------------

The oxide under the plate of a gated diode holds the whole plate voltage
when the silicon below it is at 0 V. The procedure sweeps the plate until
that oxide conducts, on the eight gated diodes
(:numref:`fig-hvt-conn-p6`, :numref:`tab-hvt-p6`). It gives the field
that the trench oxide and the dielectrics under Metal1 and Metal2 hold,
which the routes that isolate by oxide need (:ref:`hv-dielectric`). It
destroys the structure, so it is the last sweep on a die.

.. figure:: hvt-conn-p6.svg
   :name: fig-hvt-conn-p6
   :alt: Connection diagram on a cross-section of structure NGM1, an
         N-well with a separate Metal1 plate over its edge. The well pad
         is joined to the substrate needle at 0 V. Channel A of the
         source-measure unit sweeps the plate pad from 0 V to 150 V in
         1 V steps, stops at a plate current of 100 nA and has a limit of
         1 µA. The substrate pads and the chuck are at 0 V on the low
         terminal.

   Connections for the oxide sweep.

.. list-table:: Settings of the oxide sweep
   :name: tab-hvt-p6
   :header-rows: 1
   :widths: 35 65

   * - Setting
     - Value
   * - Well pad, substrate pads and chuck
     - Joined, at 0 V, on the low terminal of the plate channel
   * - Plate pad
     - 0 V to +150 V in steps of 1 V, with 100 ms of settling at each
       step
   * - End of the sweep
     - The first step whose plate current reaches 100 nA, or 150 V. The
       current limit of the channel is 1 µA
   * - Check sweep
     - 0 V to 10 V afterwards. Current above 100 nA there is a hard
       short, and less is a breakdown that healed
   * - Recorded
     - Plate voltage and plate current at each step, as procedure P6
       (:numref:`tab-hvt-record`), with the check sweep as index 2; the
       time per step in the session file

The well is joined to the substrate so that the silicon under the plate
stays near 0 V. A positive plate inverts a lightly doped surface within
about 10 V (`Gated diode (P4)`_), and the inversion layer is joined to
the well, at 0 V. Over P-well the surface depletes by a volt at most
before it inverts. The
oxide therefore holds the plate voltage, and the field is that voltage
over the oxide thickness.

The thickness is the equivalent oxide thickness of the plate's
capacitance: 0.312 µm under polysilicon, 1.18 µm under Metal1 and 2.30 µm
under Metal2 (:numref:`fig-hv-metal-stack`). The 150 V of the channel is
then 4.81 MV/cm under polysilicon:

.. math::

   E = \frac{V}{t}
     = \frac{150\ \text{V}}{0.312 \times 10^{-4}\ \text{cm}}
     = 4.81\ \text{MV/cm}

.. list-table::
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`E`
     - Field in the oxide under the plate
     - V/cm
   * - :math:`V`
     - Plate voltage, with the silicon at 0 V
     - V
   * - :math:`t`
     - Equivalent oxide thickness under the plate
     - cm

Under Metal1 the same 150 V is 1.27 MV/cm, and under Metal2 0.65 MV/cm
(:download:`calc.py <calc.py>`, section 4). Thin thermal oxide breaks
down at 9 MV/cm to 11 MV/cm and a thick buried oxide near 6 MV/cm
(:ref:`hv-dielectric`). Neither is the trench oxide or a deposited
dielectric of this process, and no strength is published for those, so
the measurement supplies the number.

At 6 MV/cm the oxide under polysilicon would conduct at 187 V, above the
150 V of the channel, and that under Metal1 at 707 V. A plate that has
not conducted by 150 V is therefore the likely result under metal. It is
recorded as a lower bound: the oxide holds more than 150 V, which is 2.6
times the working voltage of 57 V. A source that reaches a higher voltage
extends the sweep, within what the pads and probes hold
(`Open questions`_).

The plate has other neighbours at 0 V than the silicon. A metal plate
lies 1.2 µm from the metal of the well's via stack (`Gated diode (P4)`_),
where 150 V is 1.25 MV/cm across the dielectric between them. The plate
current does not say which path conducted. The result is the weakest of
them, which is the value a design with the same spacings needs.

The voltage at which an oxide conducts depends on how long the field is
applied, so the step time is part of the result. No simulation gives the
value. The report lists, for each plate, the median plate voltage at
100 nA over the dies and the field, or the voltage reached as a lower
bound.

Order of work
-------------

The procedures run in an order that puts the least stressful first and
decides early what the later ones are compared with
(:numref:`fig-hvt-order`). A first pass reaches the process decision
before the rest of the die is touched. It is P1 on the 29 structures that
the decision tables read, and P2 on the four plain N-wells and the two
open references (:numref:`tab-hvt-first-pass`). On one die it takes about
1.7 hours, so the decision on five dies is known after 8.6 hours of
probing.

.. list-table:: The first pass: what reaches the process decision
   :name: tab-hvt-first-pass
   :header-rows: 1
   :widths: 30 40 30

   * - Question
     - Structures
     - Procedure
   * - Leakage of the pads, and the substrate contact
     - OPEN and OPENb
     - Contact check; P1 to 150 V
   * - Surface P-well: A, An or B (:numref:`tab-hvt-decision`)
     - NT1, NT5 and NT20 with their copies, NT10; NW0, NW1p5, NW3 and NW6
       with their copies; NA0p6 with its copies, NA0p6T10
     - P1
   * - Deep P layer: L or D (:numref:`tab-hvt-deep`)
     - NM1_6, NM1_6b and NM1_6c; NAM1_6 and NAM1_6b
     - P1
   * - Deep P layer from the capacitance
     - CVN, CVNb, CVN2 and CVN3, with OPEN and OPENb
     - P2 to 10 V, or to the bias limit of the die
       (:numref:`tab-hvt-p2-limit`) where that is lower

The first pass settles the surface P-well. For the deep layer its
breakdown sweeps give only a pointer, from one plate, which the
capacitance call of step 3 confirms or contradicts
(:numref:`tab-hvt-deep-rule`). A deep-layer answer at step 3 is
provisional, since the avalanche light is the one check on a capacitance
call. The report names the photograph of step 10 that is outstanding,
NR3_2b or NAR3_2b, and that photograph is taken before the answer is
acted on.

The rest of the die follows, with the least stressful procedure first on
each structure (:numref:`tab-hvt-order`). The capacitance of a large well
is measured before its own breakdown sweep, within the bias limit of the
die. DT20, its copies and DT5 are swept before CVD and CVD2, whose limit
they set, and NT20V and NT20Vb before CVNV.

The limits are not worked out by hand. After the breakdown sweeps of step
2, and again after those of step 4, the script prints the bias limit of
every large well and the voltage limit of P5 on every contacted ring of
each die, with the structure that set each (`Analysis script`_):

.. code-block:: sh

   uv run python docs/high-voltage/test-die/analyse.py MEASUREMENTS --limits

The report holds the same table, with the voltage that each sweep
reached, and names any of these wells that was not swept on the die.

A limit is printed only when every well it rests on has been swept. Until
then its row reads "wait" with the names of the wells still to sweep, and
gives no number. After step 2 that is the case for CVNV, CVD and CVD2,
whose wells are swept in step 4. A limit from part of the wells could lie
above the breakdown voltage of the others. A well that cannot be swept on
a die is declared with ``--lost DIE.STRUCTURE``, and the limit then rests
on the remaining wells.

The 22 structures with two pads are kept out of the general breakdown
sweeps. Avalanche can charge the oxide and the surface that their other
procedures read, so each gets those procedures first. On the eight gated
diodes the first part of P4 comes before anything else. On the 14
structures with a pad on ring 1 the order is P5, P3 and then P1.

P5 comes first. It ends below avalanche, and its ring current shows from
which well voltage the reading of P3 is valid. The sweep of P3 follows,
to 1 µA, and is the first breakdown sweep of the structure.
Two sweeps of P1 then complete the three, with the ring pad unprobed. The
last sweep of P5, to the current limit, ends the work on the structure.
The
femtoampere reading of P3 is thus taken on a structure that has not been
in avalanche, and the first sweep that the comparison uses is the first
one made. The gated diodes with metal plates get P1 and the second part
of P4 after that.

The avalanche light is photographed on the copies after the sweeps at
85 °C (`Breakdown sweep (P1)`_). The polysilicon plates follow, because
their oxide may fail first. NGP4 is among them: its first part of P4 is
made with the other gated diodes, and its P1 and second part here. The
oxide sweep of the eight gated diodes is the last measurement on a die,
since it destroys them (`Oxide under a plate (P6)`_).

.. list-table:: Order of work on each die
   :name: tab-hvt-order
   :header-rows: 1
   :widths: 6 34 60

   * - Step
     - Procedure
     - Structures
   * - 1
     - Contact check, with the well needle on NT1 and one substrate
       needle on a substrate pad; then P1 to 150 V
     - NT1 and the substrate pads; OPEN and OPENb
   * - 2
     - First pass: P1
     - The 29 structures of :numref:`tab-hvt-first-pass`
   * - 3
     - Limits from the script; first pass: P2. The surface P-well is
       decided, and the deep layer provisionally
     - CVN, CVNb, CVN2 and CVN3, with OPEN and OPENb
   * - 4
     - P1; limits from the script; then P2
     - P1 on DT20, DT20b, DT20c, DT5, NT20V and NT20Vb; P2 on the other
       seven large wells
   * - 5
     - P4, first part
     - The eight gated diodes
   * - 6
     - P5 to its limit; P3, the first breakdown sweep; P1 twice; P5 to
       the current limit
     - The 14 structures with a pad on ring 1
   * - 7
     - P1
     - Every other structure with one pad except those with a
       polysilicon plate; on one die only, also the large wells
   * - 8
     - P1, then P4, second part
     - The seven gated diodes with a metal plate
   * - 9
     - P1 at 85 °C; P4, first part, at 85 °C
     - NT20, NC0, NW0, NA0p6, DT20, NM1_6 and NR3_2; the eight gated
       diodes
   * - 10
     - Avalanche light, at 25 °C
     - NT20c or NT20d, NC0b or NC0c, NC15b, DT20c, and NR3_2b or NAR3_2b
   * - 11
     - P1; on NGP4 also P4, second part
     - NP1, NP2, NP4, NP4b, NP6, NPM12, NPM12b, DPM12 and NGP4
   * - 12
     - P6
     - The eight gated diodes
   * - 13
     - Comparison
     - Each structure against its prediction

.. figure:: hvt-order.svg
   :name: fig-hvt-order
   :alt: Flow of thirteen steps on each die. 1, contact check with the
         well needle on NT1, and OPEN and OPENb swept to 150 V. 2, the
         first pass: P1 on the 29 structures of the decision. 3, the
         limits from the script and P2 on CVN, CVNb, CVN2 and CVN3; the
         surface P-well is decided, and the deep layer provisionally. 4,
         P1 on DT20
         with its copies, DT5, NT20V and NT20Vb, the limits from the
         script, then P2 on the other large wells. 5, the first part of
         P4 on the eight gated diodes. 6, on the 14 contacted rings, P5
         to its limit, P3 as the first breakdown sweep, P1 twice and P5
         to 10 µA. 7, P1 on the other single-pad structures except the polysilicon
         plates, and on the large wells on one die. 8, P1 and the second
         part of P4 on the gated diodes with metal plates. 9, at 85 °C,
         P1 on a subset and the first part of P4 again. 10, the
         avalanche light on five copies. 11, the structures with
         polysilicon plates. 12, the oxide sweep P6 on the eight gated
         diodes, which destroys them. 13, comparison of each structure
         with its prediction.

   Order of work on each die.

Process assumption decision
---------------------------

Two questions about the process decide what a termination can do, and the
simulations cover each answer (:numref:`fig-hvt-assumptions`). The first
is where the foundry places P-well at the surface: everywhere (A),
everywhere except beside NAT (An), or only where drawn (B). The second is
whether a heavily doped P layer lies a few micrometres under the N-wells
(D) or only under deep N-wells (L).

The decision rests on the pattern between structures, not on absolute
voltages, so that a model that reads high or low by one factor for every
structure still gives the right answer. Two terms have fixed meanings. Two
values are "the same" when they differ by less than 15 % of the lower one
or 3 V, whichever is larger. One value is "much higher" than another when
it is at least twice as large.

The factor of 2 follows from the predictions. In every family the
reference wells of the decision break down at 17.8 V or less where a heavy
surface limits them, and at 62.9 V or more where the light substrate does,
a factor of 3.53
(:download:`calc.py <calc.py>`, section 5). Two is about the geometric
mean of that factor and the 1.15 of "the same", so it lies as far, in
ratio, from either.

One absolute limit stays for the surface P-well, and the deep layer has
another, the predicted cap (:numref:`tab-hvt-deep-rule`). A common value
for every N-well selects A or An
only if it is below 30 V, the border below which a heavy surface limits
(`Comparison with predictions`_), and B needs the plain wells at 30 V or
more. A value on the wrong side of 30 V is not a scale error of the model
but a different mechanism, and leaves the decision undecided. Scaling
every prediction by 0.7 to 1.5 keeps every family on its side. The windows of the published values are reported
beside the pattern without deciding: "near 14 V" is 8 V to 25 V, round
the published 10 V minimum and 14 V typical [HV-GF180-EP-5]_, and "above
40 V" marks a well clear of P-well. The limits are choices. The copies
show whether the spread across a die fits inside them
(`Copies across the die`_). The same limits apply to the ratios of the
next section.

The pattern across groups 1, 3 and 4 answers the first question
(:numref:`tab-hvt-decision`). Each structure's value is its median over
the dies, and a structure with copies counts as the mean of the
structure and its copies. Group 1 is NT1, NT5, and the mean of NT20,
NT20b, NT20c and NT20d, which is also the group 1 value that other groups
are compared with. Group 3 is NW0, as the mean of NW0, NW0b and NW0c,
then NW1p5, NW3 and NW6. Group 4 is the mean of NA0p6, NA0p6b and NA0p6c.
The last row of the table is checked first and, if it matches, decides.
When no row matches, the decision is undecided, and the report states
which condition of the nearest row failed, with the values. With every
N-well at 35 V and NW0 at 18 V, for instance, the group 1 value is 1.94
times NW0, short of the factor of 2 that B needs.

.. list-table:: Measured patterns and the surface P-well each selects
   :name: tab-hvt-decision
   :header-rows: 1
   :widths: 22 22 22 34

   * - Group 1, plain N-wells
     - Group 3, drawn P-well
     - Group 4, NAT beside an N-well
     - Conclusion
   * - NT1, NT5 and the group 1 value the same, below 30 V
     - The same as group 1 at every distance
     - Much higher than group 1
     - An: the foundry generates P-well everywhere, and NAT blocks it,
       also in the strip beside an N-well
   * - NT1, NT5 and the group 1 value the same, below 30 V
     - The same as group 1 at every distance
     - The same as group 1
     - A: P-well everywhere, and either it fills the strip between an
       N-well and NAT, or NAT does not block it without a transistor. The
       die cannot tell these two apart
   * - NT5 the same as the group 1 value, 30 V or more
     - NW0 much lower than group 1. Rises with distance to the same as
       group 1 at NW6
     - The same as group 1
     - B: only drawn P-well exists
   * - NT5 the same as the group 1 value, below 30 V
     - Rises with distance, to much higher than group 1 at NW6
     - Any
     - Drawing any P-well stops the generation in that structure. A
       distant drawn P-well is then itself a way to clear the edge. No
       simulated family holds this, so the decision stays undecided
   * - No knee on most dies, or the group 1 value higher than NT10, or
       group 4 higher than NA0p6T10
     - Any
     - Any
     - Not avalanche, or the P+ ring is reached first: see
       :numref:`tab-hvt-inconclusive`

Some structures refine the result. If NT1 is near 14 V while the wells
with a distant ring are much higher, a P+ region close to the well can
explain the published value. The simulation gives NT1 a value far above
14 V under B, so a value near 14 V there would disagree with the model as
well. The mean of NT20V and NT20Vb against the group 1 value shows whether
the 6 V area differs. NT20Vw, with the layer over the well only, and
NT20Vt, with it over the termination only, show which of the two carries
a difference, and NW0V and NA0p6V which surrounding. NT20L against NT20
shows how far the lead moves a result. NW2 and NW10 refine the P-well
series. NA1, NA2 and NA4 show at what width the strip beside NAT fills
with P-well. No simulated process fills a wide strip and leaves a narrow
one empty, so their prediction equals that of NA0p6 under every process. A
ratio to NA0p6 that disagrees is therefore the result, and the three
widths locate where the strip fills.

Three kinds of evidence bear on the second question: the breakdown
voltages, the capacitance of the large wells and the avalanche light
(:numref:`tab-hvt-deep`). Under An and B the answer is L or D only when
two kinds agree and none contradicts. One kind alone, however clear, is
reported as what it points to, and the deep layer stays undecided.

The breakdown voltages bear on the question only if some N-well edge is
clear of P-well, under An or B. Under A
every N-well breaks down at its surface first. Under An the plate on a
plain N-well is limited by P-well, so the plate under NAT, NAM1_6, takes
its place in the first row. The capacitance of the large wells bears on
the question in every case, and under A it is the only kind of evidence.

A deep P layer caps every N-well at the breakdown voltage of its flat
bottom. Only a structure whose edge would hold more than the bottom can
show that cap, so only such structures count. They are the plates and
rings on wells with cut corners whose predicted ratio to the reference is
within 0.05 of 1 under D and at least 1.15 under L
(:numref:`tab-hvt-pred-band`). The 0.05 covers the spread of the D
predictions of those structures, at most 0.04, and the 1.15 is the
tolerance of a ratio.

Every plate on a well with cut corners counts, from NM1_1p5 upwards, and
most ring structures whose first gap is 3 µm or less. NR1_1p4 and NR1S4
do not, since both are predicted at 1.11 under L, nor do the wider
contacted gaps, predicted at 1. A structure and its copies count once, as
one design, by their mean. Under B the same structure under NAT has the
same prediction and the same reference, so it joins that design: NAM1_6
and NM1_6 are one. Under An the two have different references and stay
apart, and only the one under NAT counts.

Square corners do not count, nor do the series that bring the P+ ring or
a drawn P-well close to the well: NC0 and NA0p6C0, NT1 and NT2, NW1p5 and
NW2, and the others like them. Their predictions under D lie below the
cap for reasons unrelated to the deep layer. A measured value above such
a prediction is expected under D too, most of all at a square corner
(`Comparison with predictions`_), and says nothing about the layer.

A design exceeds when its ratio to the reference lies above the ratio
predicted under D by more than 15 %. The share of the measured designs
that exceed is the first test. At most a tenth points to D, and the few
that exceed are named as outliers. Two thirds or more points to L. A
share between the two says nothing without the second test, as when one
kind of structure alone, such as every Metal1 plate, reads high.

A large share is not enough for L. If the edge of the plain well is
weaker than predicted, the reference is low, and under D every capped
design then exceeds it. The two cases differ in their pattern
(:numref:`fig-hvt-deep-pattern`). Under L the designs hold different
voltages, the multi-ring structures about 1.5 times the plain well and
the Metal plates about 1.25 times. Under a cap they all stop at one
voltage.

The second test therefore compares two groups: the third of the measured
designs that L predicts highest, and the third it predicts lowest. Their
medians are predicted 1.23 apart as a quotient under L, and 1 under a
cap. L needs the measured quotient above 1.15, the tolerance of "the
same". A quotient below 1.075, half that tolerance above 1, is against L
at any share: the designs that L predicts highest are then no higher than
the others. A quotient from 1.075 to 1.15 fits neither.

A quotient below 1.075 points to D only if the designs can be capped at
the simulated depth. A design stands clearly above the predicted cap when
it exceeds and its voltage lies above its own D prediction by more than
the tolerance of "the same", 15 % or 3 V. A cap allows at most a tenth of
the measured designs to do so, the share that it allows to exceed. With
more, the designs fit neither the pattern of L nor the predicted cap, and the
breakdown voltages show nothing. Under B that is the case with plates at
84 V, 1.25 times the plain well, beside rings that add nothing: 18 of 33
designs then stand clearly above 62.9 V.

The designs stop at one voltage when the quotient lies within 0.075 of 1
and their ratios lie within 15 % of each other from the 10th to the 90th
percentile. One design in ten at each end is left out, so that a single
noisy design does not hide a cap. With all 33 designs measured, the three
lowest and the three highest are left out.

.. figure:: hvt-deep-pattern.svg
   :name: fig-hvt-deep-pattern
   :alt: Graph of the predicted ratio to the plain well for the 33 capped
         designs under B, in the order L predicts, from Metal2 plates at
         the left to rings of five at the right. Under L the points rise
         from about 1.2 to about 1.6. Under D they lie at 1. Under D with
         a plain well reading 20 % low they lie on one level near 1.25:
         all above the dashed line at 1.15 that marks an excess, and
         flat. The lowest third and the highest third are shaded.

   Capped designs under L, under D, and under D with a weak plain edge.

The pattern cannot be tested when either third holds fewer than two
designs, or when L predicts the two thirds 1.15 apart or less. That is
the case when the rings are lost and only plates remain, or when one
design alone is measured, as in the first pass: there the plate of the
first row is the only counted design, under B and under An alike.

A design that did not break down within its sweep gives a lower bound on
its ratio. In the highest third such designs make the quotient a lower
bound. Above 1.15 it still shows the pattern of L, and at 1.15 or below
it is no test. In the lowest third they make the quotient an upper bound,
which is no test either.

The breakdown voltages point to L, point to D or show nothing
(:numref:`tab-hvt-deep-rule`). They never decide alone. What they point
to becomes the answer only when the capacitance call or the avalanche
light agrees with it.

.. list-table:: What the breakdown voltages point to on the deep P layer
   :name: tab-hvt-deep-rule
   :header-rows: 1
   :widths: 44 12 44

   * - Observed on the measured capped designs
     - Points to
     - Stated in the reason
   * - No capped design is measured
     - Nothing
     - That none was measured
   * - Every measured design has a ratio within 15 % of its L prediction,
       and within 15 % of its D prediction or of 1, the ratio of a plate
       or ring that adds nothing
     - Nothing
     - What was compared, and the ratios beside both predictions; no
       count
   * - Two thirds or more exceed, and only one design does
     - L
     - That design, and that L needs two independent designs
   * - Two thirds or more exceed, at least two of them, and the quotient
       is above 1.15
     - L
     - The count and the quotient
   * - A tenth or less exceed, and the quotient is not above 1.15 or
       cannot be tested, as in the whole first pass
     - D
     - Whether the ratio of the first row is 1 within 15 % and outside
       the range of its L prediction; whether six designs are measured,
       a ring design among them; whether they stand at a voltage that is
       the same as the predicted cap
   * - More than a tenth exceed, and all stop at one voltage
     - D
     - Whether that voltage is the same as the predicted cap, so that
       the plain well's edge is weaker than its prediction; whether a
       ring design is among them
   * - More than a tenth exceed, and the quotient is below 1.075 without
       one common voltage; a tenth or less of the designs stand clearly
       above the predicted cap
     - D
     - The count and the quotient
   * - The same, with more than a tenth of the designs clearly above the
       predicted cap
     - Nothing
     - The number of those designs, which is against the pattern of L and
       against the predicted cap
   * - More than a tenth and fewer than two thirds exceed, and the
       quotient is above 1.15
     - L
     - The count and the quotient
   * - The quotient is from 1.075 to 1.15 or cannot be tested, and two
       thirds or more exceed: of all designs, at least two of them, or of
       the ring designs, with at least two ring designs measured
     - L
     - Why the pattern shows nothing, and the share of the ring designs
   * - A tenth or less exceed while the quotient is above 1.15; or none
       of the rows above
     - Nothing
     - What was observed

The rows are tried from the top, and the first that fits applies. One
ring design that exceeds is not a share of the ring designs: with fewer
than two of them measured, the second-last row rests on the share of all
designs alone.

The breakdown voltages point to D most clearly with six measured designs,
a ring design among them, at the predicted cap. A plate that does not
act, for instance over an oxide thicker than the simulated one, reads 1
under L as well. One plate at 1, as in the first pass, is therefore weak
evidence, and so are plates at 1 on a die whose rings are all lost. The
reason names each such shortfall.

A ratio that fits both answers shows nothing. A design fits L within
15 % of its L prediction. It fits D within 15 % of its D prediction, or
within 15 % of 1, the ratio of a plate or ring that adds nothing. The
plate of the first row is predicted at 1.27 under L, so a measured ratio
from 1.08 to 1.15 lies within 15 % of 1.27 and of 1.

The reason then states what was compared and leaves the count of designs
that exceed out. When every measured design
fits both, the breakdown voltages show nothing. One plate in the first
pass can do so. The capacitance call beside it then does not decide
alone.

The reason also states the voltage of the designs beside the predicted
cap. Plates and rings that add nothing stand at the plain well's voltage
under L too. With every structure at 84 V against a predicted cap of
62.9 V, the ratios are those of D and the voltage is not. The cap is an
absolute voltage, so a model that reads more than 15 % high or low for
every structure gives the same reason.

Near the predicted cap the breakdown voltages cannot tell D from L with
terminations that add nothing. Plates and rings within 5 % of a plain
well at 56 V fit both. So do plates and rings that all stop at one
voltage 1.2 to 1.3 times the plain well, between 64 V and 69 V. The
breakdown voltages therefore never decide alone. Without a capacitance
call and without a photograph, the reason says that neither the
capacitance nor the avalanche light confirms it, with the state of each.
The deep layer is then undecided, and the comparison runs under both
families of the surface P-well, whose decision is unaffected.

The predicted cap is the median of the D predictions of the measured
designs, 62.9 V under BD (:numref:`tab-hvt-pred-band`). The voltage found
is the median of the designs that broke down. A common voltage that is
"the same" as the predicted cap is the simulated deep layer. Any other
common voltage is a limit that no simulated process holds, such as a
layer at another depth. The reason then reads "a common limit at 85.0 V,
not at the predicted cap of 62.9 V", and still points to D.

The two flat rows of :numref:`tab-hvt-deep-rule` treat a voltage above
the predicted cap differently. Designs that all stop at one voltage show
a single limit, which a layer at another depth explains, so they point to
D at any voltage. Designs that are flat without one common voltage show
no single limit. Above the predicted cap they fit neither a cap nor the
pattern of L, and only there does the count of designs clearly above the
cap remove the pointer.

A reason that rests on the share of the designs gives the count, as
"30 of 33 measured capped designs exceed". Four reasons give none. They
are a ratio that fits both, no capped plate or ring structure measured,
and a single design above its D prediction where L needs two independent
designs. The fourth is photographs that disagree beside breakdown
voltages that show nothing. A reason with the count also says where the
first-row ratio lies when that
ratio agrees with both predictions or with neither. It says why the first
row falls short when it does, and lists its plate among the outliers only
if that plate exceeds. Whether a structure lies above the agreement range of its D
prediction in volts is reported beside the ratios, without deciding.

As a worked example, take process BD with every N-well that is not capped
reading 0.8 times its prediction. The plain wells then stand near 50 V
and the capped designs near 63 V. All 33 designs exceed, at ratios near
1.25. The highest third over the lowest third is 1.0, the ratios lie
within a few per cent of each other, and 63 V is the predicted cap, so
the breakdown voltages point to D. Alone they leave the deep layer
undecided. A capacitance ratio of 1.0 at 10 V lies above the threshold of
0.925 (:numref:`tab-hvt-layer-rule`) and calls D, and the result is then
D. A ratio of 0.83 calls L, and the result is undecided with both stated.
With every design at 85 V above plain wells at 67 V, the same tests point
to D, and the reason names 85 V as a limit that is not the predicted cap.

The capacitance call of `Capacitance against voltage (P2)`_ is the second
kind of evidence. Under An and B it confirms what the breakdown voltages
point to, and the answer is then L or D. If it contradicts them, the deep
layer is undecided, and the reason states both. Beside breakdown voltages
that show nothing it does not decide alone. Under A the capacitance is
the only kind of evidence. Its call is the answer there, and the reason
says that it rests on one kind.

The avalanche light is the third kind
(`Breakdown sweep (P1)`_). Light across the well bottom selects D on
every N-well whose D prediction lies within 5 % of that of the plain
reference. The simulation records no place of breakdown, so that
voltage test stands in for a well that D limits at its bottom. Some
wells that pass it have a corner predicted at nearly the same voltage
under L and may show the edge under D; light at their edge is not
counted. A well near the 5 % line, such as NC4 just inside it, would fall
on the other side with a small change of the model. The wells that pass include every capped design and,
under B, the plain reference and the corner of 15 µm among the
photographed copies. Light
at the edge or at the corner vertices of a capped design selects L: the
edge limits that design, and no cap does. At the edge of a plain well
alone it decides nothing, since a weak plain edge shows it under D as
well.

Light across the bottom of any other N-well is not counted. The square
corner of a plain well breaks down at its vertices below the cap under L
and under D alike, and under An so does the surface of a well outside NAT
(:numref:`tab-hvt-pred-band`). A record of ``bottom`` on NC0b, or under
An on NT20c or NR3_2b, therefore contradicts the simulation under both
assumptions. The reason names the structure and says that the record is
not counted. If the layer caps the wells well below the simulated
63 V, the bottom can limit such a well too; the note then questions a
true photograph, and the photograph of the ring design still decides.
A record of ``bottom`` on a well without a simulated
prediction is named and not counted either. The deep N-well DT20c shows
the bottom under every assumption and decides nothing. A record whose
``light`` column holds two different values is rejected as unreadable.

The light confirms what the breakdown voltages point to, as the
capacitance does. If it contradicts them, or the capacitance call, the
deep layer is undecided, and the reason states each. Beside breakdown
voltages that show nothing, the capacitance and the light decide together
when they agree, and neither decides alone. Under A the light shows only
where the surface limits a well.

Every record of light counts, on each die. A record of ``none seen``
neither confirms nor contradicts. Photographs that disagree give no call:
light across a well bottom in one record, and light at the edge of a
capped design in another, on two dies or on two structures. One of them
contradicts either answer, so the deep layer is then undecided even where
the breakdown voltages and the capacitance agree. The reason names the
records that disagree.

.. list-table:: Measurements that show a deep P layer under the N-wells
   :name: tab-hvt-deep
   :header-rows: 1
   :widths: 34 33 33

   * - Measurement
     - Layer under deep N-well only (L)
     - Layer under the whole wafer (D)
   * - Under B, the mean of NM1_6, NM1_6b and NM1_6c divided by the group
       1 value. Under An, the mean of NAM1_6 and NAM1_6b divided by the
       mean of NA0p6, NA0p6b and NA0p6c
     - Above 1 by the predicted ratio (:numref:`tab-hvt-pred-band`)
     - 1: the plate adds nothing
   * - Share of the measured capped designs, plates and rings on wells
       with cut corners, whose ratio to the reference exceeds the D
       prediction (:numref:`tab-hvt-pred-band`) by more than 15 %
     - Two thirds or more
     - A tenth or less; or any share, if the designs all stop at one
       voltage
   * - The third of those designs that L predicts highest over the third
       it predicts lowest
     - Above 1.15: higher than the plain well by different amounts
     - Below 1.075, with a tenth or less of the designs clearly above
       the predicted cap. Within 0.075 of 1, with the designs within
       15 % of each other from the 10th to the 90th percentile: all stop
       at one voltage, set at the bottom of the well
   * - That voltage against the cap predicted under D
     - –
     - The same, within 15 % or 3 V
   * - Ratio :math:`s` of each set of three sizes, at 5 V, 7 V or 10 V,
       where its residual is 2.5 % or less
     - Below the threshold of :numref:`tab-hvt-layer-rule`, down to 0.05
       below the L value
     - At or above it, up to 0.05 above the D value; outside both,
       neither
   * - Avalanche light on a capped ring design, NR3_2b or NAR3_2b, with
       DT20c as the picture of light across a well bottom
     - At the edge or the corner vertices: the edge limits the design
     - Across the well bottom, as on DT20c: the deep layer caps the well
   * - Profile of the wells under NAT beyond 10 V
     - Reported only: no simulated capacitance
     - Reported only: no simulated capacitance

Group 5 checks the picture of the deep layer itself. Every deep N-well
structure is predicted to break down near 30 V, at the bottom of the
well, under every assumption. Values that are the same across the group
confirm it. A deep N-well with NAT over its edge or with a plate that
holds much more than the plain one contradicts it, and the deep N-well
predictions are then wrong. The simulated deep N-well barely reaches the
surface, so a member with a close ring or a P-well that holds less than
the plain one would show a real well that does.

Comparison with predictions
---------------------------

Once the two answers select a family of processes, such as BL, each
remaining structure is compared with its prediction under that family in
two ways (:numref:`tab-hvt-pred-band`).

The first and main comparison is a ratio. The measured breakdown voltage
of a structure is divided by that of its reference structure on the same
die, chosen by the selected assumption (:numref:`tab-hvt-refs`). The
measured ratio is the median of these ratios over the dies that have both
structures. The same ratio is formed from the predictions, and the
structure agrees when the measured ratio lies between 0.85 and 1.15 times
the predicted one. A ratio cancels most of the
error of the ionisation coefficients, as long as both structures lie in
the same regime.

A die on which the structure does not break down by the end of its sweep
gives a lower bound on its ratio: the highest voltage reached over the
reference. The median over the dies is then a lower bound too, unless
every bound lies above the middle value, or above the upper of the two
middle values of an even number of dies. A lower bound above 1.15 times
the predicted ratio disagrees. One between 0.85 and 1.15 times it agrees as far as a
bound can, and one below 0.85 times it is inconclusive. A reference
without breakdown gives no ratio on that die.

As a worked example, a structure predicted at 1.59 times NT20 holds
150 V, the end of the sweep, on a die where NT20 breaks down at 109 V. Its
ratio is above :math:`150 / 109 = 1.38`, inside the range
:math:`0.85 \times 1.59 = 1.35` to :math:`1.15 \times 1.59 = 1.83`, so it
agrees.

.. list-table:: Reference structure of the ratio under each assumption
   :name: tab-hvt-refs
   :header-rows: 1
   :widths: 22 39 39

   * - Assumption
     - Structures
     - Reference
   * - A
     - Every N-well
     - Mean of NW0, NW0b and NW0c
   * - An
     - Every structure under NAT except NA0p6 and its copies
     - Mean of NA0p6, NA0p6b and NA0p6c, the plain well under NAT,
       because NT20 is then limited by P-well
   * - An and B
     - Every other N-well, the drawn P-well series included
     - Mean of NT20, NT20b, NT20c and NT20d
   * - Any
     - Every deep N-well
     - Mean of DT20, DT20b and DT20c

Each reference is the mean, die by die, of a structure and its copies.
The copies stand in both halves of the die, so a gradient along the die
moves the mean less than it moves any one of them. The predicted ratio
uses the value of the first-named structure alone, which lies within
about 1 % of the mean of the copies' predictions. A copy lost on a die
leaves the mean of the others. A reference all of whose copies break down
on no die, for instance because they are shorted, is replaced by
structures whose prediction equals its own within 2 % under every
simulated process (:numref:`tab-hvt-stand-ins`). The 2 % is
far inside the 15 % of "the same", so a stand-in changes a
verdict only where the ratio already lies within 2 % of a limit.

The first row of stand-ins with a measured member is used, and the report
names it. The decision of :numref:`tab-hvt-decision`
uses the same stand-ins for the values of groups 1 and 4. NT1 and NA0p6C0
are not stand-ins: their predictions differ, by 40 % and 31 % under BL. DC0
is not one either, although its prediction equals that of DT20: it has
four vertices of 90° in place of eight of 135°, and the simulation holds
neither kind.

.. list-table:: Stand-ins for a reference that breaks down on no die
   :name: tab-hvt-stand-ins
   :header-rows: 1
   :widths: 24 34 42

   * - Reference
     - Stand-ins, in order
     - Remarks
   * - Group 1, the mean of NT20, NT20b, NT20c and NT20d
     - NT20L, NT20V and NT20Vb; then NT10; then NT5 and NT5b
     - With NT5 as the group 1 value, the test of NT5 against group 1 is
       empty
   * - Mean of NW0, NW0b and NW0c, under A
     - The four copies of NT20; then NT20L, NT20V and NT20Vb; then NT10;
       then NT5 and NT5b
     - For ratios only, under A, where every N-well has one prediction.
       The decision has no stand-in: NW0 and its copies alone have drawn
       P-well against them in the 3.3 V area, and only they show B
   * - Group 4, the mean of NA0p6, NA0p6b and NA0p6c
     - NA0p6T10
     - With NA0p6T10, the check of the P+ ring
       (:numref:`tab-hvt-inconclusive`) is empty
   * - Mean of DT20, DT20b and DT20c
     - DT10; then DT5; then DT2p6
     - –

There are two regimes. Where a heavily doped surface limits, as at
P-well, the model reads high, and where the lightly doped substrate
limits it may read low (:ref:`hv-test-predictions`). A ratio across the
two, such as NW0 against NT20 under B, is not a valid test, and the band
table marks every such ratio. The regime is taken from the prediction:
below 30 V a heavy surface limits.

The second comparison is absolute. Each structure has a band, the range
of its predictions over the family, and an agreement range, the band
widened by a rule that follows the same regimes. The lower end of the band
is widened downwards and the upper end upwards, each by the rule for its
own value. Below 30 V the widening is 30 % down and 15 % up, and at 30 V
and above it is 15 % down and 25 % up. The rule and its widths are
choices, set by the direction of the model's error in each regime.

The measured value used is the median over the dies, from the first
sweep at 25 °C, at 1 µA. A short is left out. A die without breakdown
counts at the highest voltage it reached, and the median is then a lower
bound on the same condition as the ratio above. The decisions on the
surface P-well and the deep layer leave a structure out only if half the
dies or more had no breakdown.

Each die is checked against the others first. For every structure that
broke down on three dies or more, the die's value is divided by the
median over all dies. The die's factor is the median of these quotients
over its structures, and a die whose factor lies outside 0.85 to 1.15 is
named in the report.

The 0.15 is the tolerance of "the same" and of a ratio. A whole die
further off than that differs from the others by more than two structures
may, which points to another wafer, a wrong setting or a probing fault
rather than spread. The medians keep the die, since one outlier moves a
median over five dies little. Its own ratios cancel a factor common to
the die.

The report repeats the decision without the flagged dies and lists every
verdict that then changes. A structure outside its range is reported with the
direction and size of the difference. Differences in one direction across
a group point to a wrong profile or oxide charge, which the capacitance
and gated-diode results then correct. A difference on one structure alone
points to that termination. A structure whose simulation did not finish
has no range, and its measurement stands alone.

The corner sections err in a known direction for each kind of corner.
A cut corner is simulated as an arc of its nominal radius, and its eight
135° vertices are not modelled, so its prediction is optimistic: a
measured value below it is expected. A square corner (NC0 and its
copies, NA0p6C0, NM1_6C0, NAM1_6C0, DC0 and DAo1C0, with their copies) is
simulated as a cylinder of 1 µm radius,
far smaller than the depletion region of 4 µm to 6 µm at breakdown. The
section is a thin post whose field converges from all round, while a 90°
vertex is a wedge, so its prediction is probably pessimistic: a measured
value above it is expected.

Under BL the difference can exceed the 15 % of "the same". By the estimates
on the drawn outline (:numref:`tab-hvt-mc-outline`), the ratio of NC0 to
NT20 would be about 0.9, where the sections predict 0.69. That of NM1_6C0
would be about 1.3, where they predict 0.96. A ratio of a square corner
that "disagrees" upwards by this much is therefore no evidence against the
process assumption. No square corner takes part in the decision on the deep
layer.

The reference NT20 is itself a cut corner, which the estimates put about
10 % below its section. For a structure limited by an equal cut corner this
cancels in the ratio. A plate barely moves its corner, so its ratio rises:
NM1_6 over NT20 would be about 1.33, against 1.27 predicted. That widens
the separation of L from D in the decision on the deep layer, and puts no
decision at risk.

:numref:`tab-hvt-mc-radius` gives the
corner section at radii of 1 µm, 2 µm, 4 µm, 8 µm and 15 µm. The corner
series NC0, NC2, NC4, NT20 and NC15 is read against it by hand, each
measured value beside the simulated section of the same nominal radius,
1 µm for the square corner. The report gives these structures the same
verdicts as any other, and those verdicts take a cut corner for an arc.
A measured series that rises with the radius as the
sections do says the cut acts as a radius would; a flat one says the
vertices decide. The photographs of the avalanche light show where.

The size series NH10, NT20 and NH35 has one prediction, that of NT20,
since the section is the same. Its ratios to NT20 are therefore predicted
to be 1. A ratio that falls with size points to a weak spot along the
straight edges, which a longer edge is more likely to hold. Leakage
below breakdown is compared by area and perimeter, without a prediction.

Copies across the die
~~~~~~~~~~~~~~~~~~~~~

The die is 5 mm tall, and 39 structures are copies of another, 31 of
them 1.7 mm to 3.3 mm from their originals. A gradient of the
process along the die, such as a dose or an oxide thickness that changes
across the wafer, would move every far copy the same way against its
original, and by more for the pairs further apart. Random spread
scatters the copies both ways.

The report divides each copy by its original on the same die, takes the
median over the dies, and gives the distance between the two. A ratio
within 15 % of 1, the tolerance of a ratio, agrees. The report also
counts the copies above their originals and gives the median ratio of
the pairs more than 1.5 mm apart, which together show a gradient. The
references are means over copies in both halves, so a gradient changes
them little; the per-die outlier check stays as it is, since a gradient
moves every die alike.

.. _hvt-analysis:

Analysis script
---------------

The script ``docs/high-voltage/test-die/analyse.py`` performs the
reduction and the comparison from the records of :numref:`tab-hvt-record`
(:numref:`fig-hvt-analysis`). It reads every CSV file under the folder it
is given and writes a report in Markdown:

.. code-block:: sh

   uv run python docs/high-voltage/test-die/analyse.py MEASUREMENTS --out report.md

.. figure:: hvt-analysis.svg
   :name: fig-hvt-analysis
   :alt: Flow of seven steps. 1, the sweep records, one CSV file per
         sweep. 2, the breakdown voltage of each die, from the first sweep
         at 25 °C, at 1 µA and at 100 nA. 3, the median over the dies,
         with the spread, shorts left out. 4, the decision: A, An or B by
         the pattern, and L or D with the capacitance of P2, or
         undecided. 5, the comparison: the ratio to the reference
         structure and the agreement range. 6, P2 to P5 against their
         rules. 7, the report, with the verdicts, the quantities that have
         no prediction and the inconclusive items.

   Steps of the analysis script from the records to the report.

The script takes the first breakdown sweep of a structure with a pad on
ring 1 from its record of P3, when that record reaches 1 µA. It lists
the voltage limit of P2 on every large well and of P5 on every contacted
ring, with the structure that set it and the voltage the sweep reached.
``--limits`` prints that table alone, from the breakdown sweeps made so
far (`Order of work`_). The script reads the avalanche light from the
column ``light`` of the P1 records. It reduces the last sweep of P5 and
the oxide sweep P6 after the other procedures. The report opens with the decision of
:numref:`tab-hvt-decision` and
:numref:`tab-hvt-deep`, or the reason it is undecided, and the values
behind it, the absolute windows among them. A deep-layer answer that
rests on the breakdown voltages and the capacitance, with no avalanche
light that bears on it, is marked provisional. The line names the
photograph still to take: NR3_2b or NAR3_2b, or the copy that replaces
one lost on every die (`Breakdown sweep (P1)`_). A photograph that was
taken and showed no light is not called outstanding. The line then says
that it does not confirm the answer, which stays provisional, as it does
when no copy is left to photograph. One row per structure then
gives the median, the number of dies, the spread, the reference, the
measured and predicted ratios with their verdict, and the agreement range
with the absolute verdict. The factor of each die and the result without
any outlier follow, then each copy against its original, then P2 to P5,
each with the verdict of its rule, and "no prediction" for every quantity
the simulation does not give. The last sweep of P5 and the oxide sweep
follow them. A structure without a simulated value under
the family is reported with its measured values and no verdict. The report
ends with the inconclusive items of
:numref:`tab-hvt-inconclusive` that the records show, the current balance
among them, and with any file it could not use.

The script takes the reference structures, the predicted ratios, the
bands and the agreement ranges from the code that writes the tables of
:ref:`hv-test-predictions`. It takes the rules of P2 to P5 from the code
that writes :numref:`tab-hvt-pt-range` and prints the numbers of this
page. The page and the script therefore cannot differ. ``--family`` compares under a family named by
hand, for instance when the decision is undecided. Its exit status is 0
whatever the comparison shows, and 2 when a record cannot be read, with
the file and row named.

``--example DIR`` writes a synthetic set of records under BL, so that the
script can be tried without silicon. Those files are not measurements.
Each breakdown sweep is an ideal diode at the predicted voltage with a
spread of 3 % between dies. A structure without a value under the family
takes that of the structure whose section it shares: a copy its
original's, and NH10 and NH35 that of NT20. A large
well takes the value of the smallest well of its kind, CVN3 or CVNA3, and
a deep N-well that of DT5. In the oxide sweep of the example the
polysilicon plate conducts at 140 V and the metal plates hold 150 V;
neither is a prediction. The large wells have their breakdown sweep on
the first die only, as in :numref:`tab-hvt-order`, and the sweep of P3
ends at 1 µA. The area capacitance is the published model
times the simulated ratio of :numref:`tab-hvt-mc-cap` under the family's
deep layer, linear between its biases. The five photographed copies
carry a fourth sweep with the column ``light``, as BL would show it:
``edge`` on NT20c, NC0b, NC15b and NR3_2b, and ``bottom`` on DT20c. The
report of the example therefore rests on all three kinds of evidence.

``test_analyse.py``, ``test_capacitance.py``, ``test_decide.py``,
``test_light.py``, ``test_endsweeps.py`` and ``test_records.py`` run the
script on such sets under five families,
also with every prediction scaled by 0.7 and by 1.5. They check that the
script recovers each family from a set with its capacitance sweeps, and
without them the surface P-well with a pointer for the deep layer. They
check the doping of the simulated curve within
1 %, the punch-through voltages within one step and a flagged current
balance, in P1 and in the record of P3. They check the limits of P5
without a plain well, the table of limits before any P2 or P5 sweep, and
a P5 sweep that ends in avalanche. They also check a ratio beyond the
sweep as a lower bound, an
outlier die, and lost references with their stand-ins. Other sets hold a
capacitance that fits neither curve or leaves a residual above 2.5 %, the
copies against their originals, the first pass alone, and P5 at another
substrate doping.

Further sets are built to mislead the deep-layer decision. They hold no
capacitance sweep and no photograph, so each can only point to an answer.
Under BD, the
square corners read 20 % high, or NT1 alone 25 % high, or NW1p5 alone
20 % high, or one or two capped designs 25 % to 30 % high: each still
points to D. Every Metal1 plate 20 % high points nowhere. A plain edge at
0.75 to 0.85 times its prediction points to D under BD and AnD, and to L
under BL. At 0.8 with a spread of 8 % between dies it points to D, and
never to L. Values half-way between L and D are undecided. With every
well under NAT at a flat 30 V and the others at 14 V, the square corner
under NAT does not point to L.

Other sets put the capacitance call beside the breakdown voltages. A call
that agrees with them gives the answer. Every
design capped at 75 V or 85 V, or BD with a weak plain edge or with every
plate lost, stays undecided beside a capacitance call of L. BL with every
plate 10 % or 20 % weak, or every ring 10 % weak, stays undecided beside a
call of D. One ineffective plate in the first pass under BL points to D,
and a call of L leaves it undecided. One plate at 1.10 or 1.13 in the
first pass shows nothing, and no capacitance call beside it decides.

Two sets under BL fit neither L nor the predicted cap. In one the plates
stand at 1.25 times the plain well and the rings add nothing. In the
other the plates stand at 1.5 times and the rings at 1.2 times. A
capacitance call of D, or light across the bottom, leaves each undecided.

Under BL and AnL with every plate and ring held within 5 % of its plain
well, a set at 84 V and a set at 56 V both point to D, and neither gives
D. Light at the edge of NR3_2b then leaves each undecided, and light
across the bottom gives D. Beside breakdown voltages that show nothing, a
capacitance call alone and the light alone decide nothing, and the two
together decide. Under A the capacitance call stands alone.

The last sets of this kind hold photographs under BL beside breakdown
voltages and a capacitance call that agree on L. Light across the bottom
of NT20c beside light at the edge of NR3_2b leaves the deep layer
undecided. So does light across the bottom of NR3_2b beside light at the
edge of NAR3_2b, and so do two differing records of one die. NR3_2b
without light, or shorted on every die, leaves L provisional.

Further sets check the last sweep of P5: under BD it reads the
punch-through voltage of the gap of 5 µm, which the first sweep cannot,
and the breakdown voltage at 8 µm. Under BL the gap of 2 µm ends on the
ring current, and its breakdown is reported as not reached. They check
the oxide sweep, and a limit that waits for NT20V and NT20Vb.
The last sets hold names in capitals,
a hot sweep after walk-out, P5 without a substrate current and a
capacitance sweep beyond its bias limit:

.. code-block:: sh

   uv run python docs/high-voltage/test-die/analyse.py --example DIR
   uv run --with pytest pytest docs/high-voltage/test-die

Distinguishable outcomes
------------------------

The die separates some answers firmly, others only through particular
structures, and some not at all (:numref:`tab-hvt-tell`).

.. list-table:: What the die can and cannot tell apart
   :name: tab-hvt-tell
   :header-rows: 1
   :widths: 30 20 50

   * - Question
     - Told apart
     - By what
   * - P-well everywhere (A), everywhere but beside NAT (An), or only
       where drawn (B)
     - Yes, firmly
     - Groups 1, 3 and 4, by differences of tens of volts
       (:numref:`tab-hvt-decision`)
   * - Deep P layer under N-wells or not (D or L), when some N-well edge
       is clear of P-well
     - Yes, by two kinds of evidence that agree
     - The mean of the three Metal1 plates of 6 µm over the mean of the
       four plain wells, and the share of the other plates and rings that
       exceed with the pattern among them; with them the capacitance
       wells or the avalanche light (:numref:`tab-hvt-deep-rule`). Plain
       wells alone cannot: their predictions under L, under
       L with heavier substrate and under D lie within a few volts
       (:numref:`tab-hvt-pred-b`)
   * - Deep P layer under N-wells (D), or none with terminations that
       add nothing, when every plate and ring stops near the predicted
       cap
     - Not by breakdown voltages
     - The capacitance wells, or the avalanche light on NR3_2b or
       NAR3_2b against the picture of DT20c (:numref:`tab-hvt-deep`)
   * - Whether a plate rescues a 90° vertex
     - Yes
     - NM1_6C0 against NC0 and against NM1_6, with the photographs of the
       avalanche light. The simulation predicts a partial rescue: above
       the square corner alone, below the plate on a cut corner
       (:numref:`tab-hvt-pred-key`). Both square-corner predictions are
       probably pessimistic, so the rescue may be larger
   * - What rings and the spacing to a neighbouring well hold, when NAT
       is what clears the edge (An)
     - Yes
     - Groups 8 and 10 and the contacted rings under NAT, against NA0p6.
       Under A they equal the other P-well-limited wells; under B they
       equal the plates and rings without NAT
   * - Deep P layer under N-wells or not, when P-well lies against every
       N-well
     - By capacitance only
     - The three plain N-wells at 7 V or 10 V, or less firmly at 5 V
       (:numref:`tab-hvt-layer-rule`). No
       breakdown voltage differs, and no second kind of evidence checks
       the call
   * - Under A: P-well in the strip beside NAT, or NAT that blocks
       nothing
     - No
     - Both give group 4 the value of group 1
   * - A breakdown set at a vertex, or coefficients that are off
     - Only with photographs
     - The light of the avalanche on copies of NT20, NC0 and NC15. A cut
       corner that
       fails below its prediction and a square corner that holds above
       its prediction both fit the known direction of the corner sections
   * - A plain well in the 6 V area against one in the 3.3 V area
     - By more than the spread
     - The mean of NT20V and NT20Vb against the four copies of NT20;
       NT20Vw and NT20Vt for whether the well or its termination differs,
       within the 0.5 µm strip their common edge leaves; NW0V and NA0p6V
       for the surrounding; and CVNV for the capacitance
   * - A gradient along the die, or random spread
     - Yes, beyond 15 % between a pair
     - The copies against their originals, by distance

If P-well lies against every N-well and NAT does not clear it, the die
says nothing about terminations: every N-well structure breaks down at the
same low voltage. That is a valid result. It would show that no junction
of an N-well to the substrate reaches 57 V in this process as it stands.

One wrong second observation can still give a wrong deep-layer answer,
where the breakdown voltages point the same way. Under An and B the
synthetic sets of the reviews (:ref:`hv-test-submission`) showed these
kinds of set:

* Under L, every plate and ring stands near the plain well, or all stop
  at one voltage above it. No multiple of the plain well bounds that
  voltage: sets at 1.45 times a plain well 15 % weak pointed to D. A
  capacitance call of D, or a reading of light across the bottom, then
  gives D. So does a die whose rings add nothing and whose plates stand
  within 15 % of the predicted cap.
* Under D, the plain edge is weak and the plates or the rings are lost or
  add nothing. A call or a reading of L then gives L.
* Under D, the plain edge is 15 % weak, the plates stand at the cap and
  the rings 10 % above them. Nearly every design then exceeds, with a
  quotient near 1.1 that fits neither pattern, which leans to L
  (:numref:`tab-hvt-deep-rule`). A call or a reading of L gives L.
* A layer under the whole wafer lies so deep that it caps only the rings,
  near 95 V. A call or a reading of L gives L.
* In the first pass one plate points alone, and no ring design is
  measured. A wrong capacitance call that agrees with it stands until the
  photograph of step 10.

The list holds what those sets showed and is not complete. One statement
held in every set: under An and B no deep-layer answer was wrong without
a wrong second observation.

Under A the capacitance call is believed, because nothing else bears on
the question, and the die has no check on it. Two wrong observations that
agree give a wrong answer wherever the breakdown voltages do not
contradict them. On the same sets, a true photograph removed every wrong
answer under An and B where the ring design could be photographed.

Each outcome of the decision leads to a design step
(:numref:`tab-hvt-outcomes`). Under L with a clear edge, a termination and
a spacing rule come directly from the measured structures. Under D, and
under A, no junction termination holds the working voltage with margin,
and the next step is a route that isolates by oxide or outside the die
(:ref:`hv-routes`). The oxide sweep supplies the field that those routes
rest on (`Oxide under a plate (P6)`_). The voltages of the table are the
nominal predictions.

.. csv-table:: Process outcomes, what the measurements show, and the
               design step that follows
   :name: tab-hvt-outcomes
   :file: hvt-tab-outcomes.csv
   :header-rows: 1
   :widths: 10 30 30 30

.. _hvt-sample:

Sample size and records
-----------------------

At least five dies are measured, taken from different positions along the
reel on which the bare dies arrive [HV-WS-SITE]_. Dies from one position
may be neighbours on the wafer, and would understate the spread. The QR
code and the text in the south-west corner of a die name its project and
its run, and are the same on every die (:ref:`hvt-id-cells`). They do
not tell one die from another, so each die takes its identifier from its
position on the reel.

The whole die takes about 17 hours of probing: 6.6 hours of P1 with the
avalanche light, 3.0 of P2 with its corrections, 2.1 of P3, 2.0 of P4,
0.7 of P5, 0.2 of P6 and 2.7 at 85 °C
(:download:`calc.py <calc.py>`, section 6). Five dies take about 87
hours. The first pass takes 1.7 hours per die, 8.6 hours for five.

The figures assume 60 s to place the probes, full sweeps of 300 steps of
100 ms with four changes of range, the averaging of
:numref:`tab-hvt-instrument` in P2, 3 s per step in P3 and 1 s per step
in P4. They assume five structures photographed, two sweeps of P5 on
each contacted ring, and 150 steps of 100 ms in P6. They also assume 30
minutes to heat the chuck and 30 to cool it,
10 minutes of open and short correction per die, and P1 on the large
wells on one die of the five. They are estimates, not measurements.

Each bias point is one row of a CSV file with the columns of
:numref:`tab-hvt-record`, in the order measured. One file holds one sweep
and is named ``DIE.STRUCTURE.PROCEDURE.SWEEP.csv``, for example
``R03.NT20.P1.1.csv``, with the values of its own columns. A die
identifier holds letters, digits and hyphens only. The die prints every
name in capitals, NA0P6 for NA0p6 and NT20VW for NT20Vw
(:ref:`hv-test-structures`). No two names differ in case alone, so the
script takes a name in any letter case, in the file name and in the
column, and refuses only a name that is not on the die. A separate file per
session records the instruments, their settings, the probe positions and
the position of each die on the reel.

Every file has all the columns but the optional last one, with a header
row. Values are in the
units the names give. A cell that does not apply is left empty. A current
is positive when it flows from the instrument into the pad. The
comparison uses magnitudes, so an instrument with the opposite convention
gives the same result.

.. list-table:: Columns of a measurement record
   :name: tab-hvt-record
   :header-rows: 1
   :widths: 28 72

   * - Column
     - Content
   * - ``die``
     - Identifier of the die
   * - ``structure``
     - Name of the structure, as in :numref:`tab-hvt-index` or as on the
       die, in any letter case
   * - ``procedure``
     - P1 to P6
   * - ``sweep``
     - Index of the sweep of that procedure on that structure and die,
       from 1, in the order made at every temperature
   * - ``direction``
     - ``up`` or ``down``
   * - ``temperature_c``
     - Chuck temperature
   * - ``v_well_v``, ``i_well_a``
     - Voltage of the well pad against the substrate pads, and the current
       at the well pad. In P2 the voltage is the reverse bias
   * - ``i_sub_a``
     - Current at the substrate pads
   * - ``v_aux_v``, ``i_aux_a``
     - Voltage and current at the second pad, if any
   * - ``c_f``, ``d``, ``freq_hz``
     - Capacitance, dissipation factor and frequency, for P2
   * - ``time_s``
     - Time since the start of the sweep
   * - ``light``
     - Optional, in a P1 record made after a photograph of the avalanche
       light: ``bottom``, ``edge`` or ``none seen``

A procedure needs some cells in every row: P1 the well voltage and
current; P2 the bias, capacitance, dissipation factor and frequency; P3
also the ring voltage; P4 also the plate voltage and current; P5 the
well and ring currents. P6 needs the well voltage, 0 V, and the plate
voltage and current. P5 also holds the substrate current where a channel
measures it. The record of P5 with index 1 is the sweep to its limit, and
the one with index 2 the last sweep, to the current limit. The first
sweep at 25 °C is the lowest index whose
temperature lies between 20 °C and 30 °C, and the third is the third such
sweep. A sweep between 80 °C and 90 °C counts as one at 85 °C, and the
last sweep at 25 °C is the highest such index below it. On a structure
with a pad on ring 1, the record of P3 is the first breakdown sweep, and
the records P1 with indices 1 and 2 are the second and third.

Safety
------

The well probe carries up to 150 V and is bare metal. The current limit of
10 µA protects the die, not the operator: it is a setting, and the
instrument can supply far more. The source-measure unit's interlock is
wired to the cover of the probe station, so that the output is off
whenever the cover is open. Probes are moved only with the output off and
the well pad at 0 V. The plate probe of P6 carries the same 150 V.

In P2 the substrate needle, the substrate pads, the back of the die and
the chuck carry the bias, down to −60 V. The chuck is a large bare
surface, and the capacitors of a bias tee stay charged when the output is
switched off: up to 60 V and 1.8 mJ. The interlock covers the bias
channel as well. The cover is opened only after the bias has returned to
0 V and the channel reads less than 1 nA
(`Capacitance against voltage (P2)`_). If the interlock trips during a
sweep, the output is switched on again at 0 V with the cover closed, so
that the capacitors discharge through the feed resistor before anything
is touched.

Inconclusive results
--------------------

Some results cannot be read as a breakdown voltage, and the die has a
check for each (:numref:`tab-hvt-inconclusive`).

.. list-table:: Results that make a measurement inconclusive
   :name: tab-hvt-inconclusive
   :header-rows: 1
   :widths: 30 35 35

   * - Cause
     - Sign
     - Check
   * - Leakage along the surface before avalanche
     - No knee: the voltages at 100 nA and 1 µA are far apart
     - The T series. Surface leakage at a fixed voltage falls as the ring
       moves away, and rises steeply at 85 °C
   * - Leakage of a pad, a lead or a probe
     - Current on a structure no larger than on an open reference
     - OPEN and OPENb swept to 150 V on every die. A reading counts only if
       it is ten times the larger of their currents at that voltage
   * - Depletion region reaches the P+ ring
     - Breakdown voltage still rising between ring distances of 10 µm and
       20 µm: the group 1 value above NT10, or group 4 above NA0p6T10
     - The value at 20 µm is then a lower bound for the other structures,
       which share that distance. No plain well has a ring further away
   * - Charge trapped in the oxide
     - Walk-out between the first and third sweep
     - Both values reported. The first sweep on a fresh die is the one
       compared with the prediction, and the last one at 25 °C with the
       sweep at 85 °C
   * - Light
     - Current that changes with the lamp
     - Sweep repeated with the lamp off and the enclosure closed
   * - Oxide under a plate conducts
     - A sweep that cannot be repeated: the next one shows a short
     - Plate current in P4. On plates joined to the well, a second sweep.
       The polysilicon plates are swept last on each die, and a hard
       short is recorded apart from avalanche
   * - Series resistance in a capacitance reading
     - Readings at 100 kHz and 1 MHz differ by more than 1 %, or the
       dissipation factor exceeds 0.1
     - Lower frequency. The smaller well, which has less resistance
   * - Area and edge do not separate
     - The fit over three sizes leaves a residual above 2.5 %
     - The set gives no layer call; each size checked against the OPEN
       subtraction and the fill
   * - Current leaves by another path
     - Above 100 nA, the substrate current, with the ring current in P5,
       differs from the well current by more than 10 %, in P1, P3 or P5
     - Probes, the second pad and the chuck connection checked, and the
       sweep repeated
   * - Avalanche before the sweep of P3
     - The first P5 sweep ends on the substrate current, with less
       current in the ring
     - Listed in the report. The sweep of P3 is then not the first
       avalanche of the structure, and its breakdown voltage is read as a
       second sweep
   * - Poor substrate contact
     - Resistance between two substrate pads above a few tens of ohms, or
       with one needle no forward current at −0.8 V
     - Probes reseated
   * - Capacitance bias too close to breakdown
     - The bias of a large well exceeds the limit of its die
       (:numref:`tab-hvt-p2-limit`)
     - Listed in the report; the readings above the limit are compared
       with those of the well's copy or of another die
   * - A die unlike the others
     - The die's factor, the median of its values over those of all
       dies, outside 0.85 to 1.15
     - Named in the report, and the decision repeated without it

Open questions
--------------

* Are "the same" (15 % or 3 V), "much higher" (a factor of 2), the border
  of 30 V and the widths of the agreement range wide enough for the
  spread across a die and between dies? The windows of 8 V, 25 V and
  40 V are reported only, and do not decide.
* Are the tolerances of the other procedures right: 0.6 µm of equivalent
  gap for punch-through, 15 % or 1 V for the ring step, and the
  capacitance threshold half-way between L and D? Each rests on the
  simulation's own spread, not on silicon.
* Does the shift of the effective gap with doping, 0.324 µm per e-fold,
  hold at gaps other than 2 µm? Only NR3_2 was simulated at three
  dopings.
* Is a band of 0.85 to 1.15 right for the outlier check by die? It rests
  on the tolerance of a ratio, not on a measured spread between dies.
* Does the deep P layer, if it exists, lie where the capacitance test
  expects it? No simulated capacitance extends beyond 10 V, so the deeper
  profile of the wells under NAT has no prediction to meet.
* Can the meter resolve CVN3 and CVNA3? At about 0.4 pF at 10 V, 10 fF is
  2.5 % of the reading, the whole of what the residual test allows.
* How far does the D curve move with the depth of the deep P layer? The
  ceilings of :numref:`tab-hvt-cap-sens` show that depth to be uncertain,
  but the capacitance record holds one depth only, so the D side of the
  test carries no allowance for it beyond the 0.05 of the reading.
* Under A, does P-well fill the strip beside NAT, or does NAT not block
  it? No structure on the die separates the two, although NA1, NA2 and
  NA4 show whether a wider strip behaves differently.
* What breakdown voltage does a large well have? It bounds the bias, and
  so the depth, of the capacitance profile. If P-well surrounds the large
  wells and NAT does not clear it from the wells under NAT, the profile
  may reach less than 2 µm below the well.
* Can the instrument at hand resolve the surface-generation step of P4?
  The step may be as small as 12 fA at 25 °C.
* Does a probe on a bare Metal5 pad, or a wire bond, survive 150 V next to
  the pad's neighbours at a pitch of 150 µm? No voltage rating is
  published for the passivation or the pad.
* Is 150 V enough? If a structure does not break down by 150 V, only a
  lower bound is recorded. The oxide sweep reaches 4.81 MV/cm under
  polysilicon but only 1.27 MV/cm under Metal1 and 0.65 MV/cm under
  Metal2 (`Oxide under a plate (P6)`_).
* Can the camera tell light across the bottom of a well from light along
  its edge, on a well 40 µm across? DT20c gives the picture to compare
  with, but none has been taken.
* What voltage and surge do the terminals of the capacitance meter at
  hand withstand? The manual decides between its own protection, the
  clamp and the maker's fixture (`Capacitance against voltage (P2)`_).

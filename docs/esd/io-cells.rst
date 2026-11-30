.. _esd-io-cells:

gf180mcu I/O cell protection
============================

The standard gf180mcu I/O cells have ESD protection built in. The cells'
netlists give the size of each protection device, and the foundry has
measured the limits of each device.

Library rating
--------------

The foundry I/O library, :library:`gf180mcu_fd_io`, targets 2000 V
:term:`human body model <Human body model>`, 200 V machine model and 500 V
:term:`charged device model <Charged device model>` on every pad
([ESD-GF180-IO]_, ESD protection page). It also targets ±100 mA
:term:`latch-up` immunity ([ESD-GF180-IO]_, latch-up page). No
:std:`IEC 61000-4-2` level is given for the library.

The library ships a netlist of every cell ([ESD-GF180-IO-SRC]_). Three of
them contain the protection structures that follow:

* :cell:`gf180mcu_fd_io__bi_t`, the bidirectional digital pad. The input-only
  pads :cell:`in_c <gf180mcu_fd_io__in_c>` and :cell:`in_s <gf180mcu_fd_io__in_s>` contain the same protection.
* :cell:`gf180mcu_fd_io__dvdd` and :cell:`gf180mcu_fd_io__dvss`, the pads that
  bring the I/O supply DVDD and its ground DVSS onto the chip. Each one
  contains a :term:`rail clamp`.
* :cell:`gf180mcu_fd_io__asig_5p0`, the analogue pad, which has diodes only.

Protection structure
--------------------

Three parts protect the bidirectional pad. Two are inside it: the output
driver and the secondary protection of the input gates. The third, the
rail clamp, is inside each supply pad, beside a diode from DVSS to DVDD.
:numref:`fig-esd-io-cell` shows them all.
:numref:`fig-esd-io-gds-cell` shows the same parts in the layouts of both
cells, drawn from the foundry's GDS files: the output driver and the
secondary protection in the bidirectional pad, and the rail clamp in a
supply pad.
Every pad sits on two rings of metal that run round the chip: DVDD and
DVSS.

.. figure:: figures/io-cell.svg
   :name: fig-esd-io-cell
   :alt: Schematic between a DVDD rail at the top and a DVSS rail at the
         bottom, in two dashed boxes: the parts inside :cell:`gf180mcu_fd_io__bi_t`
         on the left, and the parts inside the supply pads on the right.
         On the left, the PAD connects to a diode up to DVDD, labelled
         drain diode of PMOS drivers, 480 µm of gate, and a diode up from
         DVSS, labelled drain diode of NMOS drivers, 304 µm of gate. A
         110 Ω resistor, four of 440 Ω in parallel, leads to the protected
         net, with two diodes of 40 µm² to the rails and the input buffer.
         On the right, a rail clamp, in the order of the layout. First an
         NMOS transistor with 4000 µm of gate, between DVDD and DVSS. Three
         inverters drive its gate. Their input is the node where a 360 kΩ
         resistor from DVDD meets a MOS capacitor to DVSS. Last, a diode
         of 160 µm², in four parts, points from DVSS to DVDD.
   :width: 100%

   The ESD protection of :cell:`gf180mcu_fd_io__bi_t`, and the rail clamp and
   its diode in each DVDD and DVSS pad.

.. figure:: figures/gds-cells.svg
   :name: fig-esd-io-gds-cell
   :alt: Two layouts, each 350 µm long and 75 µm wide, with their layers
         in grey. Above, the bidirectional pad. From the left: the bond
         pad, labelled PAD. Two groups of red drains, labelled drain diode
         of NMOS drivers, 304 µm of gate, on 4 drains, and drain diode of
         PMOS drivers, 480 µm of gate, on 6 drains. In grey
         lettering, the pre-drivers, output signal buffers and pull-up and
         pull-down resistors, which the schematic leaves out. Three blue
         blocks labelled 110 Ω, 40 µm² diode to DVDD and 40 µm² diode from
         DVSS. A black block labelled input buffer and logic. Below, the
         DVDD supply pad. From the left: the DVDD bond pad, then orange
         blocks labelled clamp NMOS, 4000 µm of gate, three inverters, MOS
         capacitor, 360 kΩ and 160 µm² diode from DVSS to DVDD. In grey
         lettering, four supply capacitors.
   :width: 100%

   The parts of :numref:`fig-esd-io-cell` in the layouts of
   :cell:`gf180mcu_fd_io__bi_t`, above, and :cell:`gf180mcu_fd_io__dvdd`, below, each in
   the schematic's colour, with a label that starts as the schematic's
   does. The layers are
   grey, and grey lettering names what the schematic leaves out.
   :ref:`esd-layout-floorplan` and :ref:`esd-layout-clamp` describe each
   part.

Each symbol of the schematic is a group of shapes in a layout.
:numref:`tab-esd-schematic-layout` pairs them, with the layout figure
that shows each one.

.. list-table:: Each part of the schematic and its form in the layout
   :name: tab-esd-schematic-layout
   :header-rows: 1
   :widths: 30 46 24

   * - In the schematic
     - In the layout
     - Layout figure
   * - PAD
     - The bond pad and the metal 2 bus over both output drivers
     - :numref:`fig-esd-io-gds-pad-net`
   * - Drain diode of the PMOS drivers, 480 µm of gate
     - Six P+ drains of the PMOS output drivers, in an N-well with an N+
       ring on DVDD
     - :numref:`fig-esd-io-gds-pad-net`, :numref:`fig-esd-io-gds-silicide`
   * - Drain diode of the NMOS drivers, 304 µm of gate
     - Four N+ drains of the NMOS output drivers, inside a P+ ring on
       DVSS
     - :numref:`fig-esd-io-gds-pad-net`, :numref:`fig-esd-io-gds-driver`
   * - 110 Ω resistor
     - Four polysilicon resistors in a row
     - :numref:`fig-esd-io-gds-secondary`
   * - Two 40 µm² diodes
     - Two strips of 20 µm × 1 µm for each diode: P+ strips to DVDD, N+
       strips from DVSS
     - :numref:`fig-esd-io-gds-secondary`
   * - Input buffer
     - The input buffer and logic at the core end of the cell
     - :numref:`fig-esd-io-gds-cell`
   * - 360 kΩ resistor
     - Twelve timer resistors of 30 kΩ
     - :numref:`fig-esd-io-gds-clamp`
   * - MOS capacitor
     - Eight timer capacitors of 10 µm × 25 µm
     - :numref:`fig-esd-io-gds-clamp`
   * - Three inverters
     - The three inverters between the clamp transistor and the timer
     - :numref:`fig-esd-io-gds-clamp`
   * - Clamp NMOS, 4000 µm of gate
     - Four blocks of 20 fingers, each finger 50 µm wide
     - :numref:`fig-esd-io-gds-clamp`
   * - Diode from DVSS to DVDD, 160 µm²
     - Four N+ strips of 40 µm × 1 µm, behind the timer resistors
     - :numref:`fig-esd-io-gds-clamp`
   * - DVDD ring and DVSS ring
     - Stripes of metal 3 to metal 5 that cross every pad cell
     - :numref:`fig-esd-io-gds-ring`

Primary protection
~~~~~~~~~~~~~~~~~~

The pad has no separate primary diodes. The output transistors are the
primary protection. Their drains connect to the pad, and each drain is a
diffusion in a well, so it forms a diode with that well:

* The PMOS drains (P+ in an N-well tied to DVDD) form a diode from the pad
  to DVDD. Four transistors of 80 µm and four of 40 µm give 480 µm of
  gate width ([ESD-BI-T-CDL]_, lines 42 to 72). The layout draws them as
  12 gates of 40 µm.
* The NMOS drains (N+ in a P-well tied to DVSS) form a diode from DVSS to
  the pad. Eight transistors of 38 µm give 304 µm of gate width (same
  lines), as eight gates in the layout.

:numref:`fig-esd-io-cell-primary` picks these two diodes out of the
schematic. :numref:`fig-esd-io-gds-pad-net` shows the pad's metal and every
drain it connects to, in the layout.

.. figure:: figures/io-cell-primary.svg
   :name: fig-esd-io-cell-primary
   :alt: The schematic of the ESD protection with only the primary protection in
         colour: the two drain diodes of the output drivers, on a black PAD wire. The secondary protection, the rail clamp and its diode are grey.
   :width: 100%

   The primary protection in the schematic :numref:`fig-esd-io-cell`, with its
   layout in :numref:`fig-esd-io-gds-pad-net`.

.. figure:: figures/gds-pad-net.svg
   :name: fig-esd-io-gds-pad-net
   :alt: Layout of the pad end of the bidirectional pad, with its layers in
         grey. Beyond the bond pad, the metal 2 of the PAD net is ruled
         with black lines and outlined in black: it runs as a bus over
         both output drivers. Under the bus, four NMOS drains and six PMOS
         drains are drawn red and labelled as the drain diodes, with
         304 µm and 480 µm of gate. Ten outlined, unruled shapes are gaps
         in the metal over the sources. A metal 2 wire 2 µm wide runs on
         to the 110 Ω of the secondary protection. In grey lettering: a
         gap in the metal, the pre-drivers, the output signal buffers,
         the pull-up and pull-down resistors and the 110 Ω.
   :width: 100%

   The primary protection of :numref:`fig-esd-io-cell-primary` in the
   layout, with labels that start as the schematic's do: the ten red
   drains, and the black metal 2 that joins them to the bond pad. :ref:`esd-layout-pad` describes the
   connection.

The cross-section :numref:`fig-esd-driver-section` cuts across the gates.
:numref:`fig-esd-io-gds-driver` shows the same NMOS transistors from
above, in the layout, with the rings that surround them. The line A–A′
in the layout is the cut that the cross-section draws for the NMOS: from
the drain contacts at A, across the blocked drain, the gate and the
source, to the P+ ring at A′. The cross-section has the NMOS at the left,
as the layouts do. Its cuts run across the page, and the layouts' cuts
run up the page.

.. figure:: figures/driver-section.svg
   :name: fig-esd-driver-section
   :alt: Cross-section of the two output transistors. Right, a PMOS in an
         N-well on DVDD: its P+ drain, connected to PAD and silicide
         blocked for 2.78 µm beside the gate, forms a diode from PAD to
         DVDD with the N-well, 480 µm of gate in all. Left, an NMOS in a
         P-well on DVSS: its N+ drain, connected to PAD and silicide
         blocked for 3.78 µm, forms a diode from DVSS to PAD with the
         P-well, 304 µm of
         gate in all. The NMOS gate is 1.15 µm long and the PMOS gate
         0.7 µm. A dashed red line follows each diode's current through
         its well, between the drain and the guard ring. The P-well has a
         dashed edge, because the layout draws no P-well shape there.
         A hatched bar over each blocked drain is the silicide block, and
         each transistor's source and guard ring are named. The letters A,
         at the NMOS drain, and A′, at the P+ guard ring, mark the cut A–A′
         of the layout; B, at the PMOS drain, and B′, at the N+ guard
         ring, mark the cut B–B′. A parasitic NPN transistor inside
         the NMOS, with the drain as collector, the P-well as base and the
         source as emitter, triggers at 10.7 V and snaps back to about 6 V.

   The output transistors in cross-section, whose drains are the pad's
   primary protection, schematic and not to scale. A and A′ are the ends
   of the cut marked in :numref:`fig-esd-io-gds-driver`, and B and B′
   those of the cut in panel (b) of :numref:`fig-esd-io-gds-silicide`.
   :numref:`fig-esd-io-gds-paths` draws the diode and snapback currents on
   both drivers.

.. figure:: figures/gds-nmos-driver.svg
   :name: fig-esd-io-gds-driver
   :alt: Enlarged layout of one corner of the NMOS output drivers. Inside an N+
         guard ring on DVDD and a P+ guard ring on DVSS lie a source strip on
         DVSS and a gate 1.15 µm long. Next is a wide drain on PAD, silicide
         blocked for 3.78 µm on each side of its row of contacts. A second gate,
         a shared source and a third gate follow. A red arrow from the P+
         ring to the drain contacts and a purple arrow from the drain to
         the source mark the cross-section's diode and NPN transistor. A
         dash-dot line A–A′ runs from the drain contacts across the gate
         and source to the P+ ring. It is the cut of the cross-section.
   :width: 100%

   One corner of the NMOS output drivers in the layout, seen from above.
   The line A–A′ is the cut that :numref:`fig-esd-driver-section` draws.
   :ref:`esd-layout-driver-parts` describes each part.

These transistors are drawn as ESD devices. Their drains are silicide
blocked for 3.78 µm (NMOS) and 2.78 µm (PMOS), and the NMOS gates are
1.15 µm long, against 0.7 µm in the rest of the cell. The design manual
requires silicide blocking at the drain of a transistor that must survive
the turn-on of its :term:`parasitic bipolar transistor <Snapback>`
([ESD-GF180-DRM-14-4]_). The blocked silicide adds resistance that spreads
the current across the whole width. :numref:`fig-esd-io-gds-silicide`
shows the blocked drains in the layout.

.. figure:: figures/gds-silicide-block.svg
   :name: fig-esd-io-gds-silicide
   :alt: Three layouts at the same scale. (a) An NMOS output driver, its drain
         silicide blocked for 3.78 µm on each side of the drain contacts. (b) A
         PMOS output driver, its drain blocked for 2.78 µm on each side,
         with its N+ guard ring on DVDD. A dash-dot line B–B′ runs from
         the drain contacts across the gate and source to that ring, and
         a red arrow marks the drain diode. (c) A PMOS pre-driver with no
         silicide block, where contacts stand beside every gate.
   :width: 100%

   The blocked drains of :numref:`fig-esd-driver-section` in the layout,
   NMOS in (a) and PMOS in (b), beside a PMOS pre-driver transistor that
   has no silicide block. :ref:`esd-layout-silicide` gives the sizes.

The NMOS output transistors, with their gates held low, also act as a
grounded-gate NMOS. Above about 10.7 V the parasitic NPN transistor inside
each one turns on and :term:`snaps back <Snapback>` to about 6 V
(:ref:`esd-limits`).

Secondary protection
~~~~~~~~~~~~~~~~~~~~

The input buffer's transistor gates are reached through four 440 Ω
polysilicon resistors in parallel, about 110 Ω, and two small diodes of
40 µm² junction area to DVDD and DVSS ([ESD-BI-T-CDL]_, lines 568 to 573).
The resistor limits the current that reaches the small diodes, so the
gates stay below the pad by the voltage across it. The difference grows
with the current: in the simulated +2 kV human body model discharge the pad
reaches 5.6 V and the gates 5.4 V, and in the +8 kV IEC discharge the pad
reaches 15.6 V and the gates 12.4 V (:numref:`tab-esd-events-voltage`).
:numref:`fig-esd-io-cell-secondary` picks these parts out of the
schematic, and :numref:`fig-esd-io-gds-secondary` shows the resistors and
the diodes in the layout.

.. figure:: figures/io-cell-secondary.svg
   :name: fig-esd-io-cell-secondary
   :alt: The schematic of the ESD protection with only the secondary protection in
         colour: the 110 Ω resistor and the two 40 µm² diodes. The primary protection, the rail clamp and its diode are grey.
   :width: 100%

   The secondary protection in the schematic :numref:`fig-esd-io-cell`, with its
   layout in :numref:`fig-esd-io-gds-secondary`.

.. figure:: figures/gds-secondary.svg
   :name: fig-esd-io-gds-secondary
   :alt: Layout of the secondary protection, in the colours of the
         cross-section: N+ orange, P+ blue, N-well pale orange. PAD
         arrives from the left on a metal 2 wire and ends on four
         polysilicon resistors in parallel, outlined in blue and labelled
         110 Ω. The protected net after them, ruled and outlined in black,
         passes over two P+ diode strips in an N-well on DVDD and two N+
         diode strips in P-type silicon on DVSS, each outlined in blue. It
         leaves at the right for the input
         buffer. Grey lettering names three rings and a branch to the
         pull-up and pull-down resistors, which the schematic leaves out.
   :width: 100%

   The secondary protection of :cell:`gf180mcu_fd_io__bi_t` in the layout: the
   blue part of :numref:`fig-esd-io-cell-secondary`, outlined in blue, with
   labels that start as the schematic's do.
   :ref:`esd-layout-secondary` gives the size of each part.

Rail clamp
~~~~~~~~~~

A positive discharge into the pad, with DVSS grounded, flows through the
PMOS drain diode onto the DVDD ring. Nothing on DVDD would then let it
reach DVSS, except breakdown. Each DVDD and DVSS pad therefore contains a
rail clamp ([ESD-DVDD-CDL]_):

#. Twelve 30 kΩ polysilicon resistors in series, 360 kΩ, charge eight
   10 µm × 25 µm MOS capacitors from DVDD.
#. When DVDD rises in nanoseconds, the capacitor voltage lags, so the
   timer node stays near DVSS.
#. Three inverters, powered from DVDD itself, invert that low level. The
   third drives the gate of an NMOS transistor 4000 µm wide (80 fingers of
   50 µm) between DVDD and DVSS.
#. The transistor turns on and conducts the discharge current from DVDD to
   DVSS at a few volts.

Each supply pad also holds a diode from DVSS to DVDD, in four parts of
40 µm², 160 µm² in all ([ESD-DVDD-CDL]_, line 50). It conducts when DVSS
rises above DVDD.

:numref:`fig-esd-io-cell-clamp` picks these parts out of the schematic,
and :numref:`fig-esd-io-gds-clamp` shows them in the layout of the DVDD
pad.

.. figure:: figures/io-cell-clamp.svg
   :name: fig-esd-io-cell-clamp
   :alt: The schematic of the ESD protection with only the rail clamp and its diode in
         colour: the clamp NMOS, three inverters, the 360 kΩ resistor, the MOS capacitor
         and the 160 µm² diode. The primary and secondary protection are grey.
   :width: 100%

   The rail clamp and its diode in the schematic :numref:`fig-esd-io-cell`, with its
   layout in :numref:`fig-esd-io-gds-clamp`.

.. figure:: figures/gds-clamp.svg
   :name: fig-esd-io-gds-clamp
   :alt: Layout of the DVDD supply pad, 350 µm long, with its layers in
         grey. From the left: the DVDD bond pad, then orange blocks
         labelled clamp NMOS, 4000 µm of gate, three inverters, MOS
         capacitor, 360 kΩ and 160 µm² diode from DVSS to DVDD. In grey
         lettering, four supply capacitors, which the schematic leaves out.
   :width: 100%

   The rail clamp and its diode of :numref:`fig-esd-io-cell-clamp` in the
   layout of :cell:`gf180mcu_fd_io__dvdd`, in the schematic's order and with
   labels that start as the schematic's do.
   :ref:`esd-layout-clamp` describes each part.

The clamp needs no supply. The discharge itself raises DVDD, which powers
the inverters. The timer's time constant decides which events turn it on:

.. math::

   \begin{aligned}
   \tau_\text{clamp} &= R_\text{clamp} \times C_\text{clamp} \\
   C_\text{clamp} &= \frac{\varepsilon_0 \times
   \varepsilon_\text{ox}}{t_\text{ox}} \times A_\text{clamp}
   \end{aligned}

.. list-table::
   :header-rows: 1
   :widths: 18 52 16 14

   * - Symbol
     - Meaning
     - Value
     - Unit
   * - :math:`\tau_\text{clamp}`
     - Time constant of the clamp timer
     - result
     - s
   * - :math:`R_\text{clamp}`
     - Timer resistor, 12 × 30 kΩ ([ESD-DVDD-CDL]_)
     - 360
     - kΩ
   * - :math:`C_\text{clamp}`
     - Timer capacitance, with the MOS capacitors in inversion
     - result
     - F
   * - :math:`\varepsilon_0`
     - Permittivity of free space
     - 8.854 × 10⁻¹²
     - F/m
   * - :math:`\varepsilon_\text{ox}`
     - Relative permittivity of the gate oxide ([ESD-GF180-MODELS]_,
       ``epsrox``)
     - 3.9
     - none
   * - :math:`t_\text{ox}`
     - Thickness of the 6 V gate oxide ([ESD-GF180-MODELS]_, ``toxe``)
     - 15.2
     - nm
   * - :math:`A_\text{clamp}`
     - Total capacitor area, 8 × 10 µm × 25 µm
     - 2000
     - µm²

The oxide capacitance is
:math:`8.854 \times 10^{-12} \times 3.9 / 15.2\ \text{nm} = 2.27\ \text{fF/µm}^2`,
so :math:`C_\text{clamp} = 2.27\ \text{fF/µm}^2 \times 2000\ \text{µm}^2 =
4.5\ \text{pF}` and
:math:`\tau_\text{clamp} = 360\ \text{k}\Omega \times 4.5\ \text{pF} =
1.6\ \text{µs}`. The foundry's capacitor model gives 2.18 fF/µm² in
inversion, 4.35 pF in all, which agrees ([ESD-GF180-MODELS]_). This is a
hand estimate. The simulations on :doc:`results-hbm` use the transistor
models instead.

The estimate holds once the capacitors are in inversion. The timer node
starts at DVSS, where the capacitors are depleted and the model gives only
0.075 pF. The node therefore rises quickly to about 0.7 V, with a time
constant of 360 kΩ × 0.075 pF = 27 ns, and only then charges at the
1.6 µs rate. 0.7 V is below the
first inverter's switching voltage, so the clamp still turns on.

A human body model discharge decays with a time constant of 150 ns, ten
times shorter than 1.6 µs, so the clamp stays on for the whole event. A
supply that rises much more slowly than 1.6 µs lets the timer node follow
DVDD, so the clamp stays off in normal use (:numref:`fig-esd-clamp-timing`).
:numref:`fig-esd-hbm-pos` shows a whole simulated event.

.. figure:: figures/clamp-timing.svg
   :name: fig-esd-clamp-timing
   :alt: Two graphs of voltage. (a) In the first 100 ns of an ESD event
         DVDD jumps to 4.5 V within nanoseconds and decays with a 150 ns
         time constant; the timer node rises only to about 0.7 V to 0.8 V,
         far below DVDD, so the clamp gate follows DVDD and the clamp is
         on. (b) In a power-up over 100 µs, much slower
         than the 1.6 µs time constant, the timer node follows DVDD and the
         clamp gate stays at 0 V.

   The rail clamp timer in the first 100 ns of an ESD event and in a slow
   power-up, from the hand estimate above with an illustrative DVDD.

Discharge paths
---------------

An ESD test applies each polarity between a pin and each supply pin.
:numref:`fig-esd-paths` draws the current's path in each case, and
:numref:`fig-esd-io-gds-paths` draws the same currents on the layout of
the output drivers. :numref:`fig-esd-io-gds-ring` follows the main path of
the first case along the rails to a supply pad, and
:numref:`tab-esd-paths` lists every path.

.. figure:: figures/paths.svg
   :name: fig-esd-paths
   :alt: Four copies of the pad's protection between DVDD and DVSS, one
         per discharge mode, with the current's path drawn thick and
         arrowheads for its direction. Positive,
         PAD to DVSS: through the PMOS drain diode onto DVDD, the rail clamp
         and DVSS to ground; above 10.7 V the output NMOS also snaps back
         from PAD to DVSS. Negative, PAD to DVSS: from ground through the
         NMOS drain diode to PAD. Positive, PAD to DVDD: through the PMOS
         drain diode to the grounded DVDD. Negative, PAD to DVDD: from the
         grounded DVDD through the rail clamp to DVSS and the NMOS drain
         diode to PAD; above 9.7 V the PMOS drain also avalanches from DVDD
         to PAD.
   :width: 100%

   The current path of each discharge mode through the bidirectional pad.

.. figure:: figures/gds-paths.svg
   :name: fig-esd-io-gds-paths
   :alt: Two layouts with each diffusion coloured by its net: PAD dark red,
         DVDD magenta, DVSS green. (a) Positive discharges: in the PMOS
         drivers, red arrows run from the P+ drains across the N-well to
         its N+ ring on DVDD, and in the NMOS drivers purple arrows run
         from each drain to the sources beside it. (b) Negative
         discharges: in the NMOS drivers, red arrows run from the P+ ring
         on DVSS to the N+ drains. Grey lettering names the outer guard
         rings, which the paths diagram leaves out. The avalanche
         of the PMOS drains and the rail clamp are not drawn.
   :width: 100%

   The diode and snapback currents of :numref:`fig-esd-paths`, drawn on the
   layout of the output drivers. The red arrows are the two drain diodes
   of that figure, and the purple arrows its dashed purple path through
   the output NMOS. Its other dashed path, the PMOS avalanche, is not
   drawn.
   :ref:`esd-layout-paths` follows each one.

.. figure:: figures/gds-ring.svg
   :name: fig-esd-io-gds-ring
   :alt: The pad ends of a bidirectional pad cell, above, and a DVSS supply
         pad cell, below. Beyond the bond pads, stripes of metal 3 to 5,
         ruled in magenta for DVDD and in green for DVSS, cross both
         cells. A red path with arrowheads, in
         five numbered steps, runs from the PAD bond pad to the PMOS
         drains, onto the DVDD stripes, along them into the supply pad,
         through the clamp transistor and back to the DVSS bond pad.
   :width: 100%

   The thick red path of the panel "Positive, PAD to DVSS" in
   :numref:`fig-esd-paths`, drawn on the layout of two neighbouring cells.
   :ref:`esd-layout-ring` lists the numbered steps.

.. list-table:: Current paths through the bidirectional pad
   :name: tab-esd-paths
   :header-rows: 1
   :widths: 24 76

   * - Discharge
     - Path
   * - Positive, PAD to DVSS
     - PMOS drain diode onto DVDD, then the rail clamp to DVSS. Above
       10.7 V the output NMOS also snaps back, from the pad to DVSS
   * - Negative, PAD to DVSS
     - NMOS drain diode, forward biased, from DVSS to the pad
   * - Positive, PAD to DVDD
     - PMOS drain diode, forward biased, onto DVDD
   * - Negative, PAD to DVDD
     - The rail clamp from DVDD to DVSS, switched on as DVDD rises above
       DVSS, then the NMOS drain diode, forward biased, from DVSS to the
       pad. Above about 9.7 V the PMOS drain also conducts in avalanche,
       from DVDD to the pad

The analogue pad :cell:`asig_5p0 <gf180mcu_fd_io__asig_5p0>` has the same two diode paths, with larger
dedicated diodes, each four 150 µm² parts (600 µm² in all), and no
series resistor
([ESD-ASIG-CDL]_). Its signal reaches the core directly, so the core
circuit connected to it sees the full pad voltage.

.. _esd-limits:

TLP limits
----------

The gf180mcu design manual gives :term:`transmission line pulse <TLP>`
(TLP) measurements of each ESD device. A TLP tester applies rectangular
pulses 100 ns long with a 10 ns rise, at rising current, and measures the
voltage, and the leakage current after each one ([ESD-GF180-DRM-14-4]_,
[ESD-GF180-DRM-14-5-5]_). :numref:`fig-esd-tlp-limits` plots the measured
points of all four devices. The current at
which the device fails, the :term:`second breakdown current`, scales with
the device's width, so the manual gives it per micrometre
(:numref:`tab-esd-limits`).

.. list-table:: TLP limits of 5 V and 6 V ESD devices
   :name: tab-esd-limits
   :header-rows: 1
   :widths: 34 22 22 22

   * - Device
     - Turn-on (V)
     - Failure current (mA/µm)
     - Voltage at failure (V)
   * - N+/P-well diode [ESD-GF180-DRM-14-5-7]_
     - about 1, forward
     - 30
     - 6.7
   * - P+/N-well diode [ESD-GF180-DRM-14-5-8]_
     - about 1, forward
     - 31
     - 6.9
   * - Grounded-gate NMOS [ESD-GF180-DRM-14-5-5]_
     - 10.7, snaps back to 6.2
     - 7
     - 8
   * - Grounded-gate PMOS [ESD-GF180-DRM-14-5-6]_
     - 9.7, does not snap back
     - 5.3
     - 14.1

The 6.2 V holding voltage is the manual's table value. A straight line
through the measured points after snapback meets zero current at 5.8 V,
and the simulation uses that fit (:doc:`simulation`). The PMOS has no
snapback: its current rises steadily above its avalanche voltage, to
failure at about 14 V.

.. figure:: figures/tlp-limits.svg
   :name: fig-esd-tlp-limits
   :alt: Two graphs of TLP current per micrometre of width against voltage
         from 0 to 15 V. Top, the two diodes conduct forward from about
         1 V and reach about 28 to 30 mA/µm by 4.5 to 5.5 V; they fail at
         30 mA/µm at 6.7 V and 31 mA/µm at 6.9 V. Bottom, the grounded-gate
         NMOS blocks to 10.7 V, snaps back to about 6.8 V and rises steeply,
         its straight-line fit meeting zero current at 5.8 V; it fails at
         7 mA/µm at 8 V. The grounded-gate PMOS avalanches at 9.7 V with no
         snapback and fails at 5.3 mA/µm at 14.1 V. Dotted lines mark the
         8.5 V minimum junction breakdown and the 12 V minimum gate oxide
         breakdown.
   :width: 100%

   TLP measurements of the four 6 V ESD devices, with each device's
   failure point, read from the gf180mcu design manual.

The voltage that the protection reaches must stay below the limits of the
circuits it protects (:numref:`tab-esd-breakdown`).

.. list-table:: Breakdown voltages that bound the pad voltage
   :name: tab-esd-breakdown
   :header-rows: 1
   :widths: 50 25 25

   * - Breakdown
     - Minimum (V)
     - Typical (V)
   * - 6 V gate oxide [ESD-GF180-EP-OX]_
     - 12
     - 16
   * - N+ to P-well junction of a 6 V NMOS [ESD-GF180-EP-JN]_
     - 8.5
     - 11
   * - P+ to N-well junction of a 6 V PMOS [ESD-GF180-EP-JN]_
     - 8.5
     - 10.5

The minimum oxide breakdown is taken as the limit for the input
transistors' gates. The design manual also warns that TLP results can
differ from human body model results, because the waveforms differ
([ESD-GF180-DRM-14-4]_).

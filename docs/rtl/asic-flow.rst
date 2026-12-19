.. _rtl-asic-flow:

Place and route on gf180mcu
===========================

The RTL is placed and routed on gf180mcuD as a hard block of 2.0 mm by
3.2 mm, with its 4 KiB data SRAM built from eight of the foundry's SRAM
macros and the two frame slots of :doc:`processor-frames` from three each. LibreLane [RTL-LIBRELANE]_ runs the whole flow, from Yosys
synthesis to the sign-off checks, inside wafer.space's precheck image
[RTL-WS-PRECHECK]_, pinned by its digest, so that the tools and the PDK are
the versions that wafer.space checks a design with. The block holds the
processor and the Ethernet forwarding path of :doc:`ethernet`, but no pads
and none of the power blocks yet. It shows that the system on chip of
:doc:`index` can be built, and measures its timing and area after routing
for each processor core.

The flow
--------

:numref:`fig-rtl-asic-flow` shows the steps. ``evampire_rtl/chip.py``
writes the chip's Verilog, as for :doc:`resources`, and
``evampire_rtl/asic.py`` writes the LibreLane configuration: the clocks,
the block size, where each SRAM macro goes, and the settings of
:numref:`tab-rtl-asic-settings`. LibreLane's classic flow then synthesises
the design to the 7-track 5 V standard cells
(:library:`gf180mcu_fd_sc_mcu7t5v0`). OpenROAD [RTL-OPENROAD]_ places the
macros and the cells, builds the clock tree, routes and checks the timing.
KLayout [RTL-KLAYOUT]_ writes the GDS and checks its design rules, and
Netgen [RTL-NETGEN]_ compares it with the netlist.

.. graphviz:: asic-flow.dot
   :name: fig-rtl-asic-flow
   :caption: From the chip's Verilog to the checked layout and the results.
   :alt: Flow diagram. chip.py writes the Verilog and asic.py the
         configuration. Yosys synthesises the Verilog; OpenROAD makes the
         floorplan, places the macros and builds the power grid, then
         places the cells, builds the clock tree and routes. KLayout writes
         the GDS and checks its design rules; Netgen compares layout and
         netlist; OpenROAD checks the timing at nine corners. asic_report.py
         writes the results.

.. code-block:: sh

   make -C rtl asic      # every core, then the results in docs/rtl/asic

``make -C rtl asic`` needs Docker, and downloads the image (about 11 GB)
the first time. On a workstation with 88 threads, running the three
cores at once, each core took between about 93 minutes (SERV) and 108
minutes (PicoRV32). Of that, 40 to 45 minutes is the design-rule check,
and about 30 minutes the two timing repairs, after the clock tree and
after global routing.
The run fails if a sign-off check of :ref:`rtl-asic-signoff` fails, if
setup timing fails at the typical corner, or if hold timing fails at any
corner (LibreLane's defaults); setup at the slow and fast corners is only
reported. The ``RTL ASIC flow`` workflow on GitHub runs it for the default
core on every pull request that changes the RTL.

.. list-table:: Settings that differ from LibreLane's defaults for gf180mcuD
   :name: tab-rtl-asic-settings
   :header-rows: 1
   :widths: 32 68

   * - Setting
     - Why
   * - Block 2.0 mm × 3.2 mm
     - Room for the fourteen macros (2.93 mm²) and the logic. At 2.0 mm by
       1.5 mm, with the Ethernet path and the eight data macros alone, the
       placement was 84 % full and the clock tree's buffers could not be
       placed.
   * - ``PL_TARGET_DENSITY_PCT`` 60 %
     - The cells are packed closer than LibreLane's 40 % would put them, so
       that wires are short. At 40 % on this block each run missed 125 MHz
       at the typical corner on a different few paths, mostly wire, and long
       Metal2 runs broke the antenna rule. In a trial at 55 %, before the
       power port helpers, VexRiscv reached 124.4 MHz at the typical corner
       with the largest wire parasitics, short of 125 MHz; at 65 % the
       placer could not legalise four of its cells after the clock tree.
   * - ``PNR_SDC_FILE``, ``SIGNOFF_SDC_FILE``: ``asic_data/evampire.sdc``
     - Five clocks instead of LibreLane's one (:ref:`rtl-asic-timing`).
       ``CLOCK_PERIOD``, 20 ns, is the processor's: the 50 MHz that the
       BIOS is built for; the clock of the chip is not chosen yet.
   * - ``PDN_CFG``: LibreLane's power grid script with one connection added
     - The macros' power pins are on Metal3, which the default grid does
       not reach (:ref:`rtl-asic-power`).
   * - ``ROUTING_OBSTRUCTIONS``: Metal3, 2 µm round each macro
     - Keeps routed wires from the macros' wide Metal3 power shapes
       (rule M3.2b).
   * - ``PRIMARY_GDSII_STREAMOUT_TOOL``: KLayout
     - Magic's GDS of the macros has dozens of their inner cells as extra
       top cells, which LibreLane's render of the layout rejects.
   * - ``RUN_MAGIC_DRC``: off
     - The design-rule check is KLayout's (:ref:`rtl-asic-signoff`).
   * - ``PL_RESIZER_SETUP_SLACK_MARGIN`` 0.3 ns,
       ``PL_RESIZER_HOLD_SLACK_MARGIN`` 0.25 ns
     - Timing repair before routing aims that far inside the limits, not
       0.05 ns and 0.1 ns, so that the longer wires after routing still
       meet them: with the defaults, routing took paths of the 125 MHz
       clocks up to 0.29 ns over at the typical corner, and one hold path
       0.04 ns under at the fast one.
   * - ``RUN_POST_GRT_RESIZER_TIMING``, ``GRT_RESIZER_SETUP_SLACK_MARGIN``
       0.3 ns
     - Timing is repaired again after global routing, with the wires'
       estimated parasitics, to 0.3 ns inside the limit.
   * - ``GRT_ANTENNA_REPAIR_MARGIN`` 20 %, ``GRT_ANTENNA_REPAIR_ITERS`` 5,
       ``DRT_ANTENNA_REPAIR_ITERS`` 6
     - Antenna repair aims further below the limit, in more passes, than
       the defaults (10 %, three passes), which can leave a net just over
       its limit.
   * - ``RUN_HEURISTIC_DIODE_INSERTION``, ``HEURISTIC_ANTENNA_THRESHOLD``
       200 µm
     - A diode beside each sink of a net longer than 200 µm, placed before
       routing (:ref:`rtl-asic-signoff`).
   * - ``ERROR_ON_SYNTH_CHECKS``: off for VexRiscv
     - Three wires in its Verilog are never driven; ``asic.py`` checks the
       synthesis instead (:ref:`rtl-asic-signoff`).

Floorplan
---------

:numref:`fig-rtl-asic-floorplan` shows the block for each core. The eight
data macros sit in two rows of four, 60 µm from the bottom and left edges
and 40 µm apart; above them, the receive slot's three macros fill a row,
then the transmit slot's three. The logic fills the strip above the macros
and the channels between them. Each macro,
:cell:`sram512x8m8wm1 <gf180mcu_fd_ip_sram__sram512x8m8wm1>`, is
431.86 µm by 484.88 µm (its LEF), and has all its signal pins on Metal2
along its bottom edge.

.. figure:: asic/floorplan.svg
   :name: fig-rtl-asic-floorplan
   :alt: Three rectangles of 2.0 by 3.2 millimetres, one per core:
         VexRiscv, SERV and PicoRV32. In each, orange SRAM macros fill the
         lower two thirds: two rows of four, then two rows of three. Blue
         squares, darker where there are more logic cells, cover the strip
         above the macros and the channels between and round them.

   The block of each core: the SRAM macros, and the logic cells in each
   50 µm square.

``Gf180Sram`` (``evampire_rtl/sram.py``) turns the macros into one 32-bit
memory on the processor's Wishbone bus. Each macro holds 512 words of 8
bits, so a row of four macros, one per byte lane, holds 512 32-bit words,
and the second row the next 512. The resource report gives the area of
these and of the other ways to build the memory (:ref:`rtl-sram-macros`).

Access to the SRAM
------------------

The macros are synchronous: at the rising edge of their clock, with chip
enable ``CEN`` low, they read the word at ``A`` onto ``Q``, or, with
``GWEN`` low, write ``D`` into it, only in the bits whose ``WEN`` is low.
:numref:`fig-rtl-asic-sram-access` shows a write and a read through the
wrapper. A request is sampled at one edge, which starts the macro access,
and ``ack`` follows in the next cycle, when read data is on ``Q``. The
byte-select lines drive ``WEN``, so a byte write costs nothing extra.

.. wavedrom::
   :name: fig-rtl-asic-sram-access
   :caption: A write and then a read through the SRAM wrapper. Each takes
             two clock cycles; the macro samples at the first edge.
   :alt: Timing diagram. During the write, cyc and stb are high, we is
         high, CEN and GWEN are low, the address is A1 and the data D1;
         ack goes high in the second cycle. During the read, cyc and stb are
         high, we is low, CEN is low and GWEN high, the address is A2; Q
         shows the word at A2 from the second cycle, with ack high.

   { "signal": [
       { "name": "clk",     "wave": "p......" },
       { "name": "cyc, stb", "wave": "01.01.0" },
       { "name": "we",      "wave": "x1.x0.x" },
       { "name": "adr",     "wave": "x3.x4.x", "data": ["A1", "A2"] },
       { "name": "dat_w",   "wave": "x3.x...", "data": ["D1"] },
       { "name": "CEN",     "wave": "10.10.1" },
       { "name": "GWEN",    "wave": "x0.x1.x" },
       { "name": "Q",       "wave": "x....5.", "data": ["word at A2"] },
       { "name": "ack",     "wave": "0.10.10" }
     ],
     "config": { "hscale": 1 }
   }

``CEN`` stays low for the whole request, ``ack`` cycle included: the macro
samples its inputs a little after the clock edge, so an enable that rose at
the edge would cut the access short. Repeating the same read or write in
the ``ack`` cycle changes nothing. ``CEN`` is high whenever the bus has no
request, as in reset, when the processor makes none; this matters because
the macro only starts working after ``CEN`` has once fallen from high.
``rtl/tests/test_sram_macros.py`` simulates the wrapper with Icarus Verilog
[RTL-ICARUS]_ against the PDK's model of the macro, and writes and reads
back words and single bytes. Icarus Verilog ignores the model's timing
checks (its ``specify`` block), so the simulation checks the data and the
byte lanes, and the static timing analysis of :ref:`rtl-asic-timing` checks
the timing.

.. _rtl-asic-power:

Power grid
----------

:numref:`fig-rtl-asic-power` shows how power reaches the cells and the
macros. LibreLane's grid for gf180mcuD has vertical straps on Metal4 and
horizontal straps on Metal5, and joins the Metal4 straps through stacks of
vias to the Metal1 rail along each row of cells. Over a macro it joins
only Metal4 to Metal5, but the macro's ``VDD`` and ``VSS`` pins are
mostly on Metal3, with a few shapes on Metal1 and Metal2 and none on
Metal4, so that grid alone leaves every macro unpowered.
``rtl/evampire_rtl/asic_data/pdn_cfg.tcl`` is LibreLane's script with one
addition: vias from each Metal4 strap that crosses a macro down to the
macro's Metal3 power shapes.

.. graphviz:: asic-power.dot
   :name: fig-rtl-asic-power
   :caption: The power grid, and where the cells and the SRAM macros join
             it. The dashed connection is the one added to LibreLane's grid.
   :alt: Diagram of layers. Metal5 horizontal straps connect through vias
         to Metal4 vertical straps. Metal4 connects through a via stack to
         the Metal1 cell rails, which feed the standard cells. A dashed
         connection of Metal3 to Metal4 vias joins Metal4 to the SRAM
         macro's VDD and VSS pins on Metal3.

.. _rtl-asic-signoff:

Sign-off checks
---------------

:numref:`tab-rtl-asic-results` gives the results of each core. The block
passes the design-rule check, the comparison of layout and netlist (LVS)
and the antenna check for all three cores. ``asic.py`` fails a run in
which any of these counts is not 0.

.. csv-table:: Results after routing, by processor core
   :name: tab-rtl-asic-results
   :file: asic/results.csv
   :header-rows: 1

The logic cells and area count every cell that is not fill, a tap, an end
cap or a macro. That includes the memories that stay as flip-flops
(:doc:`resources`), such as SERV's register file, and the buffers that
placement, timing repair and the clock tree add. So
they are larger than the logic of :numref:`tab-rtl-resources-summary`,
which leaves every memory out. The setup slack at each process corner is
the worst over the three wiring extractions (minimum, nominal and maximum
parasitics), and the hold slack is the worst over all nine corners.

The logic cells include the antenna diodes. The antenna rule limits the
metal joined to a transistor's gate while the chip is made, as a ratio of
the metal's area to the gate's: on Metal2 a fixed 400. OpenROAD's repairs,
after global routing and in detailed routing, left a net or two over it
on the 3.2 mm block whatever their settings: on SERV, a straight Metal2
run of about 160 µm to one flip-flop's input, at 1.09 times the limit.
The diodes those repairs add join such a net above Metal2, so they do not
count against its Metal2 run, and once a net has one the repair adds no
jumper. A diode beside each sink of a net longer than 200 µm, placed
before routing, joins the net at the sink and cleared every violation in
trial runs: about 20 000 diodes on VexRiscv and 22 500 on PicoRV32, about
0.1 mm². At 300 µm, with about half as many, one of VexRiscv's nets was
still left, from a register of the processor's clock to its synchroniser
in the 125 MHz clock.

The design-rule check is KLayout's run of the PDK's rule deck, the check
that wafer.space's precheck runs. Magic's design-rule check, which
LibreLane also runs by default, reports about twenty thousand errors
inside the foundry's SRAM macros, where KLayout's deck reports none, and
takes about 12 minutes for it, so it is turned off. Outside the macros, a
routed Metal3 wire must keep further from a macro's wide Metal3 shapes than
from an ordinary edge (rule M3.2b), which the 2 µm keep-out of
:numref:`tab-rtl-asic-settings` ensures.

VexRiscv's Verilog, as LiteX's ``pythondata-cpu-vexriscv`` ships it, uses
three wires that nothing drives: a flag for compressed instructions, which
the ``minimal`` variant does not have, and the two bits of the vectored
interrupt mode of ``mtvec``. Yosys's first check, on the design as read,
reports them; optimisation removes them with the logic that reads them,
and Yosys's checks after synthesis report nothing. LibreLane can only stop
on every problem of the first check or on none, so for VexRiscv
``asic.py`` stops on any problem other than these three wires, and on any
problem after synthesis, instead.

.. _rtl-asic-timing:

Timing
------

The block has five clocks, which ``asic_data/evampire.sdc`` declares:
the processor's clock, at 20 ns, three Ethernet clocks at 8 ns
(125 MHz), the transmit clock and each port's receive clock, and the USB
serial port's clock at 20.8 ns (48 MHz, :doc:`usb-serial`). Every
crossing between them goes through synchronisers or the rate-matching
buffers, so the constraints declare them unrelated, and no path between
two of them is timed. The pins of the processor's UART, SPI flash and
MDIO get 20 % of the processor's period on either side, as LibreLane's
own constraints do. The RGMII pins are not timed: what RGMII asks of them
is the skew between each port's clock and data at the chip's pins, which
the pads will set, and the block has none (:ref:`rtl-ethernet`). Nor
are the pins of the CC lines, the power ports and the USB serial port:
their inputs come through two-flip-flop synchronisers, and their outputs
drive analogue circuits that are not designed yet.

OpenROAD checks the timing at the nine corners of
:numref:`tab-rtl-asic-corners`: three process, temperature and voltage
corners of the standard cells and the macros, each with three extractions
of the wiring. :numref:`fig-rtl-asic-timing` shows the worst setup slack,
over all five clocks, at each process corner.

.. list-table:: The timing corners of LibreLane for gf180mcuD
   :name: tab-rtl-asic-corners
   :header-rows: 1
   :widths: 20 25 20 35

   * - Corner
     - Process
     - Temperature
     - Supply
   * - tt
     - typical
     - 25 °C
     - 5.0 V
   * - ss
     - slow
     - 125 °C
     - 4.5 V
   * - ff
     - fast
     - −40 °C
     - 5.5 V

.. figure:: asic/timing.svg
   :name: fig-rtl-asic-timing
   :alt: Bar chart of setup slack in nanoseconds for VexRiscv, SERV and
         PicoRV32 at three corners. At the typical and fast corners every
         core has positive slack; at the slow corner the bars fall below
         zero.

   Worst setup slack of each core at each process corner, over the
   processor's 20 ns clock, the Ethernet clocks' 8 ns and the USB clock's
   20.8 ns.

A negative slack means the path is too slow for its clock.
:numref:`tab-rtl-asic-results` gives, for the slow and typical corners,
the fastest clock that the processor's paths meet, the fastest that
every Ethernet clock's paths meet and the fastest that the USB clock's
paths meet, from OpenROAD's report of each clock; the targets are
50 MHz, 125 MHz and 48 MHz. Hold slack is positive at every
corner for every core. The macros themselves are
not the limit: their Liberty files give a shortest cycle of 6.6 ns at the
typical corner and 11.9 ns at the slow one.

The counts of pins over their capacitance and slew limits in
:numref:`tab-rtl-asic-results` are warnings, not sign-off failures.
LibreLane's configuration for gf180mcuD limits every net to 0.2 pF, but
the clock pin of each macro alone is 0.298 pF (its Liberty file), so the
clock nets to the macros exceed it whatever drives them. The clock buffers
that drive them, :cell:`clkbuf_16 <gf180mcu_fd_sc_mcu7t5v0__clkbuf_16>`,
are rated to 3.8 pF.

Alternatives
------------

* **LibreLane installed directly, or OpenLane 2.** Either runs the same
  steps, but the tool and PDK versions would then be chosen here rather
  than by the image that wafer.space checks designs with.
* **Flip-flops for the data SRAM.** No macros, so no power-grid or
  routing changes, but 2.086 mm² of flip-flops alone against 1.675 mm² of
  macros (:doc:`resources`), before the multiplexers that read them.
* **Smaller macros.** The 64, 128 and 256-word macros
  (:numref:`tab-rtl-sram-macros`) store a bit in more area than the
  512-word one, so eight 512-word macros are the cheapest 4 KiB.
* **Magic as the design-rule check.** It disagrees with KLayout's deck
  inside the foundry's own macros, and wafer.space's precheck uses
  KLayout.

Open questions
--------------

* The clock of the chip. At 20 ns the typical and fast corners pass and
  the slow corner, at 125 °C, does not; whether the chip must meet timing
  at 125 °C depends on where it is used.
* The Ethernet path at the slow corner. It meets 125 MHz at the typical
  and fast corners, but not at the slow one
  (:numref:`tab-rtl-asic-results`). If the chip must forward at
  1000 Mbit/s at 125 °C, the forwarding logic needs shorter paths, with
  more register stages.
* The core voltage. The flow uses the 5 V standard cells and macros; the
  3.3 V ones are slower (the macros' shortest cycle is 9.2 ns at the
  typical 3.3 V corner).
* Whether the 0.2 pF limit should apply to the clock nets of the macros,
  whose pins alone exceed it.
* The size of the block, which is not yet the smallest that routes.

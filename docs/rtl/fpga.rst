.. _rtl-fpga:

FPGA prototype
==============

The system on chip of :doc:`index` runs on a SQRL Acorn CLE-215+, an M.2
card with a Xilinx Artix-7 200T FPGA, at fpgas.online [RTL-FPGAS-ONLINE]_.
It is the same ``EvampireSoC`` as in the simulation and on the chip, at the
chip's 50 MHz clock, and it boots its BIOS from an SPI flash on all three
processor cores. The bitstream is built with openXC7 [RTL-OPENXC7]_, an
open-source flow, and CI builds it for every core; a run on a board needs
a claim on a shared board, so it is run by hand and its UART text kept in
the repository.

The board
---------

fpgas.online's welland site keeps several Acorn cards, each in an M.2 slot
of a Raspberry Pi 5 that anyone may use over ssh, with a camera over the
card. :numref:`fig-rtl-fpga-setup` shows how a run reaches the FPGA. The
Pi loads the FPGA over JTAG on its header and reads its UART on its own
serial port; two spare pins of the card's P2 header go to two more of the
Pi's GPIOs. The card's flash holds the site's own design, which the FPGA
loads at reset: a run loads the FPGA's configuration memory only, and
never writes the flash.

.. graphviz:: fpga-setup.dot
   :name: fig-rtl-fpga-setup
   :caption: A run on an Acorn at fpgas.online, from the workstation to the
             FPGA.
   :alt: Diagram. The workstation, running fpga.py and acorn.py, claims a
         board through the fpgas.online broker and reaches the Raspberry Pi
         5 over ssh. The Pi connects to the Acorn's Artix-7 200T over JTAG on
         GPIO 10, 9, 11 and 8, a UART on GPIO 14 and 15 to the FPGA's J2 and
         K2, two spare pins from GPIO 3 and 4 to J5 and H5, and PCIe. A
         camera over the card streams video back. The card's flash, which
         holds the site's design, loads the FPGA at reset.

``rtl/evampire_rtl/acorn.py`` follows the site's steps for loading a
design [RTL-FPGAS-ONLINE]_. It claims a free Acorn through the site's
broker, which refuses a board that somebody is using, and copies the
bitstream to the Pi. It takes the card off the PCIe bus, which loading
would otherwise crash, and loads the FPGA with ``openFPGALoader``, reading
the UART from before the load ends. After a few BIOS commands it loads the site's own
design back, puts the card back on the bus, deletes its file and releases
the claim. It does that on every exit, an interrupted or failed run
included, and a run ends well within its claim.

Inside the FPGA
---------------

:numref:`fig-rtl-fpga-inside` shows what the FPGA holds. A PLL makes the
50 MHz system clock from the card's 200 MHz oscillator. The UART is on
the pins that the site wires to the Pi, J2 and K2, and the four user LEDs,
which the camera shows, run a LED chaser. The spare pin J5 carries a
heartbeat, bit 24 of a counter on the system clock, and H5 is high once
the system clock domain is out of reset. The Pi times the heartbeat's
edges, which gives the system clock without the UART: 2\ :sup:`24` cycles
between edges 0.3356 s apart is 50.0 MHz.

.. graphviz:: fpga-inside.dot
   :name: fig-rtl-fpga-inside
   :caption: The FPGA's contents: the system on chip, its clock, and the
             program's flash in block RAM.
   :alt: Diagram. The card's 200 MHz oscillator feeds a PLL that makes the
         50 MHz system clock of EvampireSoC, which holds the processor, SRAM,
         UART and SPI flash interface. The SPI flash interface connects over
         chip select, clock, MOSI and MISO to RomFlash, the program in block
         RAM. The SoC also drives the UART pins K2 and J2 to the Pi, the
         four user LEDs, and the heartbeat and running pins J5 and H5.

The program is in an SPI flash, as on the chip (:doc:`spi-flash`); on the
FPGA that flash is inside the design, between the SPI flash interface and
``RomFlash``, on internal wires.

The flash in block RAM
----------------------

The simulation's flash is LiteSPI's pin-level model of a flash
[RTL-LITESPI]_, which reads its memory without a clock, through two ports.
On the FPGA that becomes distributed RAM and a wide multiplexer: with it,
the system clock of the whole design reached only 35.8 MHz. ``RomFlash``
(``rtl/evampire_rtl/flash_rom.py``) holds the same data in block RAM with a
clocked read port, and answers what the system on chip sends: the read
command 0x03, a 24-bit address, then data for as long as chip select stays
low.

:numref:`fig-rtl-fpga-romflash` shows how it meets the timing of LiteSPI's
model with a read port that takes one system clock. The port is given the
address while the last address bit arrives, so the first byte is ready on
the next clock, and the following address while each byte is sent, so the
next byte is always ready. LiteSPI's interface reads it correctly with an
SPI clock of 4 or more system clocks, the system on chip's smallest SPI
clock divisor (:doc:`spi-flash`). ``rtl/tests/test_spiflash.py`` reads words through
LiteSPI's real PHY from both models and checks that the data and the clock
cycles of every read are the same.

.. wavedrom::
   :name: fig-rtl-fpga-romflash
   :caption: RomFlash at the end of the address: the read port takes the
             address with the last address bit and the next address while
             the byte goes out. The SPI clock is 4 system clocks here.
   :alt: Timing diagram. The system clock runs at four times the SPI clock.
         MOSI carries the last address bit A0 into a rising SPI clock edge.
         On that edge the read port's address becomes the byte's address,
         and one system clock later the port's data holds the byte while
         the port's address moves on to the next one. MISO then carries the
         byte's bit 7, and bit 6 after the falling edge that follows the
         next rising edge.

   { "signal": [
       { "name": "sys clk", "wave": "p..............." },
       { "name": "SPI clk", "wave": "0.1.0.1.0.1.0.1." },
       { "name": "MOSI",    "wave": "3...x...........", "data": ["A0"] },
       { "name": "port address", "wave": "x.45............", "data": ["n", "n+1"] },
       { "name": "port data", "wave": "x..45...........", "data": ["byte n", "byte n+1"] },
       { "name": "MISO",    "wave": "1...6....6...6..", "data": ["bit 7", "bit 6", "bit 5"] }
     ],
     "config": { "hscale": 1 }
   }

Changes to the open flow
------------------------

openXC7's place and route, ``nextpnr-xilinx``, is from 2024, and the
Yosys of the OSS CAD Suite is the dated build that the resource report
uses. :numref:`tab-rtl-fpga-changes` lists what ``rtl/evampire_rtl/fpga.py``
changes in LiteX's build for them.

.. list-table:: Changes to LiteX's openXC7 build
   :name: tab-rtl-fpga-changes
   :header-rows: 1
   :widths: 38 62

   * - Change
     - Why
   * - LiteX's SDR registers as plain flip-flops
     - On a 7-series part they become IDDR and ODDR cells, which must sit at
       a pad; the SPI flash wires are inside the FPGA.
   * - Flatten before synthesis, without ``$scopeinfo`` cells
     - Yosys keeps flattened modules' names in these cells, which drive
       nothing and which ``nextpnr-xilinx`` cannot place.
   * - No state machine extraction
     - Yosys's extraction stops on PicoRV32 with an internal assertion; it
       only re-encodes state machines.
   * - nextpnr's target clock 50 MHz, not 200 MHz
     - ``nextpnr-xilinx`` checks every clock against one target, and LiteX
       gives it the highest constraint, the oscillator's.

.. _rtl-fpga-firmware:

Firmware on the board
---------------------

The Acorn has no Ethernet, so the firmware build (``fpga.py --firmware c``
or ``rust``) wires both Ethernet ports inside the FPGA, each one's output
to the other's input, and puts the transceiver models of :doc:`ethernet`
on the MDIO line, as the simulation does (:numref:`fig-rtl-fpga-loopback`).
The ports transmit on the system clock and receive on the system clock
delayed by a quarter of a cycle, which the FPGA's PLL makes, as a
transceiver's internal delay puts its receive clock in the middle of the
data. On the system clock itself the receive side would sample the pins as
the transmit side's double-data-rate multiplexers switch them: the
simulation resolves that race the same way every time, but the board did
not, and no frame came back. The flash holds the BIOS and, 64 KiB in, the
firmware, which the BIOS boots (:doc:`firmware`).

.. graphviz:: fpga-loopback.dot
   :name: fig-rtl-fpga-loopback
   :caption: The firmware build on the Acorn: the flash with the BIOS and
             the firmware, and the Ethernet ports and transceiver models
             inside the FPGA.
   :alt: RomFlash, holding the BIOS at 0 and the firmware at 64 KiB, feeds
         the processor over SPI. The processor writes to the UART to the
         Pi on K2 and J2, and to the registers ethphy_mdio and ethernet
         control. Those drive MDC and MDIO to the transceiver models at
         addresses 1 and 2, and forward and speed to both ports, A and B,
         whose outputs are wired to each other's inputs.

``RomFlash`` keeps each part of the flash that holds data, the BIOS and
the firmware, in a memory of its own, and reads 0xff between them without
one. As one memory of about 70 000 bytes, most of them the 0xff of the
gap, it took 17 block RAMs, and the Acorn printed nothing at all, though
the same design runs in Verilator; as two it takes 7 and 5 smaller ones,
and both firmwares run. :numref:`lst-rtl-fpga-firmware` is what the board
printed with the C firmware, its LLDP and its ARP and ping self-tests
included (:doc:`firmware`). The ARP and ping replies it printed are those
of the firmware's Python reference, byte for byte, the ARP reply padded
with zeros to the 60 bytes of the shortest frame, and the Rust firmware's
run printed the same lines.

.. literalinclude:: fpga/firmware-c.txt
   :name: lst-rtl-fpga-firmware
   :caption: The UART of an Acorn running the C firmware with VexRiscv,
             from the BIOS's boot to the firmware's self-tests.
   :language: text
   :start-at: --=========== Initialization

Results
-------

:numref:`tab-rtl-fpga-results` gives each core's build and its run on an
Acorn. Every core boots: its BIOS checks its own image in the flash, prints
the processor at 50 MHz, gives its prompt and answers ``ident`` and
``help``. Its reads from the flash are about 50 times as fast as in the
simulation, which runs at 1 MHz (:doc:`spi-flash`): the same number of
cycles at 50 times the clock.

.. csv-table:: Builds and runs on an Acorn CLE-215+, by processor core
   :name: tab-rtl-fpga-results
   :file: fpga/results.csv
   :header-rows: 1

:numref:`lst-rtl-fpga-uart` is what the default core printed. The
identifier reads ``-`` on the board and in the simulation alike.

.. literalinclude:: fpga/uart-vexriscv.txt
   :name: lst-rtl-fpga-uart
   :caption: The UART of an Acorn running the system on chip with VexRiscv.
   :language: text

.. code-block:: sh

   make -C rtl fpga          # every core's bitstream
   make -C rtl fpga-boards   # and a run of each on an Acorn
   make -C rtl fpga-firmware # both firmwares, built and run on an Acorn

``make -C rtl fpga`` downloads openXC7 and builds the Acorn's chip
database the first time, which takes about ten minutes, then each core in
two to six minutes. ``make -C rtl fpga-boards`` needs the site's ssh
set-up, which ``acorn.py`` describes; a load takes about a minute and a
half.

Alternatives
------------

* **Vivado.** Xilinx's own tools meet timing more easily, but they are not
  open source and need an account to download, which CI cannot have.
* **The site's other boards.** Its Arty A7 and NeTV2 boards are not
  offered (their checks fail or they are missing). Its Fomu and Tiny Tapeout FPGA boards carry
  an iCE40UP5K with 5280 logic cells, which leaves little room for the
  Ethernet blocks; the Acorn's FPGA has 215 360, about 40
  times as many [RTL-XILINX-DS180]_.
* **The card's own flash.** Writing the program there would replace the
  site's design, which every other visitor relies on.
* **LiteSPI's model at a lower clock.** With it the design reached
  35.8 MHz, so the system clock would have to come down, set by a stand-in
  for the flash rather than by the design.

Open questions
--------------

* Whether a run on a board can be part of CI, which needs a claim on a
  shared board from an automated job.
* The identifier that ``ident`` prints, ``-`` on the board and in the
  simulation alike, where it should be the system on chip's name.

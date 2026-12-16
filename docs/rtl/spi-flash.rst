.. _rtl-spi-flash:

Program in SPI flash
====================

The processor runs its program in place from an external SPI NOR flash
chip, which ``EvampireSoC`` maps into the address space at ``0x20000000``
(:ref:`req-processor`). LiteSPI [RTL-LITESPI]_ turns each word the
processor reads there into a read command on four pins, so the chip needs
no memory for its program. The price is time: every instruction comes over
one serial data line, at a few hundred system clock cycles a word.

Pins and the read command
-------------------------

:numref:`tab-rtl-spi-flash-pins` lists the four pins. The flash's
write-protect and hold pins are tied high on the board, since the design
uses one data line each way. The reference part is a 16 MiB W25Q128JV, as
LiteSPI describes it. The design uses only the plain read command,
``0x03``, which SPI NOR flash chips share.

.. list-table:: SPI flash pins
   :name: tab-rtl-spi-flash-pins
   :header-rows: 1
   :widths: 20 20 60

   * - Pin
     - Direction
     - Use
   * - ``cs_n``
     - Output
     - Chip select, low for the length of one command
   * - ``clk``
     - Output
     - SPI clock, the system clock divided by an even number of at least 4
   * - ``mosi``
     - Output
     - Command and address to the flash
   * - ``miso``
     - Input
     - Data from the flash

:numref:`fig-rtl-spi-flash-read` shows one read. With chip select low, the
chip sends the command byte and then a 24-bit address on MOSI, changing it
on each falling edge of the clock, and the flash samples it on the rising
edges. The flash then sends the data from that address on MISO in the same
way, changed on falling edges and sampled by the chip on rising edges, for
as long as chip select stays low.

.. wavedrom::
   :name: fig-rtl-spi-flash-read
   :caption: A read from the SPI flash: command 0x03, a 24-bit address,
             then data. Each phase is drawn shorter than its 8, 24 and 32
             clocks.
   :alt: Timing diagram with four signals. CS_N falls at the start and
         rises at the end. CLK runs throughout. MOSI carries the command
         byte 0x03, then the 24-bit address. MISO is idle until then, and
         after the address carries the data, 32 clocks per word.

   { "signal": [
       { "name": "cs_n", "wave": "10.................1" },
       { "name": "clk",  "wave": "0n.................l" },
       { "name": "mosi", "wave": "x3....4.......x....x",
         "data": ["command 0x03", "address, 24 bits"] },
       { "name": "miso", "wave": "z.............5....z",
         "data": ["data, 32 bits"] }
     ],
     "config": { "hscale": 1 }
   }

Time per word
-------------

The processor has no cache, so every instruction and every constant comes
from the flash. :numref:`tab-rtl-spi-flash-cycles` gives the system clock
cycles for one 32-bit read, measured in the read tests
(``rtl/tests/test_spiflash.py``, which checks them). A read at the address
after the last one
continues the same command with 32 more clocks. A read anywhere else
starts a new command, which first sends 32 bits of command and address
(:numref:`fig-rtl-spi-flash-burst`). LiteSPI holds chip select low for up
to 256 system clock cycles after a read, waiting for the next address; a
read that comes later also starts a new command. The processors here ask
for their next word well within that time.

.. wavedrom::
   :name: fig-rtl-spi-flash-burst
   :caption: Two reads in a row: at the next address the flash carries on
             sending (top); at any other address the chip starts a new
             command (bottom). Lengths are not to scale.
   :alt: Two timing diagrams. In the top one, chip select stays low and
         MISO carries word n and then word n+1 straight after it. In the
         bottom one, chip select goes high after word n and low again, MOSI
         sends the command 0x03 and a new address, and only then does MISO
         carry word m.

   { "signal": [
       ["Next address",
         { "name": "cs_n", "wave": "0..............." },
         { "name": "mosi", "wave": "x..............." },
         { "name": "miso", "wave": "5...5...z.......",
           "data": ["word n", "word n+1"] }
       ],
       {},
       ["Other address",
         { "name": "cs_n", "wave": "0...10.........." },
         { "name": "mosi", "wave": "x....3.4...x...." ,
           "data": ["0x03", "address m"] },
         { "name": "miso", "wave": "5...z......5...z",
           "data": ["word n", "word m"] }
       ]
     ],
     "config": { "hscale": 1 }
   }

.. list-table:: System clock cycles for one 32-bit read from the flash
   :name: tab-rtl-spi-flash-cycles
   :header-rows: 1
   :widths: 20 40 40

   * - Divisor
     - Next address
     - Any other address
   * - 4
     - 131
     - 274
   * - 8
     - 259
     - 530

A program that runs straight on fetches about one instruction per 131
cycles at divisor 4, and a branch costs a fresh command. At a system clock
:math:`f`, the processor therefore runs at most about

.. math::

   R = \frac{f}{N}

instructions per second, with the symbols of :numref:`tab-rtl-spi-flash-rate`:

.. list-table:: Symbols of the instruction rate
   :name: tab-rtl-spi-flash-rate
   :header-rows: 1
   :widths: 15 60 25

   * - Symbol
     - Meaning
     - Unit
   * - :math:`R`
     - Highest instruction rate
     - instructions/s
   * - :math:`f`
     - System clock frequency
     - Hz
   * - :math:`N`
     - System clock cycles per instruction fetched, 131 to 274 at divisor 4
       (:numref:`tab-rtl-spi-flash-cycles`)
     - cycles

For example, at :math:`f = 50` MHz, :math:`R` is between
:math:`50 \times 10^6 / 274 \approx 0.18` and
:math:`50 \times 10^6 / 131 \approx 0.38` million instructions per second.
The processor's clock is not decided (:ref:`req-processor`), so this is a
limit for each candidate clock, not a figure for the chip.

Clock divisor
-------------

The SPI clock is the system clock divided by an even number of at least 4.
At 2, the flash model in the simulation answers one system clock after the
falling edge of the SPI clock, on the very edge where LiteSPI samples it,
and reads come back one bit late; a test checks that this still happens,
so that the limit can be lowered if it stops. A real flash answers after a
delay that its datasheet gives, so whether the chip can run at 2 depends on
that delay and on the delays of the chip's pads.

The LiteX BIOS normally lowers the divisor at start-up until reads from the
flash fail. The processor runs from the same flash, so its own instruction
fetches would fail first; ``EvampireSoC`` turns that step off
(``SPIFLASH_SKIP_FREQ_INIT``).

Simulation
----------

The Verilator simulation connects LiteSPI's pins to LiteSPI's pin-level
model of a SPI NOR flash, which holds the BIOS. The real interface logic
and its timing are therefore what the boot test exercises
(:ref:`rtl`). The build runs twice: first to compile the BIOS, then to
build the simulation with the model holding it, and it checks that both
passes give the same BIOS.

Alternatives
------------

* **A ROM on the chip.** The BIOS is 23.0 to 24.1 KiB, depending on the
  core. Built from flip-flops at 63.66 µm² a bit (:ref:`rtl-sram-macros`),
  a ROM of that size takes 12.0 to 12.5 mm². It needs no flash chip and
  runs at the full clock, but it fixes the program at manufacture.
* **SRAM loaded from the flash at power-up.** The same BIOS in the
  foundry's SRAM macros takes 48 to 52 macros, tiled as the resource report
  tiles a memory, or 9.8 to 10.5 mm², plus a small boot loader. The
  program then runs at the full clock.
* **Four data lines (quad SPI).** Reading four bits per clock cuts the
  time per word about fourfold, for two more pins.
* **A small instruction cache.** A few hundred bytes would let loops run
  without going back to the flash, at the cost of memory on the chip.

The program is kept in the flash because both on-chip choices cost far
more die area than the whole system on chip without them, about 2 mm².

Open questions
--------------

* Whether the processor needs a small instruction cache, or four data
  lines, to meet the deadlines of its software, such as the USB Power
  Delivery reply time (:ref:`usbpd-goodcrc-deadline`).
* Whether the chip's pads and the flash allow a divisor of 2.
* Whether the four SPI flash pins fit on the chip beside the Ethernet pins
  (:doc:`../ethernet/rgmii/io-cells`).

.. _rtl:

RTL
===

The digital logic of evampire is written in Migen [RTL-MIGEN]_, a
hardware description language embedded in Python, and assembled into a
system on chip with LiteX [RTL-LITEX]_. The source is in the ``rtl/``
folder of the repository. It holds the processor of
:doc:`../architecture/index` with its data memory, a UART, the
interface to the SPI flash that holds its program (:doc:`spi-flash`),
and the forwarding path between the two Ethernet ports
(:doc:`ethernet`). Every
change is
simulated with Verilator [RTL-VERILATOR]_, which compiles the generated
Verilog into a fast cycle-based simulation, runs on an FPGA board at
fpgas.online (:doc:`fpga`), and is placed and routed on gf180mcu
(:doc:`asic-flow`).

Source tree
-----------

:numref:`tab-rtl-source` lists the parts of ``rtl/``. The project is a uv
[RTL-UV]_ project, so ``uv`` installs the exact versions of Migen and LiteX
that the lock file records, and Python 3.12, which ``.python-version``
names.

.. list-table:: Parts of the rtl folder
   :name: tab-rtl-source
   :header-rows: 1
   :widths: 30 70

   * - Path
     - Contents
   * - ``pyproject.toml``, ``uv.lock``, ``.python-version``
     - The Python packages, each LiteX package pinned to one upstream
       commit.
   * - ``evampire_rtl/soc.py``
     - ``EvampireSoC``: the processor, its data memory, a UART and the SPI
       flash interface, on any LiteX platform.
   * - ``evampire_rtl/sim.py``
     - The Verilator target: builds the SoC as a simulation binary, with a
       flash model holding the BIOS, and runs it until a given text appears
       on the UART.
   * - ``evampire_rtl/chip.py``
     - The chip target: writes the SoC as plain Verilog with the chip's
       pins, for the resource report and the place and route, with the
       data SRAM built from the foundry's SRAM macros.
   * - ``evampire_rtl/ethernet/``
     - The two RGMII ports and the forwarding path between them
       (:doc:`ethernet`), and the processor's own receive and transmit
       paths (:doc:`processor-frames`).
   * - ``evampire_rtl/power/``
     - The timing helpers of each CC line of the USB Type-C port, and a
       model of a USB Power Delivery packet on the line
       (:doc:`cc-helpers`); the measurements, the power switches and the
       Power over Ethernet start-up sequencer (:doc:`power-ports`).
   * - ``evampire_rtl/usb/``
     - The USB serial port's bit-level helpers and a model of USB packets on
       the line (:doc:`usb-serial`).
   * - ``firmware/``, ``evampire_rtl/firmware.py``
     - The firmware, in C and in Rust, and its build (:doc:`firmware`).
   * - ``evampire_rtl/sram.py``
     - ``Gf180Sram``: the data SRAM as eight SRAM macros behind a Wishbone
       slave (:doc:`asic-flow`).
   * - ``evampire_rtl/asic.py``, ``asic_data/pdn_cfg.tcl``
     - The place and route: the LibreLane configuration and its power grid
       script, run in wafer.space's precheck image (:doc:`asic-flow`).
   * - ``evampire_rtl/asic_report.py``
     - The results of the place and route, for ``docs/rtl/asic``.
   * - ``evampire_rtl/fpga.py``, ``evampire_rtl/flash_rom.py``
     - The FPGA target: the SoC on a SQRL Acorn with openXC7, and the
       program's flash in block RAM (:doc:`fpga`).
   * - ``evampire_rtl/acorn.py``, ``evampire_rtl/fpga_report.py``
     - A run on an Acorn at fpgas.online, and its results for
       ``docs/rtl/fpga``.
   * - ``evampire_rtl/resources.py``
     - The resource report: memories and logic on gf180mcu
       (:doc:`resources`).
   * - ``evampire_rtl/pdk.py``
     - Downloads the gf180mcu PDK libraries into ``build/pdk``.
   * - ``evampire_rtl/deps.py``
     - Downloads the pinned RISC-V GCC [RTL-XPACK-GCC]_, the OSS CAD Suite
       with the Yosys that the resource report runs [RTL-YOSYS]_, and the C
       library source (picolibc [RTL-PICOLIBC]_) that the pinned LiteX
       package does not carry, into ``build/deps``.
   * - ``budgets.toml``
     - The most memory and logic allowed for each core.
   * - ``tests/``
     - The tests, run with ``pytest``.
   * - ``Makefile``
     - ``make test`` runs every test; ``make sim CPU=<core>`` builds one
       core and runs it to the BIOS prompt; ``make resources`` measures
       every core against its budget; ``make fpga`` builds every core's
       bitstream and ``make fpga-boards`` runs them on Acorns; ``make
       asic`` places and routes every core.

LiteX is pinned to source archives of single commits, taken from the head
of each upstream repository, because its releases on the Python package
index lag its repositories. Updating means changing every pin together and
running the tests.

Build and simulation flow
-------------------------

:numref:`fig-rtl-flow` shows how one simulation is built. LiteX turns the
Migen description into Verilog and compiles the LiteX BIOS, a small monitor
program, with a RISC-V GCC. The BIOS image becomes the contents of the SPI
flash model in the Verilog, so the build runs twice: first to compile the
BIOS, then to build the simulation around it. Verilator compiles the
Verilog into one binary, whose UART is connected to its standard input and
output.

.. graphviz:: flow.dot
   :name: fig-rtl-flow
   :caption: From the Migen description and the BIOS to the boot test.
   :alt: Flow diagram. EvampireSoC, written in Migen in Python, goes to the
         LiteX builder. The builder writes sim.v in Verilog and compiles the
         BIOS and picolibc with RISC-V GCC. The BIOS becomes the contents
         of the flash model, the initial values in sim.v. Verilator turns
         sim.v into
         the Vsim simulation binary, and the boot test reads its UART output
         and waits for the litex> prompt.

The boot test passes when the BIOS reaches its ``litex>`` prompt, which
needs the processor, the SPI flash interface, the SRAM, the UART and the
bus between them to work. The BIOS runs from the flash model, checks its
own image there against a checksum
(:wikipedia:`CRC <Cyclic_redundancy_check>`), measures the flash's read
speed, and prints the processor it runs on, which the test compares with
the one it built. The simulation
skips the BIOS's wait for a program over the UART, which would take
minutes to simulate.

Processor core
--------------

The processor core is not chosen yet (:ref:`requirements`), so it is a
parameter of ``EvampireSoC``, and every change is tested with the three
cores of :numref:`tab-rtl-cores`. All three are open-source RISC-V cores
that LiteX supports. Keeping all three working keeps the rest of the RTL
free of anything specific to one core.

.. list-table:: Processor cores tested with every change
   :name: tab-rtl-cores
   :header-rows: 1
   :widths: 22 16 18 20 24

   * - Core
     - LiteX variant
     - Instruction set
     - BIOS image (bytes)
     - Boot test, build included (s)
   * - VexRiscv [RTL-VEXRISCV]_ (default)
     - ``minimal``
     - RV32I
     - 24 628
     - 64
   * - SERV [RTL-SERV]_
     - ``standard``
     - RV32I
     - 23 532
     - 56
   * - PicoRV32 [RTL-PICORV32]_
     - ``standard``
     - RV32IM
     - 23 876
     - 56

The instruction set is the one LiteX compiles the BIOS for (``-march``),
and the image size is that of ``bios.bin``. None of the three variants has
a cache: the ``minimal`` VexRiscv leaves out the caches of LiteX's default
VexRiscv, whose cost :doc:`resources` gives. The times were measured on
one workstation and show only how long the test takes. SERV processes one
bit at a time, so it needs more clock cycles per instruction than the other
two, but every core spends most of its time fetching instructions from the
SPI flash (:doc:`spi-flash`), so the three boot in similar times.

Memories
--------

``EvampireSoC`` has an SRAM for data, sized by a parameter, because every
bit of memory takes die area on gf180mcu. Its program is in the SPI flash
(:doc:`spi-flash`), so it has no program memory. The default SRAM is
4 KiB. The BIOS uses under 2.2 KiB of it (``.data`` and ``.bss``) on all
three cores, the rest being stack. 4 KiB is the smallest power of two with which the boot
test passes on all three. :doc:`resources` gives the area of every memory
and of the logic for each core.

Running the tests
-----------------

The tests need ``uv``, Verilator, and the libevent, json-c and zlib
development headers that LiteX's simulation modules use. The test of the
SRAM wrapper needs Icarus Verilog [RTL-ICARUS]_, and is skipped without it. The build
downloads a pinned RISC-V GCC, so that the BIOS is
the same on every machine. From the repository root:

.. code-block:: sh

   make -C rtl test                # every test, all three cores
   make -C rtl sim CPU=serv        # one core, to the BIOS prompt

The ``RTL`` workflow on GitHub runs the boot test for each core as a
separate job on every pull request, and a further job that measures the
resources (:doc:`resources`) and runs the tests of the SRAM wrapper and
the place and route. The ``RTL ASIC flow`` workflow places and routes the
default core (:doc:`asic-flow`).

Open questions
--------------

* Which processor core the chip uses.
* The size of the data memory.

.. toctree::
   :hidden:

   spi-flash
   ethernet
   processor-frames
   cc-helpers
   power-ports
   usb-serial
   firmware
   resources
   fpga
   asic-flow
   references

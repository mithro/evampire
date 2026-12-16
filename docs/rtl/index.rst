.. _rtl:

RTL
===

The digital logic of evampire is written in Migen [RTL-MIGEN]_, a
hardware description language embedded in Python, and assembled into a
system on chip with LiteX [RTL-LITEX]_. The source is in the ``rtl/``
folder of the repository. It holds the processor of
:doc:`../architecture/index` with its memories and a UART. Every change is
simulated with Verilator [RTL-VERILATOR]_, which compiles the generated
Verilog into a fast cycle-based simulation.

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
     - ``EvampireSoC``: the processor, its memories and a UART, on any
       LiteX platform.
   * - ``evampire_rtl/sim.py``
     - The Verilator target: builds the SoC as a simulation binary and runs
       it until a given text appears on the UART.
   * - ``evampire_rtl/chip.py``
     - The chip target: writes the SoC as plain Verilog with the chip's
       pins, for the resource report.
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
       every core against its budget.

LiteX is pinned to source archives of single commits, taken from the head
of each upstream repository, because its releases on the Python package
index lag its repositories. Updating means changing every pin together and
running the tests.

Build and simulation flow
-------------------------

:numref:`fig-rtl-flow` shows how one simulation is built. LiteX turns the
Migen description into Verilog and compiles the LiteX BIOS, a small monitor
program, with a RISC-V GCC. The BIOS image becomes the initial
contents of the ROM in the Verilog. Verilator compiles the Verilog into one
binary, whose UART is connected to its standard input and output.

.. graphviz:: flow.dot
   :name: fig-rtl-flow
   :caption: From the Migen description and the BIOS to the boot test.
   :alt: Flow diagram. EvampireSoC, written in Migen in Python, goes to the
         LiteX builder. The builder writes sim.v in Verilog and compiles the
         BIOS and picolibc with RISC-V GCC. The BIOS becomes the ROM
         contents, the initial values in sim.v. Verilator turns sim.v into
         the Vsim simulation binary, and the boot test reads its UART output
         and waits for the litex> prompt.

The boot test passes when the BIOS reaches its ``litex>`` prompt, which
needs the processor, the ROM, the SRAM, the UART and the bus between them
to work. The BIOS also checks its ROM image against a checksum
(:wikipedia:`CRC <Cyclic_redundancy_check>`), and prints the processor
it runs on, which the test compares with the one it built. The simulation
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
     - 24 340
     - 24
   * - SERV [RTL-SERV]_
     - ``standard``
     - RV32I
     - 23 228
     - 45
   * - PicoRV32 [RTL-PICORV32]_
     - ``standard``
     - RV32IM
     - 23 596
     - 33

The instruction set is the one LiteX compiles the BIOS for (``-march``),
and the image size is that of ``bios.bin``. None of the three variants has
a cache: the ``minimal`` VexRiscv leaves out the caches of LiteX's default
VexRiscv, whose cost :doc:`resources` gives. The times were measured on
one workstation and show only how long the test takes. SERV processes one
bit at a time, so it needs many more clock cycles per instruction than the
other two.

Memories
--------

``EvampireSoC`` has a ROM for the test program and an SRAM for data, both
sized by parameters, because every bit of memory takes die area on
gf180mcu. The chip itself keeps its program in an external SPI flash
(:ref:`req-processor`). The defaults are 32 KiB of ROM and 4 KiB of SRAM.
LiteX shrinks the ROM to the size of the image it holds, 23 to 24 KiB for
the BIOS. The BIOS uses
under 2.2 KiB of the SRAM (``.data`` and ``.bss``) on all three cores, the
rest being stack. 4 KiB is the smallest power of two with which the boot
test passes on all three. :doc:`resources` gives the area of every memory
and of the logic for each core.

Running the tests
-----------------

The tests need ``uv``, Verilator, and the libevent, json-c and zlib
development headers that LiteX's simulation modules use. The build
downloads a pinned RISC-V GCC, so that the BIOS, and with it the ROM, is
the same on every machine. From the repository root:

.. code-block:: sh

   make -C rtl test                # every test, all three cores
   make -C rtl sim CPU=serv        # one core, to the BIOS prompt

The ``RTL`` workflow on GitHub runs the boot test for each core as a
separate job on every pull request, and a further job that measures the
resources (:doc:`resources`).

Open questions
--------------

* Which processor core the chip uses.
* The size of the data memory.
* How many pins the SPI flash takes, and whether they fit beside the
  Ethernet pins (:doc:`../ethernet/rgmii/io-cells`).

.. toctree::
   :hidden:

   resources
   references

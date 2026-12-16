.. _rtl-resources:

Resources on gf180mcu
=====================

The die area of the RTL is mostly memory. The ROM that holds the test
program, the LiteX BIOS, takes about 12 mm² when built from flip-flops, and
the 4 KiB data SRAM about 1.7 mm², against under 0.25 mm² for all the logic
of the system on chip. ``make -C rtl resources`` measures every memory and
the logic for each processor core, checks them against budgets, and writes
the tables and the chart that follow.

How it is measured
------------------

The resource report (``rtl/evampire_rtl/resources.py``) builds the chip's
Verilog for each core and reads it with Yosys [RTL-YOSYS]_:

* Every memory is listed with its words, width and ports, and priced two
  ways. As flip-flops, its bits times the area of the smallest flip-flop,
  ``dffq_1`` at 63.66 µm²; this counts the storage only, not the address
  decoding around it, so it is a lower limit. As the foundry's SRAM
  macros, tiled to its depth and width (:ref:`rtl-sram-macros`).
* Everything else is synthesised to the gf180mcu 7-track 5 V standard cells
  (``gf180mcu_fd_sc_mcu7t5v0``), the cells LibreLane uses for gf180mcuD by
  default, with every memory left out as a black box. This gives the
  logic's cells, flip-flops and area.

The cell areas come from the Liberty files at the PDK commit that
wafer.space's flow uses, which ``ciel`` [RTL-CIEL]_ downloads. A cell has
the same area at every corner. The ROM holds the BIOS compiled by a pinned
RISC-V GCC (xPack ``riscv-none-elf-gcc`` 15.2.0 [RTL-XPACK-GCC]_), built
without the date or a git revision in it, so the ROM is the same on every
machine.

Totals
------

:numref:`tab-rtl-resources-summary` gives the bits in every memory that can
be written (RAM), the bits in read-only memories (ROM), and the logic
outside the memories, for each core. :numref:`fig-rtl-resources-area`
shows the area of each part, with each RAM priced at the cheaper of its two
prices and the ROM as flip-flops.

.. csv-table:: Memory and logic of the system on chip, by processor core
   :name: tab-rtl-resources-summary
   :file: resources/summary.csv
   :header-rows: 1

.. figure:: resources/area.svg
   :name: fig-rtl-resources-area
   :alt: Horizontal bar chart of area in square millimetres for each core.
         VexRiscv totals 14.5, SERV 13.8 and PicoRV32 14.1. In each, the
         logic is under 0.25, the RAM about 1.8 and the ROM 12.0 to 12.5.

   Area of the logic, the RAM and the ROM for each core.

The ROM is nearly the same size for every core, because it holds the same
BIOS, of about 23 to 24 KiB compiled for each core's instruction set. The
chip keeps its program in an external SPI flash chip
(:ref:`req-processor`), so this ROM measures the test program, not the
chip.

The ``minimal`` VexRiscv has no instruction or data cache. LiteX's default
VexRiscv has a 4 KiB instruction cache and a 4 KiB data cache, which would
add 71 168 bits of RAM, about 3.7 mm² with each memory at the cheaper of
its two prices, more than twice the
data SRAM.

Memories by core
----------------

:numref:`tab-rtl-resources-vexriscv`, :numref:`tab-rtl-resources-serv` and
:numref:`tab-rtl-resources-picorv32` list every memory. ``rom`` holds the
program and ``sram`` the data. ``storage`` and ``storage_1`` are the UART's
transmit and receive buffers, and ``mem`` holds the system on chip's
identifier, the string "evampire". The other memories belong to the
processor core. A dash means the memory cannot use the SRAM macros as they
are.

.. csv-table:: Memories with VexRiscv
   :name: tab-rtl-resources-vexriscv
   :file: resources/memories-vexriscv.csv
   :class: wrap-anywhere
   :header-rows: 1

.. csv-table:: Memories with SERV
   :name: tab-rtl-resources-serv
   :file: resources/memories-serv.csv
   :class: wrap-anywhere
   :header-rows: 1

.. csv-table:: Memories with PicoRV32
   :name: tab-rtl-resources-picorv32
   :file: resources/memories-picorv32.csv
   :class: wrap-anywhere
   :header-rows: 1

.. _rtl-sram-macros:

SRAM macros
-----------

The PDK's SRAM macros (``gf180mcu_fd_ip_sram``) hold 64, 128, 256 or 512
words of 8 bits, with one port that either reads or writes in a cycle and a
mask for writing single bits. All four are 431.86 µm wide, and their
heights in :numref:`tab-rtl-sram-macros` come from their LEF files.

.. list-table:: The foundry's SRAM macros
   :name: tab-rtl-sram-macros
   :header-rows: 1

   * - Macro
     - Bits
     - Size (µm)
     - Area (mm²)
     - Area per bit (µm²)
   * - ``sram64x8m8wm1``
     - 512
     - 431.86 × 232.88
     - 0.101
     - 196
   * - ``sram128x8m8wm1``
     - 1 024
     - 431.86 × 268.88
     - 0.116
     - 113
   * - ``sram256x8m8wm1``
     - 2 048
     - 431.86 × 340.88
     - 0.147
     - 72
   * - ``sram512x8m8wm1``
     - 4 096
     - 431.86 × 484.88
     - 0.209
     - 51

A flip-flop costs 63.66 µm² per bit before any address decoding, so only
the 512-word macro stores a bit in less area. The 256-word macro, at
72 µm² per bit, can still be smaller than flip-flops once their address
decoding is counted, and a memory of a few hundred bits is cheaper in
flip-flops. The report tiles each memory with whole 512-word macros, then
the smallest macro that holds the remaining words, one column of macros per
8 bits of width.

Only a memory with one read and one write port, read on a clock edge as the
macros are, is priced in macros. Its read and write must then never fall in
the same cycle, since the macro has one port. A ROM gets no macro price,
because a macro starts empty and would need its contents loaded at
power-up.

Budgets
-------

``rtl/budgets.toml`` holds, for each core, the most RAM bits, ROM bits,
logic flip-flops and logic area allowed. The memory budgets are the
measured bits. The logic budgets are 3 % above the measured values, because
synthesis moves them by up to about 1 % when only the order or the names of
a core's source files change. The ``RTL`` workflow fails a pull request
that goes over any budget, or whose committed tables are out of date.
Raising a budget is a change to that file, in the same pull request, so
that its review sees the cost.

The report gives Yosys every file by a name relative to the build
directory, and the core's files in sorted order, because both the paths and
the order change the synthesis result. The same commit then gives the same
tables on any machine and in any directory.

Open questions
--------------

* Whether the processor needs a small instruction cache in front of the
  SPI flash, from which it fetches every instruction.
* Whether the 256-word SRAM macro, or flip-flops, is the cheaper way to
  build memories of a few thousand bits, once the decoding around the
  flip-flops is counted.

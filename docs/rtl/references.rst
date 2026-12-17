References
==========

The tools and processor cores that the RTL is built with, each at the
upstream repository that ``rtl/pyproject.toml`` pins a commit of.

Languages and tools
-------------------

.. [RTL-MIGEN] M-Labs, `Migen <https://github.com/m-labs/migen>`__, a
   Python toolbox for building complex digital hardware.

.. [RTL-LITEX] Enjoy-Digital, `LiteX <https://github.com/enjoy-digital/litex>`__,
   a framework for building systems on chip, with its BIOS.

.. [RTL-VERILATOR] Veripool, `Verilator <https://www.veripool.org/verilator/>`__,
   a simulator that compiles Verilog into C++.

.. [RTL-UV] Astral, `uv <https://docs.astral.sh/uv/>`__, a Python package
   and project manager.

.. [RTL-YOSYS] YosysHQ, `Yosys <https://github.com/YosysHQ/yosys>`__, an
   open-source synthesis suite, with the ABC logic optimiser, run from a
   dated build of the
   `OSS CAD Suite <https://github.com/YosysHQ/oss-cad-suite-build>`__ so
   that every machine runs the same version.

.. [RTL-CIEL] FOSSi Foundation, `ciel <https://github.com/fossi-foundation/ciel>`__,
   a tool that downloads and selects versions of open-source PDKs.

.. [RTL-XPACK-GCC] xPack, `GNU RISC-V Embedded GCC
   <https://github.com/xpack-dev-tools/riscv-none-elf-gcc-xpack>`__, the
   ``riscv-none-elf-gcc`` that compiles the BIOS.

.. [RTL-LITEETH] `LiteEth <https://github.com/enjoy-digital/liteeth>`__,
   the LiteX Ethernet cores, whose MDIO block the BIOS's MDIO commands are
   written for.

.. [RTL-LITESPI] `LiteSPI <https://github.com/litex-hub/litespi>`__, the
   LiteX cores for SPI flash: the interface the processor reads its program
   through, and the pin-level flash model the simulation uses.

.. [RTL-PICOLIBC] `picolibc <https://github.com/picolibc/picolibc>`__, a C
   library for small embedded systems, in the
   `LiteX fork <https://github.com/litex-hub/picolibc>`__ that the BIOS is
   built with.

.. [RTL-ICARUS] Stephen Williams, `Icarus Verilog
   <https://github.com/steveicarus/iverilog>`__, an event-driven Verilog
   simulator, which runs the PDK's model of the SRAM macro.

Place and route
---------------

These run inside the precheck image, at the versions it holds.

.. [RTL-WS-PRECHECK] wafer.space, `gf180mcu-precheck
   <https://github.com/wafer-space/gf180mcu-precheck>`__, the checks a
   design must pass for a wafer.space shuttle, with the container image that
   holds LibreLane, its tools and the gf180mcuD PDK.

.. [RTL-LIBRELANE] FOSSi Foundation, `LibreLane
   <https://github.com/librelane/librelane>`__, an ASIC flow from RTL to
   GDS built on open-source tools, the successor of OpenLane 2.

.. [RTL-OPENROAD] The OpenROAD Project, `OpenROAD
   <https://github.com/The-OpenROAD-Project/OpenROAD>`__, which floorplans,
   places, builds clock trees, routes and checks timing.

.. [RTL-KLAYOUT] Matthias Köfferlein, `KLayout <https://www.klayout.de/>`__,
   a layout viewer and editor that writes the GDS and runs the PDK's
   design-rule deck.

.. [RTL-NETGEN] Tim Edwards, `Netgen <https://github.com/RTimothyEdwards/netgen>`__,
   which compares the netlist extracted from the layout with the design's
   (LVS).

FPGA prototype
--------------

.. [RTL-FPGAS-ONLINE] `fpgas.online <https://docs.fpgas.online/en/latest/>`__,
   remote FPGA boards that anyone may use, with the steps for loading a
   design onto an Acorn ("How to load a design onto an Acorn from its board
   page").

.. [RTL-OPENXC7] `openXC7 <https://github.com/openXC7>`__, Yosys and
   nextpnr-xilinx with the Project X-Ray database for Xilinx 7-series
   FPGAs, as the snap package of its release 0.8.2.

.. [RTL-XILINX-DS180] AMD Xilinx, `7 Series FPGAs Data Sheet: Overview
   (DS180) <https://docs.amd.com/v/u/en-US/ds180_7Series_Overview>`__, the
   logic cells of each part.

Processor cores
---------------

.. [RTL-VEXRISCV] SpinalHDL, `VexRiscv <https://github.com/SpinalHDL/VexRiscv>`__,
   a pipelined RISC-V core, in the builds of
   `pythondata-cpu-vexriscv <https://github.com/litex-hub/pythondata-cpu-vexriscv>`__.

.. [RTL-SERV] Olof Kindgren, `SERV <https://github.com/olofk/serv>`__, a
   bit-serial RISC-V core.

.. [RTL-PICORV32] YosysHQ, `PicoRV32 <https://github.com/YosysHQ/picorv32>`__,
   a size-optimised RISC-V core.

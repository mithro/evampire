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

.. [RTL-LITESPI] `LiteSPI <https://github.com/litex-hub/litespi>`__, the
   LiteX cores for SPI flash: the interface the processor reads its program
   through, and the pin-level flash model the simulation uses.

.. [RTL-PICOLIBC] `picolibc <https://github.com/picolibc/picolibc>`__, a C
   library for small embedded systems, in the
   `LiteX fork <https://github.com/litex-hub/picolibc>`__ that the BIOS is
   built with.

Processor cores
---------------

.. [RTL-VEXRISCV] SpinalHDL, `VexRiscv <https://github.com/SpinalHDL/VexRiscv>`__,
   a pipelined RISC-V core, in the builds of
   `pythondata-cpu-vexriscv <https://github.com/litex-hub/pythondata-cpu-vexriscv>`__.

.. [RTL-SERV] Olof Kindgren, `SERV <https://github.com/olofk/serv>`__, a
   bit-serial RISC-V core.

.. [RTL-PICORV32] YosysHQ, `PicoRV32 <https://github.com/YosysHQ/picorv32>`__,
   a size-optimised RISC-V core.

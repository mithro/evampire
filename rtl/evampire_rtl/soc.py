"""The evampire system on chip: the RISC-V processor and its peripherals.

The processor core is not decided (see ``docs/requirements.rst``), so the
core is a parameter. ``CPU_TYPES`` lists the cores that every change is built
and tested with.

The memory sizes are parameters as well, because on gf180mcu every byte of
SRAM costs die area. The defaults are the smallest sizes that hold the LiteX
BIOS, which is the test program for now.

SPDX-License-Identifier: Apache-2.0
"""

from litex.soc.integration.soc_core import SoCCore

# The cores built and tested by CI. The first is the default.
CPU_TYPES = ("vexriscv", "serv", "picorv32")

# Default memory sizes in bytes.
ROM_SIZE = 0x8000
SRAM_SIZE = 0x2000


class EvampireSoC(SoCCore):
    """The processor, its memories and a UART, on any LiteX platform.

    ``platform`` and ``crg`` come from the target (simulation, ASIC or FPGA),
    so that this class has no target-specific code.
    """

    def __init__(self, platform, crg, sys_clk_freq,
                 cpu_type=CPU_TYPES[0],
                 rom_size=ROM_SIZE,
                 sram_size=SRAM_SIZE,
                 uart_name="serial",
                 **kwargs):
        self.crg = crg
        SoCCore.__init__(self, platform,
            clk_freq             = sys_clk_freq,
            ident                = "evampire",
            cpu_type             = cpu_type,
            integrated_rom_size  = rom_size,
            integrated_sram_size = sram_size,
            uart_name            = uart_name,
            **kwargs)

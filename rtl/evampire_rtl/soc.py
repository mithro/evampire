"""The evampire system on chip: the RISC-V processor and its peripherals.

The processor core is not decided (see ``docs/requirements.rst``), so the
core is a parameter. ``CPU_TYPES`` lists the cores that every change is built
and tested with.

The memory sizes are parameters as well, because on gf180mcu every byte of
memory costs die area. The program in the ROM is the LiteX BIOS.

SPDX-License-Identifier: Apache-2.0
"""

from litex.soc.integration.soc_core import SoCCore

# The cores built and tested by CI. The first is the default.
CPU_TYPES = ("vexriscv", "serv", "picorv32")

# The LiteX variant of each core. VexRiscv's "minimal" variant has no
# instruction or data cache: every memory the processor reads is on the
# chip or behind the SPI flash, and LiteX's default VexRiscv caches would
# cost about 3.7 mm² of SRAM (docs/rtl/resources.rst). SERV and PicoRV32
# use LiteX's default variant, "standard", which has no cache either.
CPU_VARIANTS = {
    "vexriscv": "minimal",
    "serv": "standard",
    "picorv32": "standard",
}

# Default memory sizes in bytes. The ROM size is an upper limit: LiteX
# shrinks the ROM to the program it holds (about 23 KiB for the BIOS).
# The BIOS needs at most 2144 bytes of SRAM for its data on any of the
# cores; 4 KiB leaves the rest for the stack, and is the smallest power of
# two with which the boot test passes on all of them.
ROM_SIZE = 0x8000
SRAM_SIZE = 0x1000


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
            cpu_variant          = CPU_VARIANTS[cpu_type],
            integrated_rom_size  = rom_size,
            integrated_sram_size = sram_size,
            uart_name            = uart_name,
            **kwargs)

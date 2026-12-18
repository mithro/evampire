"""The SoC boots the LiteX BIOS in Verilator with every candidate CPU.

The BIOS runs from the SPI flash, checks its own image there (CRC), prints
the SoC it finds and tests the flash's read speed, so reaching its prompt
shows that the CPU, the SPI flash path from the pins up, the SRAM, the UART
and the bus all work.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib

import pytest

from evampire_rtl import sim
from evampire_rtl.soc import CPU_TYPES

BUILD_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "tests" / "sim"

# How each CPU names itself in the BIOS banner.
BANNER_NAMES = {
    "vexriscv": "VexRiscv",
    "serv": "SERV",
    "picorv32": "PicoRV32",
}

# Seconds for the simulation to reach the prompt, not counting the build. On
# a workstation each test, build included, takes about a minute, nearly all
# of it fetching instructions from the SPI flash, so these leave a wide
# margin for slower CI machines. SERV, being bit-serial, gets longer.
TIMEOUTS = {
    "vexriscv": 300,
    "serv": 600,
    "picorv32": 300,
}


@pytest.mark.parametrize("cpu_type", CPU_TYPES)
def test_bios_reaches_prompt(cpu_type):
    binary = sim.build(BUILD_DIR / cpu_type, cpu_type)
    output = sim.run(binary, until="litex>", timeout=TIMEOUTS[cpu_type])
    assert "BIOS CRC passed" in output
    assert f"CPU:\t\t{BANNER_NAMES[cpu_type]}" in output


@pytest.mark.parametrize("cpu_type", ["vexriscv"])
def test_bios_reaches_prompt_from_rom_flash(cpu_type):
    """The same boot with the FPGA build's flash, RomFlash, in place of
    LiteSPI's model."""
    binary = sim.build(BUILD_DIR / f"{cpu_type}-rom", cpu_type, flash="rom")
    output = sim.run(binary, until="litex>", timeout=TIMEOUTS[cpu_type])
    assert "BIOS CRC passed" in output
    assert f"CPU:\t\t{BANNER_NAMES[cpu_type]}" in output


@pytest.mark.parametrize("cpu_type", CPU_TYPES)
def test_bios_reads_the_transceivers_over_mdio(cpu_type):
    """The BIOS's own mdio_read command, which bit-bangs MDC and MDIO
    through MdioBitbang, reads the identifier registers of the two
    transceiver models, each at its address, and an absent address reads
    as all ones from the pull-up."""
    binary = sim.build(BUILD_DIR / f"{cpu_type}-mdio", cpu_type, ethernet=sim.TRANSCEIVERS)
    commands = ["mdio_read 1 2", "mdio_read 1 3", "mdio_read 2 3", "mdio_read 5 2"]
    output = sim.run(binary, until="litex>", timeout=4 * TIMEOUTS[cpu_type],
                     commands=commands)
    assert output.count("litex>") == len(commands) + 1
    replies = [line.strip() for line in output.splitlines() if line.startswith("0x0")]
    assert replies == ["0x02 0x2000", "0x03 0xa231", "0x03 0x1622", "0x02 0xffff"]

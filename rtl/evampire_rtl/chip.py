"""The evampire SoC as plain Verilog for the chip: no FPGA or simulation parts.

``ChipPlatform`` is a LiteX platform with the chip's pins and a "toolchain"
that only writes Verilog and records clock constraints. The resource report
reads that Verilog, and so will the gf180mcu ASIC flow.

Usage: uv run python -m evampire_rtl.chip [--cpu-type TYPE] [--build-dir DIR]

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import dataclasses
import os
import pathlib
import shutil

from litex.build.generic_platform import GenericPlatform, Pins, Subsignal
from litex.build.io import CRG
from litex.soc.integration.builder import Builder

from evampire_rtl import deps
from evampire_rtl.soc import (CC_LINES, CPU_TYPES, PD_PORTS, POWER_PORTS, EvampireSoC,
                              cc_pins, ethernet_pins, power_pins, usb_pins)

# The system clock frequency the chip is built for. The processor's clock is
# not decided (see docs/requirements.rst); this value only sets the BIOS's
# UART divider and the clock constraint.
SYS_CLK_FREQ = int(50e6)

# The chip's pins: the clock and reset, a UART and the SPI flash. The
# Ethernet and power pins come with their blocks.
_IO = [
    ("clk", 0, Pins(1)),
    ("rst", 0, Pins(1)),
    ("serial", 0,
        Subsignal("tx", Pins(1)),
        Subsignal("rx", Pins(1)),
    ),
    # The SPI flash that holds the program, with one data line each way. Its
    # write-protect and hold pins are tied high on the board, so the chip
    # needs only these four.
    ("spiflash", 0,
        Subsignal("cs_n", Pins(1)),
        Subsignal("clk", Pins(1)),
        Subsignal("mosi", Pins(1)),
        Subsignal("miso", Pins(1)),
    ),
    # The two RGMII ports (docs/ethernet/rgmii/io-cells.rst) and the 125 MHz
    # reference clock of their transmit side.
    ("eth_clk125", 0, Pins(1)),
    # MDC and MDIO, shared by both transceivers. MDIO's I/O cell takes the
    # output, its enable and the input separately.
    ("mdio", 0,
        Subsignal("mdc", Pins(1)),
        Subsignal("mdio_o", Pins(1)),
        Subsignal("mdio_oe", Pins(1)),
        Subsignal("mdio_i", Pins(1)),
    ),
] + [
    ("eth", i,
        Subsignal("rx_clk", Pins(1)),
        Subsignal("rx_ctl", Pins(1)),
        Subsignal("rx_data", Pins(4)),
        Subsignal("tx_clk", Pins(1)),
        Subsignal("tx_ctl", Pins(1)),
        Subsignal("tx_data", Pins(4)),
    ) for i in range(2)
] + [
    # Each CC line of the USB Type-C port: the receiver's comparator output,
    # and the BMC driver's data and enable (docs/power/usb-pd/analogue.rst).
    ("cc", i,
        Subsignal("rx", Pins(1)),
        Subsignal("tx", Pins(1)),
        Subsignal("tx_en", Pins(1)),
    ) for i in range(1, CC_LINES + 1)
] + [
    # The measurements, from the analogue-to-digital converter: a sample
    # and its channel, taken while valid (evampire_rtl.power.ports).
    ("adc", 0,
        Subsignal("valid", Pins(1)),
        Subsignal("channel", Pins(3)),
        Subsignal("data", Pins(12)),
    ),
] + [
    # Each power port's switch, and its fast fault comparator.
    ("power_switch", i,
        Subsignal("on", Pins(1)),
        Subsignal("fault", Pins(1)),
    ) for i in range(POWER_PORTS)
] + [
    # The start-up sequencer of each Ethernet port that can be a powered
    # device: its voltage comparators, and the signatures and switch it
    # drives.
    ("poe_pd", i,
        Subsignal("above_reset", Pins(1)),
        Subsignal("above_class", Pins(1)),
        Subsignal("above_class_top", Pins(1)),
        Subsignal("above_on", Pins(1)),
        Subsignal("det_en", Pins(1)),
        Subsignal("cls_en", Pins(1)),
        Subsignal("sig", Pins(3)),
        Subsignal("mark_en", Pins(1)),
        Subsignal("iso_on", Pins(1)),
    ) for i in range(PD_PORTS)
] + [
    # The USB serial port: its 48 MHz clock, the D+ and D- receivers, the
    # driver's levels and enable, and the D+ pull-up (evampire_rtl.usb).
    ("usb", 0,
        Subsignal("clk48", Pins(1)),
        Subsignal("d_p_i", Pins(1)),
        Subsignal("d_n_i", Pins(1)),
        Subsignal("d_p_o", Pins(1)),
        Subsignal("d_n_o", Pins(1)),
        Subsignal("d_oe", Pins(1)),
        Subsignal("pullup", Pins(1)),
    ),
]

TOP_NAME = "evampire"


@dataclasses.dataclass
class ChipBuild:
    top: str
    sources: list
    gateware_dir: pathlib.Path


class _VerilogOnly:
    """A LiteX toolchain stand-in: records clocks, builds nothing."""

    def __init__(self):
        self.clocks = {}

    def add_period_constraint(self, platform, clk, period, keep=True, name=None):
        self.clocks[clk] = period


class ChipPlatform(GenericPlatform):
    def __init__(self):
        GenericPlatform.__init__(self, "gf180mcu", _IO)
        self.toolchain = _VerilogOnly()

    def build(self, fragment, build_dir, build_name=TOP_NAME, run=False, **kwargs):
        """Write ``<build_dir>/<build_name>.v`` and return its namespace.

        The memory contents go in ``.init`` files beside it. Migen writes
        those into the current directory, and the Verilog loads them by that
        bare name, so both are written from inside ``build_dir``.
        """
        build_dir = pathlib.Path(build_dir).resolve()
        build_dir.mkdir(parents=True, exist_ok=True)
        self.finalize(fragment)
        verilog = self.get_verilog(fragment, name=build_name)
        path = build_dir / f"{build_name}.v"
        cwd = os.getcwd()
        os.chdir(build_dir)
        try:
            verilog.write(path.name)
        finally:
            os.chdir(cwd)
        self.add_source(str(path))
        return verilog.ns


def build(build_dir, cpu_type=CPU_TYPES[0]):
    """Build the chip's Verilog and the BIOS it runs from the SPI flash.

    Returns a ``ChipBuild``: the top module's name, every Verilog file (the
    processor core's sources, then the generated top) as names relative to
    the directory that holds them, and that directory, which tools must run
    in.

    Synthesis results depend on the names Yosys gives to cells, which
    include the paths of the source files, and on the order in which it
    reads them. So the core's sources are copied next to the top and read by
    file name alone, in sorted order: the result is then the same in any
    checkout, on any machine.
    """
    deps.ensure_all()
    platform = ChipPlatform()
    soc = EvampireSoC(platform,
        crg          = CRG(platform.request("clk"), platform.request("rst")),
        sys_clk_freq = SYS_CLK_FREQ,
        cpu_type     = cpu_type,
        sram_macros  = True,
        ethernet_pads = ethernet_pins(platform),
        cc_pads      = cc_pins(platform),
        power_pads   = power_pins(platform),
        usb_pads     = usb_pins(platform))
    builder = Builder(soc, output_dir=str(pathlib.Path(build_dir).resolve()))
    builder.build(build_name=TOP_NAME, run=False)
    gateware = pathlib.Path(builder.gateware_dir).resolve()
    top_file = gateware / f"{TOP_NAME}.v"
    # Some cores add their sources with os.walk, whose order depends on the
    # filesystem; sort them by name.
    core_files = sorted((pathlib.Path(f).resolve() for f, *_ in platform.sources
                         if pathlib.Path(f).resolve() != top_file),
                        key=lambda p: p.name)
    names = [p.name for p in core_files]
    if len(set(names)) != len(names) or top_file.name in names:
        raise RuntimeError(f"two source files share a name: {sorted(names)}")
    for source in core_files:
        shutil.copyfile(source, gateware / source.name)
    return ChipBuild(TOP_NAME, names + [top_file.name], gateware)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cpu-type", default=CPU_TYPES[0], choices=CPU_TYPES)
    parser.add_argument("--build-dir", default="build/chip")
    args = parser.parse_args()
    chip = build(pathlib.Path(args.build_dir) / args.cpu_type, args.cpu_type)
    print(f"top: {chip.top}")
    for source in chip.sources:
        print(source)


if __name__ == "__main__":
    main()

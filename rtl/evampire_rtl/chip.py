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

from litex.build.generic_platform import GenericPlatform, Pins, Subsignal
from litex.build.io import CRG
from litex.soc.integration.builder import Builder

from evampire_rtl import deps
from evampire_rtl.soc import CPU_TYPES, EvampireSoC

# The system clock frequency the chip is built for. The processor's clock is
# not decided (see docs/requirements.rst); this value only sets the BIOS's
# UART divider and the clock constraint.
SYS_CLK_FREQ = int(50e6)

# The chip's pins. A UART for now; the Ethernet and power pins come with
# their blocks.
_IO = [
    ("clk", 0, Pins(1)),
    ("rst", 0, Pins(1)),
    ("serial", 0,
        Subsignal("tx", Pins(1)),
        Subsignal("rx", Pins(1)),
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
    """Build the chip's Verilog and the BIOS in its ROM.

    Returns a ``ChipBuild``: the top module's name, every Verilog file (the
    generated top and the processor core's sources) and the directory that
    holds the top and its ``.init`` files, which tools must run in.
    """
    deps.ensure_all()
    platform = ChipPlatform()
    soc = EvampireSoC(platform,
        crg          = CRG(platform.request("clk"), platform.request("rst")),
        sys_clk_freq = SYS_CLK_FREQ,
        cpu_type     = cpu_type)
    builder = Builder(soc, output_dir=str(pathlib.Path(build_dir).resolve()))
    builder.build(build_name=TOP_NAME, run=False)
    # Some cores add their sources with os.walk, whose order depends on the
    # filesystem, and synthesis results change with the order in which Yosys
    # reads the files. Sort them, with the generated top last.
    top_file = (pathlib.Path(builder.gateware_dir) / f"{TOP_NAME}.v").resolve()
    sources = sorted(pathlib.Path(f).resolve() for f, *_ in platform.sources)
    sources.remove(top_file)
    sources.append(top_file)
    return ChipBuild(TOP_NAME, sources, pathlib.Path(builder.gateware_dir).resolve())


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

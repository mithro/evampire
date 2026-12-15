"""Build the evampire SoC as a Verilator simulation and run it.

``build`` turns the SoC into a Verilator binary with LiteX's simulation
platform, which connects the UART to the binary's standard input and output.
``run`` starts that binary and reads its output until a given text appears,
so a test can wait for the BIOS prompt without a terminal.

Usage: uv run python -m evampire_rtl.sim [--cpu-type TYPE] [--build-dir DIR]

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import os
import pathlib
import re
import selectors
import subprocess
import time

from litex.build.generic_platform import Pins, Subsignal
from litex.build.sim import SimPlatform
from litex.build.sim import verilator as litex_verilator
from litex.build.sim.config import SimConfig
from litex.build.io import CRG
from litex.soc.integration.builder import Builder

from evampire_rtl import deps
from evampire_rtl.soc import CPU_TYPES, EvampireSoC

# Colour and cursor codes, such as the ones around the BIOS prompt.
_ANSI_ESCAPE = re.compile(r"\x1b\[[0-9;?]*[A-Za-z]")

# The simulated clock. Its value only scales the BIOS's timing loops.
SYS_CLK_FREQ = int(1e6)

_IO = [
    ("sys_clk", 0, Pins(1)),
    ("sys_rst", 0, Pins(1)),
    ("serial", 0,
        Subsignal("source_valid", Pins(1)),
        Subsignal("source_ready", Pins(1)),
        Subsignal("source_data", Pins(8)),
        Subsignal("sink_valid", Pins(1)),
        Subsignal("sink_ready", Pins(1)),
        Subsignal("sink_data", Pins(8)),
    ),
]


def build(build_dir, cpu_type=CPU_TYPES[0], jobs=os.cpu_count()):
    """Build the simulation and return the path of its binary."""
    build_dir = pathlib.Path(build_dir).resolve()
    deps.ensure_picolibc()
    platform = SimPlatform("SIM", _IO)
    soc = EvampireSoC(platform,
        crg          = CRG(platform.request("sys_clk")),
        sys_clk_freq = SYS_CLK_FREQ,
        cpu_type     = cpu_type,
        uart_name    = "sim")
    # Without a boot medium the BIOS waits seconds of simulated time for a
    # serial upload, which takes minutes to simulate. Go straight to the
    # prompt, keeping the ROM checksum test.
    soc.add_config("BIOS_NO_BOOT")
    soc.add_config("BIOS_NO_DELAYS")
    sim_config = SimConfig()
    sim_config.add_clocker("sys_clk", freq_hz=SYS_CLK_FREQ)
    sim_config.add_module("serial2console", "serial")
    builder = Builder(soc, output_dir=str(build_dir), compile_gateware=True)
    builder.build(sim_config=sim_config, run=False, jobs=jobs)
    gateware = pathlib.Path(builder.gateware_dir)
    # LiteX compiles the Verilated model only when it also runs it, so
    # compile it here and run it separately.
    cwd = os.getcwd()
    os.chdir(gateware)
    try:
        litex_verilator._compile_sim("sim", verbose=False)
    finally:
        os.chdir(cwd)
    binary = gateware / "obj_dir" / "Vsim"
    if not binary.is_file():
        raise RuntimeError(f"Verilator did not produce {binary}")
    return binary


def run(binary, until, timeout):
    """Run the simulation until ``until`` appears in its output.

    The output is matched with its ANSI colour codes removed, since the BIOS
    colours its prompt. Returns everything the simulation printed, without
    those codes. Raises ``TimeoutError`` with
    that output if the text does not appear within ``timeout`` seconds, and
    ``RuntimeError`` if the simulation exits first.
    """
    binary = pathlib.Path(binary)
    proc = subprocess.Popen([str(binary)], cwd=binary.parent.parent,
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT)
    raw = bytearray()

    def text():
        return _ANSI_ESCAPE.sub("", raw.decode(errors="replace"))

    deadline = time.monotonic() + timeout
    selector = selectors.DefaultSelector()
    selector.register(proc.stdout, selectors.EVENT_READ)
    try:
        while until not in text():
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(
                    f"{until!r} not seen within {timeout} s; output:\n"
                    + text())
            if not selector.select(timeout=min(remaining, 1.0)):
                continue
            chunk = os.read(proc.stdout.fileno(), 4096)
            if not chunk:
                raise RuntimeError(
                    f"simulation exited with {proc.wait()} before {until!r}; "
                    "output:\n" + text())
            raw += chunk
    finally:
        selector.close()
        proc.kill()
        proc.wait()
    return text()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cpu-type", default=CPU_TYPES[0], choices=CPU_TYPES)
    parser.add_argument("--build-dir", default="build/sim")
    parser.add_argument("--until", default="litex>",
                        help="stop when this text appears (default: the BIOS prompt)")
    parser.add_argument("--timeout", type=float, default=600)
    args = parser.parse_args()
    binary = build(pathlib.Path(args.build_dir) / args.cpu_type, args.cpu_type)
    print(run(binary, args.until, args.timeout))


if __name__ == "__main__":
    main()

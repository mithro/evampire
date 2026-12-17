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
from litex.build.io import CRG
from litex.build.sim import SimPlatform
from litex.build.sim import verilator as litex_verilator
from litex.build.sim.config import SimConfig
from litex.soc.integration.builder import Builder
from migen import ClockSignal, Record, Signal

from evampire_rtl import deps
from evampire_rtl.ethernet.mdio import MdioTransceiverModel
from evampire_rtl.firmware import FIRMWARE_ADDRESS, FIRMWARE_OFFSET, LANGUAGES
from evampire_rtl.firmware import build as firmware_build
from evampire_rtl.flash_rom import RomFlash
from evampire_rtl.soc import (CPU_TYPES, PROGRAM_OFFSET, PROGRAM_SIZE, FlashChip,
                              SPIFLASH_MODULE, EvampireSoC)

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


# Transceiver models for the simulation's MDIO bus, by address: port A's at
# 1 and port B's at 2. Each starts with clause 22 registers of a link that
# is up, with auto-negotiation done, and the identifiers of a DP83867 (A)
# and a KSZ9031RNX (B).
def transceiver(ident, partner_1000=True):
    """The registers of a transceiver whose link is up, to a partner that
    offers 10 and 100 Mbit/s, and 1000 Mbit/s too with ``partner_1000``."""
    return {
        0: 0x1140,                      # auto-negotiation on, full duplex
        1: 0x796D,                      # link up, auto-negotiation complete
        2: ident[0], 3: ident[1],
        4: 0x01E1,                      # advertises 10 and 100, both duplexes
        5: 0x45E1,                      # the partner's 10 and 100 abilities
        9: 0x0300,                      # advertises 1000, both duplexes
        10: 0x0C00 if partner_1000 else 0x0000,   # the partner's 1000
    }


DP83867 = (0x2000, 0xA231)
KSZ9031 = (0x0022, 0x1622)
TRANSCEIVERS = {1: transceiver(DP83867), 2: transceiver(KSZ9031)}


def _soc(cpu_type, flash_init, trace=False, flash="litespi", ethernet=None,
         firmware=False):
    """The SoC on the simulation platform, with a flash model on its SPI
    flash pins that holds ``flash_init``.

    ``ethernet`` (a dict like ``TRANSCEIVERS``) adds both Ethernet ports and
    MDIO, with a model of each transceiver on the MDIO line. The ports run
    on the system clock, and each one's output is wired to the other's
    input. With ``firmware``, the BIOS boots the firmware at
    ``firmware.FIRMWARE_ADDRESS`` instead of stopping at its prompt.
    """
    platform = SimPlatform("SIM", _IO)
    # The SPI flash pins stay inside the simulation: the flash model drives
    # MISO, so they are not ports of the simulated top.
    pads = Record([("cs_n", 1), ("clk", 1), ("mosi", 1), ("miso", 1)])
    eth_pads = _ethernet_pads() if ethernet is not None else None
    soc = EvampireSoC(platform,
        crg           = CRG(platform.request("sys_clk")),
        sys_clk_freq  = SYS_CLK_FREQ,
        cpu_type      = cpu_type,
        uart_name     = "sim",
        spiflash_pads = pads,
        ethernet_pads = eth_pads)
    # LiteSPI's model by default; "rom" is the flash of the FPGA build.
    soc.flash = (RomFlash if flash == "rom" else FlashChip)(pads, flash_init)
    if ethernet is not None:
        _add_ethernet(soc, eth_pads, ethernet)
    if trace:
        # LiteX writes the waveform only while this sim_trace signal is set.
        platform.add_debug(soc, reset=1)
    soc.add_config("BIOS_NO_DELAYS")
    if firmware:
        # Straight to the firmware in the flash, without waiting for a
        # serial upload, which takes minutes to simulate.
        soc.add_constant("FLASH_BOOT_ADDRESS", FIRMWARE_ADDRESS)
        soc.add_constant("SERIAL_BOOT_DISABLE")
    else:
        # Without a boot medium the BIOS waits seconds of simulated time for
        # a serial upload. Go straight to the prompt, keeping the BIOS's
        # checksum test.
        soc.add_config("BIOS_NO_BOOT")
    return soc


def _ethernet_pads():
    """The Ethernet pins, inside the simulation: each port's output wired
    to the other's input, and every clock the system clock."""
    def port():
        return Record([("rx_clk", 1), ("rx_ctl", 1), ("rx_data", 4),
                       ("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4)])
    return {
        "a": port(), "b": port(),
        "clk125": ClockSignal("sys"),
        "mdio": Record([("mdc", 1), ("mdio_o", 1), ("mdio_oe", 1), ("mdio_i", 1)]),
    }


def _add_ethernet(soc, pads, transceivers):
    """Wire the ports to each other, and put the transceiver models on the
    MDIO line, which is low while anything drives it low (a pull-up)."""
    a, b = pads["a"], pads["b"]
    soc.comb += [
        a.rx_clk.eq(ClockSignal("sys")), b.rx_clk.eq(ClockSignal("sys")),
        a.rx_ctl.eq(b.tx_ctl), a.rx_data.eq(b.tx_data),
        b.rx_ctl.eq(a.tx_ctl), b.rx_data.eq(a.tx_data),
    ]
    mdio = pads["mdio"]
    line = Signal()
    models = [MdioTransceiverModel(mdio.mdc, line, address, regs)
              for address, regs in transceivers.items()]
    low = mdio.mdio_oe & ~mdio.mdio_o
    for m in models:
        low = low | (m.drive_oe & ~m.drive_o)
    soc.submodules += models
    soc.comb += [line.eq(~low), mdio.mdio_i.eq(line)]


def build(build_dir, cpu_type=CPU_TYPES[0], jobs=os.cpu_count(), trace_cycles=0,
          trace_from=0, flash="litespi", ethernet=None, firmware=None):
    """Build the simulation and return the path of its binary.

    The flash model holds the BIOS, which is compiled by the build itself, so
    the build runs twice: first to compile the BIOS, then to build the
    simulation with the flash model holding it. The BIOS is the same both
    times (``deps.make_reproducible``).
    """
    build_dir = pathlib.Path(build_dir).resolve()
    deps.ensure_all()
    trace = bool(trace_cycles)
    bios_bin = build_dir / "software" / "bios" / "bios.bin"
    # Both passes build the same SoC, so that the BIOS in the flash matches
    # the registers of the simulated one.
    options = dict(trace=trace, flash=flash, ethernet=ethernet, firmware=bool(firmware))
    Builder(_soc(cpu_type, flash_init=[], **options), output_dir=str(build_dir),
            csr_json=str(build_dir / "csr.json"),
            compile_gateware=False).build(run=False, build=False)
    bios = bios_bin.read_bytes()
    if len(bios) > PROGRAM_SIZE:
        raise RuntimeError(f"the BIOS is {len(bios)} bytes, more than the "
                           f"{PROGRAM_SIZE} bytes set aside in the flash")
    flash_init = bytes(PROGRAM_OFFSET) + bios
    if firmware:
        # The firmware, built against the first pass's software tree, after
        # the BIOS.
        flash_init = (flash_init.ljust(FIRMWARE_OFFSET, b"\xff")
                      + firmware_build(build_dir, firmware))
    soc = _soc(cpu_type, flash_init=flash_init, **options)
    sim_config = SimConfig()
    sim_config.add_clocker("sys_clk", freq_hz=SYS_CLK_FREQ)
    sim_config.add_module("serial2console", "serial")
    builder = Builder(soc, output_dir=str(build_dir), compile_gateware=True)
    trace_args = {}
    if trace_cycles:
        # A VCD of trace_cycles system clock cycles from cycle trace_from
        # (LiteX takes picoseconds).
        ps = 1e12 / SYS_CLK_FREQ
        trace_args = dict(trace=True, trace_start=int(trace_from * ps),
                          trace_end=int((trace_from + trace_cycles) * ps))
    # LiteX compiles the model with -O0 by default; -O3 runs it several times
    # faster, which the slow fetches from the flash need.
    builder.build(sim_config=sim_config, run=False, jobs=jobs, opt_level="O3",
                  **trace_args)
    if bios_bin.read_bytes() != bios:
        raise RuntimeError("the BIOS of the second build pass differs from the one "
                           "in the flash model")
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


def run(binary, until, timeout, commands=()):
    """Run the simulation until ``until`` appears in its output.

    Each of ``commands`` is typed at the BIOS once its prompt appears, the
    first at the first prompt, the next at the prompt after it, and so on;
    ``until`` is then looked for only in what comes after the last one.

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
    pending = list(commands)
    # Where in the output ``until`` is looked for.
    mark = 0

    def text():
        return _ANSI_ESCAPE.sub("", raw.decode(errors="replace"))

    def prompts():
        return text().count("litex>")

    deadline = time.monotonic() + timeout
    selector = selectors.DefaultSelector()
    selector.register(proc.stdout, selectors.EVENT_READ)
    try:
        while pending or until not in text()[mark:]:
            # The prompt for the next command has appeared.
            if pending and prompts() > len(commands) - len(pending):
                proc.stdin.write(pending.pop(0).encode() + b"\n")
                proc.stdin.flush()
                mark = len(text())
                continue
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
    parser.add_argument("--flash", default="litespi", choices=["litespi", "rom"],
                        help="the flash model: LiteSPI's, or the FPGA build's RomFlash")
    parser.add_argument("--ethernet", action="store_true",
                        help="add the Ethernet ports, MDIO and two transceiver models")
    parser.add_argument("--firmware", choices=LANGUAGES,
                        help="boot this firmware from the flash (implies --ethernet)")
    parser.add_argument("--command", action="append", default=[],
                        help="a command to type at the BIOS prompt (repeatable)")
    args = parser.parse_args()
    binary = build(pathlib.Path(args.build_dir) / args.cpu_type, args.cpu_type,
                   flash=args.flash,
                   ethernet=TRANSCEIVERS if args.ethernet or args.firmware else None,
                   firmware=args.firmware)
    print(run(binary, args.until, args.timeout, args.command))


if __name__ == "__main__":
    main()

"""The FPGA target: the system on chip on a SQRL Acorn CLE-215+.

The Acorn is an M.2 card with a Xilinx Artix-7 200T (``xc7a200t-fbg484-3``).
fpgas.online keeps several in its welland site, each on a Raspberry Pi 5
that loads the FPGA over JTAG and talks to its UART (``evampire_rtl.acorn``
does both). The build uses openXC7, the open-source Yosys and
nextpnr-xilinx flow, which ``evampire_rtl.deps`` downloads.

The system on chip is the same ``EvampireSoC`` as in the simulation and on
the chip, at the chip's 50 MHz clock. Its program is in an SPI flash, as on
the chip; on the FPGA the flash is ``RomFlash``, a flash in block RAM that
answers reads with the same timing as the simulation's model of a flash,
connected to the SPI flash interface by internal wires. The card's own configuration flash holds
fpgas.online's design and is not touched.

The UART is on the card's P2 header (FPGA transmit on K2, receive on J2),
which fpgas.online wires to the Pi's serial port, and the four user LEDs,
which a camera over the card shows, run a LED chaser.

Usage: uv run python -m evampire_rtl.fpga [--cpu-type TYPE]

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import pathlib
import re

from litex.build.generic_platform import IOStandard, Misc, Pins, Subsignal
from litex.build.io import InferredSDRIO, SDRInput, SDROutput
from litex.build.yosys_wrapper import YosysWrapper
from litex.gen import LiteXModule
from litex.soc.cores.clock import S7PLL
from litex.soc.cores.led import LedChaser
from litex.soc.integration.builder import Builder
from litex_boards.platforms import sqrl_acorn
from migen import ClockDomain, ClockSignal, Record, Signal

from evampire_rtl import chip, deps
from evampire_rtl.ethernet.loopback import TRANSCEIVERS, add_loopback, loopback_pads
from evampire_rtl.firmware import FIRMWARE_OFFSET, LANGUAGES, boot_firmware
from evampire_rtl.firmware import build as firmware_build
from evampire_rtl.flash_rom import RomFlash
from evampire_rtl.soc import (CPU_TYPES, PROGRAM_OFFSET, PROGRAM_SIZE,
                              EvampireSoC)

# The card and its FPGA, as Project X-Ray names the part.
VARIANT = "cle-215+"
PART = "xc7a200tfbg484-3"

# The chip's clock, from the card's 200 MHz oscillator.
SYS_CLK_FREQ = chip.SYS_CLK_FREQ

# The UART pins as fpgas.online wires them to the Pi (its P2 header).
SERIAL_TX = "K2"
SERIAL_RX = "J2"
UART_BAUD = 115200
# The P2 header's two spare pins, wired to the Pi's GPIO3 and GPIO4: a
# heartbeat of the system clock and the state of its reset, which the Pi can
# read without the UART (``evampire_rtl.acorn``).
HEARTBEAT = "J5"
RUNNING = "H5"
HEARTBEAT_BIT = 24  # 50 MHz / 2**25: about 1.5 Hz

BUILD_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "fpga"
# nextpnr's log, in the build's gateware directory.
NEXTPNR_LOG = "sqrl_acorn_nextpnr.log"


class _FlipFlopSDR:
    """LiteX's generic lowering of an SDR register: a flip-flop. The SPI flash
    pins are inside the FPGA, between the SPI interface and the flash model,
    and the 7-series lowering (an IDDR or ODDR, which must sit at a pad)
    cannot be used on them."""

    @staticmethod
    def lower(dr):
        return InferredSDRIO(dr.i, dr.o, dr.clk, dr.clk_domain)


def platform():
    """litex-boards' Acorn, with the UART on the pins fpgas.online uses and
    SDR registers as flip-flops (``_FlipFlopSDR``)."""
    p = sqrl_acorn.Platform(variant=VARIANT, toolchain="openxc7")
    xilinx_get_verilog = p.get_verilog

    def get_verilog(*args, special_overrides=dict(), **kwargs):
        overrides = {SDRInput: _FlipFlopSDR, SDROutput: _FlipFlopSDR}
        overrides.update(special_overrides)
        return xilinx_get_verilog(*args, special_overrides=overrides, **kwargs)

    p.get_verilog = get_verilog
    # Flatten before synth_xilinx does, without the $scopeinfo cells in which
    # Yosys keeps the names of flattened modules: they drive nothing, and
    # openXC7's nextpnr-xilinx does not know them. And mark every wire as no
    # state machine: Yosys's FSM extraction, which only re-encodes state
    # machines, stops on PicoRV32's mem_wordsize with an internal assertion
    # (consteval.h, a cell without a Y port).
    template = list(YosysWrapper._default_template)
    template.insert(template.index("synth_{target} {synth_opts} -top {build_name}"),
                    "hierarchy -top {build_name}\nproc\nflatten -noscopeinfo\n"
                    "setattr -set fsm_encoding \"none\" w:*")
    p.toolchain._yosys_template = template
    # nextpnr-xilinx checks every clock against --freq: it does not carry
    # the oscillator's constraint through the PLL. LiteX gives it the highest
    # constraint, the 200 MHz oscillator; give it the system clock instead.
    # The oscillator's 200 MHz then goes unchecked, but it only feeds the PLL.
    toolchain = p.toolchain
    litex_timing_constraints = toolchain.build_timing_constraints

    def build_timing_constraints(vns):
        result = litex_timing_constraints(vns)
        toolchain._nextpnr._pnr_opts = re.sub(
            r"--freq [0-9.]+", f"--freq {SYS_CLK_FREQ / 1e6:g}", toolchain._nextpnr._pnr_opts)
        # Keep nextpnr's log, which evampire_rtl.fpga_report reads.
        toolchain._nextpnr._pnr_opts += f" --log {NEXTPNR_LOG}"
        return result

    toolchain.build_timing_constraints = build_timing_constraints
    cm = p.constraint_manager
    cm.available = [r for r in cm.available if r[0] != "serial"]
    p.add_extension([("serial", 0,
                      Subsignal("tx", Pins(SERIAL_TX)),
                      Subsignal("rx", Pins(SERIAL_RX)),
                      Misc("SLEW=FAST"),
                      IOStandard("LVCMOS33")),
                     ("p2_gpio", 0,
                      Subsignal("heartbeat", Pins(HEARTBEAT)),
                      Subsignal("running", Pins(RUNNING)),
                      IOStandard("LVCMOS33"))])
    return p


class _CRG(LiteXModule):
    """The system clock from the 200 MHz oscillator; reset until the PLL
    locks."""

    def __init__(self, platform, sys_clk_freq, loop_clock=False):
        # The SoC's reset register drives this.
        self.rst = Signal()
        self.cd_sys = ClockDomain()
        self.pll = pll = S7PLL(speedgrade=-3)
        self.comb += pll.reset.eq(self.rst)
        clk200 = platform.request("clk200")
        pll.register_clkin(clk200, 200e6)
        pll.create_clkout(self.cd_sys, sys_clk_freq)
        if loop_clock:
            # The Ethernet loopback's receive clock: the system clock a
            # quarter of a cycle late (ethernet.loopback.add_loopback).
            self.cd_eth_loop = ClockDomain()
            pll.create_clkout(self.cd_eth_loop, sys_clk_freq, phase=90)
        platform.add_false_path_constraints(self.cd_sys.clk, pll.clkin)


def _soc(cpu_type, flash_init, firmware=False):
    """The SoC on the Acorn. With ``firmware``, it also has both Ethernet
    ports and MDIO, wired inside the FPGA with transceiver models
    (``ethernet.loopback``), since the board has no Ethernet, and the BIOS
    boots the firmware that follows it in the flash."""
    p = platform()
    pads = Record([("cs_n", 1), ("clk", 1), ("mosi", 1), ("miso", 1)])
    eth_pads = loopback_pads() if firmware else None
    soc = EvampireSoC(p,
        crg           = _CRG(p, SYS_CLK_FREQ, loop_clock=firmware),
        sys_clk_freq  = SYS_CLK_FREQ,
        cpu_type      = cpu_type,
        uart_baudrate = UART_BAUD,
        spiflash_pads = pads,
        ethernet_pads = eth_pads)
    if firmware:
        add_loopback(soc, eth_pads, TRANSCEIVERS, rx_clock=ClockSignal("eth_loop"))
    soc.flash = RomFlash(pads, flash_init)
    soc.leds = LedChaser(pads=p.request_all("user_led"), sys_clk_freq=SYS_CLK_FREQ)
    gpio = p.request("p2_gpio")
    counter = Signal(HEARTBEAT_BIT + 1)
    running = Signal()
    soc.sync += [counter.eq(counter + 1), running.eq(1)]
    soc.comb += [gpio.heartbeat.eq(counter[HEARTBEAT_BIT]), gpio.running.eq(running)]
    if firmware:
        boot_firmware(soc)
    else:
        # As in the simulation: straight to the prompt, with the BIOS's
        # checksum test of its own image in the flash.
        soc.add_config("BIOS_NO_BOOT")
    return soc


def build(build_dir=BUILD_DIR, cpu_type=CPU_TYPES[0], firmware=None):
    """Build the bitstream and return its path.

    The flash model holds the BIOS, which the build compiles, so the build
    runs twice, as the simulation's does (``sim.build``). With ``firmware``
    ("c" or "rust"), the flash also holds that firmware after the BIOS, and
    the build goes into its own directory."""
    name = cpu_type if firmware is None else f"{cpu_type}-{firmware}"
    build_dir = pathlib.Path(build_dir).resolve() / name
    deps.ensure_all()
    deps.fpga_env(PART)
    bios_bin = build_dir / "software" / "bios" / "bios.bin"
    Builder(_soc(cpu_type, flash_init=[], firmware=bool(firmware)),
            output_dir=str(build_dir), csr_json=str(build_dir / "csr.json"),
            compile_gateware=False).build(run=False)
    bios = bios_bin.read_bytes()
    if len(bios) > PROGRAM_SIZE:
        raise RuntimeError(f"the BIOS is {len(bios)} bytes, more than the "
                           f"{PROGRAM_SIZE} bytes set aside in the flash")
    flash_init = [(PROGRAM_OFFSET, bios)]
    if firmware:
        # A segment of its own: the gap after the BIOS takes no block RAM.
        flash_init.append((FIRMWARE_OFFSET, firmware_build(build_dir, firmware)))
    soc = _soc(cpu_type, flash_init=flash_init, firmware=bool(firmware))
    builder = Builder(soc, output_dir=str(build_dir))
    # nextpnr fails the build if the system clock's timing is not met.
    builder.build(timingstrict=True)
    if bios_bin.read_bytes() != bios:
        raise RuntimeError("the BIOS of the second build pass differs from the one "
                           "in the flash model")
    bitstream = pathlib.Path(builder.gateware_dir) / f"{soc.platform.name}.bit"
    if not bitstream.is_file():
        bitstream = next(pathlib.Path(builder.gateware_dir).glob("*.bit"))
    return bitstream


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cpu-type", default=CPU_TYPES[0], choices=CPU_TYPES)
    parser.add_argument("--firmware", choices=LANGUAGES,
                        help="add the Ethernet loopback and boot this firmware")
    args = parser.parse_args()
    print(build(cpu_type=args.cpu_type, firmware=args.firmware))


if __name__ == "__main__":
    main()

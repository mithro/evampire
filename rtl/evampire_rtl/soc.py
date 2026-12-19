"""The evampire system on chip: the RISC-V processor and its peripherals.

The processor core is not decided (see ``docs/requirements.rst``), so the
core is a parameter. ``CPU_TYPES`` lists the cores that every change is built
and tested with.

The program is held in an external SPI flash chip, not on the chip
(``docs/requirements.rst``), because on gf180mcu every byte of memory costs
die area. The processor runs it in place: LiteSPI maps the flash into the
address space and reads it a word at a time. The program is the LiteX BIOS
for now. The data SRAM is on the chip, and its size is a parameter.

SPDX-License-Identifier: Apache-2.0
"""

import math

from litex.soc.integration.soc import SoCConstant, SoCRegion
from litex.soc.integration.soc_core import SoCCore
from litespi.flash_model import LiteSPINORFlashModel
from litespi.modules import W25Q128JV
from litespi.opcodes import SpiNorFlashOpCodes
from litespi.phy.generic import LiteSPIPHY

from migen import ClockDomain, Module, ResetSignal
from migen.genlib.cdc import MultiReg

from evampire_rtl.ethernet.core import PORTS as ETH_PORTS
from evampire_rtl.ethernet.core import EthernetClocks, EthernetPorts
from evampire_rtl.ethernet.mdio import MdioBitbang
from evampire_rtl.power.cc import CcHelpers
from evampire_rtl.power.ports import PowerPorts
from evampire_rtl.usb.serial import UsbSerial
from evampire_rtl.sram import Gf180Sram

# The cores built and tested by CI. The first is the default.
CPU_TYPES = ("vexriscv", "serv", "picorv32")

# The LiteX variant of each core. VexRiscv's "minimal" variant has no
# instruction or data cache, which LiteX's default VexRiscv has and which
# would cost about 3.7 mm² of SRAM (docs/rtl/resources.rst). SERV and
# PicoRV32 use LiteX's default variant, "standard", which has no cache
# either.
CPU_VARIANTS = {
    "vexriscv": "minimal",
    "serv": "standard",
    "picorv32": "standard",
}

# The data SRAM, in bytes. The BIOS needs at most 2144 bytes for its data on
# any of the cores; 4 KiB leaves the rest for the stack, and is the smallest
# power of two with which the boot test passes on all of them.
SRAM_SIZE = 0x1000

# The SPI flash. The part is a reference example of a common 16 MiB SPI NOR
# flash; the design uses only the plain read command (0x03), with one data
# line each way, which every SPI NOR flash has.
SPIFLASH_MODULE = W25Q128JV(SpiNorFlashOpCodes.READ_1_1_1)
SPIFLASH_ORIGIN = 0x20000000
# The highest SPI clock asked for, in Hz: LiteX's default for a SPI flash.
# The SPI clock is the system clock divided by an even number, at least 4.
# At 2, the pin-level flash model's answer, which comes one system clock
# after the SPI clock's falling edge, arrives on the edge where the PHY
# samples it, and reads come back one bit late (tests/test_spiflash.py).
SPIFLASH_CLK_FREQ = 20e6
SPIFLASH_MIN_DIVISOR = 4

# Where the program sits in the flash, and the most it may take.
PROGRAM_OFFSET = 0
PROGRAM_SIZE = 0x10000


def spiflash_divisor(sys_clk_freq, clk_freq=SPIFLASH_CLK_FREQ):
    """The even divisor of the system clock, at least
    ``SPIFLASH_MIN_DIVISOR``, that gives an SPI clock of at most
    ``clk_freq``."""
    divisor = max(SPIFLASH_MIN_DIVISOR, math.ceil(sys_clk_freq / clk_freq))
    return divisor + divisor % 2


# The CC lines of the chip's one USB Type-C port: CC1 and CC2, each with
# its own comparator and BMC driver (docs/power/usb-pd/analogue.rst).
CC_LINES = 2

# The power ports: Ethernet ports A and B and the USB Type-C port, each
# with a switch and a voltage and current measurement; and the Ethernet
# ports that can be powered devices, each with a start-up sequencer
# (evampire_rtl.power.ports).
POWER_PORTS = 3
PD_PORTS = 2


class EvampireSoC(SoCCore):
    """The processor, its SRAM, a UART and the SPI flash, on any LiteX
    platform.

    ``platform`` and ``crg`` come from the target (simulation, ASIC or FPGA),
    so that this class has no target-specific code. ``spiflash_pads`` are
    the SPI flash pins; by default they are the platform's ``spiflash`` pins,
    and a simulation passes its own, connected to a flash model.

    ``ethernet_pads``, if given, adds the two Ethernet ports and their
    management interface: a dict with ``a`` and ``b`` (each port's RGMII
    pins), ``clk125`` (the transmit clock) and ``mdio`` (``ethernet_pins``
    gives them from a platform's pins).

    ``cc_pads``, if given, adds the timing helpers of each CC line of the
    USB Type-C port (``evampire_rtl.power.cc``), named ``cc1``, ``cc2``
    and so on: a list with each line's ``rx``, ``tx`` and ``tx_en``
    (``cc_pins`` gives them from a platform's pins).

    ``usb_pads``, if given, adds the USB serial port's helpers
    (``evampire_rtl.usb.serial``), named ``usb``, with their 48 MHz clock
    domain ``usb`` from ``usb_pads.clk48`` (``usb_pins`` gives them from a
    platform's pins).

    ``power_pads``, if given, adds the power port helpers
    (``evampire_rtl.power.ports``), named ``power``: an object with
    ``samples``, ``switches`` and ``classifiers`` (``power_pins`` gives them
    from a platform's pins).

    With ``sram_macros``, the data SRAM is built from the foundry's SRAM
    macros (``evampire_rtl.sram``), as on the chip; otherwise it is LiteX's
    SRAM, which every simulator and FPGA can run.
    """

    def __init__(self, platform, crg, sys_clk_freq,
                 cpu_type=CPU_TYPES[0],
                 sram_size=SRAM_SIZE,
                 uart_name="serial",
                 spiflash_pads=None,
                 sram_macros=False,
                 ethernet_pads=None,
                 cc_pads=None,
                 power_pads=None,
                 usb_pads=None,
                 **kwargs):
        self.crg = crg
        SoCCore.__init__(self, platform,
            clk_freq             = sys_clk_freq,
            ident                = "evampire",
            cpu_type             = cpu_type,
            cpu_variant          = CPU_VARIANTS[cpu_type],
            cpu_reset_address    = SPIFLASH_ORIGIN + PROGRAM_OFFSET,
            integrated_rom_size  = 0,
            integrated_sram_size = 0 if sram_macros else sram_size,
            uart_name            = uart_name,
            **kwargs)

        if sram_macros:
            self.sram = Gf180Sram(sram_size)
            self.bus.add_slave("sram", self.sram.bus, SoCRegion(
                origin = self.mem_map["sram"],
                size   = sram_size,
                mode   = "rwx"))

        if ethernet_pads is not None:
            # The two RGMII ports and the forwarding path between them
            # (evampire_rtl.ethernet).
            pads = {p: ethernet_pads[p] for p in ETH_PORTS}
            self.ethclk = EthernetClocks(ethernet_pads["clk125"], pads)
            self.ethernet = EthernetPorts(pads, macros=sram_macros)
            # MDC and MDIO, which the firmware drives bit by bit. The name
            # gives the registers the names the LiteX BIOS's MDIO commands
            # use (evampire_rtl.ethernet.mdio).
            self.ethphy_mdio = MdioBitbang(ethernet_pads["mdio"])

        for i, pads in enumerate(cc_pads or []):
            setattr(self, f"cc{i + 1}", CcHelpers(pads))

        if power_pads is not None:
            self.power = PowerPorts(power_pads, sys_clk_freq)

        if usb_pads is not None:
            # The 48 MHz domain takes the system's reset through two of its
            # own flip-flops, so that it is released on its clock.
            self.clock_domains.cd_usb = ClockDomain("usb")
            self.comb += self.cd_usb.clk.eq(usb_pads.clk48)
            self.specials += MultiReg(ResetSignal("sys"), self.cd_usb.rst, "usb", reset=1)
            self.usb = UsbSerial(usb_pads)

        if spiflash_pads is None:
            spiflash_pads = platform.request("spiflash")
        self.mem_map["spiflash"] = SPIFLASH_ORIGIN
        divisor = spiflash_divisor(sys_clk_freq)
        phy = LiteSPIPHY(spiflash_pads, SPIFLASH_MODULE,
                         device          = platform.device,
                         default_divisor = divisor)
        # add_spi_flash works out the clock it tells the software from
        # clk_freq, with its own rounding; giving it the clock the PHY runs
        # at keeps the two the same.
        self.add_spi_flash(mode="1x", module=SPIFLASH_MODULE, phy=phy,
                           clk_freq=sys_clk_freq / divisor, with_master=False)
        self.constants["SPIFLASH_PHY_MIN_DIVISOR"] = SoCConstant(SPIFLASH_MIN_DIVISOR)
        # The BIOS lowers the SPI clock divisor at start-up until reads from
        # the flash fail. The processor runs from that flash, so its own
        # instruction fetches would fail first: keep the divisor set here.
        self.add_constant("SPIFLASH_SKIP_FREQ_INIT")
        # The BIOS is linked to run from the flash.
        self.bus.add_region("rom", SoCRegion(
            origin = SPIFLASH_ORIGIN + PROGRAM_OFFSET,
            size   = PROGRAM_SIZE,
            linker = True))


def ethernet_pins(platform):
    """The Ethernet pins of ``platform`` (``eth`` 0 and 1, ``eth_clk125`` and
    ``mdio``), as ``EvampireSoC`` takes them."""
    pads = {p: platform.request("eth", i) for i, p in enumerate(ETH_PORTS)}
    pads["clk125"] = platform.request("eth_clk125")
    pads["mdio"] = platform.request("mdio")
    return pads


def cc_pins(platform):
    """The CC pins of ``platform`` (``cc`` 1 to ``CC_LINES``, so that the
    pins of CC1 are ``cc1_*``, like its registers), as ``EvampireSoC``
    takes them."""
    return [platform.request("cc", i) for i in range(1, CC_LINES + 1)]


def usb_pins(platform):
    """The USB serial port's pins of ``platform`` (``usb``), as
    ``EvampireSoC`` takes them."""
    return platform.request("usb")


class _PowerPins:
    pass


def power_pins(platform):
    """The power pins of ``platform`` (``adc``, ``power_switch`` 0 to
    ``POWER_PORTS`` - 1 and ``poe_pd`` 0 to ``PD_PORTS`` - 1), as
    ``EvampireSoC`` takes them."""
    pads = _PowerPins()
    pads.samples = platform.request("adc")
    pads.switches = [platform.request("power_switch", i) for i in range(POWER_PORTS)]
    pads.classifiers = [platform.request("poe_pd", i) for i in range(PD_PORTS)]
    return pads


class FlashChip(Module):
    """An SPI flash chip inside the design: LiteSPI's pin-level model, which
    the simulation puts on the SPI flash pins in place of a real chip. (The
    FPGA build uses ``flash_rom.RomFlash``.)

    A plain Migen module, so that LiteX does not look inside it for
    registers. LiteX gives the model's memory a register window otherwise,
    which moves every register after it, so the BIOS compiled for one build
    would not match another.
    """

    def __init__(self, pads, init):
        self.submodules.model = LiteSPINORFlashModel(pads, SPIFLASH_MODULE, init=init)

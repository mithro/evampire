"""LiteSPI reads the SPI flash through its real PHY, at the pins.

The flash is LiteSPI's pin-level model of a SPI NOR flash, so these tests
check the SPI commands and timing that the chip's pins carry, not a model
of the PHY. They run in Migen's own simulator, which takes seconds.

SPDX-License-Identifier: Apache-2.0
"""

import pytest
from litespi import LiteSPI
from litespi.flash_model import LiteSPINORFlashModel
from litespi.phy.generic import LiteSPIPHY
from migen import Module, Record, run_simulation

from evampire_rtl.soc import SPIFLASH_MIN_DIVISOR, SPIFLASH_MODULE, spiflash_divisor

# A pattern that tells apart every byte of the first words.
INIT = [(i * 37 + 11) & 0xff for i in range(64)]


class _Dut(Module):
    def __init__(self, divisor):
        pads = Record([("cs_n", 1), ("clk", 1), ("mosi", 1), ("miso", 1)])
        self.submodules.phy = LiteSPIPHY(pads, SPIFLASH_MODULE, device="sim",
                                         default_divisor=divisor)
        self.submodules.spi = LiteSPI(self.phy, mmap_endianness="little",
                                      with_master=False)
        self.submodules.flash = LiteSPINORFlashModel(pads, SPIFLASH_MODULE, init=INIT)


def _read_words(divisor, addresses):
    dut = _Dut(divisor)
    got = []

    def bus():
        for adr in addresses:
            got.append((yield from dut.spi.bus.read(adr)))

    run_simulation(dut, bus(), vcd_name=None)
    return got


def _expected(adr):
    b = INIT[adr * 4:adr * 4 + 4]
    return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)


@pytest.mark.parametrize("divisor", [SPIFLASH_MIN_DIVISOR, 8])
def test_reads_words_in_order(divisor):
    addresses = [0, 1, 2, 3]
    assert _read_words(divisor, addresses) == [_expected(a) for a in addresses]


@pytest.mark.parametrize("divisor", [SPIFLASH_MIN_DIVISOR, 8])
def test_reads_words_out_of_order(divisor):
    addresses = [5, 0, 9, 1]
    assert _read_words(divisor, addresses) == [_expected(a) for a in addresses]


def test_reads_wrong_at_divisor_2():
    """At divisor 2 the model's answer meets the PHY's sampling edge, which
    is why ``SPIFLASH_MIN_DIVISOR`` is 4. If this starts reading correctly,
    the limit can come down."""
    addresses = [0, 1]
    assert _read_words(2, addresses) != [_expected(a) for a in addresses]


@pytest.mark.parametrize("sys_clk_freq, divisor", [
    (1e6, 4),     # the simulation: far below 20 MHz, held at the minimum
    (50e6, 4),    # 12.5 MHz
    (100e6, 6),   # 5 rounds up to the next even number: 16.7 MHz
    (200e6, 10),  # 20 MHz exactly
])
def test_divisor(sys_clk_freq, divisor):
    assert spiflash_divisor(sys_clk_freq) == divisor

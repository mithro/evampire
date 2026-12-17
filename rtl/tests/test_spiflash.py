"""LiteSPI reads the SPI flash through its real PHY, at the pins.

The flash is LiteSPI's pin-level model of a SPI NOR flash, so these tests
check the SPI commands and timing that the chip's pins carry, not a model
of the PHY. The same reads run against ``RomFlash``, the flash that the
FPGA build holds in block RAM, which must give the same data in the same
number of clock cycles. They run in Migen's own simulator, which takes
seconds.

SPDX-License-Identifier: Apache-2.0
"""

import pytest
from litespi import LiteSPI
from litespi.flash_model import LiteSPINORFlashModel
from litespi.phy.generic import LiteSPIPHY
from migen import Module, Record, run_simulation

from evampire_rtl.flash_rom import RomFlash
from evampire_rtl.soc import SPIFLASH_MIN_DIVISOR, SPIFLASH_MODULE, spiflash_divisor

# A pattern that tells apart every byte of the first words.
INIT = [(i * 37 + 11) & 0xff for i in range(64)]


MODELS = {
    "litespi": lambda pads, init: LiteSPINORFlashModel(pads, SPIFLASH_MODULE, init=init),
    "rom": RomFlash,
}


class _Dut(Module):
    def __init__(self, divisor, model="litespi", init=INIT):
        pads = Record([("cs_n", 1), ("clk", 1), ("mosi", 1), ("miso", 1)])
        self.submodules.phy = LiteSPIPHY(pads, SPIFLASH_MODULE, device="sim",
                                         default_divisor=divisor)
        self.submodules.spi = LiteSPI(self.phy, mmap_endianness="little",
                                      with_master=False)
        self.submodules.flash = MODELS[model](pads, init)


def _read_timed(divisor, addresses, model="litespi", init=INIT):
    """Read the words at ``addresses`` over the flash's bus, and return
    ``(values, cycles)``: the data, and the system clock cycles from each
    request to its acknowledge."""
    dut = _Dut(divisor, model, init)
    bus = dut.spi.bus
    values, cycles = [], []

    def reader():
        for adr in addresses:
            yield bus.adr.eq(adr)
            yield bus.sel.eq(0xf)
            yield bus.we.eq(0)
            yield bus.cyc.eq(1)
            yield bus.stb.eq(1)
            yield
            n = 1
            while not (yield bus.ack):
                yield
                n += 1
            values.append((yield bus.dat_r))
            cycles.append(n)
            yield bus.cyc.eq(0)
            yield bus.stb.eq(0)
            yield

    run_simulation(dut, reader(), vcd_name=None)
    return values, cycles


def _read_words(divisor, addresses, model="litespi"):
    return _read_timed(divisor, addresses, model)[0]


def _expected(adr):
    b = INIT[adr * 4:adr * 4 + 4]
    return b[0] | (b[1] << 8) | (b[2] << 16) | (b[3] << 24)


@pytest.mark.parametrize("model", MODELS)
@pytest.mark.parametrize("divisor", [SPIFLASH_MIN_DIVISOR, 8])
def test_reads_words_in_order(divisor, model):
    addresses = [0, 1, 2, 3]
    assert _read_words(divisor, addresses, model) == [_expected(a) for a in addresses]


@pytest.mark.parametrize("model", MODELS)
@pytest.mark.parametrize("divisor", [SPIFLASH_MIN_DIVISOR, 8])
def test_reads_words_out_of_order(divisor, model):
    addresses = [5, 0, 9, 1]
    assert _read_words(divisor, addresses, model) == [_expected(a) for a in addresses]


@pytest.mark.parametrize("divisor", [SPIFLASH_MIN_DIVISOR, 8])
def test_rom_flash_times_like_litespis_model(divisor):
    """RomFlash answers in the same clock cycles as LiteSPI's model, for
    reads that continue a command and reads that start one."""
    for addresses in ([0, 1, 2, 3], [0, 9, 3, 12, 13]):
        assert (_read_timed(divisor, addresses, "rom")
                == _read_timed(divisor, addresses, "litespi"))


@pytest.mark.parametrize("model", MODELS)
def test_reads_past_the_contents_as_erased(model):
    """Past the end of its contents the flash reads 0xff, as erased."""
    init = INIT[:10]
    values, _ = _read_timed(SPIFLASH_MIN_DIVISOR, [2, 3, 4], model, init)
    # Word 2 is bytes 8 and 9, then two erased bytes.
    assert values == [0xffff0000 | (init[9] << 8) | init[8], 0xffffffff, 0xffffffff]


def test_rom_flash_segments_read_as_one_flash():
    """RomFlash with segments (the FPGA build's BIOS and firmware) reads as
    LiteSPI's model holding the same bytes with 0xff between them, in the
    same clock cycles, across the gap and its edges."""
    first, second = INIT[:20], INIT[20:44]
    flat = first + [0xff] * 12 + second       # second at byte 32
    segments = [(0, first), (32, second)]
    addresses = [0, 4, 5, 7, 8, 9, 10, 2, 13]
    assert (_read_timed(SPIFLASH_MIN_DIVISOR, addresses, "rom", segments)
            == _read_timed(SPIFLASH_MIN_DIVISOR, addresses, "litespi", flat))


def test_rom_flash_rejects_overlapping_segments():
    pads = Record([("cs_n", 1), ("clk", 1), ("mosi", 1), ("miso", 1)])
    with pytest.raises(ValueError):
        RomFlash(pads, [(0, [1, 2, 3, 4]), (2, [5, 6])])


@pytest.mark.parametrize("divisor, next_word, other_word", [
    (4, 131, 274),
    (8, 259, 530),
])
def test_cycles_per_word(divisor, next_word, other_word):
    """System clock cycles from request to acknowledge for one 32-bit read,
    as docs/rtl/spi-flash.rst gives them. A read at the next address
    continues the command; any other address starts a new one."""
    _, cycles = _read_timed(divisor, [0, 1, 2])
    assert cycles[1:] == [next_word, next_word]
    _, cycles = _read_timed(divisor, [0, 9, 3])
    assert cycles[1:] == [other_word, other_word]


def test_reads_wrong_at_divisor_2():
    """At divisor 2 the model's answer meets the PHY's sampling edge, which
    is why ``SPIFLASH_MIN_DIVISOR`` is 4. If this starts reading correctly,
    the limit can come down."""
    for adr, word in zip([0, 1, 5], _read_words(2, [0, 1, 5])):
        got = [(word >> (8 * i)) & 0xff for i in range(4)]
        sent = INIT[adr * 4:adr * 4 + 4]
        # The flash sends each byte most significant bit first. Read one bit
        # late, every byte's lower 7 bits are the 7 bits the flash sent first,
        # and its top bit is the last bit of the byte before.
        for i in range(4):
            assert got[i] & 0x7f == sent[i] >> 1
            if i:
                assert got[i] >> 7 == sent[i - 1] & 1


@pytest.mark.parametrize("sys_clk_freq, divisor", [
    (1e6, 4),     # the simulation: far below 20 MHz, held at the minimum
    (50e6, 4),    # 12.5 MHz
    (100e6, 6),   # 5 rounds up to the next even number: 16.7 MHz
    (200e6, 10),  # 20 MHz exactly
])
def test_divisor(sys_clk_freq, divisor):
    assert spiflash_divisor(sys_clk_freq) == divisor

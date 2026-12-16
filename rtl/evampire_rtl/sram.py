"""The data SRAM built from the foundry's SRAM macros.

``Gf180Sram`` is a 32-bit Wishbone slave made of ``gf180mcu_fd_ip_sram``
macros of 512 words of 8 bits. Each row of four macros holds 512 words, one
macro per byte lane, so a 4 KiB SRAM is two rows of four. The macros are
instantiated by name; their behaviour, layout and timing come from the PDK.

How a macro works (its Verilog model and Liberty files in the PDK):

* Everything happens at the rising edge of ``CLK``. With ``CEN`` (chip
  enable, active low) low, ``GWEN`` (global write enable, active low) high
  reads the word at ``A``, which appears on ``Q`` after the edge and stays
  there until the next read.
* With ``GWEN`` low, the edge writes ``D`` into the word at ``A``, but only
  the bits whose ``WEN`` bit (write enable, active low) is low; the others
  keep their value. This gives byte writes for free.
* ``CEN`` must go from high to low once after power-up before the macro
  works, so it is held high whenever no access is under way, reset
  included.

Wishbone reads and writes take one cycle: the request is sampled at an edge,
which starts the macro access, and ``ack`` comes in the next cycle, when the
read data is on ``Q``.

SPDX-License-Identifier: Apache-2.0
"""

from litex.soc.interconnect import wishbone
from migen import (Array, Cat, ClockSignal, Instance, Module, Replicate,
                   Signal, log2_int)

MACRO = "gf180mcu_fd_ip_sram__sram512x8m8wm1"
MACRO_WORDS = 512
LANES = 4  # bytes in a 32-bit word, one macro each


class Gf180Sram(Module):
    """A ``size``-byte SRAM of 512 x 8 macros behind a Wishbone slave."""

    def __init__(self, size):
        words = size // LANES
        rows = words // MACRO_WORDS
        # Whole rows of macros, and a power of two of them, so that the
        # row is a field of the word address.
        if size % LANES or words % MACRO_WORDS or rows < 1 or rows & (rows - 1):
            raise ValueError(f"the SRAM must be {MACRO_WORDS * LANES} bytes "
                             f"times a power of two, not {size}")
        self.bus = bus = wishbone.Interface(data_width=32,
                                            adr_width=log2_int(words))
        self.macros = rows * LANES

        a_bits = log2_int(MACRO_WORDS)
        address = bus.adr[:a_bits]
        row = Signal(max=max(rows, 2))
        read_row = Signal.like(row)
        if rows > 1:
            self.comb += row.eq(bus.adr[a_bits:log2_int(words)])

        # The macros are enabled for the whole Wishbone cycle, not only until
        # ack: a macro samples its inputs a little after the clock edge
        # (hold time), so an enable that fell at the very edge where it reads
        # would cut the access short. Repeating a read or a write on the ack
        # edge, with the same address and data, changes nothing.
        active = Signal()
        self.comb += active.eq(bus.cyc & bus.stb)
        self.sync += [
            bus.ack.eq(active & ~bus.ack),
            read_row.eq(row),
        ]

        q = [Signal(32, name=f"q{r}") for r in range(rows)]
        for r in range(rows):
            for lane in range(LANES):
                self.specials += Instance(MACRO,
                    name     = f"sram_r{r}_b{lane}",
                    i_CLK    = ClockSignal("sys"),
                    i_CEN    = ~(active & (row == r)),
                    i_GWEN   = ~bus.we,
                    i_WEN    = Replicate(~bus.sel[lane], 8),
                    i_A      = address,
                    i_D      = bus.dat_w[8 * lane:8 * lane + 8],
                    o_Q      = q[r][8 * lane:8 * lane + 8])
        self.comb += bus.dat_r.eq(Array(q)[read_row] if rows > 1 else q[0])

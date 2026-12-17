"""An SPI NOR flash that answers reads from block RAM, for FPGA builds.

The system on chip runs its program from an external SPI flash. On the FPGA
the flash is inside the design, on internal wires. LiteSPI's pin-level model
of a flash (``litespi.flash_model``), which the simulation uses, reads its
memory without a clock, through two ports; on an FPGA that becomes
distributed RAM and a wide multiplexer, which limits the system clock of
the whole design to about 36 MHz on the Acorn. ``RomFlash`` holds the same
data in block RAM with a clocked read port.

It answers only what the system on chip sends: the read command 0x03 with a
24-bit address, one bit per SPI clock (SPI mode 0), and then data, one byte
after another, for as long as chip select stays low. Other commands are
ignored. Its timing on the pins is that of LiteSPI's model: the first data
bit is on MISO one system clock after the last address bit is taken, and
each further bit after a falling SPI clock edge. tests/test_spiflash.py
reads through LiteSPI's real PHY from both models and checks that the data
and the clock cycles are the same.

The clocked read takes one system clock: the port is given the address as
the last address bit arrives, and the following address while each byte is
sent, so the next byte is always ready. LiteSPI's PHY reads it correctly
with an SPI clock of 4 or more system clocks, the system on chip's
``SPIFLASH_MIN_DIVISOR``.

SPDX-License-Identifier: Apache-2.0
"""

from migen import (Cat, FSM, If, Memory, Module, Mux, NextState, NextValue,
                   ResetInserter, Signal)

READ = 0x03
ADDRESS_BITS = 24


class RomFlash(Module):
    """``init`` is the flash's contents: either bytes from address 0, or a
    list of ``(offset, bytes)`` segments. Everywhere else the flash reads
    0xff, as an erased flash does. Each segment is a memory of its own, so a
    gap between two, such as the one between the BIOS and the firmware,
    takes no block RAM. ``pads`` has ``cs_n``, ``clk``, ``mosi`` and
    ``miso``."""

    def __init__(self, pads, init):
        if isinstance(init, (bytes, bytearray)) or not init or isinstance(init[0], int):
            init = [(0, init)]
        segments = [(offset, list(data)) for offset, data in init if len(data)]
        ends = sorted((offset, offset + len(data)) for offset, data in segments)
        if any(a[1] > b[0] for a, b in zip(ends, ends[1:])):
            raise ValueError("RomFlash segments overlap")
        ports = []
        for offset, data in segments:
            mem = Memory(8, max(len(data), 2), init=data)
            port = mem.get_port()  # one clock from address to data
            self.specials += mem, port
            ports.append((offset, len(data), port))

        # SPI clock edges, seen in the system clock domain.
        clk_d = Signal()
        rise, fall = Signal(), Signal()
        self.sync += clk_d.eq(pads.clk)
        self.comb += [rise.eq(pads.clk & ~clk_d), fall.eq(~pads.clk & clk_d)]

        command = Signal(8)
        address = Signal(ADDRESS_BITS)
        count = Signal(max=ADDRESS_BITS)
        read_addr = Signal(ADDRESS_BITS)
        shift = Signal(8)
        bit = Signal(max=8)
        sampled = Signal()  # a rising edge came since the last shift
        in_range = Signal()

        command_next = Signal(8)
        address_next = Signal(ADDRESS_BITS)
        self.comb += [
            command_next.eq(Cat(pads.mosi, command)[:8]),
            address_next.eq(Cat(pads.mosi, address)[:ADDRESS_BITS]),
        ]

        fsm = ResetInserter()(FSM(reset_state="COMMAND"))
        self.submodules.fsm = fsm
        self.comb += fsm.reset.eq(pads.cs_n)
        self.sync += If(pads.cs_n, command.eq(0), address.eq(0), count.eq(0))

        # The read port's address: the new address while it arrives, so that
        # its first byte is ready one clock after the last address bit, and
        # the next address while bytes are sent.
        wanted = Signal(ADDRESS_BITS)
        self.comb += wanted.eq(Mux(fsm.ongoing("ADDRESS"), address_next, read_addr + 1))
        # Each segment's port reads the wanted address, less its offset;
        # the byte comes from the segment that holds the address, one clock
        # later, or is 0xff.
        data = Signal(8)
        found = 0
        value = 0
        for offset, length, port in ports:
            hit = Signal()
            here = (wanted >= offset) & (wanted < offset + length)
            self.comb += port.adr.eq(Mux(here, wanted - offset, 0))
            self.sync += hit.eq(here)
            found = found | hit
            value = value | Mux(hit, port.dat_r, 0)
        self.comb += in_range.eq(found)
        self.comb += data.eq(Mux(in_range, value, 0xff))

        fsm.act("COMMAND",
            If(rise,
                NextValue(command, command_next),
                If(count == 7,
                    NextValue(count, 0),
                    If(command_next == READ, NextState("ADDRESS"))
                    .Else(NextState("IGNORE")),
                ).Else(NextValue(count, count + 1)),
            ),
        )
        fsm.act("ADDRESS",
            If(rise,
                NextValue(address, address_next),
                If(count == ADDRESS_BITS - 1,
                    NextValue(read_addr, address_next),
                    NextState("LOAD"),
                ).Else(NextValue(count, count + 1)),
            ),
        )
        fsm.act("LOAD",
            NextValue(shift, data),
            NextValue(bit, 0),
            NextValue(sampled, 0),
            NextState("DATA"),
        )
        fsm.act("DATA",
            If(rise, NextValue(sampled, 1)),
            If(fall & sampled,
                NextValue(sampled, 0),
                If(bit == 7,
                    NextValue(read_addr, read_addr + 1),
                    NextValue(shift, data),
                    NextValue(bit, 0),
                ).Else(
                    NextValue(shift, shift << 1),
                    NextValue(bit, bit + 1),
                ),
            ),
        )
        fsm.act("IGNORE")

        self.comb += pads.miso.eq(Mux(fsm.ongoing("DATA"), shift[7], 1))

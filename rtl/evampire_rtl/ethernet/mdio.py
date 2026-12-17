"""MDC and MDIO, driven by the processor's firmware bit by bit
(docs/ethernet/rgmii/mdio.rst).

``MdioBitbang`` gives the firmware three output bits and one input bit. Its
registers have the names and layout of LiteEth's ``LiteEthPHYMDIO`` (``w``
with ``mdc``, ``oe`` and ``w``; ``r`` with ``r``), so that the LiteX BIOS's
``mdio_read``, ``mdio_write`` and ``mdio_dump`` commands and its
``libliteeth`` MDIO functions drive it unchanged when the SoC names it
``ethphy_mdio``. Unlike LiteEth's, it does not make a three-state pin: the
chip's I/O cell takes the output, its enable and the input as three
signals, so those are its pins.

``MdioTransceiverModel`` is the management side of a transceiver, for
simulation only, in Migen's simulator and in Verilator: it answers read and
write frames of clause 22 addressed to it, from and to a table of registers.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSRField, CSRStatus, CSRStorage
from migen import FSM, Array, Cat, If, Module, NextState, NextValue, Signal
from migen.genlib.cdc import MultiReg


class MdioBitbang(LiteXModule):
    """``pads`` has ``mdc``, ``mdio_o``, ``mdio_oe`` and ``mdio_i``."""

    def __init__(self, pads):
        self._w = CSRStorage(name="w", fields=[
            CSRField("mdc", size=1, description="MDC, the management clock."),
            CSRField("oe", size=1, description="Drive MDIO."),
            CSRField("w", size=1, description="The bit driven on MDIO."),
        ])
        self._r = CSRStatus(name="r", fields=[
            CSRField("r", size=1, description="MDIO as read."),
        ])
        # The register's bits, rather than its fields, whose connection LiteX
        # makes only inside a SoC's register bank.
        self.comb += [
            pads.mdc.eq(self._w.storage[0]),
            pads.mdio_oe.eq(self._w.storage[1]),
            pads.mdio_o.eq(self._w.storage[2]),
        ]
        mdio_in = Signal()
        self.specials += MultiReg(pads.mdio_i, mdio_in)
        # CSRStatus makes its value from its fields, so the field is driven.
        self.comb += self._r.fields.r.eq(mdio_in)


class MdioTransceiverModel(Module):
    """A transceiver's management interface at ``address``, for
    simulation: Migen's and Verilator's. It is logic, in the ``sys``
    domain, so it runs inside the Verilated SoC too. It holds 32 registers,
    starting at ``regs`` (a dict of register number to value; others start
    at 0xFFFF), answers clause 22 read frames addressed to it and takes
    write frames. It samples MDC and MDIO in the ``sys`` clock, so MDC must
    be much slower than that clock, as it is when firmware drives it.

    ``mdio`` is the line as the bus sees it; the model drives ``drive_o``
    while ``drive_oe``. ``writes`` counts the writes it took."""

    def __init__(self, mdc, mdio, address, regs):
        self.drive_o = Signal()
        self.drive_oe = Signal()
        self.writes = Signal(16)
        self.table = Array(Signal(16, reset=regs.get(i, 0xFFFF), name=f"phy{address}_reg{i}")
                           for i in range(32))

        last_mdc = Signal()
        rise = Signal()
        self.sync += last_mdc.eq(mdc)
        self.comb += rise.eq(mdc & ~last_mdc)

        ones = Signal(max=33)
        n = Signal(max=33)
        shift = Signal(16)
        op = Signal(2)
        phy = Signal(5)
        reg = Signal(5)
        data = Signal(16)

        self.submodules.fsm = fsm = FSM(reset_state="HUNT")
        # 32 or more ones, then the 0 of ST.
        fsm.act("HUNT",
            If(rise,
                If(mdio,
                    If(ones != 32, NextValue(ones, ones + 1)),
                ).Else(
                    NextValue(ones, 0),
                    If(ones == 32, NextState("ST")),
                ),
            ),
        )
        fsm.act("ST",
            If(rise,
                If(mdio, NextValue(n, 0), NextState("HEADER")).Else(NextState("HUNT")),
            ),
        )
        # OP, PHYAD and REGAD: 12 bits.
        fsm.act("HEADER",
            If(rise,
                NextValue(shift, Cat(mdio, shift[:15])),
                NextValue(n, n + 1),
                If(n == 11, NextState("DECODE")),
            ),
        )
        fsm.act("DECODE",
            NextValue(op, shift[10:12]),
            NextValue(phy, shift[5:10]),
            NextValue(reg, shift[0:5]),
            NextValue(n, 0),
            If((shift[10:12] == 0b10) & (shift[5:10] == address),
                NextValue(data, self.table[shift[0:5]]),
                NextState("READ_TA"),
            ).Elif(shift[10:12] == 0b01,
                NextState("WRITE"),
            ).Else(
                NextState("HUNT"),
            ),
        )
        # A read: the line floats for the first bit of the turnaround; the
        # transceiver drives 0 after the next rising edge, then the 16 bits,
        # each changing just after a rising edge, then lets go.
        fsm.act("READ_TA",
            If(rise, NextValue(self.drive_oe, 1), NextValue(self.drive_o, 0),
               NextState("READ")),
        )
        fsm.act("READ",
            If(rise,
                NextValue(n, n + 1),
                If(n == 16,
                    NextValue(self.drive_oe, 0), NextValue(ones, 0), NextState("HUNT"),
                ).Else(
                    NextValue(self.drive_o, data[15]),
                    NextValue(data, Cat(0, data[:15])),
                ),
            ),
        )
        # A write: the turnaround (1, 0) and 16 bits.
        fsm.act("WRITE",
            If(rise,
                NextValue(shift, Cat(mdio, shift[:15])),
                NextValue(n, n + 1),
                If(n == 17,
                    If(phy == address,
                        NextValue(self.table[reg], Cat(mdio, shift[:15])),
                        NextValue(self.writes, self.writes + 1),
                    ),
                    NextValue(ones, 0), NextState("HUNT"),
                ),
            ),
        )

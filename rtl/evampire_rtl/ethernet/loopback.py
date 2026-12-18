"""Both Ethernet ports and MDIO inside the design, with no transceivers:
for the Verilator simulation and for an FPGA board without Ethernet.

``loopback_pads`` gives ``EvampireSoC`` its Ethernet pins as internal
signals; ``add_loopback`` then wires each port's output to the other's
input, runs both on the system clock, and puts a model of each transceiver
(``mdio.MdioTransceiverModel``, which is logic) on the MDIO line. The
firmware sees two transceivers whose links are up, and its decisions reach
the forwarding registers as on the chip.

SPDX-License-Identifier: Apache-2.0
"""

from migen import ClockSignal, Record, Signal

from evampire_rtl.ethernet.mdio import MdioTransceiverModel


# Transceiver models for the MDIO line, by address: port A's at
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



def loopback_pads():
    """The Ethernet pins as signals inside the design, for ``EvampireSoC``'s
    ``ethernet_pads``: every clock is the system clock."""
    def port():
        return Record([("rx_clk", 1), ("rx_ctl", 1), ("rx_data", 4),
                       ("tx_clk", 1), ("tx_ctl", 1), ("tx_data", 4)])
    return {
        "a": port(), "b": port(),
        "clk125": ClockSignal("sys"),
        "mdio": Record([("mdc", 1), ("mdio_o", 1), ("mdio_oe", 1), ("mdio_i", 1)]),
    }


def add_loopback(soc, pads, transceivers, rx_clock=None):
    """Wire the ports to each other, and put the transceiver models on the
    MDIO line, which is low while anything drives it low (a pull-up).

    ``rx_clock`` is the receive clock of both ports: the system clock by
    default. Sampling the pins on the very clock that switches their
    double-data-rate multiplexers is a race; a simulator resolves it the
    same way every time, but hardware does not, so on an FPGA it must be
    the system clock delayed by a quarter of a cycle, as a transceiver's
    internal delay puts RXC in the middle of the data."""
    a, b = pads["a"], pads["b"]
    clk = ClockSignal("sys") if rx_clock is None else rx_clock
    soc.comb += [
        a.rx_clk.eq(clk), b.rx_clk.eq(clk),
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

"""The two Ethernet ports and the forwarding path between them, with the
registers that the processor's firmware sets.

Clock domains, which the caller creates (docs/ethernet/rgmii/clock-domains):

* ``eth_tx`` (and ``eth_tx_n``, its falling edge): the 125 MHz transmit
  clock, which runs both ports' transmit sides and the forwarding logic;
* ``eth_rx_a``, ``eth_rx_b`` (and ``*_n``): each port's receive clock
  (RXC, from its transceiver), which runs its receive side and the write
  side of its rate-matching buffer;
* ``sys``: the processor's clock, in which the registers are.

Registers (CSRs), in the ``sys`` domain:

* ``control``: ``forward`` (bit 0), forwarding between the ports on;
  ``speed`` (bits 1-2), both ports' speed: 0 is 10, 1 is 100 and 2 is 1000
  Mbit/s, the coding of RGMII's in-band status; and ``hold_a``, ``hold_b``
  (bits 3, 4), set at reset, which keep each port's rate-matching buffer
  empty and its forwarding idle. The firmware sets them from what it reads
  over MDIO (docs/ethernet/rgmii/speed-policy.rst): a port is held while
  MDIO shows its link down, so that its buffer starts empty, whatever its
  receive clock did meanwhile. The buffer's write side is emptied only
  while that clock runs, so the hold is released on MDIO's link, never on
  ``status``, whose link bits come from the receive clock's domain.
* ``status``: ``link_a``, ``link_b`` (bits 0, 1), each port's link bit from
  RGMII's in-band status, or from a byte port's ``link`` pin, through a
  two-flip-flop synchroniser.

Each port's output selector also takes frames from the processor
(``proc_a``, ``proc_b``); the processor's transmit path connects there.

SPDX-License-Identifier: Apache-2.0
"""

from litex.gen import LiteXModule
from litex.soc.interconnect.csr import CSRField, CSRStatus, CSRStorage
from migen import ClockDomain, Module, ResetSignal, Signal
from migen.genlib.cdc import MultiReg

from evampire_rtl.ethernet.byteport import ByteRx, ByteTx
from evampire_rtl.ethernet.cdc import stable
from evampire_rtl.ethernet.forward import ForwardFramer, RateMatch, TxArbiter
from evampire_rtl.ethernet.mac import ProcessorRx, ProcessorTx
from evampire_rtl.ethernet.rgmii import SPEED_1000, RGMIIRx, RGMIITx, TxTiming

PORTS = ("a", "b")
# Each port's interface to its transceiver: RGMII to an external one, or the
# byte interface of an integrated one (byteport.py).
RGMII = "rgmii"
BYTE = "byte"


class EthernetPorts(LiteXModule):
    """``pads`` maps "a" and "b" to each port's pins. ``interfaces`` maps
    them to ``RGMII`` (the default) or ``BYTE``: an RGMII port's pins are
    ``tx_clk``, ``tx_ctl``, ``tx_data`` (4), ``rx_ctl`` and ``rx_data``
    (4); a byte port's are ``byteport.byte_pins``. Everything behind the
    port is the same for both. ``tx_level`` is for Migen's simulator only
    (see ``rgmii.DDROutput``)."""

    def __init__(self, pads, tx_level=None, processor=True, macros=False, interfaces=None):
        interfaces = dict(interfaces or {})
        for p in PORTS:
            interfaces.setdefault(p, RGMII)
            if interfaces[p] not in (RGMII, BYTE):
                raise ValueError(f"port {p}: unknown interface {interfaces[p]!r}")
        self.interfaces = interfaces
        self.control = CSRStorage(fields=[
            CSRField("forward", size=1, reset=0,
                     description="Forwarding between the ports on."),
            CSRField("speed", size=2, reset=SPEED_1000,
                     description="Both ports' speed: 0 is 10, 1 is 100, 2 is 1000 Mbit/s."),
            CSRField("hold_a", size=1, reset=1,
                     description="Hold port A's receive buffer empty."),
            CSRField("hold_b", size=1, reset=1,
                     description="Hold port B's receive buffer empty."),
        ])
        self.status = CSRStatus(fields=[
            CSRField("link_a", size=1, description="Port A's link, from its transceiver."),
            CSRField("link_b", size=1, description="Port B's link, from its transceiver."),
        ])

        # The register's bits, used directly rather than through its fields,
        # whose connection LiteX makes only inside a SoC's register bank.
        ctl_forward = self.control.storage[0]
        ctl_speed = self.control.storage[1:3]
        ctl_hold = {"a": self.control.storage[3], "b": self.control.storage[4]}
        links = {}

        # The registers in the 125 MHz domain.
        forward = Signal()
        self.specials += MultiReg(ctl_forward, forward, "eth_tx")
        speed = self._stable(ctl_speed, "eth_tx", "speed_tx")
        self.timing = timing = TxTiming(speed)
        self.forward = forward
        self.speed = speed

        self.rx, self.buf, self.arb, self.tx = {}, {}, {}, {}
        for p in PORTS:
            cd_rx = f"eth_rx_{p}"
            if interfaces[p] == BYTE:
                rx = ByteRx(pads[p], cd=cd_rx)
            else:
                rx_speed = self._stable(ctl_speed, cd_rx, f"speed_{p}")
                rx = RGMIIRx(pads[p], cd=cd_rx, cd_n=f"{cd_rx}_n", speed=rx_speed)
            buf = RateMatch(rx.source, rx.byte_tick, cd_w=cd_rx, cd_r="eth_tx",
                            name=f"rate_match_{p}")
            # The hold empties the buffer from both sides: the write side
            # in the receive clock, once it runs, and the read side.
            hold_w = Signal(reset=1, name=f"hold_w_{p}")
            hold_r = Signal(reset=1, name=f"hold_r_{p}")
            self.specials += [
                MultiReg(ctl_hold[p], hold_w, cd_rx, reset=1),
                MultiReg(ctl_hold[p], hold_r, "eth_tx", reset=1),
            ]
            self.comb += [buf.clear_w.eq(hold_w), buf.clear_r.eq(hold_r)]
            arb = TxArbiter(timing.byte_ce)
            if interfaces[p] == BYTE:
                tx = ByteTx(pads[p], timing)
            else:
                tx = RGMIITx(pads[p], timing, level=tx_level)
            self.comb += [tx.valid.eq(arb.valid), tx.data.eq(arb.data), tx.error.eq(arb.error)]
            link = Signal(name=f"link_{p}")
            self.specials += MultiReg(rx.link, link)
            links[p] = link
            self.rx[p], self.buf[p], self.arb[p], self.tx[p] = rx, buf, arb, tx
            setattr(self.submodules, f"rx_{p}", rx)
            setattr(self.submodules, f"buf_{p}", buf)
            setattr(self.submodules, f"arb_{p}", arb)
            setattr(self.submodules, f"tx_{p}", tx)

        # CSRStatus makes its value from its fields, so the fields are driven.
        self.comb += [self.status.fields.link_a.eq(links["a"]),
                      self.status.fields.link_b.eq(links["b"])]

        # Each port's frames go out of the other.
        self.framer_ab = ForwardFramer(self.buf["a"], self.arb["b"], timing.byte_ce, forward)
        self.framer_ba = ForwardFramer(self.buf["b"], self.arb["a"], timing.byte_ce, forward)
        self.comb += [self.framer_ab.clear.eq(self.buf["a"].clear_r),
                      self.framer_ba.clear.eq(self.buf["b"].clear_r)]

        if processor:
            # The processor's own paths (mac.py): it receives what each
            # port's framer reads, A then B, and sends through both ports'
            # output selectors. With macros, each slot is SRAM macros.
            self.cpu_rx = ProcessorRx([self.framer_ab.tap, self.framer_ba.tap],
                                      macros=macros,
                                      clears=[self.framer_ab.clear, self.framer_ba.clear])
            self.cpu_tx = ProcessorTx([self.arb["a"], self.arb["b"]], timing.byte_ce,
                                      macros=macros)

    def _stable(self, value, cd, name):
        """``cdc.stable`` for this module."""
        return stable(self, value, cd, name, reset=SPEED_1000)


class EthernetClocks(Module):
    """The Ethernet clock domains, from the chip's pins: ``eth_tx`` from
    the 125 MHz reference clock, ``eth_rx_a`` and ``eth_rx_b`` from each
    port's RXC, and for each its falling edge (``*_n``), whose clock is its
    inverse. The domains with state take their reset from the system's,
    through two flip-flops in each, so that it is released on that domain's
    clock; the falling-edge capture flip-flops need none."""

    def __init__(self, clk125, pads):
        domains = {"eth_tx": clk125}
        for p in PORTS:
            domains[f"eth_rx_{p}"] = pads[p].rx_clk
        for name, clk in domains.items():
            cd = ClockDomain(name)
            cd_n = ClockDomain(f"{name}_n", reset_less=True)
            self.clock_domains += cd, cd_n
            self.comb += [cd.clk.eq(clk), cd_n.clk.eq(~clk)]
            # Two flip-flops in the domain carry the system's reset into it,
            # released on that domain's clock.
            self.specials += MultiReg(ResetSignal("sys"), cd.rst, name, reset=1)

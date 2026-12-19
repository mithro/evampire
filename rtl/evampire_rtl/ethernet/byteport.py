"""A port's byte interface to an integrated transceiver, in place of RGMII
(docs/ethernet/rgmii/port-logic.rst, "Interface to the forwarding logic";
docs/ethernet/phy-electrical/integration/requirements.rst).

The transceiver gives the same information as GMII, one byte per byte time
at every speed, so the double-data-rate stages, the nibbles and the
in-band status of RGMII are not needed.

Receive, in the transceiver's receive clock (the port's ``eth_rx_*``
domain): ``rx_ce`` is high once per byte time, at idle too, and in each
cycle in which it is high ``rx_data``, ``rx_dv`` (high from the
preamble's first byte to the frame's last) and ``rx_er`` are taken.
Between strobes they may hold or change. ``link`` is the transceiver's
link status.

Transmit, master mode: the transceiver sends with evampire's 125 MHz clock
(``eth_tx``), so the bytes need no buffer. ``tx_ce`` is high in each cycle
that carries a new byte, ``tx_data``, ``tx_en`` (high from the preamble's
first byte to the frame's last) and ``tx_er``. In slave mode the
transceiver sends with the clock it recovers from the master, and the
bytes cross to it through a transmit buffer, a later variant
(docs/rtl/ethernet.rst, "Integrated transceiver").

SPDX-License-Identifier: Apache-2.0
"""

from migen import If, Module, Signal

from evampire_rtl.ethernet.rgmii import RxBytes, frame_bytes


def byte_pins():
    """The pins of one port's byte interface, as ``(name, width)``."""
    return [("rx_ce", 1), ("rx_data", 8), ("rx_dv", 1), ("rx_er", 1), ("link", 1),
            ("tx_ce", 1), ("tx_data", 8), ("tx_en", 1), ("tx_er", 1)]


class ByteRx(Module):
    """The receive side: the same ``source``, ``byte_tick`` and ``link`` as
    ``RGMIIRx``, from ``pads`` (``byte_pins``) in the domain ``cd``. The
    byte pins are registered when ``rx_ce`` is high and held between
    strobes, so that data valid stays a level through the frame; then the
    bytes up to and including the SFD are dropped and each frame's first
    and last bytes marked."""

    def __init__(self, pads, cd="eth_rx"):
        self.source = out = RxBytes()
        self.link = Signal()
        sync = getattr(self.sync, cd)

        ce, data, dv, er = Signal(), Signal(8), Signal(), Signal()
        sync += [
            ce.eq(pads.rx_ce),
            If(pads.rx_ce, data.eq(pads.rx_data), dv.eq(pads.rx_dv), er.eq(pads.rx_er)),
            self.link.eq(pads.link),
        ]
        # The gap between frames is counted in byte times.
        self.byte_tick = ce
        frame_bytes(self, sync, out, ce & dv, data, er, dv, strip=1, end_error=0)


class ByteTx(Module):
    """The transmit side, in master mode: the same ``valid``, ``data`` and
    ``error`` as ``RGMIITx``, taken in each cycle in which ``timing``'s
    ``byte_ce`` is high, onto ``pads`` (``byte_pins``) in the domain
    ``cd``, registered, with ``tx_ce`` marking each new byte."""

    def __init__(self, pads, timing, cd="eth_tx"):
        self.valid = Signal()
        self.data = Signal(8)
        self.error = Signal()
        getattr(self.sync, cd).__iadd__([
            pads.tx_ce.eq(timing.byte_ce),
            If(timing.byte_ce,
                pads.tx_data.eq(self.data), pads.tx_en.eq(self.valid),
                pads.tx_er.eq(self.error),
            ),
        ])

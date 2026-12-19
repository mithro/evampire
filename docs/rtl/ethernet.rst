.. _rtl-ethernet:

Ethernet forwarding path
========================

The forwarding path of the RTL carries every :term:`frame` received on
one RGMII port out of the other, as :ref:`req-forwarding` requires, and
drops LLDP frames. The firmware sets it up and reads the transceivers
over MDC and MDIO. It is in ``rtl/evampire_rtl/ethernet/``: ``rgmii.py``
holds each port's receive and transmit sides, ``forward.py`` the
rate-matching buffers, the forwarding decision and the output selectors,
and ``core.py`` puts two ports together with their registers;
``byteport.py`` holds the byte interface that replaces RGMII for an
integrated transceiver. The
processor's own receive and transmit paths, in ``mac.py``, take what the
framers read and use the output selectors' second input
(:doc:`processor-frames`). ``mdio.py`` holds the management interface.

Blocks and clocks
-----------------

:numref:`fig-rtl-eth-path` shows the blocks of the path. Each port's
receive side runs on that port's RXC, the clock its transceiver recovers
from the cable. It captures RXD on both edges, strips the
:term:`preamble` and :term:`start frame delimiter`, and gives one byte
per clock with ``first``, ``last`` and ``error`` flags. Its
rate-matching buffer moves the bytes into evampire's 125 MHz transmit
clock, where everything else runs (:ref:`rgmii-clock-domains`).

.. graphviz:: ethernet-path.dot
   :name: fig-rtl-eth-path
   :caption: The forwarding path in the RTL, port A to B on the top row
             and B to A on the bottom row.
   :alt: Port A's receive block, on port A's receive clock, feeds rate
         matching buffer A of 32 entries of 17 bits, which feeds the
         forward framer from A to B, then transmit arbiter B and
         transmitter B. The bottom row is the same from port B to port A.
         The control and status registers, in the processor clock, give
         both framers the forward bit. The processor's transmit path feeds
         both arbiters.

``EthernetClocks`` makes the clock domains from the chip's pins:
``eth_tx`` from the 125 MHz reference, ``eth_rx_a`` and ``eth_rx_b`` from
the two RXC pins, and for each its inverse, whose flip-flops capture
and drive the falling-edge half of each byte. Each domain takes the
processor's reset through two of its own flip-flops, so the reset is
released on that domain's clock. A receive clock comes from its
transceiver and may not run during that reset, so each port also has a
hold bit (:ref:`rtl-eth-registers`), which empties that port's buffer
from both sides, in each side's own clock, until the firmware releases
it.

At 100 and 10 Mbit/s the transmit side still runs at 125 MHz and moves
on a clock enable, ``byte_ce``, high one cycle in 10 or in 100. It
reaches every block of that clock, so it comes straight from a
flip-flop, set a clock ahead. The receive side assembles bytes from nibbles and marks each new byte with
``byte_tick``. The same forwarding logic therefore serves every speed
(:ref:`rgmii-10-100-logic`).

Rate-matching buffer
--------------------

Each buffer is a first-in, first-out memory of 32 entries, written on
the port's RXC and read on the 125 MHz clock. Its read and write
positions cross between the clocks in Gray code through two flip-flops
each. An entry holds the byte, its three flags, and for a frame's first
byte the number of byte times the line was idle before it (the gap and
the received preamble), counted up to 63.

The buffer never holds a whole frame (:ref:`req-memory`). The output
starts its preamble 15 byte times after a frame's first byte enters the
buffer, and sends that byte 8 byte times later, so about 17 bytes wait
in the buffer, the framer holding the other 6. The receive and transmit
clocks may differ by up to 200 ppm (:ref:`arch-rate-matching`), so a
9000-byte frame drifts by under 2 bytes either way within the frame.
Over a run of frames the drift would add up; the gap rule of
:ref:`rtl-eth-gap` takes it back, within the limit given there.

A byte that finds the buffer full is lost, and the next byte of its
frame carries an error flag, so the output ends the frame with an error
and the next receiver drops it. If the lost byte is the frame's last,
the frame ends instead where the next frame's first byte begins
(:ref:`rtl-eth-decision`).

At 10 and 100 Mbit/s a frame that ends on half a byte loses the half,
and its last byte carries an error flag.

.. _rtl-eth-decision:

Forwarding decision
-------------------

``ForwardFramer`` reads a frame from the buffer and decides what to do
with it. :numref:`fig-rtl-eth-framer` shows its states. It waits two to
three byte times after a frame's first byte arrives, as slack against a
read clock faster than the write clock. It then reads the six bytes of
the destination address, with each byte's error flag, before anything is
sent. A frame to the LLDP address
``01-80-C2-00-00-0E`` is dropped (:ref:`req-forwarding`), and so is
every frame while the ``forward`` bit is clear, which the firmware
clears while the two ports' speeds differ (:ref:`rgmii-policy`).

.. graphviz:: ethernet-framer.dot
   :name: fig-rtl-eth-framer
   :caption: The states of the forwarding framer.
   :alt: State diagram. IDLE throws away bytes that start no frame, and
         goes to SLACK, of two byte times, on a frame's first byte, or
         straight to ADDRESS when the next frame is already waiting. SLACK
         goes to ADDRESS, which reads six bytes, then to DECIDE, or back to
         IDLE if the frame ends or the next one starts first. DECIDE goes to
         SEND_ADDRESS then SEND when the output grants the line, or to
         DISCARD when forwarding is off, the frame is LLDP, or the output
         refuses. SEND returns to IDLE after the frame's last byte, or when
         the output ends the frame early; DISCARD after the last byte or at
         the next frame's first.

Otherwise the framer asks the other port's output selector for the line.
Once granted, it gives the six address bytes it holds, with their error
flags, and then the rest of the frame from the buffer, one byte each time
the transmitter takes one. A dropped frame is read out at the rate it
arrives.

A frame ends at its byte marked last. If that byte was lost, the next
frame's first byte ends it, and the framer gives no byte in its place;
if the buffer runs dry, as when a link fails during a frame, there is no
byte to give either. In both cases the output selector sends one byte
with an error and ends the frame there, so that a frame never holds the
line without an end, and the next receiver drops it. The rest of a frame
that ran dry is then read out and dropped, up to its last byte or the
next frame's first.

When the next frame is already in the buffer as one ends, the framer
skips the two byte times of slack: the frame's bytes are already behind
it. Without that, the framer needs more byte times between frames than
the shortest gap allows, and the buffer would fill by a byte with every
frame of a long run.

.. _rtl-eth-gap:

Output selector and gap
-----------------------

``TxArbiter`` is a port's output selector. It sends seven preamble bytes
and the start frame delimiter ahead of every frame, whatever preamble
arrived (:ref:`rgmii-preamble-shrink`), and then the frame. It takes
either a forwarded frame or a processor frame, and never interrupts one
under way. A processor frame waits for an idle line and a full 12-byte
gap. A forwarded frame that starts while a processor frame is going out
is refused, and the framer drops it, as :numref:`fig-output-selector`
shows.

The gap before a forwarded frame follows the gap it arrived with. A
transmitter leaves at least 12 byte times between frames, but a
receiver may see as few as 8 (:ref:`rgmii-gap`). If the output always
waited 12 byte times, frames arriving at the shortest gap would come in
faster than they leave, and fill the buffer. The output gap, in byte
times, is given by the equation below, whose symbols
:numref:`tab-rtl-eth-gap-symbols` lists:

.. math::

   g_\mathrm{out} = \min\bigl(12,\ \max(8,\ g_\mathrm{in} - 8)\bigr)

.. list-table:: Symbols of the output gap
   :name: tab-rtl-eth-gap-symbols
   :header-rows: 1
   :widths: 20 60 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`g_\mathrm{out}`
     - Idle byte times on the output before the next forwarded frame's
       preamble
     - byte times
   * - :math:`g_\mathrm{in}`
     - Idle byte times on the input before the frame's first byte,
       including its received preamble and start frame delimiter
     - byte times

For example, frames received with the full 12-byte gap and an 8-byte
preamble have :math:`g_\mathrm{in} = 20`, and go out with
:math:`g_\mathrm{out} = 12`. Frames received at the shortest gap of 8
bytes have :math:`g_\mathrm{in} = 16` and go out with
:math:`g_\mathrm{out} = 8`, so the output keeps pace with the input.
:numref:`fig-rtl-eth-gap` shows the second case.

Copying the gap keeps the output in step with the input frame by frame,
but not with a receive clock faster than the transmit clock: each frame
then adds a fraction of a byte to the buffer, which a long run of frames
would fill. So while the buffer holds more than 6 entries, against the
5 it holds as a frame is granted the line in step at 1000 Mbit/s (about 1
at 100 and 10 Mbit/s), the next frame goes out
after the shortest gap, 8 byte times, whatever it arrived with. A sender
leaves 20 bytes of gap and preamble between frames on average, the output
then 16, so the buffer empties back towards its usual level. Over a long
run of 1518-byte frames at the normal gap, with the receive clock 200 ppm
fast, the buffer peaks at 25 of its 32 entries, and ninety such frames all
come out whole.

The rule has a limit. The output cannot send a frame with less than 16
bytes of gap and preamble ahead of it, so input frames that keep coming at
the shortest gap, 16 bytes apart, leave it no room to take back a faster
receive clock: at 200 ppm a run of sixty 1518-byte frames overflows the
buffer from about the 32nd, and those frames go out ending with an error.
A sender leaves a 12-byte gap; the 8-byte gap is the most a gap may shrink
on its way to a receiver (:ref:`rgmii-gap`), not a rate a sender keeps
up, so frames arriving that way frame after frame should not occur.

.. wavedrom::
   :name: fig-rtl-eth-gap
   :alt: Timing diagram. On the input, frame N ends, then 8 idle byte times,
         then 8 bytes of preamble and start frame delimiter, then frame N+1.
         On the output, a little later, frame N ends, then 8 idle byte
         times, then 8 bytes of preamble and start frame delimiter, then
         frame N+1, so the output period equals the input period.
   :caption: Frames received at the shortest gap of 8 byte times go out
             with the same gap, so the delay through the path stays the
             same from frame to frame (the drawing is not to scale).

   { "signal": [
       { "name": "input", "wave": "4..2.......3.......5..", "data": ["frame N", "gap 8", "preamble, SFD", "frame N+1"] },
       { "name": "output", "wave": "x.4..2.......3.......5", "data": ["frame N", "gap 8", "preamble, SFD", "N+1"] }
     ],
     "config": { "hscale": 1 }
   }

.. _rtl-eth-registers:

Registers
---------

The processor sets the path through two registers, listed in
:numref:`tab-rtl-eth-registers`. They are in the processor's clock, and
each bit crosses into the clock that uses it through two flip-flops. The
two bits of ``speed`` are taken only once they have read the same for
two clock cycles, so a change never shows a value that was not written.
The firmware reads each transceiver's speed and link over MDIO and sets
``speed``, ``forward`` and the hold bits to match (:ref:`rgmii-policy`).

.. list-table:: Registers of the forwarding path
   :name: tab-rtl-eth-registers
   :header-rows: 1
   :widths: 18 14 68

   * - Register
     - Bits
     - Meaning
   * - ``control``
     - 0
     - ``forward``: forwarding between the ports on. Clear at reset.
   * - ``control``
     - 2 to 1
     - ``speed``: both ports' speed; 0 is 10, 1 is 100 and 2 is
       1000 Mbit/s, the coding of RGMII's in-band status. 2 at reset.
   * - ``control``
     - 3, 4
     - ``hold_a``, ``hold_b``: keep the port's rate-matching buffer
       empty and its frames from being forwarded, while its link is down.
       Set at reset. The firmware releases a port's hold only once MDIO
       shows its link up, so that its receive clock has run while held:
       the buffer's write side is emptied only by that clock.
   * - ``status``
     - 0, 1
     - ``link_a``, ``link_b``: each port's link bit from RGMII's in-band
       status (:ref:`rgmii-in-band`). Meaningless until that port's
       receive clock has run, so the hold is released on MDIO's link, not
       on these.

Management interface
--------------------

The firmware reads and sets the transceivers over MDC and MDIO
(:doc:`../ethernet/rgmii/mdio`), bit by bit, through the block
``ethphy_mdio`` in ``rtl/evampire_rtl/ethernet/mdio.py``.
:numref:`fig-rtl-eth-mdio` shows it. Its register ``w`` holds MDC, the
enable of MDIO's driver and the bit it drives, and its register ``r``
gives MDIO as read, through two flip-flops. The registers have the names
and the layout of LiteEth's MDIO block [RTL-LITEETH]_, so the LiteX
BIOS's ``mdio_read``, ``mdio_write`` and ``mdio_dump`` commands drive it
unchanged.

.. graphviz:: ethernet-mdio.dot
   :name: fig-rtl-eth-mdio
   :caption: MDC and MDIO, driven by the firmware, with the two
             transceiver models of the simulation.
   :alt: The firmware, such as the BIOS's mdio_read command, writes the
         register block ethphy_mdio, whose register w holds mdc, oe and w
         and whose register r holds r. ethphy_mdio drives mdc to the
         transceiver models at addresses 1 and 2, and mdio_o and mdio_oe
         to the MDIO line with its pull-up. The models drive the line when
         they answer. The line comes back as mdio_i through two flip-flops
         to register r.

The chip has four pins for it: MDC, and MDIO's output, output enable and
input, which its I/O cell joins into one three-state pad. The firmware
sets the pace, so MDC needs no divider. The BIOS's loops give a
clock far slower than the 2.5 MHz limit (:ref:`rgmii-mdc-rate`).

``MdioTransceiverModel`` is a transceiver's management interface, built
as logic so that it runs both in Migen's simulator and in the Verilated
SoC. It holds 32 registers, answers read frames addressed to it, and
takes write frames. With ``sim.py --mdio`` the simulation carries two
models, at addresses 1 and 2, holding the identifier registers of a
DP83867 and a KSZ9031RNX.

.. _rtl-eth-byteport:

Integrated transceiver
----------------------

Each port is RGMII, to an external transceiver, or a byte port, to an
integrated one: ``EthernetPorts`` takes ``interfaces``, which maps each
port to ``RGMII`` or ``BYTE``. The chip's ports are RGMII. A byte port
gives the forwarding logic the same bytes, with the same ``first``,
``last`` and ``error`` flags and the same ``byte_tick``, so the
rate-matching buffer, the framer, the output selector and the
processor's paths are the same for both (:ref:`rgmii-byte-interface`).
:numref:`fig-rtl-eth-byteport` shows a byte port.

.. graphviz:: ethernet-byteport.dot
   :name: fig-rtl-eth-byteport
   :caption: A byte port between an integrated transceiver and the
             forwarding logic; the dashed transmit buffer is needed only
             in slave mode.
   :alt: Block diagram. The integrated transceiver's receive side sends
         rx_ce, rx_data, rx_dv and rx_er to ByteRx, which registers the
         pins, drops the preamble and SFD and marks the first and last
         bytes, on the receive clock; the rate-matching buffer takes them
         to 125 MHz and the forwarding logic, as for RGMII. The output
         selector feeds ByteTx, which takes a byte on byte_ce and
         registers the pins tx_ce, tx_data, tx_en and tx_er to the
         transceiver's transmit side. A dashed transmit buffer between
         ByteTx and the transceiver, on the recovered clock, is marked
         slave mode, later.
   :align: center

The transceiver gives one byte per byte time at every speed, with
``rx_ce`` high once per byte time, idle too, and ``rx_dv`` and ``rx_er``
as on GMII. ``ByteRx`` takes ``rx_data``, ``rx_dv`` and ``rx_er`` only in
a cycle in which ``rx_ce`` is high and holds them between strobes, so the
transceiver may change them between strobes. It then takes the same step
from bytes to frame bytes as RGMII's receive side, a function that both
use. The transceiver's link status comes in on its own pin, in place of
RGMII's in-band status.

``ByteTx`` takes a byte from the output selector on ``byte_ce`` and puts
it on registered pins, with ``tx_ce`` high in each cycle that carries a
new byte. That is master mode, in which the transceiver sends with
evampire's 125 MHz clock. In slave mode it sends with the clock it
recovers from the master, so the bytes need a transmit buffer into that
clock (:doc:`/ethernet/phy-electrical/integration/requirements`); that
variant is not built yet.

Tests
-----

:numref:`tab-rtl-eth-tests` lists the tests of the path, which run in
Migen's simulator with ``make -C rtl test``. The clocks of the
transceiver models are set 200 ppm either side of evampire's, the
largest difference two ends may have.

.. list-table:: Tests of the forwarding path
   :name: tab-rtl-eth-tests
   :header-rows: 1
   :widths: 28 72

   * - File
     - What it checks
   * - ``test_rgmii.py``
     - A transmitter looped back to a receiver at 10, 100 and
       1000 Mbit/s: frames unchanged, the error flag, short preambles
       and the clock delay of the transceiver; at 100 Mbit/s, a frame
       ending on half a byte ends with an error.
   * - ``test_forward.py``
     - The buffer, framer and output selector on bytes: frames unchanged
       with a full preamble, LLDP and forwarding off dropped, a
       9000-byte frame at 200 ppm either way, sixty 1518-byte frames with
       the receive clock 200 ppm fast, the output gap for input gaps of
       16, 20 and over, twenty frames at the shortest gap at a constant
       delay of 15 byte times, an error in the destination address, a
       frame that lost its end and one cut short, and the rules for
       processor frames.
   * - ``test_grayfifo.py``
     - The Gray-coded buffer between two clocks, with and without a spare
       entry: overfilled, it keeps its oldest entries intact; with random
       writes and reads, either clock faster, every entry arrives once and
       in order.
   * - ``test_mdio.py``
     - The BIOS's MDIO sequence, written in Python, against two
       transceiver models on one line: reads from each address, all ones
       from an absent address, and a write reaching only its
       transceiver.
   * - ``test_sim_boot.py``
     - In Verilator, the BIOS's ``mdio_read`` command typed at its
       prompt reads the identifiers of both models, and 0xffff from an
       absent address.
   * - ``test_ethernet.py``
     - Both ports through their pins, with models of the two
       transceivers: frames from A to B at 1000 Mbit/s with A's clock
       at 125 MHz and 200 ppm either side, at 100 Mbit/s, LLDP kept off
       B, nothing forwarded while off, nothing from a held port, a frame
       cut short with an error by a hold during it and the next frame
       whole, and a speed that reads wrongly for one clock never taken.
   * - ``test_byteport.py``
     - Byte ports, with a model of an integrated transceiver: frames from
       A to B unchanged at 1000 and 100 Mbit/s with its clock at 125 MHz
       and 200 ppm either side, and at 10 Mbit/s; a transceiver that drives
       its pins only with the strobe; a frame without an SFD dropped and
       the next one whole; from a byte port out of an RGMII port; an error
       on a received byte sent with it, at 1000 and 100 Mbit/s; the link
       pin going up and down in the status register; and an unknown
       interface refused.

Cost on gf180mcu
----------------

The two buffers hold 1088 bits, which :doc:`resources` lists as
``rate_match_a`` and ``rate_match_b``. They are built from flip-flops,
about 0.07 mm² together, because they are too small for the foundry's
SRAM macros. The rest of the path and the management interface add 545
flip-flops and about 0.063 mm² of logic to every core.

Open questions
--------------

* The transmit buffer of a byte port in slave mode, which crosses from
  evampire's clock to the transceiver's recovered clock, and its depth
  (:ref:`rtl-eth-byteport`).
* Frames from the processor under load. A processor frame waits for an
  idle line and a 12-byte gap, and a forwarded frame takes the line first,
  so a run of forwarded frames at the shortest gaps can hold off an LLDP
  frame for as long as it lasts.
* Frames that arrive at the shortest gap for a long run with a receive
  clock faster than the transmit clock, which overflow the buffer
  (:ref:`rtl-eth-gap`). Sending a preamble shorter than 8 bytes after
  such a frame would make room, but receivers may need the full preamble
  (:ref:`rgmii-preamble-shrink`).
* The timing of the RGMII pins. The place and route
  (:doc:`asic-flow`) times the logic behind them at 125 MHz, but not the
  pins themselves: the skew between each port's clock and data that RGMII
  allows (:ref:`rgmii-tx-stage`) is set by the I/O cells and their wiring,
  which the block does not have yet.

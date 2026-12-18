.. _rtl-processor-frames:

Processor frames
================

The processor receives and sends Ethernet frames of its own through two
paths beside the forwarding path, in ``rtl/evampire_rtl/ethernet/mac.py``.
The receive path gives the processor the frames addressed to it
(:ref:`req-processor-delivery`), and the transmit path sends the frames it
writes (:ref:`req-processor-transmit`). Each direction has one frame slot of
1536 bytes, the smallest storage that :ref:`req-memory` allows, enough for
the longest normal frame of 1522 bytes.

Frame slots
-----------

Each slot is a memory of 512 words of 24 bits, three bytes a word, built
on the chip from three of the foundry's 512-word SRAM macros side by side
(:numref:`tab-rtl-frames-slot`). The slots run on the processor's clock,
because the macros cannot run at 125 MHz at every process corner
(:doc:`asic-flow`). A frame arrives at up to 125 Mbyte/s, one byte per
125 MHz cycle, so the processor's clock, writing one word per cycle,
must be at least 125/3 = 41.7 MHz for the slot to keep up at
1000 Mbit/s.

.. list-table:: A frame slot, by its parts
   :name: tab-rtl-frames-slot
   :header-rows: 1
   :widths: 30 70

   * - Part
     - Size
   * - Words
     - 512 of 24 bits: 1536 bytes, the frame's bytes in order, three a word
   * - On the chip
     - Three macros of 512 words of 8 bits, one byte of each word
   * - On an FPGA and in simulation
     - One Migen memory of 512 words of 24 bits

A 32-bit word, four macros a row as in the data SRAM (:doc:`asic-flow`),
would hold 2048 bytes, a third more macros than 1522 bytes need. The
24-bit word costs the processor nothing: it reads and writes the slot four
bytes at a time, in order, through registers, never by address, and
hardware packs the bytes.

Receive path
------------

:numref:`fig-rtl-frames-rx` shows the receive path. On the 125 MHz clock
it watches the bytes that each forwarding framer reads from its
rate-matching buffer (:doc:`ethernet`), so it sees every frame received on
either port, those that are not forwarded, such as LLDP frames, included.
It takes one frame at a time; a frame that starts on the other port
while one is being taken is not received.

.. graphviz:: frames-rx.dot
   :name: fig-rtl-frames-rx
   :caption: The processor's receive path.
   :alt: The bytes that the framer from A to B and the framer from B to A
         read go to a block that takes one frame at a time and checks its
         address under a mask, its checksum and its length. That block
         sends three bytes a word, then the verdict, through a crossing of
         16 entries, and the words are kept in the slot of 512 words of 24
         bits, three SRAM macros, if the frame is good. The slot is read
         four bytes at a time through the status, data and release
         registers by the processor.

For each frame it:

* compares the first six bytes, the destination address, with the
  ``address`` register, bit by bit where the ``mask`` register has a 1, so
  that the mask selects a single address, a group of them, or all of them
  (:ref:`req-processor-delivery`);
* checks the checksum with LiteEth's CRC engine [RTL-LITEETH]_ as the
  bytes go by;
* checks that the frame is 64 to 1522 bytes long and that no byte came
  with an error flag.

These steps take three clocks, so that each fits the 125 MHz clock on
gf180mcu: one to choose the port and follow the frame, one to check and
pack its bytes, and one to write them into the crossing. The length checks
are registers kept with the byte count, and the checksum is compared in
the third clock, when the CRC register holds the value after the frame's
last byte. The bytes cross
to the processor's clock three at a time, through a Gray-coded buffer of
16 entries, the last word with the verdict. The buffer holds at most 15,
so that the entry it writes next is always free and is written without
waiting on the full flag, which would otherwise reach every entry in the
same clock. The words fill
the slot as they come, and the slot is given to the processor only if the
verdict is good; otherwise the next frame writes over it. A good frame
that finds the slot full is dropped and counted. A frame that loses an
entry because the crossing is full is bad, even when the entry lost is the
one just before its end. A frame whose port is held while it is under way
ends there, as bad, so that the other port's frames are not held up
waiting for its end.

The processor reads the ``status`` register until ``ready`` is set, then
reads the ``data`` register once for every four bytes of ``length``, and
writes ``release``, which empties the slot for the next frame. The data
register changes only between reads, so each read takes exactly the four
bytes it shows. Hardware refills it from the slot, three bytes every two
clock cycles, so reads must be at least six processor clock cycles apart:
a quicker read gets the same four bytes again, and nothing marks them. The
firmware, which runs from the SPI flash, reads far less often than that.

Transmit path
-------------

:numref:`fig-rtl-frames-tx` shows the transmit path. The processor writes
a frame's bytes into the ``data`` register four at a time, then its length
and the ports to send it out of into ``control``, and writes ``start``.
The frame is the addresses, type field and payload, without the
checksum; the hardware adds the rest (:numref:`fig-frame-layout`).

.. graphviz:: frames-tx.dot
   :name: fig-rtl-frames-tx
   :caption: The processor's transmit path.
   :alt: The processor writes four bytes a write into the data, control,
         start and status registers, which fill the slot of 512 words of
         24 bits, three SRAM macros. For each pass the slot's words go
         through a crossing of 16 entries to a block that gives the frame's
         bytes, zeros up to 60 and the checksum, to output selector A for
         port A or output selector B for port B.

For each chosen port in turn, A first, the slot's words cross to the
125 MHz clock. Once the first eight words are there, the path asks that
port's output selector for the line (:doc:`ethernet`). Once granted, it
gives the frame's bytes, then zeros up to 60 bytes, the shortest frame
without its checksum, then the checksum, low byte first. The bytes pass
through two registers on the way, so that the selector's request for a
byte, which depends on the port's speed, reaches only them in one 125 MHz
cycle; the 8 bytes of preamble that follow the grant give time to fill
them. The output
selector adds the preamble and start frame delimiter, and sends a
processor frame only in a gap between forwarded frames. ``status`` shows
``busy`` until every chosen port has sent the frame. If a port's output
selector ends the frame early, because the path ran dry, ``aborted`` shows
that port.

Registers
---------

:numref:`tab-rtl-frames-registers` lists the registers, which are in the
processor's clock. Their full names in the system on chip begin with
``ethernet_cpu_rx_`` and ``ethernet_cpu_tx_``. The address and mask cross to
the 125 MHz clock through two flip-flops and are taken only once they read
the same for two cycles, as ``speed`` is (:ref:`rtl-eth-registers`).

.. list-table:: Registers of the processor's paths
   :name: tab-rtl-frames-registers
   :header-rows: 1
   :widths: 22 78

   * - Register
     - Meaning
   * - ``rx_address``
     - The address to receive, 48 bits, its first byte in bits 7 to 0.
   * - ``rx_mask``
     - The address bits that must match; all ones at reset.
   * - ``rx_status``
     - ``ready`` (bit 0), a frame in the slot; ``port`` (bit 1), 0 for A
       and 1 for B; ``length`` (bits 12 to 2), its bytes without the
       checksum; ``dropped`` (bits 20 to 13), good frames dropped for a
       full slot, counting round.
   * - ``rx_data``
     - The next four bytes of the frame, the first in bits 7 to 0; a read
       moves on by four.
   * - ``rx_release``
     - A write empties the slot.
   * - ``tx_data``
     - A write adds four bytes to the frame, the first in bits 7 to 0.
   * - ``tx_control``
     - ``length`` (bits 10 to 0), the frame's bytes without the checksum,
       at most 1518, which the hardware does not check: it sends any length
       up to the slot's 1536 bytes, and a receiver drops a frame longer than
       1518; ``ports`` (bits 12 and 11), bit 11 for A and bit 12 for B.
   * - ``tx_start``
     - A write sends the frame.
   * - ``tx_status``
     - ``busy`` (bit 0), the frame is being sent; ``aborted`` (bits 2 and
       1), the ports on which it was cut short.

Tests
-----

:numref:`tab-rtl-frames-tests` lists the tests, which run in Migen's
simulator with the 125 MHz clock and a 50 MHz processor clock.

.. list-table:: Tests of the processor's paths
   :name: tab-rtl-frames-tests
   :header-rows: 1
   :widths: 28 72

   * - File
     - What it checks
   * - ``test_mac.py``
     - Receive: a frame to the processor's address, frames from both ports
       with their port, lengths of 60 to 63 bytes (0, 1 and 2 bytes in the
       last word) and 1518, other addresses refused, the mask selecting
       group addresses, bad checksums, errors, short and long frames
       dropped, a full slot dropping and counting, a frame that loses
       entries in a full crossing never handed over, and a port held
       during a frame not holding up the other port. Transmit: a short
       frame padded with its checksum, a 1514-byte frame, and a frame out
       of both ports.
   * - ``test_ethernet.py``
     - Through the pins, with the transceiver models: a frame to the
       processor's address both crosses to port B and reaches the
       processor, and a frame the processor sends out of port B reaches
       port B's transceiver.

Cost on gf180mcu
----------------

:doc:`resources` lists the two slots as ``rx_buffer`` and ``tx_buffer``,
three macros each, 0.628 mm² each, and their crossings as ``rx_cross`` and
``tx_cross``. The paths add about 1200 flip-flops of logic to every core,
about 400 of them for the address and mask and their crossing. On the chip
the macros take a row each above the data SRAM (:doc:`asic-flow`).

Open questions
--------------

* A second slot in each direction (:ref:`req-memory`), so that the
  hardware can fill or empty one while the processor works on the other:
  three more macros a direction.
* The processor's clock, which must be at least 41.7 MHz for the receive
  path to keep up at 1000 Mbit/s.
* Frames that arrive on both ports at once: the receive path takes the one
  that starts first and misses the other.

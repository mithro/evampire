USB Power Delivery helpers
==========================

Each CC line of the USB Type-C port has two timing helpers in the
processor's clock: an :term:`input capture`, which timestamps every edge of
the CC comparator, and a shift register, which sends the :term:`BMC` half
bits of a message that the firmware prepared. They are the generic helpers
of :ref:`usbpd-helpers`, and neither knows USB Power Delivery: the firmware
decodes edge times into bits, 4b5b symbols and the CRC, and encodes a
message into half bits. The chip's one USB Type-C port has two CC lines,
CC1 and CC2, each with its own comparator and BMC driver
(:ref:`usbpd-comparators`), so it has two sets, ``cc1`` and ``cc2``.
The code is ``rtl/evampire_rtl/power/cc.py``.

.. graphviz:: cc-helpers.dot
   :name: fig-rtl-cc-helpers
   :caption: The helpers of one CC line, between the analogue front end and
             the processor.
   :alt: Block diagram. The CC comparator's output passes two flip-flops and
         an edge detector into a capture FIFO of D entries of 17 bits, which
         also takes the value of a 16-bit free-running counter; the
         processor reads it through the status and data registers. The
         processor writes the divider, data, length and start registers;
         the data go through a transmit FIFO of 8 words of 32 bits to a
         shift register that sends one half bit every divider plus one
         cycles to the BMC driver's tx and tx_en inputs.

Input capture
-------------

:numref:`fig-rtl-cc-helpers` shows both helpers. The comparator's output
crosses into the processor's clock through two flip-flops. On each change
of level, the value of a 16-bit counter of the processor's clock and the
new level go into a :term:`FIFO` of ``depth`` entries, 16 by default. The
firmware reads ``status`` for the number of entries waiting, then ``data``
that many times. Each entry stays in ``data`` until a read takes it, so a
read always gets the entry it shows; a read while no entry is shown takes
nothing. How long the firmware may leave the FIFO unread for a given depth
is on :ref:`usbpd-helpers`.

An edge that finds the FIFO full is lost and sets ``overflow``, which stays
set until the firmware writes ``clear``, which also empties the FIFO. The
counter wraps after 65 536 cycles, 1.3 ms at 50 MHz, far longer than the
longest interval within a message, one unit interval of 3.7 µs at
270 kbit/s; the firmware takes the difference of successive times modulo
2\ :sup:`16`.

Half-bit shift register
-----------------------

The firmware writes ``divider``, then the message's half bits into ``data``
as 32-bit words, bit 0 first, then the number of half bits into ``length``,
and writes ``start``. The shift register then sends one half bit every
``divider`` + 1 cycles on ``tx``, with ``tx_en`` high for the whole message
so that the BMC driver drives the line only then
(:numref:`fig-rtl-cc-shift`). The FIFO holds 8 words, 256 half bits, so the
firmware tops it up while ``room`` shows space; the longest message, 429
bits, is 858 half bits (:ref:`usbpd-durations`).

.. wavedrom::
   :caption: The shift register sending the half bits 1, 0, 0, 1 with
             divider = 2: each half bit lasts three cycles of the
             processor's clock, schematic.
   :name: fig-rtl-cc-shift
   :alt: Timing diagram. After the start write, tx_en rises and stays high
         for twelve clock cycles. tx is high for three cycles, low for six,
         high for three, then low when tx_en falls.

   {"signal": [
     {"name": "clk", "wave": "p..............."},
     {"name": "start", "wave": "010............."},
     {"name": "tx_en", "wave": "0.1...........0."},
     {"name": "tx", "wave": "0.1..0.....1..0."},
     {"name": "half bit", "wave": "x.=..=..=..=..x.", "data": ["1", "0", "0", "1"]}
   ],
   "config": {"hscale": 1}}

The bit rate follows from the processor's clock and the divider:

.. math::

   f_\text{bit} = \frac{f_\text{sys}}{2 \times (d + 1)}

.. list-table::
   :header-rows: 1
   :widths: 22 58 20

   * - Symbol
     - Meaning
     - Unit
   * - :math:`f_\text{bit}`
     - Bit rate on the CC line
     - bit/s
   * - :math:`f_\text{sys}`
     - Processor's clock
     - Hz
   * - :math:`d`
     - Value of ``divider``
     - (none)

For :math:`f_\text{sys}` = 50 MHz and :math:`d` = 82:

.. math::

   f_\text{bit} = \frac{50 \times 10^{6}}{2 \times 83}
                = 301.2 \times 10^{3}\ \text{bit/s}

That is inside 270 kbit/s to 330 kbit/s (:pd:`Table 5.9`). The rate is the
same for the whole message, as pBitRate requires (:ref:`usbpd-transmitter`).
Each edge lands on a cycle of the processor's clock, so the edge timing is
that clock's period, 20 ns at 50 MHz.

If the FIFO is empty when a word is due, or at the start, the message
stops there and ``underrun`` is set; words written after that are dropped,
so that none of them goes out with a later message. A word written while
the FIFO is full is lost and sets ``overrun``. Writing ``clear`` ends any
message being sent, empties the FIFO and clears both flags. Only ``clear``
clears ``underrun``, so the firmware writes it before each message.

Registers
---------

:numref:`tab-rtl-cc-registers` lists the registers of one CC line. Their
full names begin with ``cc1_`` or ``cc2_``.

.. list-table:: Registers of one CC line
   :name: tab-rtl-cc-registers
   :header-rows: 1
   :widths: 30 70

   * - Register
     - Meaning
   * - ``capture_counter``
     - The free-running counter, in cycles of the processor's clock.
   * - ``capture_status``
     - ``count`` (bits 7 to 0), entries waiting; ``overflow`` (bit 8), an
       edge was lost.
   * - ``capture_data``
     - The oldest entry: the edge's time in bits 15 to 0 and the level
       after it in bit 16. A read takes it.
   * - ``capture_clear``
     - Writing 1 empties the FIFO and clears ``overflow``.
   * - ``shifter_divider``
     - Cycles per half bit, less one.
   * - ``shifter_data``
     - A write adds 32 half bits, bit 0 first.
   * - ``shifter_length``
     - Half bits to send after ``start``.
   * - ``shifter_start``
     - Writing 1 starts sending.
   * - ``shifter_clear``
     - Writing 1 ends any message being sent, empties the FIFO and clears
       ``underrun`` and ``overrun``.
   * - ``shifter_status``
     - ``busy`` (bit 0); ``room`` (bits 8 to 1), words the FIFO can take;
       ``underrun`` (bit 9); ``overrun`` (bit 10).

Packet model
------------

``rtl/evampire_rtl/power/pdmodel.py`` models a USB Power Delivery packet on
the line from the tables of :doc:`/power/usb-pd/packets`: the preamble,
the ordered set, 4b5b symbols, the CRC-32 and the EOP, in biphase mark
coding. It encodes a message into the shift register's words and decodes
edge times back into the message, checking the CRC. The tests use it, and
it is the reference for the firmware that will drive the helpers.

Tests
-----

:numref:`tab-rtl-cc-tests` lists the tests, in ``rtl/tests/test_cc.py``,
which run in Migen's simulator with a 50 MHz processor's clock.

.. list-table:: Tests of the CC line helpers
   :name: tab-rtl-cc-tests
   :header-rows: 1
   :widths: 35 65

   * - Test
     - What it checks
   * - The model and the CRC example
     - The GoodCRC message 41h 02h has the checksum 46B5 0D97h
       (:ref:`usbpd-crc`); packets go through the model and back; a
       corrupted packet is refused.
   * - A message sent and captured
     - The GoodCRC packet sent through the shift register at 301.2 kbit/s,
       looped back to the capture, decodes back to the message; every edge
       is a whole number of half bits after the first; ``tx_en`` is high
       for exactly the message.
   * - Underrun
     - A message longer than the words written stops, with ``underrun``.
   * - Overrun
     - A word written to a full FIFO sets ``overrun``; ``clear`` empties
       the FIFO and clears it.
   * - A stopped message
     - A word written after an underrun is dropped, and after ``clear`` the
       next message sends exactly its own half bits; ``tx`` is low whenever
       the shift register is not sending.
   * - Clear while sending
     - ``clear`` ends a message being sent, and none of its words goes out
       with the next.
   * - Overflow and clear
     - Edges beyond the FIFO's depth set ``overflow``; ``clear`` empties the
       FIFO and clears it.
   * - A read at the load
     - A read of ``data`` in any cycle near the one that loads a new entry
       never takes that entry unread.

Cost on gf180mcu
----------------

Each CC line has a capture FIFO of 16 entries of 17 bits and a transmit
FIFO of 8 words of 32 bits: 528 bits, 1056 bits for both lines.
:doc:`resources` gives them as ``cc_capture`` and ``cc_tx``, with the logic
they add; both depths are parameters of ``CcHelpers``.

Alternatives
------------

* **Output compare** for transmit, a register or FIFO of edge times
  (:ref:`usbpd-helpers`). It needs software for every edge, 19.2
  instructions per bit against 7.2 for the shift register
  (:numref:`tab-usbpd-methods`), so the shift register is built.
* **A USB-specific helper** that decodes BMC, 4b5b and the CRC and answers
  GoodCRC by itself, as the FUSB302B does (:ref:`usbpd-helpers`). It takes
  the 195 µs reply deadline off the software, but it is larger and USB
  only; the generic helpers come first, and the deadline stays with the
  firmware.
* **No helpers**, with the processor polling the comparator and timing the
  driver itself. It needs the core to reach the rates of
  :numref:`tab-usbpd-methods` with interrupts off for a whole message,
  which depends on the core and its clock, both still open.

Open questions
--------------

* Which helpers the chip keeps, once the processor core and its clock are
  chosen (:ref:`usbpd-helpers`), and the depths of both FIFOs.
* Whether the GoodCRC reply needs a hardware helper, which depends on the
  firmware meeting the 195 µs deadline (:ref:`usbpd-goodcrc-deadline`).
* The firmware that drives the helpers, in C and Rust, which is not
  written yet.

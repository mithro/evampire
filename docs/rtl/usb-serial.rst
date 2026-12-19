USB serial helpers
==================

The USB serial port has two bit-level helpers at full speed, 12 Mbit/s,
in a 48 MHz clock: a receive deserialiser and a transmit serialiser, with
the CRC checks. They are the first helpers of the chosen split of
:doc:`/usb-serial/software-cost`, and they leave the firmware a byte
stream in each direction. The firmware does everything above the packet:
the PIDs, the handshakes, the descriptors and the CDC-ACM requests. The
code is ``rtl/evampire_rtl/usb/serial.py``, its registers are named
``usb_``, and ``usbmodel.py`` beside it models packets on the line for
the tests.

Blocks and clocks
-----------------

:numref:`fig-rtl-usb-blocks` shows the helpers. Both run in the domain
``usb``, from the chip's ``usb_clk48`` pin, four cycles per bit, and pass
bytes to and from the processor's clock through Gray-coded buffers like
those of :doc:`ethernet`. The receivers' D+ and D- outputs come in through
two flip-flops. The domain takes the processor's reset through two of its
own flip-flops.

.. graphviz:: usb-serial.dot
   :name: fig-rtl-usb-blocks
   :caption: The USB serial helpers between the analogue front end and the
             processor.
   :alt: Block diagram. The D+ and D- receivers feed UsbRx through two
         flip-flops. UsbRx, at 48 MHz, samples once per bit, finds SYNC,
         undoes NRZI and stuffing, finds the SE0, and checks CRC5 and
         CRC16. It writes bytes and packet ends into a receive buffer of
         16 entries of 12 bits, which the processor reads. The processor
         writes a transmit buffer of 16 entries of 9 bits, which feeds
         UsbTx, which sends SYNC, stuffing, NRZI and the end of packet to
         the D+ and D- driver. The processor also sets the D+ pull-up.
   :align: center

Receive deserialiser
--------------------

``UsbRx`` samples the line state, J, K or SE0, once per bit, two cycles of
48 MHz after the last change between J and K, so in the middle of the bit
(:numref:`fig-rtl-usb-sample`). Bit stuffing puts a change at least every
seven bits, and the phase is set again at each one, so a sender's clock
error of 0.25 % moves the sample by at most 7 × 83.33 ns × 0.0025, 1.5 ns,
between changes (:doc:`/usb-serial/timing`).

.. wavedrom::
   :caption: The receiver's sample, two cycles of 48 MHz after a change
             between J and K, and every four cycles after that,
             schematic.
   :name: fig-rtl-usb-sample
   :alt: Timing diagram over three bits. The line goes J, K, K. A 48 MHz
         clock has four cycles per bit. The phase counter is 0 one cycle
         after the change to K, then counts 1, 2, 3, 0. A sample is taken
         where the counter is 1, two cycles after the change, and every
         four cycles after that.

   {"signal": [
     {"name": "48 MHz", "wave": "p..........."},
     {"name": "line", "wave": "3...4.......", "data": ["J", "K"]},
     {"name": "phase", "wave": "=....=======", "data": ["…", "0", "1", "2", "3", "0", "1", "2"]},
     {"name": "sample", "wave": "0.....10..10"}
   ],
   "config": {"hscale": 1}}

After SYNC, three or more changes and then a 1, the receiver undoes the
NRZI coding (a change is a 0), drops the 0 stuffed after six 1s, and
gives each byte, least significant bit first. A 1 where a stuffed 0 is due
is an error. An SE0 of two cycles or more, 41.7 ns, ends the packet; an
SE0 of up to 14 ns between J and K, which a transmitter may show, is
shorter than a cycle and is not seen (:doc:`/usb-serial/timing`). The
packet's last entry carries its flags: an error, for a stuffing error or
bits that do not make whole bytes, and whether the CRC5 and the CRC16 over
the bytes after the PID leave their residuals
(:doc:`/usb-serial/signalling`). The firmware takes the CRC5 flag for a
token and the CRC16 flag for a data packet.

Transmit serialiser
-------------------

The firmware writes a packet's bytes, the PID first, with bit 8 set on the
last. ``UsbTx`` then sends SYNC, the bytes with a 0 stuffed after six 1s,
counting from SYNC's last bit, all NRZI coded, and the end of packet: SE0
for two bits and J for one (:numref:`fig-rtl-usb-ack`). It drives the line
only from SYNC's first bit to that J. If the buffer runs dry before the
last byte, the packet ends there with an end of packet, so the host sees a
bad packet, and ``underrun`` is set.

.. wavedrom::
   :caption: An ACK as the serialiser sends it: SYNC, the PID and the end
             of packet, one bit every four cycles of 48 MHz.
   :name: fig-rtl-usb-ack
   :alt: Timing diagram. The enable rises with the first bit. The line
         shows K J K J K J K K for SYNC, J J K J J K K K for the ACK PID,
         two bits of SE0, one J, and then the enable falls.

   {"signal": [
     {"name": "line", "wave": "==================.==", "data": ["idle J", "K", "J", "K", "J", "K", "J", "K", "K", "J", "J", "K", "J", "J", "K", "K", "K", "SE0", "J", "idle"]},
     {"name": "d_oe", "wave": "01..................0"}
   ],
   "config": {"hscale": 1}}

Registers
---------

:numref:`tab-rtl-usb-registers` lists the registers; their full names
begin with ``usb_``.

.. list-table:: Registers of the USB serial helpers
   :name: tab-rtl-usb-registers
   :header-rows: 1
   :widths: 25 75

   * - Register
     - Meaning
   * - ``control``
     - ``pullup`` (bit 0), the D+ pull-up, which connects the device;
       ``rx_clear`` (bit 1), which empties the receive buffer and clears
       ``overflow`` while set.
   * - ``rx_status``
     - ``count`` (bits 7 to 0), entries waiting; ``overflow`` (bit 8), a
       byte lost to a full buffer.
   * - ``rx_data``
     - The oldest entry: a byte in bits 7 to 0, or a packet's end, bit 8,
       with ``error`` (bit 9), ``crc5_ok`` (bit 10) and ``crc16_ok``
       (bit 11). A read takes it.
   * - ``tx_data``
     - A write adds a byte; bit 8 marks the packet's last.
   * - ``tx_status``
     - ``room`` (bit 0), the buffer can take a byte; ``busy`` (bit 1), a
       packet is going out; ``underrun`` (bit 2), the last packet ran out
       of bytes.

Tests
-----

:numref:`tab-rtl-usb-tests` lists the tests, in ``rtl/tests/test_usb.py``,
which run in Migen's simulator against the model in ``usbmodel.py``. The
model's CRC16 leaves the residual of :doc:`/usb-serial/signalling` over
every packet, and its SETUP token to address 0, endpoint 0 is
``2D 00 10``.

.. list-table:: Tests of the USB serial helpers
   :name: tab-rtl-usb-tests
   :header-rows: 1
   :widths: 30 70

   * - Test
     - What it checks
   * - Packets received
     - Seven packets, tokens, an ACK and data packets with no data, with
       64 random bytes and with 0xFF bytes that need a stuffed bit after
       every six, come out whole with no error and good CRC flags. The
       sender's bit time is nominal and 0.25 % either side, at three
       phases against the 48 MHz clock.
   * - Bad packets
     - A wrong CRC16 and a wrong CRC5 are flagged, and seven 1s or a part
       of a byte are an error.
   * - A short SE0
     - An SE0 of one cycle inside a packet does not end it.
   * - Packets sent
     - Each of the seven packets goes out at four cycles per bit, and the
       model decodes exactly it from the line; a buffer that runs dry ends
       the packet and sets ``underrun``.
   * - Loopback
     - Each packet sent, fed back to the receiver, comes out whole.
   * - The registers
     - With the processor's clock at 50 MHz and the USB clock at 48 MHz, a
       DATA0 packet from the host is read from ``rx_data`` with its CRC16
       flag, an ACK written to ``tx_data`` goes out as the model's, and
       the pull-up follows ``control``.

Cost on gf180mcu
----------------

The two buffers hold 16 × 12 and 16 × 9 bits, 336 bits, which
:doc:`resources` lists as ``usb_rx`` and ``usb_tx``; their depths are
parameters of ``UsbSerial``. Both are too small for the foundry's SRAM
macros, so they are built from flip-flops, about 0.021 mm² together. The
rest of the helpers adds 229 flip-flops and 0.023 mm² to 0.029 mm² of logic
to each core.

Alternatives
------------

* **ValentyUSB's eptri interface**, in Migen, which builds the same
  helpers and the automatic handshakes and packet buffers too
  (:doc:`/usb-serial/software-cost`). Its last release installs no code
  as a package, and it has not been brought up to date with LiteX since
  2022, so the helpers here are written for this chip; eptri remains the
  reference for the handshakes.
* **LUNA's CDC-ACM core**, which LiteX now uses for its USB serial port.
  It does enumeration and the CDC-ACM requests in hardware too, the larger
  split that :doc:`/usb-serial/software-cost` sets aside, and it is
  written in Amaranth, not Migen.
* **One sample per bit**, at a phase set from SYNC and corrected at each
  change, from a clock of 12 MHz or a multiple. It needs a finer phase
  step than four samples per bit give (:doc:`/usb-serial/timing`); the
  48 MHz clock is the one the specification suggests.

Open questions
--------------

* The automatic handshakes and the packet buffers, the fourth helper of
  the chosen split (:doc:`/usb-serial/software-cost`), which are not built
  yet; until they are, the firmware has to reply within the reply
  deadline.
* The source of the 48 MHz clock, and whether a frame timer trims it
  against the host (:doc:`/usb-serial/timing`).
* The depths of the two buffers.
* The analogue front end: the receivers, the driver and the pull-up
  (:doc:`/usb-serial/analogue`).

.. _rtl-firmware:

Firmware
========

evampire's firmware sets up the two Ethernet transceivers and keeps the
forwarding path at one speed, as the port speed policy
(:ref:`rgmii-policy`) asks. It exists twice, in C and in Rust, with the
same behaviour and the same output, so that the choice of language stays
open (:ref:`rtl-firmware-open`). Both are in ``rtl/firmware/``. The LiteX
BIOS boots either from the SPI flash, where it runs in place, and it then
drives MDIO bit by bit through the registers of :ref:`rtl-ethernet`. It
also answers ARP and ping (:ref:`rtl-firmware-net`).

Boot from the SPI flash
-----------------------

The SPI flash holds the BIOS at its start and the firmware 64 KiB in,
behind an 8-byte header, as :numref:`fig-rtl-fw-boot` shows. The flash
appears at address 0x2000_0000. At reset the processor runs the BIOS,
whose flash boot reads the header, checks the firmware's length and its
CRC-32 over the code, and jumps to the code, which then runs from the
flash. Its data and stack are in the SRAM. ``evampire_rtl/firmware.py``
builds either firmware and writes the header.

.. graphviz:: firmware-boot.dot
   :name: fig-rtl-fw-boot
   :caption: The SPI flash's contents, and the BIOS booting the firmware.
   :alt: The flash holds the BIOS at offset 0, 64 KiB long, which runs from
         reset; at offset 0x1_0000 the 8-byte header of length and CRC-32;
         and at 0x1_0008 the firmware code, which runs in place. The BIOS's
         flashboot reads the header and checks the length and the CRC. If
         the CRC is good it jumps to 0x2001_0008, the firmware code.

The firmware needs no copy in the SRAM, whose few KiB hold only data, and
no loader of its own: the BIOS's checks catch an empty or damaged flash.
Every instruction is then fetched from the flash, which is slow
(:doc:`spi-flash`), but the firmware waits on MDIO most of the time.

Firmware loop
-------------

:numref:`fig-rtl-fw-loop` shows what the firmware does. At start it sets
both transceivers to advertise 10, 100 and 1000 Mbit/s in full duplex
only, and restarts auto-negotiation. It then reads, in a loop, five
registers of each transceiver over MDIO, listed in
:numref:`tab-rtl-fw-registers`. It works out each port's link, speed and
duplex mode from them: the best mode that both the transceiver and its
partner advertise.

.. graphviz:: firmware-loop.dot
   :name: fig-rtl-fw-loop
   :caption: The firmware's loop.
   :alt: At start, the firmware sets each transceiver to advertise every
         full-duplex speed. Then, in a loop, it reads registers 1, 4, 5, 9
         and 10 of each transceiver, resolves each port's link, speed and
         duplex, takes a step of the policy, restricts or restores a port's
         advertisement if the step asks for it, and writes the forward and
         speed register, then reads again.

.. list-table:: Transceiver registers the firmware uses
   :name: tab-rtl-fw-registers
   :header-rows: 1
   :widths: 12 30 58

   * - Register
     - Name
     - Use
   * - 0
     - Control
     - Written to restart auto-negotiation after a change of
       advertisement.
   * - 1
     - Status
     - The link status bit, read twice, because it holds a loss of link
       until read.
   * - 4
     - Autonegotiation advertisement
     - Written: 10 and 100 Mbit/s full duplex, or 10 Mbit/s alone. Read
       to resolve the mode.
   * - 5
     - Link partner ability
     - Read: what the partner offers at 10 and 100 Mbit/s.
   * - 9
     - 1000BASE-T control
     - Written: 1000 Mbit/s full duplex, or nothing. Read to resolve the
       mode.
   * - 10
     - 1000BASE-T status
     - Read: whether the partner offers 1000 Mbit/s.

All six are standard registers, which every transceiver has
(:numref:`tab-rgmii-registers` gives their bits and where they are
defined), so the firmware needs nothing specific to one transceiver. A
policy step then decides whether to forward
and at what speed, and whether a port must give up its higher speeds or
get them back (:ref:`rgmii-slow-partner`). The firmware carries the
decision out and writes ``forward`` and ``speed``. It prints each change
on the UART, for example
``A up 1000 full, B up 1000 full; forwarding on, 1000 Mbit/s``.

LLDP self-test
--------------

Once forwarding is on, each firmware checks the processor's own frame
paths (:doc:`processor-frames`) on the test benches, the simulation and
the FPGA build, where each port's output is wired to the other's input.
:numref:`fig-rtl-fw-lldp` shows the first half. The firmware sets its
receive address to the LLDP address, ``01-80-C2-00-00-0E``, and sends a
33-byte LLDP frame (:std:`IEEE 802.1AB <802.1AB>`) out of port A: a chassis
ID, a port ID naming the port, a time to live and the end. The frame comes
back on port B, where the forwarding path does not forward it, as it never
forwards LLDP, and the receive path takes it. The firmware compares the
60 bytes it receives, the frame padded with zeros, with what it sent,
then does the same from B to A, and prints
``LLDP out of A: 60 bytes received on B, as sent``.

.. graphviz:: firmware-lldp.dot
   :name: fig-rtl-fw-lldp
   :caption: The LLDP self-test, out of port A and back on port B.
   :alt: The firmware gives an LLDP frame for port A to the transmit path,
         which sends it out of port A's output. That is wired to port B's
         input, whose framer from B to A does not forward the LLDP frame;
         the receive path, set to the LLDP address, takes it from the
         framer's tap and gives the firmware 60 bytes from port B.

A frame to any other address would not do: with the ports wired to each
other, the forwarding path would send it back out of the port it came in
on, round and round.

.. _rtl-firmware-net:

ARP and ping
------------

Each firmware answers ARP requests for the chip's address and ICMP echo
requests (ping) to it. The chip's addresses are ``02-00-00-00-00-01`` and
``10.0.0.1``, constants in ``net.c`` and ``lib.rs``. The responder
answers a request sent to that MAC address or to the broadcast address,
with well-formed headers and good checksums, out of the port it came in
on, and ignores every other frame. An echo request must be a whole
datagram, not a fragment, without IP options and with code 0, and must
not come from the broadcast address or a multicast one, which a host
silently discards. An ARP
reply gives the chip's addresses; an echo reply carries the request's data
back, with both checksums worked out anew.

The firmware's loop polls the receive path once per pass, from start-up,
whether or not the links are up, and answers what calls for an answer. It
keeps only a frame's first 256 bytes, so that its two frame buffers leave
room for the stack in the 4 KiB data SRAM. A ping of more than 214 bytes
of data is therefore not answered.

The receive path's address filter takes one address under one mask
(:doc:`processor-frames`), which cannot select both the chip's address and
the broadcast address. So the firmware clears the mask and takes every
frame, and the responder checks the destination itself. The receive path
holds one frame at a time, so under heavy traffic between the ports a
request can be lost while the slot holds another frame.

The self-test after the LLDP self-test checks the responder on the test
benches (:numref:`fig-rtl-fw-net`). The firmware plays a host,
``02-00-00-00-00-02`` at ``10.0.0.2``, on port A. It sends an ARP request
for the chip's address out of port A; the request comes in on port B,
where the responder answers out of B, and the answer comes in on A. It
then does the same with a ping carrying 32 bytes. It prints each answer
in hex, ``ARP reply on A: 02 00 ...``, for the test to check. Forwarding
is off during the self-test: with the ports wired to each other, the
forwarding path would send every one of these frames round the loop, as
it would any frame but LLDP.

.. graphviz:: firmware-net.dot
   :name: fig-rtl-fw-net
   :caption: The ARP and ping self-test, from the firmware as a host on
             port A to its responder on port B and back.
   :alt: The firmware, as a host, sends a request out of port A's output,
         which is wired to port B's input. The receive path gives it to
         the responder, net.c or lib.rs. The reply goes through the
         transmit path out of port B's output, which is wired to port A's
         input, where the firmware as host receives it and prints it in
         hex.

C and Rust
----------

:numref:`tab-rtl-fw-languages` compares the two firmwares. The policy is
a function without hardware access in each, ``policy.c`` and ``lib.rs``,
and both are tested against one table of cases,
``rtl/firmware/policy_cases.txt``, on the build machine. The same holds
for the ARP and ping responder, ``net.c`` and ``lib.rs``. Its table of
cases, ``rtl/firmware/net_cases.txt``, is written by ``net_cases.py`` from
a Python reference of the responder.

.. list-table:: The two firmwares
   :name: tab-rtl-fw-languages
   :header-rows: 1
   :widths: 22 39 39

   * -
     - C
     - Rust
   * - Source
     - ``rtl/firmware/c``
     - ``rtl/firmware/rust``
   * - Compiler
     - The pinned RISC-V GCC of the BIOS
     - Rust 1.100.1, pinned, installed by ``evampire_rtl/deps.py``
   * - Start-up code and libraries
     - LiteX's: its start-up code for each processor core, its C library
       and ``printf``
     - Its own start-up code; only ``core``, no crate from outside
   * - Register addresses
     - LiteX's ``csr.h``
     - ``csr.rs``, written from LiteX's ``csr.json``
   * - Code size, VexRiscv (bytes)
     - 9224
     - 8320

The code size is that of ``firmware.bin`` in the simulation build. The C
firmware's code is larger mostly because of ``printf``; the Rust firmware
writes its few messages without formatting.

Tests
-----

:numref:`tab-rtl-fw-tests` lists the tests. The tests in Verilator boot
each firmware through the BIOS with the simulation of :doc:`ethernet`:
both Ethernet ports, each one's output wired to the other's input, and
two transceiver models on the MDIO line, whose registers describe links
that are up.

.. list-table:: Tests of the firmware
   :name: tab-rtl-fw-tests
   :header-rows: 1
   :widths: 28 72

   * - File
     - What it checks
   * - ``test_policy.py``
     - On the build machine: the C policy, compiled by its C compiler, and
       the Rust policy, with ``cargo test``, against every case of the
       table; the cases cover every action.
   * - ``test_net.py``
     - On the build machine: ``net_cases.txt`` is what the reference writes,
       and the reference's replies have good checksums and go back to the
       asker. The C and the Rust responders give exactly its reply, or
       none, in every one of its 38 cases. The cases are requests to the
       chip's and the broadcast address, and short, long, odd-length and
       padded frames. They also cover bad checksums, other addresses and
       protocols, IP options, fragments, a wrong ICMP code, wrong ARP
       fields, IPv4 lengths that do not fit the frame, and broadcast and
       multicast sources.
   * - ``test_firmware.py``
     - In Verilator, on every processor core and in both languages: the
       BIOS boots the firmware, which finds both links at 1000 Mbit/s in
       full duplex and turns forwarding on. On VexRiscv, in both
       languages: with port B's partner at 100 Mbit/s at most, the
       firmware restricts port A to 100 Mbit/s, then turns forwarding on
       at 100 Mbit/s. On every core and in both languages, the LLDP
       self-test: each port's frame back on the other port, as sent; and
       the ARP and ping self-test: each answer, as received on port A, is
       the reference's reply to the request, padded to 60 bytes.

Both firmwares also run on an Acorn at fpgas.online, with the same
Ethernet ports and transceiver models inside the FPGA, and print the same
decision as in the simulation (:ref:`rtl-fpga-firmware`).

.. _rtl-firmware-open:

Open questions
--------------

* Whether the chip's firmware is written in C or in Rust.
* Whether the firmware polls the transceivers, as now, or waits for
  their interrupt pins.
* Whether the receive path's address filter takes the broadcast address
  as well as its own, so that the firmware need not take every frame
  (:ref:`rtl-firmware-net`).
* The chip's IP address, a constant in the firmware, and how it is set:
  by DHCP, by a stored setting, or from LLDP.
* The longest frame the firmware answers, set by the room in the data
  SRAM, whose size is open (:doc:`index`).

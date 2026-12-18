"""A model of a USB Power Delivery packet on the CC line, for the tests of
the CC helpers and as the reference for the firmware: the preamble, the
ordered set, 4b5b symbols, the CRC-32 and the EOP, in biphase mark coding
(docs/power/usb-pd/packets.rst, docs/power/usb-pd/cc-signalling.rst).

Every table here is the one on those pages. Bits go on the wire bit b0
of each symbol first, and the header, data and CRC least significant byte
first, low nibble first.

SPDX-License-Identifier: Apache-2.0
"""

import zlib

# tab-usbpd-4b5b: nibble to symbol, written b4 to b0.
SYMBOLS = [0b11110, 0b01001, 0b10100, 0b10101, 0b01010, 0b01011, 0b01110, 0b01111,
           0b10010, 0b10011, 0b10110, 0b10111, 0b11010, 0b11011, 0b11100, 0b11101]
NIBBLES = {s: n for n, s in enumerate(SYMBOLS)}

# tab-usbpd-kcodes.
SYNC1, SYNC2, SYNC3 = 0b11000, 0b10001, 0b00110
RST1, RST2 = 0b00111, 0b11001
EOP = 0b01101

# tab-usbpd-sop.
SOP = (SYNC1, SYNC1, SYNC1, SYNC2)
SOP_PRIME = (SYNC1, SYNC1, SYNC3, SYNC3)
HARD_RESET = (RST1, RST1, RST1, RST2)

PREAMBLE_BITS = 64


def _symbol_bits(symbol):
    return [(symbol >> i) & 1 for i in range(5)]


def crc32(data):
    """The packet's CRC-32: zlib's, which the page shows is the same."""
    return zlib.crc32(bytes(data)) & 0xFFFFFFFF


def packet_bits(data, ordered_set=SOP):
    """The bits of a packet carrying ``data`` (the header and data
    objects), in the order sent: the preamble, the ordered set, the
    4b5b symbols of the data and its CRC, and the EOP."""
    bits = [i & 1 for i in range(PREAMBLE_BITS)]
    for k in ordered_set:
        bits += _symbol_bits(k)
    payload = bytes(data) + crc32(data).to_bytes(4, "little")
    for byte in payload:
        bits += _symbol_bits(SYMBOLS[byte & 0xF]) + _symbol_bits(SYMBOLS[byte >> 4])
    bits += _symbol_bits(EOP)
    return bits


def bmc_half_bits(bits, level=0):
    """Biphase mark coding of ``bits``, two half bits each: the line
    changes level at the start of every bit, and again in the middle of a
    1. ``level`` is the line's level before the first bit."""
    out = []
    for b in bits:
        level ^= 1
        out.append(level)
        if b:
            level ^= 1
        out.append(level)
    return out


def words(half_bits):
    """The half bits packed into 32-bit words, bit 0 first, for the
    shift register's FIFO."""
    out = []
    for i in range(0, len(half_bits), 32):
        w = 0
        for j, h in enumerate(half_bits[i:i + 32]):
            w |= h << j
        out.append(w)
    return out


def decode_intervals(times, ui):
    """Bits from the times of successive edges (in any unit), for a unit
    interval of ``ui`` in the same unit: an interval near a whole UI is a
    0, and two near half a UI are a 1. Raises ValueError on an interval
    that is neither."""
    bits = []
    i = 0
    gaps = [b - a for a, b in zip(times, times[1:])]
    while i < len(gaps):
        g = gaps[i]
        if 0.75 * ui <= g <= 1.25 * ui:
            bits.append(0)
            i += 1
        elif 0.25 * ui <= g < 0.75 * ui and i + 1 < len(gaps) \
                and 0.25 * ui <= gaps[i + 1] < 0.75 * ui:
            bits.append(1)
            i += 2
        else:
            raise ValueError(f"interval {g} at edge {i} is neither a whole nor a half UI")
    return bits


def parse(bits):
    """The ordered set and data of a packet from its bits, from the end
    of the preamble: the ordered set's four K-codes, then symbols until
    the EOP. Raises ValueError if there is no start, a symbol is invalid
    or the CRC does not leave the residual."""
    # The preamble alternates and ends with a 1. The first K-code breaks
    # the alternation: Sync-1 (sent 0 0 0 1 1) at its second bit, RST-1
    # (sent 1 1 1 0 0) at its first.
    i = next((i for i in range(1, len(bits)) if bits[i] == bits[i - 1]), None)
    if i is None:
        raise ValueError("no start of packet")
    start = i if bits[i] else i - 1
    symbols = [sum(b << j for j, b in enumerate(bits[i:i + 5]))
               for i in range(start, len(bits) - 4, 5)]
    ordered_set = tuple(symbols[:4])
    nibbles = []
    for s in symbols[4:]:
        if s == EOP:
            break
        if s not in NIBBLES:
            raise ValueError(f"invalid symbol {s:05b}")
        nibbles.append(NIBBLES[s])
    else:
        raise ValueError("no EOP")
    if len(nibbles) % 2:
        raise ValueError("odd number of nibbles")
    payload = bytes(nibbles[i] | nibbles[i + 1] << 4 for i in range(0, len(nibbles), 2))
    if len(payload) < 4 or crc32(payload[:-4]) != int.from_bytes(payload[-4:], "little"):
        raise ValueError("bad CRC")
    return ordered_set, payload[:-4]

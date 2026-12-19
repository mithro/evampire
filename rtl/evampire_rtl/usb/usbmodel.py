"""A model of USB full-speed packets on the line, for the tests of the USB
helpers (docs/usb-serial/signalling.rst, docs/usb-serial/timing.rst).

A packet is its bytes, the PID first; on the line it is SYNC, the bytes
least significant bit first with a 0 stuffed after six 1s, all NRZI coded
(a 0 is a change of level, a 1 none), then the end of packet: SE0 for two
bit times and J for one. The line state is J, K or SE0; at full speed J is
D+ high and D- low.

SPDX-License-Identifier: Apache-2.0
"""

J, K, SE0 = "J", "K", "SE0"
# The line levels (D+, D-) of each state at full speed.
LEVELS = {J: (1, 0), K: (0, 1), SE0: (0, 0)}
SYNC_BITS = [0, 0, 0, 0, 0, 0, 0, 1]

# PIDs: the 4-bit type and its complement in the high nibble.
PID_OUT, PID_IN, PID_SOF, PID_SETUP = 0xE1, 0x69, 0xA5, 0x2D
PID_DATA0, PID_DATA1 = 0xC3, 0x4B
PID_ACK, PID_NAK, PID_STALL = 0xD2, 0x5A, 0x1E


def crc5(bits):
    """The CRC5 of ``bits`` (generator x^5 + x^2 + 1, from all ones, sent
    inverted): the 5 bits to send, first bit first."""
    reg = 0x1F
    for b in bits:
        top = (reg >> 4) & 1
        reg = (reg << 1) & 0x1F
        if top ^ b:
            reg ^= 0x05
    out = reg ^ 0x1F
    return [(out >> (4 - i)) & 1 for i in range(5)]


def crc16(data):
    """The CRC16 of the bytes ``data`` (generator x^16 + x^15 + x^2 + 1,
    from all ones, sent inverted), as the two bytes to send. The register
    is kept bit-reversed, so that it shifts right as the bits arrive, least
    significant first, and its complement goes out low byte first."""
    reg = 0xFFFF
    for byte in data:
        reg ^= byte
        for _ in range(8):
            reg = (reg >> 1) ^ 0xA001 if reg & 1 else reg >> 1
    out = reg ^ 0xFFFF
    return bytes([out & 0xFF, out >> 8])


def bits_of(data):
    """The bits of ``data``, least significant first."""
    return [(byte >> i) & 1 for byte in data for i in range(8)]


def token(pid, address, endpoint):
    """A token packet: PID, 7-bit address, 4-bit endpoint, CRC5."""
    fields = [(address >> i) & 1 for i in range(7)] + [(endpoint >> i) & 1 for i in range(4)]
    bits = fields + crc5(fields)
    return bytes([pid]) + bytes(sum(bits[8 * k + i] << i for i in range(8)) for k in range(2))


def data_packet(pid, payload):
    """A data packet: PID, the payload, its CRC16."""
    return bytes([pid]) + bytes(payload) + crc16(payload)


def stuff(bits):
    """``bits`` with a 0 inserted after every six 1s in a row."""
    out, ones = [], 0
    for b in bits:
        out.append(b)
        ones = ones + 1 if b else 0
        if ones == 6:
            out.append(0)
            ones = 0
    return out


def line_states(packet):
    """The line states, one per bit time, of ``packet`` after idle J:
    SYNC, the stuffed bits, the end of packet, and J. Stuffing starts with
    SYNC, so its last bit counts towards the six 1s."""
    states, level = [], J
    for b in stuff(SYNC_BITS + bits_of(packet)):
        if b == 0:
            level = K if level == J else J
        states.append(level)
    return states + [SE0, SE0, J]


def samples(states, period=1.0, phase=0.0, per_bit=4):
    """The line state seen at each sample of a clock ``per_bit`` times the
    bit rate, when the sender's bit time is ``period`` of the nominal one
    (1.0025 is 0.25 % slow) and its first bit starts ``phase`` of a bit
    time after the first sample."""
    out, t = [], 0.0
    end = phase + len(states) * period
    while t < end + period:
        i = int((t - phase) / period)
        out.append(J if i < 0 or i >= len(states) else states[i])
        t += 1.0 / per_bit
    return out


def decode(states):
    """The packets in a list of line states, one per bit time: each the
    bytes after SYNC, or ``None`` for one with a stuffing error or a part
    of a byte."""
    packets, i, n = [], 0, len(states)
    while i < n:
        # SYNC: KJKJKJKK from idle J.
        if states[i] != K:
            i += 1
            continue
        level, bits, ones, ok, i0 = J, [], 1, True, i
        sync = []
        while i < n and states[i] != SE0:
            b = 1 if states[i] == level else 0
            level = states[i]
            if len(sync) < 8:
                sync.append(b)
            elif ones == 6:
                if b:
                    ok = False
                ones = 0
            else:
                bits.append(b)
                ones = ones + 1 if b else 0
            i += 1
        if sync != SYNC_BITS:
            i = i0 + 1
            continue
        if len(bits) % 8:
            ok = False
        packets.append(bytes(sum(bits[8 * k + j] << j for j in range(8))
                             for k in range(len(bits) // 8)) if ok else None)
        while i < n and states[i] == SE0:
            i += 1
    return packets


BIT_NS = 1000 / 12            # 83.33 ns at 12 Mbit/s
SAMPLE_NS = 1000 / 48         # 20.83 ns at 48 MHz


def timed_samples(states, rng, period=1.0, phase_ns=0.0, jitter_ns=0.0, se0_ns=0.0,
                  eop_shift_ns=0.0):
    """The line state seen at each cycle of 48 MHz when the sender's bit
    time is ``period`` of the nominal one, its first bit starts
    ``phase_ns`` after the first sample, each change moves by up to
    ``jitter_ns`` either way (``rng`` draws it), each change between J and
    K passes through SE0 for up to ``se0_ns``, and the end of packet's SE0
    starts ``eop_shift_ns`` late (or early, if negative)."""
    edges = []          # (time, state from then on)
    t_bit = BIT_NS * period
    for i, s in enumerate(states):
        if i and s == states[i - 1]:
            continue
        t = phase_ns + i * t_bit
        if i:
            t += rng.uniform(-jitter_ns, jitter_ns)
            if s == SE0 and states[i - 1] != SE0:
                t += eop_shift_ns
            elif s != SE0 and states[i - 1] != SE0 and se0_ns:
                glitch = rng.uniform(0, se0_ns)
                edges.append((t - glitch / 2, SE0))
                t += glitch / 2
        edges.append((t, s))
    edges.sort()
    end = phase_ns + len(states) * t_bit + 4 * BIT_NS
    out, n, k, cur = [], 0, 0, J
    while n * SAMPLE_NS < end:
        t = n * SAMPLE_NS
        while k < len(edges) and edges[k][0] <= t:
            cur = edges[k][1]
            k += 1
        out.append(cur)
        n += 1
    return out

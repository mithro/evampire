"""The USB serial port's bit-level helpers, in Migen's simulator, against
the host model ``evampire_rtl.usb.usbmodel``: packets from the model, at
the nominal bit rate and 0.25 % either side, into the receive
deserialiser; packets from the transmit serialiser decoded by the model.

SPDX-License-Identifier: Apache-2.0
"""

import random

import pytest
from migen import ClockDomain, Module, Signal, run_simulation

from evampire_rtl.usb import usbmodel as m
from evampire_rtl.usb.serial import UsbRx, UsbTx


class _RxBench(Module):
    def __init__(self):
        self.clock_domains.cd_usb = ClockDomain("usb")
        self.dp = Signal(reset=1)
        self.dn = Signal()
        self.submodules.rx = UsbRx(self.dp, self.dn)


def _receive(states_at_48mhz):
    """Drive the receiver with one line state per 48 MHz cycle; return
    what it gives: a list of packets, each (bytes, error, crc5_ok,
    crc16_ok)."""
    dut = _RxBench()
    got, cur = [], bytearray()

    def drive():
        for s in states_at_48mhz + [m.J] * 40:
            dp, dn = m.LEVELS[s]
            yield dut.dp.eq(dp)
            yield dut.dn.eq(dn)
            yield
            if (yield dut.rx.valid):
                if (yield dut.rx.end):
                    got.append((bytes(cur), (yield dut.rx.error), (yield dut.rx.crc5_ok),
                                (yield dut.rx.crc16_ok)))
                    cur.clear()
                else:
                    cur.append((yield dut.rx.data))

    run_simulation(dut, {"usb": drive()}, clocks={"usb": 10})
    return got


def _packets():
    rng = random.Random(5)
    yield m.token(m.PID_SETUP, 0, 0)
    yield m.token(m.PID_IN, 0x15, 0x3)
    yield bytes([m.PID_ACK])
    yield m.data_packet(m.PID_DATA0, bytes.fromhex("8006000100004000"))
    yield m.data_packet(m.PID_DATA1, b"\xff" * 16)     # stuffing after every six 1s
    yield m.data_packet(m.PID_DATA0, b"")
    yield m.data_packet(m.PID_DATA1, bytes(rng.randrange(256) for _ in range(64)))


@pytest.mark.parametrize("period", [1.0, 1.0025, 0.9975])
@pytest.mark.parametrize("phase", [0.0, 0.3, 0.6])
def test_packets_from_the_host_are_received(period, phase):
    """Each packet, after idle J, at the nominal bit rate or 0.25 % either
    side and at three phases against the 48 MHz clock, comes out whole,
    with no error and the right CRC flags."""
    for packet in _packets():
        states = [m.J] * 8 + m.line_states(packet)
        got = _receive(m.samples(states, period=period, phase=phase))
        assert len(got) == 1, packet.hex()
        data, error, crc5_ok, crc16_ok = got[0]
        assert data == packet
        assert not error
        if len(packet) == 3 and packet[0] in (m.PID_SETUP, m.PID_IN, m.PID_OUT, m.PID_SOF):
            assert crc5_ok, packet.hex()
        if packet[0] in (m.PID_DATA0, m.PID_DATA1):
            assert crc16_ok, packet.hex()


def test_a_bad_crc16_is_flagged():
    packet = bytearray(m.data_packet(m.PID_DATA0, b"\x01\x02\x03"))
    packet[2] ^= 0x10
    got = _receive(m.samples([m.J] * 8 + m.line_states(bytes(packet))))
    assert got[0][0] == bytes(packet) and not got[0][3]


def test_a_bad_crc5_is_flagged():
    packet = bytearray(m.token(m.PID_OUT, 3, 1))
    packet[1] ^= 0x01
    got = _receive(m.samples([m.J] * 8 + m.line_states(bytes(packet))))
    assert not got[0][2]


def _toggle(level):
    return m.K if level == m.J else m.J


def test_seven_ones_inside_a_packet_are_an_error():
    """A 1 where a stuffed 0 is due (no change after six 1s), followed by
    more of the packet, is a stuffing error."""
    states = [m.J] * 8 + m.line_states(bytes([m.PID_DATA0]))[:16]
    level = states[-1]
    states += [level] * 7
    # Ten changes: whole bytes after the seven 1s.
    for _ in range(10):
        level = _toggle(level)
        states.append(level)
    states += [m.SE0, m.SE0, m.J]
    got = _receive(m.samples(states))
    assert got and got[0][1]


def test_a_part_of_a_byte_is_an_error():
    """A bit with a change after the last whole byte is not a stretched
    last bit, and is an error."""
    states = m.line_states(bytes([m.PID_ACK]))
    states = [m.J] * 8 + states[:-3] + [_toggle(states[-4]), m.SE0, m.SE0, m.J]
    got = _receive(m.samples(states))
    assert got and got[0][1]


def test_a_one_cycle_se0_does_not_end_a_packet():
    """An SE0 for one 48 MHz cycle, 20.8 ns, longer than the 14 ns a
    transceiver may show between J and K, does not end the packet."""
    packet = m.data_packet(m.PID_DATA0, b"\x55\xaa")
    sampled = m.samples([m.J] * 8 + m.line_states(packet))
    sampled[60] = m.SE0
    got = _receive(sampled)
    assert len(got) == 1 and got[0][0] == packet and not got[0][1]


class _TxBench(Module):
    def __init__(self):
        self.clock_domains.cd_usb = ClockDomain("usb")
        self.submodules.tx = UsbTx()


def _send(packet, gap_after=None):
    """Feed ``packet`` to the serialiser, one byte per read, the last
    marked; with ``gap_after``, the feed stops after that many bytes.
    Returns the line state in each cycle while it drives, and underrun."""
    dut = _TxBench()
    tx = dut.tx
    entries = [b | (0x100 if i == len(packet) - 1 else 0) for i, b in enumerate(packet)]
    if gap_after is not None:
        entries = entries[:gap_after]
    line, result = [], {}

    def drive():
        queue = list(entries)
        yield tx.readable.eq(1)
        yield tx.dout.eq(queue[0])
        started = False
        for _ in range(40 * (len(packet) + 6) * 4):
            yield
            if (yield tx.re):
                queue.pop(0)
                yield tx.readable.eq(1 if queue else 0)
                if queue:
                    yield tx.dout.eq(queue[0])
            if (yield tx.oe):
                started = True
                dp, dn = (yield tx.dp), (yield tx.dn)
                line.append({(1, 0): m.J, (0, 1): m.K, (0, 0): m.SE0}[(dp, dn)])
            elif started:
                break
        result["underrun"] = yield tx.underrun

    run_simulation(dut, {"usb": drive()}, clocks={"usb": 10})
    return line, result["underrun"]


@pytest.mark.parametrize("index", range(7))
def test_packets_sent_decode_in_the_model(index):
    """Each packet sent lasts four cycles per bit, and the model decodes
    exactly it from the line, one sample per bit."""
    packet = list(_packets())[index]
    line, underrun = _send(packet)
    assert not underrun
    assert len(line) % 4 == 0
    states = line[1::4]          # one sample in each bit
    assert states == m.line_states(packet)
    assert m.decode(states) == [packet]


def test_an_underrun_ends_the_packet():
    packet = m.data_packet(m.PID_DATA0, bytes(range(8)))
    line, underrun = _send(packet, gap_after=4)
    assert underrun
    states = line[1::4]
    assert states[-3:] == [m.SE0, m.SE0, m.J]


def test_sent_packets_come_back_through_the_receiver():
    """The serialiser's line, looped back, gives the same packets."""
    for packet in _packets():
        line, _ = _send(packet)
        got = _receive([m.J] * 16 + line)
        assert [g[0] for g in got] == [packet]


class _SocBench(Module):
    def __init__(self):
        from migen import Record
        from evampire_rtl.usb.serial import UsbSerial, pad_layout
        self.clock_domains.cd_sys = ClockDomain("sys")
        self.clock_domains.cd_usb = ClockDomain("usb")
        self.pads = Record(pad_layout())
        self.submodules.usb = UsbSerial(self.pads)


def test_the_registers_take_a_packet_in_and_send_one_out():
    """With the processor's clock at 50 MHz and the USB clock at 48 MHz:
    a DATA0 packet from the host comes out of rx_data byte by byte, then
    its end with the CRC16 flag; an ACK written to tx_data goes out on the
    pins as the model's ACK, and the pull-up follows control."""
    dut = _SocBench()
    usb, pads = dut.usb, dut.pads
    packet = m.data_packet(m.PID_DATA0, b"hello")
    host = m.samples([m.J] * 8 + m.line_states(packet))
    got, line, flags = [], [], {}

    def host_side():
        yield pads.d_p_i.eq(1)
        for _ in range(40):
            yield
        for s in host + [m.J] * 2000:
            dp, dn = m.LEVELS[s]
            yield pads.d_p_i.eq(dp)
            yield pads.d_n_i.eq(dn)
            yield
            if (yield pads.d_oe):
                line.append({(1, 0): m.J, (0, 1): m.K, (0, 0): m.SE0}[
                    ((yield pads.d_p_o), (yield pads.d_n_o))])

    def firmware():
        yield from usb.control.write(1)
        for _ in range(4):
            yield
        flags["pullup"] = yield pads.pullup
        while True:
            count = (yield from usb.rx_status.read()) & 0xFF
            if count:
                entry = yield from usb.rx_data.read()
                # The read strobe, as the register bank gives it.
                yield usb.rx_data.we.eq(1)
                yield
                yield usb.rx_data.we.eq(0)
                for _ in range(4):
                    yield
                if entry & 0x100:
                    flags["entry"] = entry
                    break
                assert entry & 0xF00 == 0     # a byte's entry carries no flags
                got.append(entry & 0xFF)
            yield
        yield from usb.tx_data.write(0x100 | m.PID_ACK)
        for _ in range(1000):
            yield

    run_simulation(dut, {"usb": host_side(), "sys": firmware()},
                   clocks={"usb": 21, "sys": 20})
    assert flags["pullup"] == 1
    assert bytes(got) == packet
    entry = flags["entry"]
    assert not entry & 0x200 and entry & 0x800    # no error, CRC16 good
    assert line[1::4] == m.line_states(bytes([m.PID_ACK]))


def test_the_model_crcs_are_those_published():
    """The SETUP token to address 0, endpoint 0 is 2D 00 10; the CRC16 of
    "123456789" is CRC-16/USB's check value, B4C8h; and over random data
    the CRC16 leaves the residual of docs/usb-serial/signalling.rst."""
    assert m.token(m.PID_SETUP, 0, 0) == bytes.fromhex("2d0010")
    assert int.from_bytes(m.crc16(b"123456789"), "little") == 0xB4C8
    rng = random.Random(3)
    for n in range(40):
        data = bytes(rng.randrange(256) for _ in range(n))
        reg = 0xFFFF
        for b in m.bits_of(data + m.crc16(data)):     # a register that shifts left
            top = reg >> 15
            reg = (reg * 2) & 0xFFFF
            if top ^ b:
                reg ^= 0x8005
        assert reg == 0b1000000000001101


def _random_packet(rng):
    if rng.random() < 0.3:
        return m.token(rng.choice([m.PID_SETUP, m.PID_IN, m.PID_OUT]), rng.randrange(128),
                       rng.randrange(16))
    data = bytes(rng.choice([0x00, 0xFF, rng.randrange(256)]) for _ in range(rng.randrange(20)))
    return m.data_packet(rng.choice([m.PID_DATA0, m.PID_DATA1]), data)


@pytest.mark.parametrize("period", [1.0, 1.0025, 0.9975])
def test_packets_with_jitter_glitches_and_a_late_end_are_received(period):
    """Forty random packets each, with every change moved by up to 9 ns
    either way, an SE0 of up to 14 ns at every change between J and K, the
    end of packet up to 2 ns early or 5 ns late, at a random phase: each
    comes out whole, with no error and good CRC flags."""
    rng = random.Random(int(period * 10000))
    for _ in range(40):
        packet = _random_packet(rng)
        states = [m.J] * 8 + m.line_states(packet)
        sampled = m.timed_samples(states, rng, period=period,
                                  phase_ns=rng.uniform(0, m.BIT_NS), jitter_ns=9,
                                  se0_ns=14, eop_shift_ns=rng.uniform(-2, 5))
        got = _receive(sampled)
        assert len(got) == 1, packet.hex()
        data, error, crc5_ok, crc16_ok = got[0]
        assert data == packet and not error, packet.hex()
        if packet[0] in (m.PID_DATA0, m.PID_DATA1):
            assert crc16_ok, packet.hex()
        else:
            assert crc5_ok, packet.hex()


@pytest.mark.parametrize("extra", range(1, 7))
def test_a_stretched_last_bit_is_not_an_error(extra):
    """Up to six bit times without a change before the end of packet are
    dropped without an error (docs/usb-serial/timing.rst)."""
    packet = m.data_packet(m.PID_DATA1, b"\x12\x34\x56")
    states = m.line_states(packet)
    states = [m.J] * 8 + states[:-3] + [states[-4]] * extra + states[-3:]
    got = _receive(m.samples(states))
    assert len(got) == 1
    data, error, _, crc16_ok = got[0]
    assert data == packet and not error and crc16_ok


@pytest.mark.parametrize("packet", [bytes.fromhex("69fafc"), bytes.fromhex("4b8dd6e041fc")])
@pytest.mark.parametrize("extra", range(1, 7))
def test_a_stretched_last_bit_after_a_stuffed_bit_is_not_an_error(packet, extra):
    """A packet whose last byte ends in six 1s, so that a stuffed 0 is its
    last bit on the line (an IN token and a DATA1 packet whose CRCs end so),
    with a stretched last bit after it."""
    states = m.line_states(packet)
    states = [m.J] * 8 + states[:-3] + [states[-4]] * extra + states[-3:]
    got = _receive(m.samples(states))
    assert len(got) == 1
    data, error, crc5_ok, crc16_ok = got[0]
    assert data == packet and not error
    assert crc5_ok if len(packet) == 3 else crc16_ok


def test_back_to_back_packets_are_both_received():
    """A token and its data packet with no idle between them but the end
    of packet's J."""
    first = m.token(m.PID_SETUP, 1, 0)
    second = m.data_packet(m.PID_DATA0, bytes.fromhex("8006000100004000"))
    states = [m.J] * 8 + m.line_states(first) + m.line_states(second)
    got = _receive(m.samples(states))
    assert [g[0] for g in got] == [first, second]
    assert not any(g[1] for g in got)


@pytest.mark.parametrize("us, reset", [(2.0, False), (3.0, True)])
def test_a_long_se0_is_a_bus_reset(us, reset):
    """An SE0 of 2.5 us or more at idle is a bus reset; one of 2 us is
    not."""
    dut = _RxBench()
    seen = {"reset": False}
    cycles = int(us * 48)

    def drive():
        for s in [m.J] * 20 + [m.SE0] * cycles + [m.J] * 20:
            dp, dn = m.LEVELS[s]
            yield dut.dp.eq(dp)
            yield dut.dn.eq(dn)
            yield
            seen["reset"] |= bool((yield dut.rx.bus_reset))

    run_simulation(dut, {"usb": drive()}, clocks={"usb": 10})
    assert seen["reset"] == reset


def test_a_packet_ending_in_six_ones_is_sent_with_its_stuffed_bit():
    """The last byte ends in six 1s: the stuffed 0 goes out before the end
    of packet."""
    packet = bytes([m.PID_DATA0, 0xFC])
    line, _ = _send(packet)
    states = line[1::4]
    assert states == m.line_states(packet)
    assert m.decode(states) == [packet]


def test_a_short_rx_clear_empties_the_buffer():
    """With entries waiting, one write of rx_clear, with the pull-up, empties
    the buffer and clears the bus reset flag, and the next packet comes
    through whole, though the stored bit is never written back to 0."""
    dut = _SocBench()
    usb, pads = dut.usb, dut.pads
    first = m.data_packet(m.PID_DATA0, b"abcdefgh")
    second = m.token(m.PID_IN, 5, 1)
    log = {"phase": 0}

    def host_side():
        yield pads.d_p_i.eq(1)
        for _ in range(40):
            yield
        # A bus reset, then a packet.
        for s in [m.SE0] * 150 + [m.J] * 40 + m.samples([m.J] * 8 + m.line_states(first)):
            dp, dn = m.LEVELS[s]
            yield pads.d_p_i.eq(dp)
            yield pads.d_n_i.eq(dn)
            yield
        while log["phase"] == 0:
            yield
        for s in m.samples([m.J] * 8 + m.line_states(second)) + [m.J] * 400:
            dp, dn = m.LEVELS[s]
            yield pads.d_p_i.eq(dp)
            yield pads.d_n_i.eq(dn)
            yield

    def firmware():
        for _ in range(1500):
            yield
        log["before"] = yield from usb.rx_status.read()
        yield from usb.control.write(3)
        for _ in range(20):
            yield
        log["after"] = yield from usb.rx_status.read()
        log["stored"] = yield usb.control.storage
        log["phase"] = 1
        got = []
        for _ in range(3000):
            if (yield from usb.rx_status.read()) & 0xFF:
                entry = yield from usb.rx_data.read()
                if entry & 0x100:
                    log["end"] = entry
                    break
                got.append(entry & 0xFF)
            yield
        log["got"] = bytes(got)

    run_simulation(dut, {"usb": host_side(), "sys": firmware()},
                   clocks={"usb": 21, "sys": 20})
    assert log["before"] & 0xFF == len(first) + 1
    assert log["before"] & 0x200            # bus reset seen
    assert log["after"] == 0                # empty, flags clear
    assert log["stored"] == 3               # the bit was never written back
    assert log["got"] == second and not log["end"] & 0x200 and log["end"] & 0x400

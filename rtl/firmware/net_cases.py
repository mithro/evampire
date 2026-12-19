"""Writes ``net_cases.txt``: frames to the firmware's ARP and ping
responder, each with the reply it must give, from the reference below.
Both firmwares' responders (``c/net.c`` and ``rust/src/lib.rs``) are tested
against the file; ``tests/test_net.py`` checks that it is up to date.

    uv run python firmware/net_cases.py firmware/net_cases.txt

Each line is a case's name, the frame in hex (without its checksum) and
the reply in hex, or ``-`` for none.

SPDX-License-Identifier: Apache-2.0
"""

import struct
import sys

# The chip's addresses, and those of the host on the test benches.
MAC = bytes([0x02, 0, 0, 0, 0, 0x01])
IP = bytes([10, 0, 0, 1])
HOST_MAC = bytes([0x02, 0, 0, 0, 0, 0x02])
HOST_IP = bytes([10, 0, 0, 2])
BROADCAST = b"\xff" * 6
ETH_ARP = 0x0806
ETH_IPV4 = 0x0800


def checksum(data):
    """The Internet checksum (RFC 1071) of ``data``."""
    if len(data) % 2:
        data += b"\0"
    s = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF


def arp(oper, sha, spa, tha, tpa, dst=BROADCAST, src=None):
    body = struct.pack("!HHBBH", 1, ETH_IPV4, 6, 4, oper) + sha + spa + tha + tpa
    return dst + (src or sha) + struct.pack("!H", ETH_ARP) + body


def ipv4(src, dst, proto, payload, ttl=64, ident=0x1234, good=True, version=4, options=b"",
         ihl=None, frag=0, total=None):
    """An IPv4 datagram; ``ihl`` and ``total`` override the header's own
    length and total length, ``frag`` its flags and fragment offset."""
    if ihl is None:
        ihl = 5 + len(options) // 4
    if total is None:
        total = 20 + len(options) + len(payload)
    header = struct.pack("!BBHHHBBH4s4s", version << 4 | ihl, 0, total, ident, frag, ttl,
                         proto, 0, src, dst) + options
    c = checksum(header)
    if not good:
        c ^= 1
    return header[:10] + struct.pack("!H", c) + header[12:] + payload


def icmp(kind, ident, seq, data, good=True, code=0):
    msg = struct.pack("!BBHHH", kind, code, 0, ident, seq) + data
    c = checksum(msg)
    if not good:
        c ^= 1
    return msg[:2] + struct.pack("!H", c) + msg[4:]


def ping(data=bytes(range(32)), dst_mac=MAC, dst_ip=IP, ip_good=True, icmp_good=True, kind=8,
         proto=1, code=0, src_ip=HOST_IP, **ip):
    body = icmp(kind, 0x4242, 1, data, icmp_good, code)
    return dst_mac + HOST_MAC + struct.pack("!H", ETH_IPV4) + ipv4(src_ip, dst_ip, proto, body,
                                                                    good=ip_good, **ip)


def reply(frame):
    """The reference: the reply to ``frame``, or None. It answers an ARP
    request for ``IP`` and an ICMP echo request to ``IP``, each sent to
    ``MAC`` or to the broadcast address, with well-formed headers and good
    checksums; anything else gets no reply. An echo request must be a whole
    datagram (not a fragment, and without the reserved flag) without IP
    options, with ICMP code 0, from a source that is neither the broadcast
    address nor a multicast one (RFC 1122, section 3.2.1.3)."""
    if len(frame) < 14 or frame[:6] not in (MAC, BROADCAST):
        return None
    kind = struct.unpack("!H", frame[12:14])[0]
    if kind == ETH_ARP and len(frame) >= 42:
        htype, ptype, hlen, plen, oper = struct.unpack("!HHBBH", frame[14:22])
        sha, spa, tpa = frame[22:28], frame[28:32], frame[38:42]
        if (htype, ptype, hlen, plen, oper) != (1, ETH_IPV4, 6, 4, 1) or tpa != IP:
            return None
        return arp(2, MAC, IP, sha, spa, dst=frame[6:12], src=MAC)
    if kind == ETH_IPV4 and len(frame) >= 34:
        ip = frame[14:]
        if ip[0] >> 4 != 4:
            return None
        ihl = (ip[0] & 15) * 4
        total = struct.unpack("!H", ip[2:4])[0]
        if ihl != 20 or total < ihl + 8 or 14 + total > len(frame):
            return None
        if checksum(ip[:ihl]) != 0 or ip[9] != 1 or ip[16:20] != IP:
            return None
        if struct.unpack("!H", ip[6:8])[0] & 0xBFFF:    # reserved, more fragments, offset
            return None
        if ip[12:16] == b"\xff" * 4 or ip[12] >= 224:  # broadcast or multicast source
            return None
        msg = ip[ihl:total]
        if msg[0] != 8 or msg[1] != 0 or checksum(msg) != 0:
            return None
        header = bytearray(ip[:ihl])
        header[8] = 64                              # time to live
        header[12:16], header[16:20] = IP, ip[12:16]
        header[10:12] = b"\0\0"
        header[10:12] = struct.pack("!H", checksum(bytes(header)))
        out = bytearray(msg)
        out[0] = 0                                  # echo reply
        out[2:4] = b"\0\0"
        out[2:4] = struct.pack("!H", checksum(bytes(out)))
        return frame[6:12] + MAC + struct.pack("!H", ETH_IPV4) + bytes(header) + bytes(out)
    return None


def cases():
    other_ip = bytes([10, 0, 0, 9])
    other_mac = bytes([0x02, 0, 0, 0, 0, 0x09])
    yield "arp_request", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP)
    yield "arp_request_to_mac", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP, dst=MAC)
    yield "arp_request_padded", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP) + b"\0" * 18
    yield "arp_for_another", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, other_ip)
    yield "arp_reply_ignored", arp(2, HOST_MAC, HOST_IP, MAC, IP, dst=MAC)
    yield "arp_short", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP)[:41]
    yield "arp_to_another_mac", arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP, dst=other_mac)
    good_arp = arp(1, HOST_MAC, HOST_IP, b"\0" * 6, IP)
    yield "arp_bad_htype", good_arp[:14] + b"\x00\x06" + good_arp[16:]
    yield "arp_bad_ptype", good_arp[:16] + b"\x86\xdd" + good_arp[18:]
    yield "arp_bad_hlen", good_arp[:18] + b"\x08" + good_arp[19:]
    yield "arp_bad_plen", good_arp[:19] + b"\x10" + good_arp[20:]
    yield "ping", ping()
    yield "ping_odd_length", ping(bytes(range(33)))
    yield "ping_no_data", ping(b"")
    yield "ping_long", ping(bytes(i & 0xFF for i in range(1400)))
    yield "ping_broadcast", ping(dst_mac=BROADCAST)
    yield "ping_padded", ping(b"") + b"\0" * 18
    yield "ping_to_another_ip", ping(dst_ip=other_ip)
    yield "ping_to_another_mac", ping(dst_mac=other_mac)
    yield "ping_bad_ip_checksum", ping(ip_good=False)
    yield "ping_bad_icmp_checksum", ping(icmp_good=False)
    yield "echo_reply_ignored", ping(kind=0)
    yield "udp_ignored", ping(proto=17)
    yield "ping_with_options", ping(options=b"\x01\x01\x01\x00")
    yield "ping_ihl_too_small", ping(ihl=4)
    yield "ping_total_past_frame", ping()[:60]
    yield "ping_total_too_short", ping(total=20 + 7)
    yield "ping_version_6", ping(version=6)
    yield "ping_fragment_more", ping(frag=0x2000)
    yield "ping_fragment_offset", ping(frag=0x0010)
    yield "ping_dont_fragment", ping(frag=0x4000)
    yield "ping_code_5", ping(code=5)
    yield "ping_reserved_flag", ping(frag=0x8000)
    yield "ping_from_broadcast", ping(src_ip=b"\xff" * 4)
    yield "ping_from_multicast", ping(src_ip=bytes([224, 0, 0, 1]))
    yield "ping_from_class_e", ping(src_ip=bytes([240, 0, 0, 1]))
    yield "ipv6_ignored", MAC + HOST_MAC + b"\x86\xdd" + bytes(40)
    yield "runt", MAC + HOST_MAC


def main():
    lines = []
    for name, frame in cases():
        r = reply(frame)
        lines.append(f"{name} {frame.hex()} {r.hex() if r else '-'}")
    text = "\n".join(lines) + "\n"
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()

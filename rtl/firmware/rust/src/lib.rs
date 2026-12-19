//! The port speed policy (docs/ethernet/rgmii/speed-policy.rst) and the ARP
//! and ping responder, without any hardware access, so that their tests run
//! on the host. They follow the C firmware's `policy.c` and `net.c` rule for
//! rule; both pass `../policy_cases.txt` and `../net_cases.txt`.
//!
//! SPDX-License-Identifier: Apache-2.0

#![cfg_attr(not(test), no_std)]

pub const SPEED_10: u8 = 0;
pub const SPEED_100: u8 = 1;
pub const SPEED_1000: u8 = 2;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Action {
    None = 0,
    Restrict100 = 1,
    Restrict10 = 2,
    Restore = 3,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug, Default)]
pub struct PortStatus {
    pub link: bool,
    pub speed: u8,
    pub full: bool,
}

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub struct PolicyOut {
    pub forward: bool,
    pub speed: u8,
    pub action: [Action; 2],
}

/// Transceiver register values of clause 22, as read over MDIO.
#[derive(Clone, Copy, Debug, Default)]
pub struct PortRegs {
    pub bmsr: u16,      // 1: status
    pub advertise: u16, // 4: auto-negotiation advertisement
    pub partner: u16,   // 5: link partner ability
    pub gbcr: u16,      // 9: 1000BASE-T control
    pub gbsr: u16,      // 10: 1000BASE-T status
}

/// 10 and 100 Mbit/s full duplex.
pub const ADVERTISE_10_100: u16 = 0x0141;
/// 10 Mbit/s full duplex.
pub const ADVERTISE_10: u16 = 0x0041;
/// 1000 Mbit/s full duplex.
pub const GBCR_1000: u16 = 0x0200;
/// Auto-negotiation on, restarted.
pub const BMCR_RESTART_AN: u16 = 0x1200;

/// The speed and duplex mode that auto-negotiation resolved: the best mode
/// that both ends advertise.
pub fn resolve(r: &PortRegs) -> PortStatus {
    let link = r.bmsr & 0x0004 != 0;
    if !link {
        return PortStatus { link, speed: SPEED_10, full: false };
    }
    let common = r.advertise & r.partner;
    let (speed, full) = if r.gbcr & 0x0200 != 0 && r.gbsr & 0x0800 != 0 {
        (SPEED_1000, true)
    } else if r.gbcr & 0x0100 != 0 && r.gbsr & 0x0400 != 0 {
        (SPEED_1000, false)
    } else if common & 0x0100 != 0 {
        (SPEED_100, true)
    } else if common & 0x0080 != 0 {
        (SPEED_100, false)
    } else if common & 0x0040 != 0 {
        (SPEED_10, true)
    } else {
        // 10 Mbit/s half duplex: the partner did not autonegotiate and was
        // found by parallel detection, or offers only that.
        (SPEED_10, false)
    };
    PortStatus { link, speed, full }
}

/// One step of the policy. `restricted` says which port (A, B) has had its
/// higher speeds removed; the step updates it.
pub fn step(restricted: &mut [bool; 2], input: &[PortStatus; 2]) -> PolicyOut {
    let mut out = PolicyOut {
        forward: false,
        speed: SPEED_1000,
        action: [Action::None; 2],
    };
    if !input[0].link || !input[1].link {
        // A link is down: forwarding off, and a restricted port advertises
        // every speed again.
        for i in 0..2 {
            if input[i].link {
                out.speed = input[i].speed;
            }
            if restricted[i] {
                out.action[i] = Action::Restore;
                restricted[i] = false;
            }
        }
        return out;
    }
    out.speed = input[0].speed;
    if !input[0].full || !input[1].full {
        return out;
    }
    if input[0].speed == input[1].speed {
        out.forward = true;
        return out;
    }
    // Different speeds: the faster port gives up its higher speeds.
    let fast = if input[0].speed > input[1].speed { 0 } else { 1 };
    let slow = input[1 - fast].speed;
    out.speed = slow;
    out.action[fast] = if slow == SPEED_100 {
        Action::Restrict100
    } else {
        Action::Restrict10
    };
    restricted[fast] = true;
    out
}

/// The chip's addresses.
pub const NET_MAC: [u8; 6] = [0x02, 0x00, 0x00, 0x00, 0x00, 0x01];
pub const NET_IP: [u8; 4] = [10, 0, 0, 1];

const ETH_HEADER: usize = 14;
const ETH_ARP: u16 = 0x0806;
const ETH_IPV4: u16 = 0x0800;
const ARP_LENGTH: usize = 28;
const BROADCAST: [u8; 6] = [0xff; 6];

fn get16(p: &[u8]) -> u16 {
    (p[0] as u16) << 8 | p[1] as u16
}

fn put16(p: &mut [u8], v: u16) {
    p[0] = (v >> 8) as u8;
    p[1] = v as u8;
}

/// The Internet checksum (RFC 1071) of `data`.
pub fn checksum(data: &[u8]) -> u16 {
    let mut sum: u32 = 0;
    let mut chunks = data.chunks_exact(2);
    for c in &mut chunks {
        sum += get16(c) as u32;
    }
    if let [last] = chunks.remainder() {
        sum += (*last as u32) << 8;
    }
    while sum >> 16 != 0 {
        sum = (sum & 0xffff) + (sum >> 16);
    }
    !sum as u16
}

/// The Ethernet header of a reply to `input`: back to its source, from us.
fn reply_header(input: &[u8], out: &mut [u8], kind: u16) {
    out[0..6].copy_from_slice(&input[6..12]);
    out[6..12].copy_from_slice(&NET_MAC);
    put16(&mut out[12..14], kind);
}

fn arp_reply(input: &[u8], out: &mut [u8]) -> usize {
    let n = ETH_HEADER + ARP_LENGTH;
    if input.len() < n || out.len() < n {
        return 0;
    }
    let a = &input[ETH_HEADER..n];
    // Ethernet, IPv4, 6- and 4-byte addresses, a request, for us.
    if get16(&a[0..2]) != 1 || get16(&a[2..4]) != ETH_IPV4 || a[4] != 6 || a[5] != 4
        || get16(&a[6..8]) != 1 || a[24..28] != NET_IP
    {
        return 0;
    }
    reply_header(input, out, ETH_ARP);
    let r = &mut out[ETH_HEADER..n];
    r[0..6].copy_from_slice(&a[0..6]);
    put16(&mut r[6..8], 2); // a reply
    r[8..14].copy_from_slice(&NET_MAC); // sender: us
    r[14..18].copy_from_slice(&NET_IP);
    r[18..28].copy_from_slice(&a[8..18]); // target: the asker's addresses
    n
}

fn ping_reply(input: &[u8], out: &mut [u8]) -> usize {
    if input.len() < ETH_HEADER + 20 {
        return 0;
    }
    let ip = &input[ETH_HEADER..];
    if ip[0] >> 4 != 4 {
        return 0;
    }
    let ihl = (ip[0] & 15) as usize * 4;
    let total = get16(&ip[2..4]) as usize;
    // No IP options.
    if ihl != 20 || total < ihl + 8 || ETH_HEADER + total > input.len()
        || ETH_HEADER + total > out.len()
    {
        return 0;
    }
    // Good checksums, ICMP, to us, from neither the broadcast address nor a
    // multicast one (RFC 1122, section 3.2.1.3), a whole datagram (no
    // reserved flag, no more fragments, no offset), an echo request with
    // code 0.
    if checksum(&ip[..ihl]) != 0 || ip[9] != 1 || ip[16..20] != NET_IP
        || ip[12] >= 224 || get16(&ip[6..8]) & 0xbfff != 0
        || ip[ihl] != 8 || ip[ihl + 1] != 0 || checksum(&ip[ihl..total]) != 0
    {
        return 0;
    }
    reply_header(input, out, ETH_IPV4);
    let r = &mut out[ETH_HEADER..ETH_HEADER + total];
    r.copy_from_slice(&ip[..total]);
    r[8] = 64; // time to live
    r[16..20].copy_from_slice(&ip[12..16]); // back to the sender
    r[12..16].copy_from_slice(&NET_IP);
    put16(&mut r[10..12], 0);
    let c = checksum(&r[..ihl]);
    put16(&mut r[10..12], c);
    r[ihl] = 0; // echo reply
    put16(&mut r[ihl + 2..ihl + 4], 0);
    let c = checksum(&r[ihl..]);
    put16(&mut r[ihl + 2..ihl + 4], c);
    ETH_HEADER + total
}

/// The reply to the frame `input` (without its checksum) in `out`: its
/// length, or 0 for none. It answers an ARP request for `NET_IP` and an
/// ICMP echo request to `NET_IP`, each sent to `NET_MAC` or to the broadcast
/// address, with well-formed headers and good checksums. An echo request
/// must be a whole datagram without IP options, with code 0, from neither
/// the broadcast address nor a multicast one.
pub fn net_reply(input: &[u8], out: &mut [u8]) -> usize {
    if input.len() < ETH_HEADER || (input[0..6] != NET_MAC && input[0..6] != BROADCAST) {
        return 0;
    }
    match get16(&input[12..14]) {
        ETH_ARP => arp_reply(input, out),
        ETH_IPV4 => ping_reply(input, out),
        _ => 0,
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn unhex(s: &str) -> Vec<u8> {
        if s == "-" {
            return Vec::new();
        }
        (0..s.len() / 2).map(|i| u8::from_str_radix(&s[2 * i..2 * i + 2], 16).unwrap()).collect()
    }

    /// Every case of ../net_cases.txt, which the C firmware also passes.
    #[test]
    fn net_cases() {
        let text = include_str!("../../net_cases.txt");
        let mut count = 0;
        for line in text.lines() {
            let fields: Vec<&str> = line.split_whitespace().collect();
            if fields.len() != 3 {
                continue;
            }
            let frame = unhex(fields[1]);
            let want = unhex(fields[2]);
            let mut out = [0u8; 2048];
            let n = net_reply(&frame, &mut out);
            assert_eq!(&out[..n], want.as_slice(), "case {}", fields[0]);
            count += 1;
        }
        assert!(count >= 20, "only {count} cases read");
    }

    /// Every case of ../policy_cases.txt, which the C firmware also passes.
    #[test]
    fn policy_cases() {
        let text = include_str!("../../policy_cases.txt");
        let mut count = 0;
        for line in text.lines() {
            let line = line.trim();
            if line.is_empty() || line.starts_with('#') {
                continue;
            }
            let (given, expected) = line.split_once(':').expect("a ':' in every case");
            let g: Vec<u8> = given.split_whitespace().map(|v| v.parse().unwrap()).collect();
            let e: Vec<u8> = expected.split_whitespace().map(|v| v.parse().unwrap()).collect();
            let input = [
                PortStatus { link: g[0] != 0, speed: g[1], full: g[2] != 0 },
                PortStatus { link: g[3] != 0, speed: g[4], full: g[5] != 0 },
            ];
            let mut restricted = [g[6] != 0, g[7] != 0];
            let out = step(&mut restricted, &input);
            let got = [
                out.forward as u8,
                out.speed,
                out.action[0] as u8,
                out.action[1] as u8,
                restricted[0] as u8,
                restricted[1] as u8,
            ];
            assert_eq!(got.as_slice(), e.as_slice(), "case {line}");
            count += 1;
        }
        assert!(count >= 15, "only {count} cases read");
    }

    #[test]
    fn resolve_picks_the_best_common_mode() {
        let up = 0x796D;
        let both_1000 = PortRegs { bmsr: up, advertise: 0x0141, partner: 0x41E1, gbcr: 0x0200, gbsr: 0x0C00 };
        assert_eq!(resolve(&both_1000), PortStatus { link: true, speed: SPEED_1000, full: true });
        let partner_100 = PortRegs { gbsr: 0, ..both_1000 };
        assert_eq!(resolve(&partner_100), PortStatus { link: true, speed: SPEED_100, full: true });
        let half_only = PortRegs { bmsr: up, advertise: 0x01E1, partner: 0x00A1, gbcr: 0, gbsr: 0 };
        assert_eq!(resolve(&half_only), PortStatus { link: true, speed: SPEED_100, full: false });
        let down = PortRegs { bmsr: 0x7969, ..both_1000 };
        assert!(!resolve(&down).link);
    }
}

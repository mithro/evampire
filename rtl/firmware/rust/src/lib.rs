//! The port speed policy (docs/ethernet/rgmii/speed-policy.rst), without
//! any hardware access, so that its tests run on the host. It follows the
//! C firmware's `policy.c` rule for rule; both pass `../policy_cases.txt`.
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

#[cfg(test)]
mod tests {
    use super::*;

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

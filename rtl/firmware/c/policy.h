/* The port speed policy (docs/ethernet/rgmii/speed-policy.rst), without
 * any hardware access, so that it also builds and runs on the host for its
 * tests.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#ifndef EVAMPIRE_POLICY_H
#define EVAMPIRE_POLICY_H

#include <stdint.h>

enum speed { SPEED_10 = 0, SPEED_100 = 1, SPEED_1000 = 2 };

enum action {
	ACTION_NONE = 0,
	ACTION_RESTRICT_100 = 1,
	ACTION_RESTRICT_10 = 2,
	ACTION_RESTORE = 3,
};

struct port_status {
	int link;	/* the link is up */
	int speed;	/* enum speed, while the link is up */
	int full;	/* full duplex, while the link is up */
};

struct policy_out {
	int forward;	/* forwarding between the ports on */
	int speed;	/* the speed both ports are set to */
	int action[2];	/* enum action, for ports A and B */
};

/* Transceiver register values of clause 22, as read over MDIO. */
struct port_regs {
	uint16_t bmsr;		/* 1: status */
	uint16_t advertise;	/* 4: auto-negotiation advertisement */
	uint16_t partner;	/* 5: link partner ability */
	uint16_t gbcr;		/* 9: 1000BASE-T control */
	uint16_t gbsr;		/* 10: 1000BASE-T status */
};

/* Register values that the policy writes. */
#define ADVERTISE_10_100 0x0141	/* 10 and 100 Mbit/s full duplex */
#define ADVERTISE_10     0x0041	/* 10 Mbit/s full duplex */
#define GBCR_1000        0x0200	/* 1000 Mbit/s full duplex */
#define BMCR_RESTART_AN  0x1200	/* auto-negotiation on, restarted */

/* The speed and duplex mode that auto-negotiation resolved: the best
 * mode that both ends advertise. */
void policy_resolve(const struct port_regs *regs, struct port_status *status);

/* One step of the policy. ``restricted`` (two flags, for ports A and B)
 * says which port has had its higher speeds removed; the step updates it. */
void policy_step(int restricted[2], const struct port_status in[2],
		 struct policy_out *out);

#endif

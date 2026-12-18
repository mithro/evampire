/* The port speed policy (docs/ethernet/rgmii/speed-policy.rst).
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#include "policy.h"

void policy_resolve(const struct port_regs *regs, struct port_status *status)
{
	uint16_t common = regs->advertise & regs->partner;

	status->link = (regs->bmsr & 0x0004) != 0;
	status->speed = SPEED_10;
	status->full = 0;
	if (!status->link)
		return;
	if ((regs->gbcr & 0x0200) && (regs->gbsr & 0x0800)) {
		status->speed = SPEED_1000;
		status->full = 1;
	} else if ((regs->gbcr & 0x0100) && (regs->gbsr & 0x0400)) {
		status->speed = SPEED_1000;
	} else if (common & 0x0100) {
		status->speed = SPEED_100;
		status->full = 1;
	} else if (common & 0x0080) {
		status->speed = SPEED_100;
	} else if (common & 0x0040) {
		status->full = 1;
	}
	/* Otherwise 10 Mbit/s half duplex: the partner did not autonegotiate
	 * and was found by parallel detection, or offers only that. */
}

void policy_step(int restricted[2], const struct port_status in[2],
		 struct policy_out *out)
{
	int i;

	out->forward = 0;
	out->speed = SPEED_1000;
	out->action[0] = out->action[1] = ACTION_NONE;

	if (!in[0].link || !in[1].link) {
		/* A link is down: forwarding off, and a restricted port
		 * advertises every speed again. */
		for (i = 0; i < 2; i++) {
			if (in[i].link)
				out->speed = in[i].speed;
			if (restricted[i]) {
				out->action[i] = ACTION_RESTORE;
				restricted[i] = 0;
			}
		}
		/* Port A's speed wins if both are up; here at most one is. */
		return;
	}
	out->speed = in[0].speed;
	if (!in[0].full || !in[1].full)
		return;
	if (in[0].speed == in[1].speed) {
		out->forward = 1;
		return;
	}
	/* Different speeds: the faster port gives up its higher speeds. */
	i = in[0].speed > in[1].speed ? 0 : 1;
	out->speed = in[1 - i].speed;
	out->action[i] = in[1 - i].speed == SPEED_100 ? ACTION_RESTRICT_100
						      : ACTION_RESTRICT_10;
	restricted[i] = 1;
}

/* evampire's firmware, in C: the port speed policy
 * (docs/ethernet/rgmii/speed-policy.rst) over MDIO, bit by bit.
 *
 * The BIOS boots it from the SPI flash, where it runs in place. It sets
 * both transceivers to advertise every full-duplex speed, then reads their
 * status in a loop, applies the policy and sets the forwarding registers,
 * and reports each change on the UART.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#include <stdio.h>
#include <stdint.h>

#include <generated/csr.h>
#include <libbase/uart.h>

#include "policy.h"

/* The transceivers' addresses on the MDIO bus, of ports A and B. */
static const int phy_address[2] = {1, 2};

/* The bits of ethphy_mdio_w. */
#define MDC 1
#define OE  2
#define DO  4

static void mdio_bits(uint32_t word, int count)
{
	while (count--) {
		uint32_t d = (word >> count) & 1 ? DO : 0;
		ethphy_mdio_w_write(d | OE);
		ethphy_mdio_w_write(d | OE | MDC);
		ethphy_mdio_w_write(d | OE);
	}
}

static void mdio_clock(int count)
{
	while (count--) {
		ethphy_mdio_w_write(MDC);
		ethphy_mdio_w_write(0);
	}
}

/* A clause 22 frame: preamble, start, operation, addresses. */
static void mdio_header(int op, int phy, int reg)
{
	ethphy_mdio_w_write(OE);
	mdio_bits(0xffffffff, 32);
	mdio_bits(1, 2);
	mdio_bits(op, 2);
	mdio_bits(phy, 5);
	mdio_bits(reg, 5);
}

static uint16_t mdio_read(int phy, int reg)
{
	uint16_t value = 0;
	int i;

	mdio_header(2, phy, reg);
	mdio_clock(2);		/* turnaround: the transceiver takes the line */
	for (i = 0; i < 16; i++) {
		value = (value << 1) | (ethphy_mdio_r_read() & 1);
		mdio_clock(1);
	}
	mdio_clock(2);
	return value;
}

static void mdio_write(int phy, int reg, uint16_t value)
{
	mdio_header(1, phy, reg);
	mdio_bits(2, 2);	/* turnaround: 1, 0 */
	mdio_bits(value, 16);
	mdio_clock(2);
}

static void read_port(int phy, struct port_regs *r)
{
	mdio_read(phy, 1);	/* the link bit latches low: read it twice */
	r->bmsr = mdio_read(phy, 1);
	r->advertise = mdio_read(phy, 4);
	r->partner = mdio_read(phy, 5);
	r->gbcr = mdio_read(phy, 9);
	r->gbsr = mdio_read(phy, 10);
}

static void advertise(int phy, uint16_t advertise, uint16_t gbcr)
{
	mdio_write(phy, 4, advertise);
	mdio_write(phy, 9, gbcr);
	mdio_write(phy, 0, BMCR_RESTART_AN);
}

/* The forwarding register: forward (bit 0), speed (bits 1-2), and each
 * port's hold bit (bits 3, 4), set while its link is down so that its
 * buffer stays empty. A new speed is written first with forwarding off,
 * and forwarding turned on in a second write, so that no frame is
 * forwarded at the old speed. */
static void set_control(const struct policy_out *out, const struct port_status *status,
			int *written_speed)
{
	uint32_t value = (out->speed << 1) | (!status[0].link << 3) | (!status[1].link << 4);

	if (out->forward && out->speed != *written_speed)
		ethernet_control_write(value);
	ethernet_control_write(value | out->forward);
	*written_speed = out->speed;
}

/* An LLDP frame (IEEE 802.1AB): to the nearest-bridge group address,
 * which the forwarding path never forwards, with a chassis ID, a port ID
 * (the port it goes out of, patched in), a time to live and the end. The
 * hardware pads it to 60 bytes and adds the checksum. */
static uint8_t lldp[] = {
	0x01, 0x80, 0xc2, 0x00, 0x00, 0x0e,		/* destination */
	0x02, 0x00, 0x00, 0x00, 0x00, 0x01,		/* source */
	0x88, 0xcc,					/* type: LLDP */
	0x02, 0x07, 0x04, 0x02, 0x00, 0x00, 0x00, 0x00, 0x01,	/* chassis ID: MAC */
	0x04, 0x02, 0x07, 'A',				/* port ID: local */
	0x06, 0x02, 0x00, 0x78,			/* time to live: 120 s */
	0x00, 0x00,					/* end */
};
#define LLDP_PORT_BYTE 26
#define FRAME_MIN 60
#define LLDP_ADDRESS 0x0e0000c28001ULL	/* its first byte in bits 7-0 */

static void send_frame(const uint8_t *frame, int length, int ports)
{
	int i;

	for (i = 0; i < length; i += 4) {
		uint32_t word = 0;
		int j;

		for (j = 0; j < 4 && i + j < length; j++)
			word |= (uint32_t)frame[i + j] << (8 * j);
		ethernet_cpu_tx_data_write(word);
	}
	ethernet_cpu_tx_control_write(length | (ports << 11));
	ethernet_cpu_tx_start_write(1);
	while (ethernet_cpu_tx_status_read() & 1)
		;
}

/* A frame from the receive slot into frame (at most max bytes), or -1 if
 * none comes in tries polls. */
static int receive_frame(uint8_t *frame, int max, int *port, int tries)
{
	uint32_t status;
	int length, i;

	do {
		status = ethernet_cpu_rx_status_read();
	} while (!(status & 1) && --tries);
	if (!(status & 1))
		return -1;
	*port = (status >> 1) & 1;
	length = (status >> 2) & 0x7ff;
	for (i = 0; i < length; i += 4) {
		uint32_t word = ethernet_cpu_rx_data_read();
		int j;

		for (j = 0; j < 4 && i + j < length; j++)
			if (i + j < max)
				frame[i + j] = word >> (8 * j);
	}
	ethernet_cpu_rx_release_write(1);
	return length;
}

/* Each port's output is the other's input on the test benches (the
 * simulation and the FPGA build), so an LLDP frame sent out of one port
 * comes back on the other, and the processor receives it there. */
static void lldp_self_test(void)
{
	static uint8_t got[FRAME_MIN];
	int from, port, length, i, same;

	ethernet_cpu_rx_address_write(LLDP_ADDRESS);
	ethernet_cpu_rx_mask_write(0xffffffffffffULL);
	for (from = 0; from < 2; from++) {
		lldp[LLDP_PORT_BYTE] = 'A' + from;
		send_frame(lldp, sizeof lldp, 1 << from);
		length = receive_frame(got, sizeof got, &port, 1000);
		if (length < 0) {
			printf("LLDP out of %c: nothing received\n", 'A' + from);
			continue;
		}
		same = length == FRAME_MIN;
		for (i = 0; same && i < FRAME_MIN; i++)
			same = got[i] == (i < (int)sizeof lldp ? lldp[i] : 0);
		printf("LLDP out of %c: %d bytes received on %c, %s\n", 'A' + from,
		       length, 'A' + port, same ? "as sent" : "different");
	}
	printf("LLDP self-test done\n");
}

static const char *const speed_name[] = {"10", "100", "1000"};

static void print_port(char name, const struct port_status *s)
{
	if (s->link)
		printf("%c up %s %s", name, speed_name[s->speed],
		       s->full ? "full" : "half");
	else
		printf("%c down", name);
}

int main(void)
{
	struct port_status status[2], last[2] = {{-1, -1, -1}, {-1, -1, -1}};
	int restricted[2] = {0, 0};
	int last_forward = -1, last_speed = -1;
	int written_speed = SPEED_1000;	/* the register's speed at reset */
	int tested = 0;
	int i;

	uart_init();
	printf("\nevampire firmware (C)\n");
	for (i = 0; i < 2; i++)
		advertise(phy_address[i], ADVERTISE_10_100, GBCR_1000);

	for (;;) {
		struct policy_out out;
		int changed = 0;

		for (i = 0; i < 2; i++) {
			struct port_regs regs;

			read_port(phy_address[i], &regs);
			policy_resolve(&regs, &status[i]);
			changed |= status[i].link != last[i].link
				|| status[i].speed != last[i].speed
				|| status[i].full != last[i].full;
			last[i] = status[i];
		}
		policy_step(restricted, status, &out);
		set_control(&out, status, &written_speed);
		for (i = 0; i < 2; i++) {
			if (out.action[i] == ACTION_NONE)
				continue;
			if (out.action[i] == ACTION_RESTORE) {
				advertise(phy_address[i], ADVERTISE_10_100, GBCR_1000);
				printf("%c: every speed advertised again\n", 'A' + i);
			} else {
				int to_10 = out.action[i] == ACTION_RESTRICT_10;
				advertise(phy_address[i],
					  to_10 ? ADVERTISE_10 : ADVERTISE_10_100, 0);
				printf("%c: restricted to %s Mbit/s\n", 'A' + i,
				       to_10 ? "10" : "100");
			}
		}
		if (changed || out.forward != last_forward || out.speed != last_speed) {
			print_port('A', &status[0]);
			printf(", ");
			print_port('B', &status[1]);
			printf("; forwarding %s, %s Mbit/s\n", out.forward ? "on" : "off",
			       speed_name[out.speed]);
			last_forward = out.forward;
			last_speed = out.speed;
		}
		if (out.forward && !tested) {
			lldp_self_test();
			tested = 1;
		}
	}
	return 0;
}

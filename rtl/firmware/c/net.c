/* The firmware's ARP and ping responder (net.h).
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#include "net.h"

const uint8_t net_mac[6] = {0x02, 0x00, 0x00, 0x00, 0x00, 0x01};
const uint8_t net_ip[4] = {10, 0, 0, 1};

#define ETH_HEADER 14
#define ETH_ARP 0x0806
#define ETH_IPV4 0x0800
#define ARP_LENGTH 28

static uint16_t get16(const uint8_t *p)
{
	return (uint16_t)(p[0] << 8 | p[1]);
}

static void put16(uint8_t *p, uint16_t v)
{
	p[0] = v >> 8;
	p[1] = v;
}

static int same(const uint8_t *a, const uint8_t *b, int n)
{
	while (n--)
		if (*a++ != *b++)
			return 0;
	return 1;
}

static void copy(uint8_t *to, const uint8_t *from, int n)
{
	while (n--)
		*to++ = *from++;
}

uint16_t net_checksum(const uint8_t *p, int n)
{
	uint32_t sum = 0;
	int i;

	for (i = 0; i + 1 < n; i += 2)
		sum += get16(p + i);
	if (n & 1)
		sum += (uint32_t)p[n - 1] << 8;
	while (sum >> 16)
		sum = (sum & 0xffff) + (sum >> 16);
	return ~sum & 0xffff;
}

static int for_me(const uint8_t *in)
{
	static const uint8_t broadcast[6] = {0xff, 0xff, 0xff, 0xff, 0xff, 0xff};

	return same(in, net_mac, 6) || same(in, broadcast, 6);
}

/* The Ethernet header of a reply to in: back to its source, from us. */
static void reply_header(const uint8_t *in, uint8_t *out, uint16_t type)
{
	copy(out, in + 6, 6);
	copy(out + 6, net_mac, 6);
	put16(out + 12, type);
}

static int arp_reply(const uint8_t *in, int len, uint8_t *out, int max)
{
	const uint8_t *a = in + ETH_HEADER;
	uint8_t *r = out + ETH_HEADER;

	if (len < ETH_HEADER + ARP_LENGTH || max < ETH_HEADER + ARP_LENGTH)
		return 0;
	/* Ethernet, IPv4, 6- and 4-byte addresses, a request, for us. */
	if (get16(a) != 1 || get16(a + 2) != ETH_IPV4 || a[4] != 6 || a[5] != 4
	    || get16(a + 6) != 1 || !same(a + 24, net_ip, 4))
		return 0;
	reply_header(in, out, ETH_ARP);
	copy(r, a, 6);
	put16(r + 6, 2);		/* a reply */
	copy(r + 8, net_mac, 6);	/* sender: us */
	copy(r + 14, net_ip, 4);
	copy(r + 18, a + 8, 10);	/* target: the asker's addresses */
	return ETH_HEADER + ARP_LENGTH;
}

static int ping_reply(const uint8_t *in, int len, uint8_t *out, int max)
{
	const uint8_t *ip = in + ETH_HEADER;
	uint8_t *r = out + ETH_HEADER;
	int ihl, total;

	if (len < ETH_HEADER + 20 || (ip[0] >> 4) != 4)
		return 0;
	ihl = (ip[0] & 15) * 4;
	total = get16(ip + 2);
	/* No IP options. */
	if (ihl != 20 || total < ihl + 8 || ETH_HEADER + total > len || ETH_HEADER + total > max)
		return 0;
	/* Good checksums, ICMP, to us, from neither the broadcast address nor
	 * a multicast one (RFC 1122, section 3.2.1.3), a whole datagram (no
	 * reserved flag, no more fragments, no offset), an echo request with
	 * code 0. */
	if (net_checksum(ip, ihl) != 0 || ip[9] != 1 || !same(ip + 16, net_ip, 4)
	    || ip[12] >= 224 || (get16(ip + 6) & 0xbfff) != 0
	    || ip[ihl] != 8 || ip[ihl + 1] != 0 || net_checksum(ip + ihl, total - ihl) != 0)
		return 0;
	reply_header(in, out, ETH_IPV4);
	copy(r, ip, total);
	r[8] = 64;			/* time to live */
	copy(r + 16, ip + 12, 4);	/* back to the sender */
	copy(r + 12, net_ip, 4);
	put16(r + 10, 0);
	put16(r + 10, net_checksum(r, ihl));
	r[ihl] = 0;			/* echo reply */
	put16(r + ihl + 2, 0);
	put16(r + ihl + 2, net_checksum(r + ihl, total - ihl));
	return ETH_HEADER + total;
}

int net_reply(const uint8_t *in, int len, uint8_t *out, int max)
{
	if (len < ETH_HEADER || !for_me(in))
		return 0;
	switch (get16(in + 12)) {
	case ETH_ARP:
		return arp_reply(in, len, out, max);
	case ETH_IPV4:
		return ping_reply(in, len, out, max);
	}
	return 0;
}

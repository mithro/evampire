/* The firmware's ARP and ping responder, without any hardware access, so
 * that its tests run on the host (../net_cases.txt). The Rust firmware's
 * lib.rs does the same, rule for rule.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#ifndef NET_H
#define NET_H

#include <stdint.h>

/* The chip's addresses. */
extern const uint8_t net_mac[6];
extern const uint8_t net_ip[4];

/* The Internet checksum (RFC 1071) of n bytes. */
uint16_t net_checksum(const uint8_t *p, int n);

/* The reply to the frame in (len bytes, without its checksum) in out (at
 * most max bytes): its length, or 0 for none. It answers an ARP request for
 * net_ip and an ICMP echo request to net_ip, each sent to net_mac or to
 * the broadcast address, with well-formed headers and good checksums. An
 * echo request must be a whole datagram without IP options, with code 0,
 * from neither the broadcast address nor a multicast one. */
int net_reply(const uint8_t *in, int len, uint8_t *out, int max);

#endif

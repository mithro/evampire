/* net.c on the host, against every case of ../net_cases.txt (its path is
 * the argument): prints each case that fails and exits non-zero if any did.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#include <stdio.h>
#include <string.h>

#include "net.h"

#define MAX 2048

static int unhex(const char *s, unsigned char *out)
{
	int n = 0;
	unsigned v;

	if (strcmp(s, "-") == 0)
		return 0;
	while (s[0] && s[1] && sscanf(s, "%2x", &v) == 1) {
		out[n++] = v;
		s += 2;
	}
	return n;
}

int main(int argc, char **argv)
{
	static char name[64], frame_hex[2 * MAX + 1], reply_hex[2 * MAX + 1];
	static unsigned char frame[MAX], want[MAX], got[MAX];
	FILE *f = argc > 1 ? fopen(argv[1], "r") : NULL;
	int cases = 0, failed = 0;

	if (!f) {
		fprintf(stderr, "usage: net_cases NET_CASES.TXT\n");
		return 2;
	}
	while (fscanf(f, "%63s %4096s %4096s", name, frame_hex, reply_hex) == 3) {
		int len = unhex(frame_hex, frame);
		int want_len = unhex(reply_hex, want);
		int got_len = net_reply(frame, len, got, MAX);

		cases++;
		if (got_len != want_len || memcmp(got, want, want_len) != 0) {
			printf("FAIL %s: %d bytes, want %d\n", name, got_len, want_len);
			failed++;
		}
	}
	fclose(f);
	printf("%d cases, %d failed\n", cases, failed);
	return failed || !cases;
}

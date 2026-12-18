/* Runs the policy on the cases of ../policy_cases.txt, read from standard
 * input, and prints one line of results per case, in the file's format:
 * "forward speed action_a action_b restricted_a restricted_b". Built for
 * the host by tests/test_firmware.py.
 *
 * SPDX-License-Identifier: Apache-2.0
 */
#include <stdio.h>
#include <string.h>

#include "policy.h"

int main(void)
{
	char line[256];

	while (fgets(line, sizeof line, stdin)) {
		struct port_status in[2];
		struct policy_out out;
		int restricted[2];

		if (line[0] == '#' || line[0] == '\n')
			continue;
		if (sscanf(line, "%d %d %d %d %d %d %d %d",
			   &in[0].link, &in[0].speed, &in[0].full,
			   &in[1].link, &in[1].speed, &in[1].full,
			   &restricted[0], &restricted[1]) != 8)
			return 1;
		policy_step(restricted, in, &out);
		printf("%d %d %d %d %d %d\n", out.forward, out.speed,
		       out.action[0], out.action[1], restricted[0], restricted[1]);
	}
	return 0;
}

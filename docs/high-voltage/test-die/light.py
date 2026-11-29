"""The avalanche light as evidence on the deep-layer question.

method.rst, section "Breakdown sweep (P1)" and table tab-hvt-deep, state
the rule. A junction in avalanche emits light where it breaks down. Light
across the bottom of an N-well, as on the deep N-well reference, shows a
cap by a layer under the well. Light at the edge or at the corner
vertices of a capped design shows that its edge limits it.

The observation is the optional column `light` of a P1 record
(measure.py): "bottom", "edge" or "none seen".

observations()  {structure: {die: what was seen}} from the sweeps.
call()          (D, L or None, reason) for deeplayer.deep(). "bottom" on a
                capped design or on the plain reference selects D. "edge"
                on a capped design selects L; on the plain reference it
                says nothing, since a weak plain edge under D shows it
                too. Under A the light shows the surface limit only.
outstanding()   the line of the report when a deep-layer answer rests on
                the breakdown voltages and the capacitance, with no light
                that bears on it: it names the photograph still to take.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import deeplayer
import measure


RING = {"B": "NR3_2b", "An": "NAR3_2b"}   # the capped ring design of step 10


def outstanding(pw, answer, seen):
    """None, or what the report adds to deep-layer answer `answer` under
    surface P-well pw when seen, the result of call(), selects nothing."""
    if answer is None or pw not in RING or seen[0]:
        return None
    return (f"Provisional: {answer} rests on the breakdown voltages and the "
            f"capacitance, and no avalanche light bears on it ({seen[1]}). "
            f"The photograph of {RING[pw]} is outstanding: take it before "
            "the answer is acted on.")


def observations(sweeps):
    out = {}
    for w in sorted(sweeps, key=lambda w: w.sweep):
        if w.procedure == "P1" and w.light:
            out.setdefault(w.structure, {})[w.die] = w.light
    return out


def call(obs, pw):
    """(D, L or None, reason) from {structure: {die: observation}} under
    surface P-well pw."""
    if not obs:
        return None, "no photograph recorded"
    if pw not in deeplayer.DEEP:
        return None, ("under A the light shows where the surface limits a "
                      "well, not the deep layer")
    capped = {m for members, *_ in deeplayer.voters(pw).values()
              for m in members}
    plain = set(deeplayer.DEEP[pw][1])
    seen = {what: sorted(n for n, by in obs.items() if what in by.values()
                         and n in (capped | plain if what == "bottom"
                                   else capped))
            for what in measure.LIGHT[:2]}
    bottom, edge = seen["bottom"], seen["edge"]
    if bottom and edge:
        return None, ("the photographs disagree: light across the bottom on "
                      f"{', '.join(bottom)} and at the edge on "
                      f"{', '.join(edge)}")
    if bottom:
        return "D", ("light across the well bottom on "
                     f"{', '.join(bottom)}: a layer under the well caps it")
    if edge:
        return "L", (f"light at the edge or the vertices of {', '.join(edge)}"
                     ", a capped design: its edge limits it, not a cap")
    return None, ("no light across the bottom, and none at the edge of a "
                  "capped design: " + ", ".join(
                      f"{n} {'/'.join(sorted(set(by.values())))}"
                      for n, by in sorted(obs.items())))

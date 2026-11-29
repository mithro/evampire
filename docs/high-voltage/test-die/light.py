"""The avalanche light as evidence on the deep-layer question.

method.rst, section "Breakdown sweep (P1)" and table tab-hvt-deep, state
the rule. A junction in avalanche emits light where it breaks down. Light
across the bottom of an N-well, as on the deep N-well reference, shows a
cap by a layer under the well. Light at the edge or at the corner
vertices of a capped design shows that its edge limits it.

The observation is the optional column `light` of a P1 record
(measure.py): "bottom", "edge" or "none seen".

observations()  {structure: {die: what was seen}} from the sweeps. Every
                record is kept: a later one of the same die that differs
                stands beside the first.
call()          Seen(D, L or None, reason, clash) for deeplayer.deep().
                "bottom" on a capped design or on the plain reference
                selects D. "edge" on a capped design selects L; on the
                plain reference it says nothing, since a weak plain edge
                under D shows it too. Records of both kinds give no call
                and set clash: one of them contradicts either answer, so
                deep() leaves the layer undecided. Under A the light
                shows the surface limit only.
copies()        the copies of capped ring designs in the order they are
                photographed: the copy of step 10 first.
outstanding()   the line of the report when a deep-layer answer rests on
                the breakdown voltages and the capacitance, with no light
                that bears on it. It names the photograph still to take,
                or says that the photograph taken showed no light, or
                that no copy is left to photograph.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import collections

import deeplayer
import measure
import pred_data as pd


RING = {"B": "NR3_2b", "An": "NAR3_2b"}   # the capped ring design of step 10
Seen = collections.namedtuple("Seen", "call reason clash", defaults=(False,))


def copies(pw):
    """The copies of the capped ring designs under surface P-well pw that
    have no pad on ring 1: RING[pw], then the other copies of its design,
    then those of the other designs, by name."""
    found = []
    for orig, (members, *_) in deeplayer.voters(pw).items():
        q = pd.STRUCTS[orig]
        if q["rings"] and not q["sense"]:
            found += [(m != RING[pw], RING[pw] not in members, m)
                      for m in members if deeplayer.original(m) != m]
    return [m for *_, m in sorted(found)]


def outstanding(pw, answer, seen, obs=None, data=None):
    """None, or what the report adds to deep-layer answer `answer` under
    surface P-well pw when seen, the result of call(), selects nothing.
    obs is the result of observations(), and data (decide.Data) tells
    which copies are lost: swept, with breakdown on no die."""
    if answer is None or pw not in RING or seen[0]:
        return None
    text = (f"Provisional: {answer} rests on the breakdown voltages and the "
            f"capacitance, and no avalanche light bears on it ({seen[1]}).")
    lost = [n for n in copies(pw) if data is not None and n in data.s
            and not data.measured(n)]
    left = [n for n in copies(pw) if n not in lost]
    if lost:
        text += f" {', '.join(lost)}: lost on every die."
    if not left:
        return text + (" No copy of a capped ring design is left to "
                       "photograph, so the answer stays provisional.")
    if left[0] in (obs or {}):
        return text + (f" The photograph of {left[0]} showed no light, "
                       f"which does not confirm {answer}: the answer stays "
                       "provisional.")
    return text + (f" The photograph of {left[0]} is outstanding: take it "
                   "before the answer is acted on.")


def observations(sweeps):
    out = {}
    for w in sorted(sweeps, key=lambda w: w.sweep):
        if w.procedure == "P1" and w.light:
            by = out.setdefault(w.structure, {})
            same = by.get(w.die, w.light) == w.light
            by[w.die if same else f"{w.die}, sweep {w.sweep}"] = w.light
    return out


def call(obs, pw):
    """Seen(D, L or None, reason, clash) from {structure: {die:
    observation}} under surface P-well pw."""
    if not obs:
        return Seen(None, "no photograph recorded")
    if pw not in deeplayer.DEEP:
        return Seen(None, "under A the light shows where the surface limits "
                    "a well, not the deep layer")
    capped = {m for members, *_ in deeplayer.voters(pw).values()
              for m in members}
    plain = set(deeplayer.DEEP[pw][1])
    seen = {what: sorted(n for n, by in obs.items() if what in by.values()
                         and n in (capped | plain if what == "bottom"
                                   else capped))
            for what in measure.LIGHT[:2]}
    bottom, edge = seen["bottom"], seen["edge"]
    if bottom and edge:
        on = {what: ", ".join(
            n + " (" + ", ".join(d for d, x in sorted(obs[n].items())
                                 if x == what) + ")"
            for n in names) for what, names in seen.items()}
        return Seen(None, "the photographs disagree: light across the bottom "
                    f"on {on['bottom']} and at the edge on {on['edge']}",
                    True)
    if bottom:
        return Seen("D", "light across the well bottom on "
                    f"{', '.join(bottom)}: a layer under the well caps it")
    if edge:
        return Seen("L", "light at the edge or the vertices of "
                    f"{', '.join(edge)}, a capped design: its edge limits "
                    "it, not a cap")
    return Seen(None, "no light across the bottom, and none at the edge of "
                "a capped design: " + ", ".join(
                    f"{n} {'/'.join(sorted(set(by.values())))}"
                    for n, by in sorted(obs.items())))

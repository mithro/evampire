"""The deep-layer question (L or D) of the process decision.

method.rst, table tab-hvt-deep, states the rule. A deep P layer under the
N-wells caps every N-well at the breakdown of its flat bottom, so a
structure whose edge would hold more shows the cap: its ratio to the
reference is 1 under D and above 1 under L. Only such structures count:

voters()   plates and rings on an N-well with cut corners whose predicted
           ratio to the reference is 1 within CAPPED under D and at least
           1 + pred_data.RATIO under L. Square corners and the series that
           move the P+ ring or a drawn P-well towards the well are left
           out: their D prediction is below the cap for reasons that have
           nothing to do with the deep layer. A structure, its copies and,
           where NAT changes no prediction, its twin under NAT are one
           design.
pattern()  whether the designs that hold most under L exceed those that
           hold least, as L predicts, or all stop at one voltage, as a cap
           makes them. An excess over the D prediction alone cannot tell L
           from D with a plain well whose edge is weaker than predicted.
breakdown()  what the breakdown voltages point to, never an answer. The
           clearest L has L_SHARE of the measured designs above their D
           prediction by more than pred_data.RATIO and the pattern of L.
           The clearest D has N_MIN designs, a ring design among them, at
           the voltage of the predicted cap, and either at most D_SHARE
           above with the plate ratio of the first row at 1, or all at one
           voltage. Anything less that leans one way points there too,
           and the reason says what falls short. Two cases show nothing:
           every measured ratio lies within pred_data.RATIO of its L
           prediction and of its D prediction or of 1; or the designs are
           flat, against L, while more than D_SHARE of them exceed and
           stand clearly above the predicted cap.
deep()     joins the three kinds of evidence: the breakdown voltages, the
           capacitance call of cv.py and the avalanche light of light.py.
           Under An and B an answer needs two kinds that agree and none
           that contradicts. Photographs that disagree with each other
           contradict either answer, so the layer is then undecided. One
           kind alone is reported as what it points to, with what is
           missing. L with terminations that add nothing
           and D near the predicted cap have the same breakdown voltages.
           Under A the capacitance is the only kind, and its call stands.

decide.py and analyse.py call this module. Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import collections
import math
import statistics

import p1rules
import pred_data as pd

CAPPED = 0.05          # D prediction within this of the reference: capped
L_SHARE = 2 / 3        # of the measured designs must exceed for L
D_SHARE = 0.1          # at most this share may exceed for D
L_MIN = 2              # designs that must exceed before L is considered
N_MIN = 6              # designs needed for D from the breakdown alone
GROUP_MIN = 2          # designs in each third of the pattern test
# The first row of tab-hvt-deep: the plate of 6 um over the plain well.
DEEP = {"B": (("NM1_6", "NM1_6b", "NM1_6c"), p1rules.G1),
        "An": (("NAM1_6", "NAM1_6b"), p1rules.G3)}
_TWIN_KEYS = ("kind", "half", "corner", "term", "rings", "plates", "gate",
              "sense", "lead_w", "pwell_gap", "dualgate")


def original(name):
    """The structure a copy (suffix b, c or d) repeats, or the name."""
    return name[:-1] if name[-1] in "bcd" and name[:-1] in pd.STRUCTS \
        else name


def capped(name, pw):
    """(reference, ratio under D, ratio under L) if D caps the structure
    under surface P-well pw, or None."""
    q = pd.STRUCTS[name]
    if q["kind"] != "nw" or q["corner"] == 0 \
            or not (q["plates"] or q["rings"]):
        return None
    ref, rd, td = pd.ratio_value(name, pw + "D")
    _, rl, tl = pd.ratio_value(name, pw + "L")
    if not (td and tl and rd and rl) or abs(rd - 1) > CAPPED \
            or rl < 1 + pd.RATIO:
        return None
    return ref, rd, rl


def twin(name, pw, found):
    """The design already in `found` that `name` repeats under NAT with
    the same predictions (within p1rules.SAME_PRED) and the same
    reference, or None. Under B, NAT changes nothing, so NAM1_6 and NM1_6
    are one design; under An their references differ and they are two."""
    p = pd.STRUCTS[name]
    if p["nat_gap"] is None:
        return None
    for other, (_, refs, rd, rl) in found.items():
        q = pd.STRUCTS[other]
        if q["nat_gap"] is None and all(p[k] == q[k] for k in _TWIN_KEYS):
            ref, rd2, rl2 = capped(name, pw)
            if pd.REF_MEMBERS.get(ref, (ref,)) == refs \
                    and abs(rd2 / rd - 1) <= p1rules.SAME_PRED \
                    and abs(rl2 / rl - 1) <= p1rules.SAME_PRED:
                return other
    return None


def voters(pw):
    """{design: (members, references, ratio under D, ratio under L)} of
    the designs that the D assumption caps under surface P-well pw."""
    out = {}
    names = sorted(pd.STRUCTS, key=lambda n: pd.STRUCTS[original(n)]
                   ["nat_gap"] is not None)      # plain originals first
    for name in names:
        orig = original(name)
        got = capped(orig, pw)
        if got is None:
            continue
        ref, rd, rl = got
        key = orig if orig in out else twin(orig, pw, out) or orig
        refs = pd.REF_MEMBERS.get(ref, (ref,))
        members = out.get(key, ((), refs, rd, rl))[0] + (name,)
        out[key] = (members,) + out.get(key, (None, refs, rd, rl))[1:]
    return out


class Row(collections.namedtuple("Row", "r rl bound ring high")):
    """One measured design: its ratio to the reference, the ratio under L,
    whether the ratio is a lower bound, whether the design has rings, and
    whether it exceeds its D prediction by more than pd.RATIO."""


def spread(vals):
    """The 90th over the 10th percentile of vals. One design in ten at
    each end is left out, so a single noisy design does not hide a cap."""
    xs = sorted(vals)
    return xs[math.ceil(0.9 * len(xs)) - 1] / xs[int(0.1 * len(xs))]


def pattern(rows):
    """(kind, measured, predicted): the third of the measured designs that
    L predicts highest over the third it predicts lowest, as medians of
    their ratios to the reference. kind is

    "L"        the quotient exceeds 1 + RATIO. Designs of the highest third
               without breakdown make it a lower bound, which stands;
    "one"      it lies within half of RATIO of 1 and spread() of the
               designs is at most 1 + RATIO: they stop at one voltage;
    "flat"     it lies below 1 + RATIO / 2 without that: the designs L
               predicts highest are no higher than the others;
    "between"  it lies from 1 + RATIO / 2 to 1 + RATIO;
    None       it cannot be tested: a third has fewer than GROUP_MIN
               designs, L predicts 1 + RATIO or less, designs of the
               lowest third did not break down (the quotient is then an
               upper bound), or the quotient is not above 1 + RATIO while
               designs of the highest third did not break down."""
    rows = sorted(rows, key=lambda r: r.rl)
    k = len(rows) // 3
    if k < GROUP_MIN:
        return None, None, None
    low, high = rows[:k], rows[-k:]
    pred = statistics.median(r.rl for r in high) \
        / statistics.median(r.rl for r in low)
    meas = statistics.median(r.r for r in high) \
        / statistics.median(r.r for r in low)
    if pred <= 1 + pd.RATIO or any(r.bound for r in low):
        return None, meas, pred
    if meas > 1 + pd.RATIO:
        return "L", meas, pred
    if any(r.bound for r in high):
        return None, meas, pred
    if meas >= 1 + pd.RATIO / 2:
        return "between", meas, pred
    if meas > 1 - pd.RATIO / 2 and spread(r.r for r in rows) <= 1 + pd.RATIO:
        return "one", meas, pred
    return "flat", meas, pred


def first_row(data, pw, ev):
    """(ratio or None, whether it selects D, why it does not, a clause for
    a reason that is undecided) of the plate of the first row."""
    num, den = DEEP[pw]
    m, n, mb = data.ratio(num, den, pw)
    pl = pd.ratio_value(num[0], pw + "L")[1]
    ev.append(f"Deep layer: mean of {', '.join(num)} over the mean of "
              f"{', '.join(den)}: measured "
              + ("–" if m is None else
                 f"{'> ' if mb else ''}{m:.2f} on {n} dies")
              + f"; predicted {pl:.2f} under {pw}L and 1 under {pw}D")
    ok_l = ok_d = None
    if m is not None and mb:    # a bound rules out only what lies below it
        ok_l, ok_d = m <= pl * (1 + pd.RATIO), m <= 1 + pd.RATIO
    elif m is not None:
        ok_l, ok_d = pd.ratio_agrees(m, pl), pd.ratio_agrees(m, 1.0)
    why = ("no die has both " + num[0] + " and its reference measured"
           if m is None else
           f"the plate ratio is only a lower bound, > {m:.2f}" if mb
           else "the plate ratio agrees with both L and D"
           if ok_l and ok_d else
           f"the plate ratio, {m:.2f}, does not agree with D")
    first = ""
    if m is not None and not mb and bool(ok_l) == bool(ok_d):
        first = (f"; the first-row ratio, {m:.2f}, lies between the two "
                 f"predictions, 1 and {pl:.2f}" if 1 < m < pl else
                 f"; the first-row ratio, {m:.2f}, agrees with neither "
                 f"prediction, 1 or {pl:.2f}")
    return m, bool(ok_d) and not ok_l and not mb, why, first


def breakdown(data, pw, ev):
    """(clear, reason, lean) from the breakdown rows of tab-hvt-deep:
    clear is L or D when the designs show the clearest pattern of it, and
    lean is L or D when they show less and still lean one way. Both are
    None only when the designs show nothing either way. deep() treats the
    two alike: neither decides without a second kind of evidence."""
    m, plate_d, plate_why, first = first_row(data, pw, ev)
    high, rows, volts, caps, both, over = [], [], [], [], [], 0
    for orig, (members, refs, rd, rl) in sorted(voters(pw).items()):
        r, _, bound = data.ratio(members, refs, pw)  # a bound counts too
        if r is None:
            continue
        up = r > rd * (1 + pd.RATIO)
        rows.append(Row(r, rl, bound, bool(pd.STRUCTS[orig]["rings"]), up))
        caps.append(pd.nominal(orig, pw + "D"))
        v = data.value(members)
        if v is not None:
            volts.append(v)
        if not bound and pd.ratio_agrees(r, rl) and (
                pd.ratio_agrees(r, rd) or pd.ratio_agrees(r, 1.0)):
            both.append(f"{orig} at {r:.2f}, with {rl:.2f} predicted under "
                        f"L and {rd:.2f} under D")
        if up:
            high.append(f"{orig} ({r:.2f} against {rd:.2f})")
            over += v is not None and v > caps[-1] \
                and not p1rules.same(v, caps[-1])
    count = (f"{len(high)} of {len(rows)} measured capped designs exceed "
             f"their D prediction by more than {100 * pd.RATIO:.0f} %")
    kind, meas, pred = pattern(rows)
    ev.append(f"Plates and rings that D caps, a structure with its copies "
              f"and its twin under NAT counted once: {count}"
              + (": " + ", ".join(high) if high else ""))
    if meas is not None:
        ev.append("The third of them that L predicts highest over the third "
                  f"it predicts lowest: measured {meas:.2f}; {pred:.2f} "
                  "under L, 1 under a cap" + ("" if kind else
                                              ": not a test"))
    v = statistics.median(volts) if volts else None
    capv = statistics.median(caps) if caps else None
    if v is not None:
        ev.append(f"The capped designs that broke down stand at {v:.1f} V "
                  f"(median); the cap predicted under {pw}D is {capv:.1f} V")
    p1rules.beside(data, pw, ev)
    if not rows:
        return None, "no capped plate or ring structure was measured", None
    if len(both) == len(rows):      # no measured design tells L from D
        who = "every" if len(rows) > 1 else "the one"
        return None, (f"{who} measured capped design lies within "
                      f"{100 * pd.RATIO:.0f} % of its L prediction, and of "
                      "its D prediction or of 1, the ratio of a plate or "
                      "ring that adds nothing: " + "; ".join(both[:3])
                      + ("; and others" if len(both) > 3 else "")), None
    share = len(high) / len(rows)
    rings = [r for r in rows if r.ring]
    up = sum(1 for r in rings if r.high)
    ring_l = len(rings) >= GROUP_MIN and up >= L_SHARE * len(rings)
    ring_txt = (f"; {up} of {len(rings)} ring designs stand above the plain "
                "well") if ring_l else ""
    quot = ("" if meas is None else
            f"the designs that L predicts highest stand at {meas:.2f} times "
            "the lowest")
    out = ("; outliers: " + ", ".join(high)) if high else ""
    mid = count if share >= L_SHARE else (
        f"{count}: more than a tenth, which D allows, and fewer than the "
        "two thirds that L needs")
    if share >= L_SHARE and len(high) < L_MIN:
        return None, (f"only {high[0]} lies above its D prediction, and L "
                      f"needs {L_MIN} independent designs"), "L"
    if share <= D_SHARE:
        if kind == "L":
            return None, (f"{count}, but {quot}, as L predicts ({pred:.2f})"
                          + out + first), None
        at_cap = v is not None and p1rules.same(v, capv)
        if plate_d and len(rows) >= N_MIN and rings and at_cap:
            return "D", (f"the plate ratio is 1: the plate adds nothing; "
                         f"{count}" + out), None
        if plate_d:
            plate_why = "the plate ratio is 1, but " + (
                f"only {len(rows)} capped design"
                + ("s were" if len(rows) > 1 else " was")
                + f" measured, and D needs {N_MIN}" if len(rows) < N_MIN else
                "no ring design is among those measured, and D needs one"
                if not rings else "no capped design broke down" if v is None
                else f"the designs stand at {v:.1f} V, not at the predicted "
                f"cap of {capv:.1f} V")
        return None, f"{plate_why}; {count}" + out, "D"
    if kind == "one":
        text = (f"{count}, but plates and rings all stop at one voltage, "
                f"about {v:.1f} V, above the plain well")
        if not p1rules.same(v, capv):
            return None, (f"{text}: a common limit at {v:.1f} V, not at the "
                          f"predicted cap of {capv:.1f} V"), "D"
        if not rings:
            return None, (f"{text}, the {capv:.1f} V of the predicted cap, "
                          "but no ring design is among them, and D needs "
                          "one"), "D"
        return "D", (f"{text}: the deep layer caps them, at the "
                     f"{capv:.1f} V predicted, and the edge of the plain "
                     "well is weaker than its prediction"), None
    if kind == "L":
        why = f"{quot}, as L predicts ({pred:.2f})"
        if share >= L_SHARE:
            return "L", f"{count}, and {why}" + first, None
        return None, f"{mid}, but {why}" + first, "L"
    if kind == "flat":
        text = f"{mid}; {quot}, not above them as L predicts ({pred:.2f})"
        if over > D_SHARE * len(rows):
            return None, (f"{text}, yet {over} of the designs that exceed "
                          f"stand above the predicted cap of {capv:.1f} V by "
                          f"more than {100 * p1rules.SAME[0]:.0f} % or "
                          f"{p1rules.SAME[1]:g} V, more than the tenth that a "
                          "cap allows: against the pattern of L and against "
                          "the predicted cap" + first), None
        return None, (f"{text}, without all stopping at one voltage"
                      + first), "D"
    lean = "L" if share >= L_SHARE or ring_l else None
    if kind == "between":
        return None, (f"{mid}, but {quot}, neither the 1 of a cap nor the "
                      f"{pred:.2f} of L" + ring_txt + first), lean
    if share >= L_SHARE:
        return None, (f"{count}, but too few designs of different kinds "
                      "broke down within their sweep to tell the pattern of "
                      "L from a cap above a weak plain well"), "L"
    return None, mid + ring_txt + first, lean


def deep(data, pw, ev, cap=(None, "no capacitance result"),
         light=(None, "no photograph recorded")):
    """(L, D or None, reason) from tab-hvt-deep: the breakdown voltages
    where some N-well edge is clear of P-well, the capacitance call of
    cv.py (cap = (call, reason)) and the avalanche light of light.py
    (light = (call, reason)). Under An and B, L or D needs two of the
    three that agree and none that contradicts. Under A the capacitance
    is the only kind, and its call stands alone."""
    if pw is None:
        return None, "the P-well question is undecided"
    bd, why, lean = (None, "under A every N-well breaks down at its "
                     "surface", None) if pw == "A" \
        else breakdown(data, pw, ev)
    ev.append(f"Deep layer from the capacitance (P2): {cap[0] or 'none'}: "
              f"{cap[1]}")
    ev.append(f"Deep layer from the avalanche light: {light[0] or 'none'}: "
              f"{light[1]}")
    seen = [(x[0], what, x[1]) for what, x in
            (("the capacitance", cap), ("the avalanche light", light)) if x[0]]
    said = " and ".join(f"{what} selects {c}" for c, what, _ in seen)
    by = " and ".join(what for _, what, _ in seen)
    because = "; ".join(r for _, _, r in seen)
    if pw == "A":
        if cap[0]:
            return cap[0], (f"{why}, so the answer rests on one kind of "
                            f"evidence: the capacitance selects {cap[0]}: "
                            f"{cap[1]}")
        return None, f"{why}; capacitance: {cap[1]}" + (
            f"; {said}, which does not decide alone" if seen else "")
    point = bd or lean
    to = f"the breakdown voltages point to {point} ({why})"
    if getattr(light, "clash", False):  # each answer has a record against it
        return None, (f"{light[1]}: one of them contradicts either answer, "
                      "and no observation that contradicts is set aside"
                      + (f"; {to}" if point else "") + (
                          f"; the capacitance selects {cap[0]} ({cap[1]})"
                          if cap[0] else ""))
    if len({c for c, _, _ in seen}) == 2:
        return None, (f"the capacitance selects {cap[0]} ({cap[1]}), while "
                      f"the avalanche light selects {light[0]} ({light[1]})"
                      + (f"; {to}" if point else ""))
    conf = seen[0][0] if seen else None
    if point and conf and point != conf:
        return None, f"{to}, while {said}: {because}"
    if point and conf:
        return conf, (f"{to}, and {by} confirm"
                      f"{'s' if len(seen) == 1 else ''} it: {because}")
    if point:
        return None, (f"{to}, and neither the capacitance ({cap[1]}) nor "
                      f"the avalanche light ({light[1]}) confirms it")
    nothing = f"the breakdown voltages show nothing either way ({why})"
    if len(seen) == 2:
        return conf, (f"the capacitance and the avalanche light select "
                      f"{conf} ({because}); {nothing}")
    if seen:
        return None, (f"{said} ({because}), which does not decide alone: "
                      f"{nothing}")
    return None, (f"{why}; capacitance: {cap[1]}; avalanche light: "
                  f"{light[1]}")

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
breakdown()  L needs L_SHARE of the measured designs above their D
           prediction by more than pred_data.RATIO and the pattern of L;
           D needs at most D_SHARE above, and the plate ratio of the first
           row at 1 or, failing that, D_MIN designs and a capacitance call
           of D. D also follows when the designs exceed but stop at one
           voltage.
deep()     joins the capacitance call of cv.py: a contradiction between
           the two is undecided, and a pointer is confirmed or
           contradicted by the capacitance.

decide.py and analyse.py call this module. Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import statistics

import p1rules
import pred_data as pd

CAPPED = 0.05          # D prediction within this of the reference: capped
L_SHARE = 2 / 3        # of the measured designs must exceed for L
D_SHARE = 0.1          # at most this share may exceed for D
L_MIN = 2              # designs that must exceed before L is considered
D_MIN = 10             # designs needed for D when the first row disagrees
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


def pattern(rows):
    """(kind, measured, predicted): the third of the measured designs that
    L predicts highest over the third it predicts lowest, as medians of
    their ratios to the reference. kind is "L" when the measured quotient
    exceeds 1 + RATIO, "one" when it lies within half of RATIO of 1 and
    every design lies within RATIO of every other, "between" otherwise,
    and None when it cannot be tested: each third has fewer than GROUP_MIN
    designs, L predicts a quotient of 1 + RATIO or less, or the quotient
    is not above 1 + RATIO while designs of the highest third did not
    break down by the end of their sweep, which makes it a lower bound.
    rows: (measured ratio, ratio under L, whether a lower bound)."""
    rows = sorted(rows, key=lambda r: r[1])
    k = len(rows) // 3
    if k < GROUP_MIN:
        return None, None, None
    low, high = rows[:k], rows[-k:]
    pred = statistics.median(r[1] for r in high) \
        / statistics.median(r[1] for r in low)
    meas = statistics.median(r[0] for r in high) \
        / statistics.median(r[0] for r in low)
    if pred <= 1 + pd.RATIO:
        return None, meas, pred
    spread = max(r[0] for r in rows) / min(r[0] for r in rows)
    if meas > 1 + pd.RATIO:
        return "L", meas, pred
    if any(r[2] for r in high):
        return None, meas, pred
    if abs(meas - 1) < pd.RATIO / 2 and spread <= 1 + pd.RATIO:
        return "one", meas, pred
    return "between", meas, pred


def breakdown(data, pw, ev, cap=None):
    """(L, D or None, reason, pointer): the answer of the breakdown rows of
    tab-hvt-deep, and the answer the structures point to when they do not
    decide. cap is the capacitance call, which D needs when the plate of
    the first row disagrees."""
    num, den = DEEP[pw]
    m, n, mb = data.ratio(num, den, pw)
    pl = pd.ratio_value(num[0], pw + "L")[1]
    ev.append(f"Deep layer: mean of {', '.join(num)} over the mean of "
              f"{', '.join(den)}: measured "
              + ("–" if m is None else
                 f"{'> ' if mb else ''}{m:.2f} on {n} dies")
              + f"; predicted {pl:.2f} under {pw}L and 1 under {pw}D")
    high, rows, volts = [], [], []
    for orig, (members, refs, rd, rl) in sorted(voters(pw).items()):
        r, _, bound = data.ratio(members, refs, pw)  # a bound counts too
        if r is None:
            continue
        rows.append((r, rl, bound))
        v = data.value(members)
        if v is not None:
            volts.append(v)
        if r > rd * (1 + pd.RATIO):
            high.append(f"{orig} ({r:.2f} against {rd:.2f})")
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
    beside(data, pw, ev)
    ok_l = ok_d = None
    if m is not None and mb:    # a bound rules out only what lies below it
        ok_l, ok_d = m <= pl * (1 + pd.RATIO), m <= 1 + pd.RATIO
    elif m is not None:
        ok_l, ok_d = pd.ratio_agrees(m, pl), pd.ratio_agrees(m, 1.0)
    plate_d = bool(ok_d) and not ok_l and not mb
    first = ""
    if m is not None and not mb and bool(ok_l) == bool(ok_d):
        first = (f"; the first-row ratio, {m:.2f}, lies between the two "
                 f"predictions, 1 and {pl:.2f}" if 1 < m < pl else
                 f"; the first-row ratio, {m:.2f}, agrees with neither "
                 f"prediction, 1 or {pl:.2f}")
    if not rows:
        return None, "no capped plate or ring structure was measured", None
    share = len(high) / len(rows)
    if share >= L_SHARE and len(high) < L_MIN:
        return None, (f"only {high[0]} lies above its D prediction, and L "
                      f"needs {L_MIN} independent designs"), "L"
    if share >= L_SHARE:
        if kind == "L":
            return "L", (f"{count}, and the designs that L predicts highest "
                         f"stand at {meas:.2f} times the lowest, as L "
                         f"predicts ({pred:.2f})" + first), None
        if kind == "one":
            v = statistics.median(volts)
            return "D", (f"{count}, but plates and rings all stop at one "
                         f"voltage, about {v:.1f} V, above the plain well: "
                         "the deep layer caps them, and the edge of the "
                         "plain well is weaker than its prediction"), None
        if kind == "between":
            return None, (f"{count}, but the designs that L predicts highest "
                          f"stand at {meas:.2f} times the lowest, neither "
                          f"the 1 of a cap nor the {pred:.2f} of L"
                          + first), None
        return None, (f"{count}, but too few designs of different kinds "
                      "broke down within their sweep to tell the pattern of "
                      "L from a cap above a weak plain well"), "L"
    if share <= D_SHARE:
        out = ("; outliers: " + ", ".join(high)) if high else ""
        if plate_d:
            return "D", (f"the plate ratio is 1: the plate adds nothing; "
                         f"{count}" + out), None
        if len(rows) >= D_MIN and cap == "D":
            return "D", (f"{count}, and the capacitance selects D; the "
                         "plate ratio of the first row, "
                         + ("not measured" if m is None else f"{m:.2f}")
                         + ", does not decide" + out), None
        why = ("no die has both " + num[0] + " and its reference measured"
               if m is None else
               f"the plate ratio is only a lower bound, > {m:.2f}" if mb
               else "the plate ratio agrees with both L and D"
               if ok_l and ok_d else
               f"the plate ratio, {m:.2f}, does not agree with D")
        return None, f"{why}; {count}" + out, None
    return None, (f"{count}: more than a tenth, which D allows, and fewer "
                  "than the two thirds that L needs" + first), None


def beside(data, pw, ev):
    """Evidence only: the N-wells above the agreement range of their D
    prediction in volts. Square corners and close rings are expected
    there, and do not decide."""
    above = []
    for name, s in sorted(data.s.items()):
        if name in pd.STRUCTS and pd.STRUCTS[name]["kind"] == "nw" \
                and s.median is not None:
            lo, hi, _ = pd.band(name, pw + "D")
            if lo is not None and s.median > pd.agreement(lo, hi)[1]:
                above.append(name)
    if above:
        ev.append("Beside the ratios, without deciding: above the agreement "
                  "range of their D prediction: " + ", ".join(above))


def deep(data, pw, ev, cap=(None, "no capacitance result")):
    """(L, D or None, reason) from tab-hvt-deep: the breakdown ratios where
    some N-well edge is clear of P-well, and the capacitance call of cv.py
    (cap = (call, reason)) in every case."""
    if pw is None:
        return None, "the P-well question is undecided"
    bd, why, lean = (None, "under A every N-well breaks down at its "
                     "surface", None) if pw == "A" \
        else breakdown(data, pw, ev, cap[0])
    ev.append(f"Deep layer from the capacitance (P2): {cap[0] or 'none'}: "
              f"{cap[1]}")
    if bd and cap[0] and bd != cap[0]:
        return None, (f"breakdown selects {bd} ({why}) and capacitance "
                      f"selects {cap[0]}")
    if bd:
        return bd, why + ("; the capacitance agrees" if cap[0] else "")
    if lean and cap[0] and lean != cap[0]:
        return None, (f"{why}, while the capacitance selects {cap[0]}: "
                      f"{cap[1]}")
    if lean and cap[0]:
        return cap[0], (f"the breakdown ratios point to {lean} without "
                        f"deciding ({why}), and the capacitance confirms "
                        f"it: {cap[1]}")
    if cap[0]:
        return cap[0], (f"the breakdown ratios do not decide ({why}); the "
                        f"capacitance selects {cap[0]}: {cap[1]}")
    return None, f"{why}; capacitance: {cap[1]}"

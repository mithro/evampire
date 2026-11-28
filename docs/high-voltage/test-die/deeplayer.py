"""The deep-layer question (L or D) of the process decision.

method.rst, table tab-hvt-deep, states the rule. A deep P layer under the
N-wells caps every N-well at the breakdown of its flat bottom, so a
structure whose edge would hold more shows the cap: its ratio to the
reference is 1 under D and above 1 under L. Only such structures vote:

voters()   plates and rings on an N-well with cut corners whose predicted
           ratio to the reference is 1 within CAPPED under D and at least
           1 + pred_data.RATIO under L. Square corners and the series that
           move the P+ ring or a drawn P-well towards the well are left
           out: their D prediction is below the cap for reasons that have
           nothing to do with the deep layer, so a value above it says
           nothing about the layer. A structure and its copies are one
           voter.
breakdown()  L needs VOTES independent voters above their D prediction by
           more than pred_data.RATIO; D needs the plate ratio of the first
           row at 1 and fewer than VOTES voters above.
deep()     joins the capacitance call of cv.py: a contradiction between
           the two is undecided, and one voter alone is a pointer that the
           capacitance may confirm or contradict.

decide.py and analyse.py call this module. Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import p1rules
import pred_data as pd

CAPPED = 0.05          # D prediction within this of the reference: capped
VOTES = 2              # independent voters needed before L is selected
# The first row of tab-hvt-deep: the plate of 6 um over the plain well.
DEEP = {"B": (("NM1_6", "NM1_6b", "NM1_6c"), p1rules.G1),
        "An": (("NAM1_6", "NAM1_6b"), p1rules.G3)}


def original(name):
    """The structure a copy (suffix b, c or d) repeats, or the name."""
    return name[:-1] if name[-1] in "bcd" and name[:-1] in pd.STRUCTS \
        else name


def voters(pw):
    """{original: (members, references, ratio under D, ratio under L)} of
    the structures that the D assumption caps under surface P-well pw."""
    out = {}
    for name, p in pd.STRUCTS.items():
        orig = original(name)
        q = pd.STRUCTS[orig]
        if q["kind"] != "nw" or q["corner"] == 0 \
                or not (q["plates"] or q["rings"]):
            continue
        ref, rd, td = pd.ratio_value(orig, pw + "D")
        _, rl, tl = pd.ratio_value(orig, pw + "L")
        if not (td and tl and rd and rl) or abs(rd - 1) > CAPPED \
                or rl < 1 + pd.RATIO:
            continue
        refs = pd.REF_MEMBERS.get(ref, (ref,))
        members = out.get(orig, ((), refs, rd, rl))[0] + (name,)
        out[orig] = (members, refs, rd, rl)
    return out


def breakdown(data, pw, ev):
    """(L, D or None, reason, pointer): the answer of the breakdown rows of
    tab-hvt-deep, and the answer that fewer than VOTES voters point to
    when they do not decide."""
    num, den = DEEP[pw]
    m, n, mb = data.ratio(num, den, pw)
    pl = pd.ratio_value(num[0], pw + "L")[1]
    ev.append(f"Deep layer: mean of {', '.join(num)} over the mean of "
              f"{', '.join(den)}: measured "
              + ("–" if m is None else
                 f"{'> ' if mb else ''}{m:.2f} on {n} dies")
              + f"; predicted {pl:.2f} under {pw}L and 1 under {pw}D")
    high, seen = [], 0
    for orig, (members, refs, rd, _) in sorted(voters(pw).items()):
        r = data.ratio(members, refs, pw)[0]     # a lower bound counts too
        if r is None:
            continue
        seen += 1
        if r > rd * (1 + pd.RATIO):
            high.append(f"{orig} ({r:.2f} against {rd:.2f})")
    ev.append(f"Plates and rings that D caps: {seen} measured, a structure "
              f"and its copies counted once; {len(high)} above the D "
              f"prediction by more than {100 * pd.RATIO:.0f} %"
              + (": " + ", ".join(high) if high else ""))
    beside(data, pw, ev)
    ok_l = ok_d = None
    if m is not None and mb:    # a bound rules out only what lies below it
        ok_l, ok_d = m <= pl * (1 + pd.RATIO), m <= 1 + pd.RATIO
    elif m is not None:
        ok_l, ok_d = pd.ratio_agrees(m, pl), pd.ratio_agrees(m, 1.0)
    plate_d = bool(ok_d) and not ok_l and not mb
    if len(high) >= VOTES:
        if plate_d:
            return None, (f"the plate ratio is 1, as under D, but "
                          f"{len(high)} capped structures hold more against "
                          "their reference than D allows"), None
        return "L", (f"{len(high)} independent plate and ring structures "
                     "hold more against their reference than D allows"), None
    if plate_d:
        return "D", ("the plate ratio is 1: the plate adds nothing"
                     + (f"; {high[0]} alone lies above its D prediction"
                        if high else "")), None
    if high:
        return None, (f"only {high[0]} lies above its D prediction, and L "
                      f"needs {VOTES} independent structures"), "L"
    if m is None:
        return None, (f"no die has both {num[0]} and its reference "
                      "measured, and no other capped structure lies above "
                      "its D prediction"), None
    if mb and ok_l and ok_d:
        return None, (f"the plate ratio is only a lower bound, > {m:.2f}, "
                      "which leaves both L and D open"), None
    if ok_l and ok_d:
        return None, "the plate ratio agrees with both L and D", None
    return None, ("the plate ratio agrees with neither L nor D, and no "
                  "capped structure lies above its D prediction"), None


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
                     "surface", None) if pw == "A" else breakdown(data, pw, ev)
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
    if cap[0]:
        return cap[0], f"{why}; capacitance: {cap[1]}"
    return None, f"{why}; capacitance: {cap[1]}"

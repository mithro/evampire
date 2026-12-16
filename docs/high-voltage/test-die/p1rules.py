"""Rules of the breakdown comparison (P1) that act on the measured values.

method.rst, "Comparison with predictions", states each rule; calc.py,
section 5, prints the numbers derived here, and analyse.py applies the
same functions through decide.py.

stand_ins()      the structures that replace a reference lost on every
                 die: only those whose prediction equals the reference's
                 within SAME_PRED under every simulated process.
ratio_verdict()  a measured ratio, or a lower bound on one, against the
                 predicted ratio.
die_factors()    the outlier check by die: the median over structures of
                 the die's value over the median of all dies.
beside()         evidence beside the deep-layer ratios (deeplayer.py): the
                 N-wells above the agreement range of their D prediction.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import math
import statistics

import pred_data as pd

# Stand-ins, tier by tier: the first tier with a measured member replaces
# the reference, which is the mean of its copies (pred_data.REF_MEMBERS).
# The copies of NT20 differ from it by up to 1.6 % in the simulation (NT20c
# under BD), so a stand-in within 2 % differs no more than a copy does. A
# copy is simulated with its original's section in a run of its own, and two
# runs of one corner section differ by up to 1.2 V: 2.9 % at worst, for
# DT20c under BD (predictions.rst gives the cause). A structure with no
# prediction under any process is dropped from its tier.
SAME_PRED = 0.02
# V: the last digit of a voltage in the report, see over_dies()
RESOLVED = 0.1
G1 = pd.REF_MEMBERS["NT20"]
NW0 = pd.REF_MEMBERS["NW0"]
G3 = pd.REF_MEMBERS["NA0p6"]   # group 4 of structures.rst, the NAT layer
DT20 = pd.REF_MEMBERS["DT20"]
LEAD_6V = ("NT20L", "NT20V", "NT20Vb")
STAND_INS = {
    G1: (LEAD_6V, ("NT10",), ("NT5", "NT5b")),
    NW0: (G1, LEAD_6V, ("NT10",), ("NT5", "NT5b")),
    G3: (("NA0p6T10",),),
    DT20: (("DT10",), ("DT5",), ("DT2p6",)),
}
# NW0 is the reference only under A, and its stand-ins equal it only there.
ONLY_UNDER = {NW0: "A"}

# Outlier check by die: a die whose median factor lies further than this
# from 1 is flagged. It is the tolerance of "the same" and of a ratio.
DIE_BAND = 0.15
DIE_MIN = 3            # dies needed before one can stand out


SAME = (0.15, 3.0)     # "the same": less than 15 % of the lower or 3 V


def same(a, b):
    """Two voltages are "the same" (method.rst): they differ by less than
    15 % of the lower or 3 V, whichever is larger."""
    if a is None or b is None:
        return False
    return abs(a - b) < max(SAME[0] * min(a, b), SAME[1])


def same_prediction(ref, cand, pw=None):
    """True when cand's prediction (the lower of edge and corner) is within
    SAME_PRED of ref's under every process, of P-well pw if given, in
    which both are resolved, and both are resolved in at least one."""
    seen = 0
    for p in pd.PRED["processes"]:
        gated, ppw = pd.parse(p)[:2]
        if gated or (pw and ppw != pw):
            continue
        a, b = pd.band_of([p], ref)[0], pd.band_of([p], cand)[0]
        if a and b:
            seen += 1
            if abs(b / a - 1) > SAME_PRED:
                return False
    return seen > 0


def tiers(key, pw=None):
    """The tiers of stand-ins for a reference, each filtered to members
    with the same prediction; () if the key has none or pw excludes it."""
    if key not in STAND_INS or (key in ONLY_UNDER and pw != ONLY_UNDER[key]):
        return ()
    ref = key[0]
    out = []
    for tier in STAND_INS[key]:
        ok = tuple(n for n in tier if same_prediction(ref, n, ONLY_UNDER.get(key)))
        if ok:
            out.append(ok)
    return tuple(out)


def stand_in(key, measured, pw=None):
    """(members to use, note or None). measured(name) is True when the
    structure broke down on at least one die. The key itself is used while
    any member is measured."""
    if any(measured(n) for n in key):
        return key, None
    ts = tiers(key, pw)
    for tier in ts:
        got = tuple(n for n in tier if measured(n))
        if got:
            note = (f"{', '.join(key)}: no breakdown on any die; "
                    f"{', '.join(got)} stand in, with the same prediction "
                    f"within {100 * SAME_PRED:g} % under every simulated "
                    "process")
            if "NT5" in got and "NT5" not in key:
                note += ("; NT5 is itself compared with group 1, so that "
                         "test is then empty")
            return got, note
    if key in STAND_INS and not (key in ONLY_UNDER
                                 and pw != ONLY_UNDER[key]):
        return key, (f"{', '.join(key)}: no breakdown on any die, and no "
                     "stand-in was measured")
    return key, None


def ratio_verdict(m, p, bound):
    """Verdict on a measured ratio m (a lower bound if bound) against the
    predicted ratio p, within pd.RATIO."""
    if not bound:
        return "agrees" if pd.ratio_agrees(m, p) else "disagrees"
    if m > p * (1 + pd.RATIO):
        return "disagrees: the lower bound is above the range"
    if m >= p * (1 - pd.RATIO):
        return "agrees: the lower bound is within the range"
    return "inconclusive: the lower bound is below the range"


def bound_median(vals):
    """(median, bound) of [(value, is a lower bound)]: the median is exact
    when every bound lies above the middle value, since raising those
    values leaves it where it is; otherwise it is a lower bound. Of an
    even number of values the median is the mean of the middle two, so
    the upper of the two counts as the middle value."""
    vals = list(vals)
    top = statistics.median_high(v for v, _ in vals)
    return (statistics.median(v for v, _ in vals),
            any(b and v <= top for v, b in vals))


def over_dies(pairs):
    """(median or None, low, mixed, high) over the dies of [(value or None,
    top)]: a die without a value counts at the voltage its sweep reached.
    Where such a die sets the median there is none, and the median lies
    between low and high: high is the median with those dies raised
    without limit, and None when that has no limit either. Two ends that
    agree within RESOLVED give the median. mixed is True when there is no
    median although some dies gave a value."""
    m, bound = bound_median([(top, True) if v is None else (v, False)
                             for v, top in pairs])
    high = statistics.median(math.inf if v is None else v for v, _ in pairs)
    if not bound or high - m < RESOLVED:
        return m, m, False, m
    return (None, m, any(v is not None for v, _ in pairs),
            None if high == math.inf else high)


def die_factors(first):
    """{die: (factor, structures)} from {(structure, die): breakdown}: for
    every structure that broke down on DIE_MIN dies or more, the die's
    value over the median of all dies, and the median of those per die."""
    by = {}
    for (st, die), b in first.items():
        if pd.STRUCTS[st]["kind"] != "open" and b.kind == "bv":
            by.setdefault(st, {})[die] = b.bv
    per = {}
    for st, vals in by.items():
        if len(vals) >= DIE_MIN:
            m = statistics.median(vals.values())
            for die, v in vals.items():
                per.setdefault(die, []).append(v / m)
    dies = {d for _, d in first}
    if len(dies) < DIE_MIN:
        return {}
    return {d: (statistics.median(fs), len(fs)) for d, fs in per.items()}


def outliers(factors):
    """The dies whose factor lies outside 1 +- DIE_BAND."""
    return sorted(d for d, (f, _) in factors.items()
                  if abs(f - 1) > DIE_BAND)


def copies():
    """[(original, copy, distance in um between their pads)] for every copy
    on the die (a name ending in b, c or d whose stem is on the die), the
    furthest first."""
    pads = {s["name"]: s["pad"] for s in pd.MAN["sites"]}
    out = []
    for n in pads:
        if n[-1] in "bcd" and n[:-1] in pads:
            (x0, y0), (x1, y1) = pads[n[:-1]], pads[n]
            out.append((n[:-1], n, ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5))
    return sorted(out, key=lambda c: -c[2])


def copy_ratios(first):
    """[(original, copy, distance, median over the dies of copy over
    original on the same die, dies, verdict)] for the pairs measured on at
    least one common die. A gradient along the die shows as ratios on one
    side of 1 that grow with the distance; spread scatters them both ways."""
    out = []
    for orig, cp, dist in copies():
        rs = [first[(cp, d)].bv / b.bv for (st, d), b in first.items()
              if st == orig and b.kind == "bv" and (cp, d) in first
              and first[(cp, d)].kind == "bv"]
        if rs:
            m = statistics.median(rs)
            out.append((orig, cp, dist, m, len(rs),
                        "agrees" if pd.ratio_agrees(m, 1.0) else "differs"))
    return out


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

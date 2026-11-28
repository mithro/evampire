"""Voltage limits of P2 and P5, taken from the breakdown sweeps of the die.

method.rst states both rules, and analyse.py reports each limit with the
structures it came from.

p2_bias_limit()  the bias of a large well: P2_FRACTION of the lowest
                 breakdown that P1 gave, on the same die, for the small
                 wells with its kind of edge, those with a P+ ring as
                 close as its own (6 um, or 11 um) included, and never
                 more than the bias source gives.
p5_limit()       the well voltage at which a P5 sweep ends if neither the
                 ring nor the substrate current has ended it: P5_FRACTION
                 of the lowest breakdown of the plain well and its copies
                 on the same die (under NAT, of the plain well under NAT).
                 It keeps P5 below avalanche, so that the sweep of P3
                 after it is the first breakdown of the structure.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import pred_data as pd

P2_FRACTION = 0.8
P2_BIAS_MAX = 60.0     # V: the bias source of method.rst
P2_PLAIN = (pd.REF_MEMBERS["NW0"] + pd.REF_MEMBERS["NT20"]
            + ("NT5", "NT5b"))
P2_LIMIT_BY = (
    (lambda p: p["kind"] == "dnw", pd.REF_MEMBERS["DT20"] + ("DT5",)),
    (lambda p: p["nat_gap"] is not None,
     pd.REF_MEMBERS["NA0p6"] + ("NA0p6T10",)),
    (lambda p: bool(p["dualgate"]), P2_PLAIN + ("NT20V", "NT20Vb")),
    (lambda p: True, P2_PLAIN))

P5_FRACTION = 0.9
P5_RING = 1e-6         # A: ring current that ends a P5 sweep
P5_SUB = 1e-7          # A: substrate current that ends a P5 sweep


def lowest(names, first):
    """(lowest breakdown in V, the structure that has it, the names not
    swept) over `names` on one die. first(structure) is its reduced first
    breakdown sweep there, or None. No breakdown counts at the voltage
    reached; a short is left out."""
    vals, missing = [], []
    for n in names:
        b = first(n)
        if b is None:
            missing.append(n)
        elif b.kind in ("bv", "none"):
            vals.append((b.bv if b.kind == "bv" else b.limit, n))
    v, by = min(vals) if vals else (None, None)
    return v, by, missing


def p2_references(name):
    return next(ns for test, ns in P2_LIMIT_BY if test(pd.STRUCTS[name]))


def p2_bias_limit(name, first):
    """(bias limit in V of large well `name` on one die, the structure
    that sets it, the reference structures not swept); the limit is None
    if none of them was swept."""
    v, by, missing = lowest(p2_references(name), first)
    return (None if v is None else min(P2_FRACTION * v, P2_BIAS_MAX),
            by, missing)


def p5_references(name):
    return pd.REF_MEMBERS["NA0p6" if pd.STRUCTS[name]["nat_gap"] is not None
                          else "NT20"]


def p5_limit(name, first):
    """(well voltage in V at which P5 on `name` ends on one die, the
    structure that sets it, the reference structures not swept)."""
    v, by, missing = lowest(p5_references(name), first)
    return (None if v is None else P5_FRACTION * v), by, missing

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
                 after it is the first breakdown of the structure. With
                 every copy shorted or unswept, the stand-ins of the plain
                 well (p1rules) set it; with none, there is no limit and
                 P5 is not run on that die.
planned()        every limit of a die, from the breakdown sweeps made so
                 far, whether or not its P2 or P5 sweep exists yet.
markdown()       the table of them, for the report and for --limits. A
                 limit is printed only once every reference well of it
                 is swept on the die or declared lost; until then the
                 table says which wells to sweep first.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import p1rules
import pred_data as pd
import tdkit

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
P5_RING = 1e-7         # A: ring current that ends a P5 sweep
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
    structure that sets it, the reference structures not swept). If no
    reference gives a value, the first tier of its stand-ins that does
    sets the limit."""
    refs = p5_references(name)
    v, by, missing = lowest(refs, first)
    for tier in () if v is not None else p1rules.tiers(refs):
        v, by, _ = lowest(tier, first)
        if v is not None:
            break
    return (None if v is None else P5_FRACTION * v), by, missing


def planned(first, dies):
    """[(die, structure, procedure, limit, set by, references not swept)]
    for P2 on every large well and P5 on every contacted ring, on each
    die, in the order of the floor plan. first is {(structure, die):
    reduced first breakdown sweep}."""
    out = []
    for die in dies:
        for site in pd.MAN["sites"]:
            n = site["name"]
            if tdkit.large(n):
                rule, proc = p2_bias_limit, "P2"
            elif pd.STRUCTS[n]["sense"]:
                rule, proc = p5_limit, "P5"
            else:
                continue
            out.append((die, n, proc)
                       + rule(n, lambda s, d=die: first.get((s, d))))
    return out


def markdown(rows, tops, lost=()):
    """The limits of planned() as a table; tops is {(die, structure,
    procedure): highest voltage of the sweep made}, and lost the (die,
    structure) pairs declared unusable. While a reference well is neither
    swept nor lost, the row gives no number: a limit from part of the
    references could lie above the breakdown of the rest."""
    out = ["", "## Voltage limits of P2 and P5", "",
           f"P2: {100 * P2_FRACTION:g} % of the lowest breakdown of the "
           "reference wells on the same die, at most "
           f"{P2_BIAS_MAX:g} V. P5: {100 * P5_FRACTION:g} % of the lowest "
           "breakdown of the plain well and its copies, or of their "
           "stand-ins. A well without breakdown counts at the voltage its "
           "sweep reached, and a shorted one is left out. Without a limit "
           "the sweep is not made on that die. \"Wait\" marks a limit "
           "whose reference wells are not all swept yet: sweep them, or "
           "declare one lost with --lost DIE.STRUCTURE.", "",
           "| Die | Structure | Procedure | Limit (V) | Set by | References "
           "not swept | Swept to (V) |", "|---|---|---|---|---|---|---|"]
    for die, st, proc, lim, by, miss in rows:
        top = tops.get((die, st, proc))
        due = [m for m in miss if (die, m) not in lost]
        out.append(f"| {die} | {st} | {proc} | "
                   + (f"wait: {', '.join(due)} not swept" if due
                      else "none: not to be swept" if lim is None
                      else f"{lim:.1f}")
                   + f" | {'–' if due else by or '–'} | "
                   + (", ".join(m + ("" if m in due else " (lost)")
                                for m in miss) or "–") + " | "
                   + ("not yet" if top is None else f"{top:.2f}") + " |")
    return out

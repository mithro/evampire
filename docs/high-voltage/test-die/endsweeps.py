"""Reduce the two sweeps that end the work on a structure.

method.rst states both. Each takes its structure further than the
procedure it follows, so it comes after every other sweep there.

final_p5()  the last sweep of P5 on a contacted ring, the record P5 with
            index 2: ring 1 at 0 V and the well swept to the current limit
            of P1, with no stop at 100 nA. It gives the punch-through
            voltage where that lies above the limit of the first sweep,
            and the breakdown voltage with the ring at 0 V: the well
            voltage at which the substrate current reaches 1 uA. Where
            the ring takes the current limit first, that breakdown is not
            reached.
oxide()     P6 on a gated diode: the well joined to the substrate and the
            plate swept upwards until its current reaches OX_LEVEL. The
            oxide thickness is the equivalent thickness of the plate's
            capacitance (physics.COX), so the field is the plate voltage
            over it. No simulation or published value gives that field.

reduce() and markdown() serve analyse.py. Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

from import_predictions import crossing
import measure
import p1rules
import physics as ph
import pred_data as pd
import rules

OX_LEVEL = 1e-7        # A: plate current that marks conduction of the oxide
OX_TOP = 150.0         # V: the end of the plate sweep
OX_STEP = 1.0          # V
EPS_OX = 3.9 * 8.854e-14    # F/cm, as in ../calc.py
PLATE = {"m1": "Metal1", "m2": "Metal2", "poly": "polysilicon"}


def thickness_um(st):
    """Equivalent oxide thickness under the plate of a gated diode."""
    layer = next(iter(pd.STRUCTS[st]["plates"]))
    return layer, EPS_OX / ph.COX[layer] * 1e4


def final_p5(sw):
    """(punch-through volts or None, breakdown volts with the ring at 0 V
    or None, highest well volts, what ended the sweep)."""
    v, ring = sw.col("v_well_v"), sw.amps("i_aux_a")
    sub = [abs(r["i_sub_a"]) if r["i_sub_a"] is not None
           else max(abs(r["i_well_a"]) - abs(r["i_aux_a"]), 0.0)
           for r in sw.rows]
    bv = crossing(v, sub, measure.BV_LEVEL)
    end = "avalanche" if bv is not None else (
        "ring current" if ring[-1] >= sub[-1] and ring[-1] >= measure.BV_LEVEL
        else "end of the sweep")
    return crossing(v, ring, measure.P5_LEVEL), bv, max(v), end


def oxide(sw):
    """(plate volts at OX_LEVEL or None, highest plate volts)."""
    v = sw.col("v_aux_v")
    return crossing(v, sw.amps("i_aux_a"), OX_LEVEL), max(v)


def reduce(sweeps, fam, dope):
    """{"P5final": [...], "P6": [...]}: one row per structure, medians
    over the dies. A die without a value counts at the voltage its sweep
    reached (p1rules.over_dies), and a median that such a die sets is
    None, with its lower bound beside it."""
    p5, p6 = {}, {}
    for w in sorted(sweeps, key=lambda w: w.sweep):
        if not w.room or w.direction != "up":
            continue
        if w.procedure == "P5" and w.sweep >= 2:
            p5.setdefault(w.structure, {})[w.die] = final_p5(w)
        elif w.procedure == "P6":
            p6.setdefault(w.structure, {}).setdefault(w.die, oxide(w))
    out = {"P5final": [], "P6": []}
    for st, by in sorted(p5.items()):
        got = list(by.values())
        pt, low, mixed, high = p1rules.over_dies([(g[0], g[2]) for g in got])
        bv, top, some, up = p1rules.over_dies([(g[1], g[2]) for g in got])
        ends = sorted(g[3] for g in got)
        row = {"name": st, "dies": len(got), "pt": pt, "low": low,
               "high": high, "mixed": mixed, "bv": bv, "top": top,
               "bv_high": up, "bv_mixed": some,
               "end": ends[len(ends) // 2],
               "verdict": "no family", "bv_verdict": "no family"}
        e = rules.p5_entry(st, fam) if fam else None
        if fam:
            row["range"] = rules.pt_range(st, fam, "P5", dope)
            row["verdict"] = rules.pt_verdict(st, fam, "P5", pt, low, dope,
                                              mixed, high)
            row["bv_verdict"] = "no prediction"
        if e and e.get("breakdown_v") is not None:
            row["bv_pred"] = e["breakdown_v"]
            row["bv_range"] = a, b = pd.agreement(e["breakdown_v"],
                                                  e["breakdown_v"])
            word = "above" if top > b else \
                "below" if up is not None and up < a else \
                "in range" if up is not None and top >= a and up <= b \
                else "inconclusive"
            row["bv_verdict"] = (
                f"{word}: {rules.between(top, up)}" if some else
                f"not reached: the sweep ended at {top:.1f} V on the "
                f"{row['end']}" if bv is None and top <= b else
                f"above: none by {top:.1f} V" if bv is None else
                "in range" if a <= bv <= b else
                ("above" if bv > b else "below") + " the range")
        out["P5final"].append(row)
    for st, by in sorted(p6.items()):
        got = list(by.values())
        layer, t = thickness_um(st)
        v, volts, _, _ = p1rules.over_dies(got)
        out["P6"].append({"name": st, "dies": len(got), "layer": PLATE[layer],
                          "t_um": t, "volts": volts, "bound": v is None,
                          "field": volts / t / 100})    # MV/cm
    return out


def markdown(o):
    out = []
    if o["P5final"]:
        out += ["### P5, final sweep to the current limit with the ring at "
                "0 V", "",
                "Breakdown: the well voltage at which the substrate current "
                "reaches 1 µA, against the value of p5.json in the "
                "agreement range of a breakdown voltage.", "",
                "| Structure | Dies | Punch-through at 1 nA (V) "
                "| Agreement range (V) | Verdict | Breakdown, ring at 0 V (V) "
                "| Predicted (V) | Agreement range (V) | Verdict |",
                "|---|---|---|---|---|---|---|---|---|"]
        for r in o["P5final"]:
            pt = f"{r['pt']:.1f}" if r["pt"] is not None else (
                f"none by {r['low']:.1f}" if not r["mixed"]
                else ends(r["low"], r["high"]))
            rng = r.get("bv_range")
            out.append(
                f"| {r['name']} | {r['dies']} | {pt} | "
                + (rules_rng(r.get("range"))) + f" | {r['verdict']} | "
                + (f"{r['bv']:.1f}" if r["bv"] is not None else
                   ends(r["top"], r["bv_high"]) if r["bv_mixed"] else "–")
                + " | "
                + (f"{r['bv_pred']:.1f}" if "bv_pred" in r else "–") + " | "
                + ("–" if rng is None else f"{rng[0]:.1f} to {rng[1]:.1f}")
                + f" | {r['bv_verdict']} |")
        out.append("")
    if o["P6"]:
        out += ["### P6, oxide under the plate of a gated diode", "",
                f"Plate voltage at {OX_LEVEL * 1e9:g} nA of plate current, "
                "with the well at 0 V, and the field across the equivalent "
                "oxide thickness of the plate. \"> \" marks a lower bound: "
                "a plate that did not conduct by the end of its sweep sets "
                "the median. No prediction.",
                "",
                "| Structure | Plate | Oxide (µm) | Dies | Plate voltage (V) "
                "| Field (MV/cm) |", "|---|---|---|---|---|---|"]
        for r in o["P6"]:
            b = "> " if r["bound"] else ""
            out.append(f"| {r['name']} | {r['layer']} | {r['t_um']:.2f} | "
                       f"{r['dies']} | {b}{r['volts']:.1f} | "
                       f"{b}{r['field']:.2f} |")
        out.append("")
    return out


def ends(low, high):
    return f"> {low:.1f}" if high is None else f"{low:.1f} to {high:.1f}"


def rules_rng(r):
    if r is None:
        return "no prediction"
    return f"{r[1]:.1f} to " + ("no upper end" if r[2] is None
                                else f"{r[2]:.1f}")

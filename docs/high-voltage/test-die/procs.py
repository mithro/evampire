"""Reduce procedures P2 to P5 and compare them with the simulation.

Each verdict comes from rules.py; a measured quantity with no simulated
counterpart is reported with "no prediction". analyse.py calls
procedures() for the results and markdown() for the report.

Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import statistics

import cv
import measure
import p1rules
import physics as ph
import pred_data as pd
import rules


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def v(x, bound=False):
    return "–" if x is None else ("> " if bound else "") + f"{x:.1f}"


def procedures(sweeps, first, fam, cap):
    """{"P2": cap, "P3": [...], "P4": [...], "P4a": [...], "P5": [...]}."""
    p3, p4, p4a, p5 = {}, {}, {}, {}
    for w in sorted(sweeps, key=lambda w: w.sweep):
        if not w.room:
            continue
        if w.procedure == "P3" and w.direction == "up":
            p3.setdefault(w.structure, {}).setdefault(w.die,
                                                       measure.ring_onset(w))
        elif w.procedure == "P5" and w.direction == "up" and w.sweep == 1:
            p5.setdefault(w.structure, {}).setdefault(w.die, measure.punch(w))
        elif w.procedure == "P4" and measure.gated_part(w) == 2:
            plate = round(statistics.median(w.col("v_aux_v")), 1)
            p4.setdefault((w.structure, plate), {})[w.die] = \
                measure.breakdown(w)
        elif w.procedure == "P4":
            well = round(statistics.median(w.col("v_well_v")), 2)
            p4a.setdefault((w.structure, well), {})[w.die] = \
                measure.gated_levels(w)
    out = {"P2": cap, "P3": [], "P4": [], "P4a": [], "P5": []}
    # P3 and P5 are read at the substrate doping P2 gives, relative to the
    # simulation; over the simulated range of dopings when it gives none.
    dope = cv.doping_factor(cap, pd.parse(fam)[2]) if fam else None
    cap["dope"] = dope
    for st, by in sorted(p3.items()):
        meas, low, mixed, high = p1rules.over_dies(
            [(x[0], x[2]) for x in by.values()])
        top = med([x[2] for x in by.values()])
        step, at = (med([x[k] for x in by.values()]) for k in (1, 3))
        row = {"name": st, "dies": len(by), "onset": meas, "top": top,
               "low": low, "high": high, "mixed": mixed, "step": step, "at": at, "verdict": "no family",
               "step_verdict": "–"}
        if fam:
            row["range"] = rules.pt_range(st, fam, "P3", dope)
            row["verdict"] = rules.pt_verdict(st, fam, "P3", meas, low, dope,
                                              mixed, high)
            srange = (None, "no point below 100 nA") if step is None \
                else rules.step_range(st, fam, at)
            if srange[0] is None:
                row["step_verdict"] = srange[1]
            else:
                row["step_range"] = srange
                row["step_verdict"] = ("agrees" if srange[0] <= step
                                       <= srange[1] else "disagrees")
        out["P3"].append(row)
    for st, by in sorted(p5.items()):
        meas, low, mixed, high = p1rules.over_dies(
            [x[:2] for x in by.values()])
        mech = sorted(x[2] for x in by.values())[len(by) // 2]
        row = {"name": st, "dies": len(by), "pt": meas, "low": low, "high": high,
               "mixed": mixed, "mech": mech, "verdict": "no family"}
        if fam:
            row["range"] = rules.pt_range(st, fam, "P5", dope)
            row["verdict"] = rules.pt_verdict(st, fam, "P5", meas, low, dope,
                                              mixed, high)
        out["P5"].append(row)
    for (st, plate), by in sorted(p4.items()):
        out["P4"].append(gated_row(st, plate, by, first, fam))
    for (st, well), by in sorted(p4a.items()):
        vfb = med([x[0] for x in by.values()])
        vt = med([x[1] for x in by.values()])
        out["P4a"].append({"name": st, "well": well, "dies": len(by),
                           "vfb": vfb, "vt": vt,
                           "estimate": threshold_estimate(st, fam, well)})
    out["P4doping"] = gated_doping(out["P4a"])
    out["P4notes"] = gated_notes(p4)
    return out


def gated_notes(p4):
    """The P4 breakdown sweeps that gave no breakdown voltage."""
    out = []
    for (st, plate), by in sorted(p4.items()):
        head = f"{st}, P4 with the plate at {plate:g} V"
        shorts = sorted(d for d, b in by.items() if b.kind == "short")
        held = sorted(d for d, b in by.items() if b.kind == "none")
        if shorts:
            out.append(f"{head}: short or leak on {', '.join(shorts)}; "
                       "left out.")
        if held:
            out.append(f"{head}: no breakdown below " + ", ".join(
                f"{by[d].limit:.1f} V on {d}" for d in held) + ".")
    return out


def gated_row(st, plate, by, first, fam):
    """P4, second part: the breakdown at one plate voltage. A sweep that
    ended without breakdown is a lower bound, as in P1."""
    vals = {d: (b.bv, False) if b.kind == "bv" else (b.limit, True)
            for d, b in by.items() if b.kind != "short"}
    bv, bound = p1rules.bound_median(vals.values()) if vals \
        else (None, False)
    row = {"name": st, "plate": plate, "dies": len(vals), "bv": bv,
           "bound": bound, "verdict": "no prediction",
           "ratio": "no prediction"}
    if bv is None:
        row["verdict"] = row["ratio"] = "short on every die"
        return row
    if abs(plate) > 0.05 or not fam:
        return row
    g = rules.gated_band(st, fam)
    if g is None:
        return row
    lo, hi, joined = g
    a, b = pd.agreement(lo, hi)
    row["range"] = (a, b)
    if bound and bv <= b:
        row["verdict"] = "inconclusive: a lower bound within or below " \
            "the range"
    else:
        row["verdict"] = "in range" if a <= bv <= b else (
            f"{'above' if bv > b else 'below'} the range")
    rs = [(x / first[(st, d)].bv, held) for d, (x, held) in vals.items()
          if (st, d) in first and first[(st, d)].kind == "bv"]
    pred = pd.band_of(["G" + fam], st)[0]
    if rs and pred and joined:
        (m, low), p = p1rules.bound_median(rs), pred / joined
        row["m_ratio"], row["p_ratio"], row["m_bound"] = m, p, low
        if (pred < pd.REGIME) != (joined < pd.REGIME):
            row["ratio"] = "across regimes: not a test"
        else:
            row["ratio"] = p1rules.ratio_verdict(m, p, low)
    return row


def surface_is_pwell(st, fam):
    pw = pd.parse(fam)[1] if fam else None
    return pw == "A" or (pw == "An" and pd.STRUCTS[st]["nat_gap"] is None)


def threshold_estimate(st, fam, well):
    """The estimate of the field threshold from the equation of method.rst
    with the nominal substrate doping: not a simulation."""
    if not fam or surface_is_pwell(st, fam):
        return None
    cox = ph.COX[next(iter(pd.STRUCTS[st]["plates"]))]
    return ph.field_threshold(rules.SUB_NOMINAL, cox, well,
                              ph.VFB_ILLUSTRATION)


def doping_from_thresholds(cox, v1, t1, v2, t2):
    """Doping that gives thresholds t1 and t2 at well voltages v1 and v2,
    by bisection on the logarithm; the flat-band voltage cancels."""
    def gap(n):
        return (ph.field_threshold(n, cox, v2, 0) - ph.field_threshold(
            n, cox, v1, 0)) - (t2 - t1)
    lo, hi = 1e13, 1e19
    if gap(lo) > 0 or gap(hi) < 0:
        return None
    for _ in range(80):
        mid = (lo * hi) ** 0.5
        lo, hi = (mid, hi) if gap(mid) < 0 else (lo, mid)
    return (lo * hi) ** 0.5


def gated_doping(rows):
    out = []
    by = {}
    for r in rows:
        if r["vt"] is not None:
            by.setdefault(r["name"], []).append((r["well"], r["vt"]))
    for st, pts in sorted(by.items()):
        if len(pts) >= 2:
            (v1, t1), (v2, t2) = sorted(pts)[0], sorted(pts)[-1]
            cox = ph.COX[next(iter(pd.STRUCTS[st]["plates"]))]
            n = doping_from_thresholds(cox, v1, t1, v2, t2)
            out.append((st, n, rules.doping_rule(n)))
    return out


def markdown(o, fam):
    f = fam or "no family"
    out = ["", "## Other procedures", "",
           f"Compared under {f} by the rules of method.rst. \"No "
           "prediction\" marks a quantity the simulation does not give.", ""]
    out += p2_md(o["P2"])
    d = o["P2"].get("dope")
    if o["P3"] or o["P5"]:
        out += ["Punch-through ranges of P3 and P5 at a substrate doping "
                + ("not measured: over the simulated range "
                   f"{rules.DOPE_RANGE[0]:.2f} to {rules.DOPE_RANGE[1]:.2f} "
                   "times the nominal" if d is None else
                   f"{d:.2f} times the nominal, from P2 against the "
                   "same reduction of the simulated curve")
                + f"; equivalent gap within {rules.GAP_TOL:g} µm.", ""]
    if o["P3"]:
        out += ["### P3, floating-ring potential", "",
                "| Structure | Dies | Onset at 1 V (V) | Agreement range (V) "
                "| Verdict | Top (V) | Step (V) | Step read at (V) "
                "| Step range (V) | Step verdict |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for r in o["P3"]:
            out.append(f"| {r['name']} | {r['dies']} | "
                       + over(r, "onset")
                       + f" | {rng(r.get('range'))} | {r['verdict']} | "
                       f"{v(r['top'])} | {v(r['step'])} | {v(r['at'])} | "
                       f"{pair(r.get('step_range'))} | {r['step_verdict']} |")
        out.append("")
    if o["P5"]:
        out += ["### P5, punch-through to a ring at 0 V", "",
                "| Structure | Dies | Punch-through at 1 nA (V) "
                "| Agreement range (V) | Verdict | Mechanism at the end |",
                "|---|---|---|---|---|---|"]
        for r in o["P5"]:
            out.append(f"| {r['name']} | {r['dies']} | {over(r, 'pt')} | "
                       f"{rng(r.get('range'))} | {r['verdict']} | "
                       f"{r['mech']} |")
        out.append("")
    out += p4_md(o)
    return out


def over(r, key):
    """A median over the dies, its lower bound, or "none by" a voltage."""
    if r[key] is not None:
        return v(r[key])
    if not r["mixed"]:
        return f"none by {v(r['low'])}"
    return v(r["low"], True) if r["high"] is None \
        else f"{v(r['low'])} to {v(r['high'])}"


def rng(r):
    if r is None:
        return "no prediction"
    return f"{r[1]:.1f} to " + ("no upper end" if r[2] is None
                                else f"{r[2]:.1f}")


def pair(r):
    return "–" if r is None else f"{r[0]:.1f} to {r[1]:.1f}"


def p2_md(c):
    out = ["### P2, capacitance against voltage", ""]
    if not c["pairs"] and not c.get("deep") and not c.get("six"):
        return out + ["- No P2 records reduced.", ""]
    out += ["| Set, largest first | Dies | Substrate doping (cm⁻³) "
            "| Against the simulation | Zero-bias area capacitance over the "
            "model | Worst residual of the fit | Ratio s | Bias (V) | Layer "
            "| Profile depth (µm) | Edge part at 0 V (fF/µm) |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in c["pairs"]:
        n = r["n_sub"]
        res = r.get("resid")
        layer = r["call"] or (f"withheld ({r['withheld']})"
                              if r.get("withheld") else "no call")
        out.append(
            f"| {', '.join(r['pair'])} | {r['dies']} | "
            + ("–" if n is None else rules.sci(n))
            + f" | {rules.doping_rule(n)} | "
            + ("–" if r["r0"] is None else f"{r['r0']:.3f}") + " | "
            + ("two sizes: none" if res is None else
               f"{100 * res:.1f} % (limit {100 * rules.CAP_RESID:g} %)")
            + " | " + ("–" if r["s"] is None else f"{r['s']:.3f}") + " | "
            + ("–" if r["v"] is None else f"{r['v']:g}") + " | "
            + layer + " | "
            + ("–" if r["depth"] is None else f"{r['depth'] * 1e4:.2f}")
            + " | " + ("–" if r["cp0"] is None else f"{r['cp0'] * 1e15:.3f}")
            + " (published model "
            + f"{ph.NW_CP * 1e9:.3f}; no prediction) |")
    out += ["", f"- Layer call: **{c['call'] or 'none'}**: {c['why']}."]
    dp = c.get("deep")
    if dp:
        out.append(f"- Deep N-well, CVD and CVD2 on {dp['dies']} dies: area "
                   f"{dp['ca'] * 1e4:.3f} and edge {dp['cp'] * 1e10:.3f} at "
                   f"the first bias, against {dp['model'][0] * 1e4:.3f} and "
                   f"{dp['model'][1] * 1e10:.3f} in the published model "
                   "(10⁻⁴ F/m² and 10⁻¹⁰ F/m); no prediction.")
    six = c.get("six")
    if six:
        r0, worst, n = six
        ok = abs(worst - 1) <= rules.CAP_RESID
        out.append(f"- CVNV over CVN2 on {n} dies: {r0:.3f} at the first "
                   f"bias, {worst:.3f} at the bias furthest from 1: "
                   + ("agrees with the models, which give the 6 V area the "
                      "same capacitance" if ok else
                      "differs from the models by more than "
                      f"{100 * rules.CAP_RESID:g} %") + ".")
    if c.get("open") is not None:
        out.append(f"- OPEN and OPENb differ by {c['open'] * 1e15:.1f} fF "
                   "at the first bias, median over the dies; their mean is "
                   "subtracted.")
    if c.get("nat") is not None:
        out.append(f"- CVNA and CVNAb over CVN2 at 0 V: {c['nat']:.3f}; what "
                   "NAT changes has no prediction.")
    out += [f"- {i}" for i in c["issues"]]
    return out + [""]


def p4_md(o):
    out = []
    if o["P4"]:
        out += ["### P4, gated diode: breakdown against plate voltage", "",
                "| Structure | Plate (V) | Breakdown, median (V) | Dies "
                "| Agreement range (V) | Verdict | Ratio to the plate "
                "joined: measured, predicted | Ratio verdict |",
                "|---|---|---|---|---|---|---|---|"]
        for r in o["P4"]:
            ratios = ("–" if "m_ratio" not in r else
                      ("> " if r["m_bound"] else "")
                      + f"{r['m_ratio']:.2f}, {r['p_ratio']:.2f}")
            out.append(f"| {r['name']} | {r['plate']:g} | "
                       f"{v(r['bv'], r['bound'])} | "
                       f"{r['dies']} | {pair(r.get('range'))} | "
                       f"{r['verdict']} | {ratios} | {r['ratio']} |")
        out.append("")
    if o["P4a"]:
        out += ["### P4, gated diode: current against plate voltage", "",
                "No simulation gives the flat-band voltage, the field "
                "threshold or the current step. The estimate is the "
                "threshold equation of method.rst with the nominal "
                "substrate doping and a flat-band voltage of −0.9 V, and "
                "carries no verdict.", "",
                "| Structure | Well (V) | Dies | Flat-band (V) "
                "| Field threshold (V) | Estimate, not a simulation (V) |",
                "|---|---|---|---|---|---|"]
        for r in o["P4a"]:
            out.append(f"| {r['name']} | {r['well']:g} | {r['dies']} | "
                       f"{v(r['vfb'])} | "
                       + (v(r["vt"]) if r["vt"] is not None
                          else "no fall in the range")
                       + " | " + (v(r["estimate"]) if r["estimate"] is not None
                                  else "P-well under the plate: none")
                       + " |")
        out.append("")
        for st, n, text in o["P4doping"]:
            out.append(f"- {st}: doping under the plate from the two "
                       "thresholds "
                       + ("–" if n is None else f"{rules.sci(n)} cm⁻³")
                       + f": {text}.")
        out.append("")
    return out


def p2(sweeps):
    c = cv.reduce(sweeps)
    c["nat"] = cv.nat_effect(sweeps)
    return c

"""Reduce the capacitance sweeps of procedure P2 (method.rst, hvt-p2).

For each die and each set of wells of one kind at several sizes (SETS):
the mean of OPEN and OPENb is subtracted at each bias, the area and edge
parts are a least-squares fit over the sizes, with a residual when there
are three, and the area part gives the doping against depth from the
slope of 1/C^2. Members of one size (a well and its copy) are averaged.
The substrate doping and the layer call follow the rules of rules.py; a
set whose residual exceeds rules.CAP_RESID gives no call. The deep N-wells
CVD and CVD2 are split the same way and reported against the published
deep N-well model, with no call. CVNV, in the 6 V area, is compared with
CVN2 bias by bias.

sim_ratio() is the simulated area capacitance over the published model,
under L or D, linear between the biases model_checks.json gives (0 V to
10 V, from the record capacitance.json) and nothing outside them.
reference_doping() is the doping the same reduction finds on that
curve, against which a measured doping is read.

analyse.py calls reduce(), synth.py sim_ratio(). Standard library only.

SPDX-License-Identifier: Apache-2.0
"""

import functools
import statistics

import physics as ph
import pred_data as pd
import rules

# sizes from the largest down; each size is a well and its copies
SETS = ((("CVN", "CVNb"), ("CVN2",), ("CVN3",)),
        (("CVNA2",), ("CVNA", "CVNAb"), ("CVNA3",)))
DEEP = (("CVD",), ("CVD2",))
DNW_MODEL = (2.2998e-4, 7.2369e-10)    # deep N-well, F/m2 and F/m
SIX = ("CVNV", "CVN2")                 # 6 V area against 3.3 V area
OPENS = ("OPEN", "OPENb")
FREQ_AGREE = 0.01      # 100 kHz and 1 MHz differ by more: series resistance
D_MAX = 0.1            # largest dissipation factor


def geometry(name):
    """(area um^2, perimeter um) of a well as drawn."""
    p = pd.STRUCTS[name]
    return ph.octagon(p["half"], p["corner"])


def curve(sw, freq):
    """[(bias, C)] of a sweep at one frequency, in order of bias."""
    return sorted((r["v_well_v"], r["c_f"]) for r in sw.rows
                  if r["freq_hz"] == freq)


def at(pts, v):
    """C at bias v, linear between readings; None outside them."""
    for (v0, c0), (v1, c1) in zip(pts, pts[1:]):
        if v0 <= v <= v1 and v1 > v0:
            return c0 + (v - v0) / (v1 - v0) * (c1 - c0)
    return pts[0][1] if pts and abs(pts[0][0] - v) < 1e-9 else None


def checks(sw):
    """Problems of one P2 sweep: dissipation factor and frequency."""
    out = []
    high = sum(1 for r in sw.rows if r["d"] > D_MAX)
    if high:
        out.append(f"{high} readings with a dissipation factor above {D_MAX}")
    freqs = sorted({r["freq_hz"] for r in sw.rows})
    if len(freqs) >= 2:
        lo, hi = curve(sw, freqs[0]), curve(sw, freqs[-1])
        worst = max((abs(c / at(hi, v) - 1) for v, c in lo
                     if at(hi, v)), default=0)
        if worst > FREQ_AGREE:
            out.append(f"readings at {freqs[0]:g} Hz and {freqs[-1]:g} Hz "
                       f"differ by up to {100 * worst:.1f} %")
    return out


def model(v):
    """Area capacitance of the published model, F/cm^2."""
    return ph.c_junction(ph.NW_CA * 1e-4, ph.NW_VBI, ph.NW_M, v)


def sim_ratio(deep, v):
    """Simulated area capacitance over the published model at bias v under
    deep layer "L" or "D"; None outside the documented biases."""
    pts = sorted((rules.CAP_D if deep == "D" else rules.CAP_L).items())
    if not pts[0][0] <= v <= pts[-1][0]:
        return None
    return at(pts, v)


@functools.lru_cache(maxsize=None)
def reference_doping(deep, step=0.25):
    """The substrate doping that reduce() finds on the simulated curve of a
    deep layer: the lowest of its profile from rules.SUB_FROM up."""
    top = max(rules.CAP_L)
    vs = [step * k for k in range(int(top / step) + 1)]
    ca = [model(v) * sim_ratio(deep, v) for v in vs]
    return min(n for v, _, n in profile(vs, ca) if v >= rules.SUB_FROM - 1e-9)


def profile(vs, ca):
    """[(bias, depth cm, doping cm^-3)] from the area capacitance ca
    (F/cm^2) at biases vs: the slope of 1/C^2 by least squares over a
    window of rules.WINDOW volts round each bias."""
    out = []
    for k, vc in enumerate(vs):
        win = [(v, 1 / c ** 2) for v, c in zip(vs, ca)
               if abs(v - vc) <= rules.WINDOW / 2 + 1e-9]
        if len(win) < 3 or win[0][0] > vc - rules.WINDOW / 2 + 1e-9 \
                or win[-1][0] < vc + rules.WINDOW / 2 - 1e-9:
            continue
        mx = sum(v for v, _ in win) / len(win)
        my = sum(y for _, y in win) / len(win)
        slope = sum((v - mx) * (y - my) for v, y in win) \
            / sum((v - mx) ** 2 for v, _ in win)
        if slope > 0:
            out.append((vc, ph.EPS / ca[k], 2 / (ph.Q * ph.EPS * slope)))
    return out


def fit(points):
    """(Ca, Cp, worst relative residual or None) of C = Ca A + Cp P over
    [(A, P, C)], weighted by 1/C so that each well counts by its relative
    error. Two points are solved exactly and have no residual."""
    w = [(a / c, p / c, 1.0) for a, p, c in points]
    saa = sum(x * x for x, _, _ in w)
    spp = sum(y * y for _, y, _ in w)
    sap = sum(x * y for x, y, _ in w)
    sa = sum(x for x, _, _ in w)
    sp = sum(y for _, y, _ in w)
    det = saa * spp - sap * sap
    if det == 0:
        return None, None, None
    ca, cp = (sa * spp - sp * sap) / det, (sp * saa - sa * sap) / det
    if len(points) < 3:
        return ca, cp, None
    return ca, cp, max(abs(ca * a + cp * p - c) / c for a, p, c in points)


def opens_at(opens, freq):
    """The OPEN curves of one die at one frequency."""
    return [curve(w, freq) for w in opens if w is not None]


def open_c(curves, v):
    """The mean of the OPEN readings at bias v, or None."""
    got = [at(c, v) for c in curves]
    got = [c for c in got if c is not None]
    return sum(got) / len(got) if got else None


def die_set(sizes, opens):
    """The reduction of one set on one die, as a dict, or None. sizes is a
    list of [sweeps of one size], the largest first."""
    big = sizes[0][0]
    freq = min(r["freq_hz"] for r in big.rows)
    curves = [[curve(w, freq) for w in ws] for ws in sizes]
    geo = [geometry(ws[0].structure) for ws in sizes]
    oc = opens_at(opens, freq)
    vs, ca, cp, res = [], [], [], []
    for v, _ in curves[0][0]:
        c0 = open_c(oc, v)
        pts = []
        for (a, p), cs in zip(geo, curves):
            got = [at(c, v) for c in cs]
            if c0 is None or None in got:
                break
            pts.append((a, p, sum(got) / len(got) - c0))
        if len(pts) < len(sizes) or min(c for _, _, c in pts) <= 0:
            continue
        a, b, r = fit(pts)
        if a is None:
            continue
        vs.append(v)
        ca.append(a * 1e8)                              # F/um^2 to F/cm^2
        cp.append(b)                                    # F/um
        res.append(r)
    if len(vs) < 2 or vs[0] > 1e-9 or min(ca) <= 0:
        return None
    prof = profile(vs, ca)
    deep = [n for v, _, n in prof if v >= rules.SUB_FROM - 1e-9]
    r0 = ca[0] / model(0)
    s = {v: at(list(zip(vs, ca)), v) / model(v) / r0 for v in rules.CAP_L
         if rules.layer_rule(v) and v <= vs[-1] + 1e-9}
    resid = None if res[0] is None else max(res)
    return {"n_sub": min(deep) if deep else None, "s": s,
            "v": rules.layer_bias(vs[-1]), "r0": r0, "ca0": ca[0],
            "cp0": cp[0], "depth": prof[-1][1] if prof else None,
            "top": vs[-1], "freq": freq, "resid": resid}


def first(sweeps):
    """{(structure, die): the first P2 sweep at 25 C}."""
    out = {}
    for w in sorted(sweeps, key=lambda w: w.sweep):
        if w.procedure == "P2" and w.room:
            out.setdefault((w.structure, w.die), w)
    return out


def med(xs):
    xs = [x for x in xs if x is not None]
    return statistics.median(xs) if xs else None


def gather(f, sizes, die):
    """[[sweeps of one size on the die]] for a set: a size whose members
    are all missing is left out."""
    got = [[f[(n, die)] for n in size if (n, die) in f] for size in sizes]
    return [g for g in got if g]


def reduce_set(f, sizes, issues):
    """The row of one set over the dies, or None."""
    big = sizes[0]
    dies = sorted({d for (st, d) in f if st in big})
    got = {}
    for d in dies:
        ws = gather(f, sizes, d)
        opens = [f.get((n, d)) for n in OPENS]
        label = "/".join(s[0] for s in sizes)
        if len(ws) < 2 or not any(opens):
            issues.append(f"{label} on {d}: "
                          + ("no OPEN measured there" if not any(opens)
                             else "fewer than two sizes measured there")
                          + "; not reduced")
            continue
        if len(ws) < len(sizes):
            issues.append(f"{label} on {d}: one size missing; the fit has "
                          "no residual there")
        r = die_set(ws, opens)
        if r is None:
            issues.append(f"{label} on {d}: no common bias from 0 V, or a "
                          "negative area part")
        else:
            got[d] = r
    if not got:
        return None
    row = {"pair": tuple(s[0] for s in sizes), "dies": len(got)}
    for key in ("n_sub", "r0", "ca0", "cp0", "depth", "top"):
        row[key] = med([r[key] for r in got.values()])
    rs = [r["resid"] for r in got.values() if r["resid"] is not None]
    row["resid"] = max(rs) if rs else None
    vstars = [r["v"] for r in got.values()]
    row["v"] = None if None in vstars else min(vstars)
    row["s"] = med([r["s"][row["v"]] for r in got.values()]) \
        if row["v"] else None
    row["call"] = rules.layer_call(row["s"], row["v"]) \
        if row["v"] and row["s"] is not None else None
    if row["call"] and row["resid"] is not None \
            and row["resid"] > rules.CAP_RESID:
        row["withheld"] = row["call"]
        row["call"] = None
    return row


def deep_split(f, issues):
    """The area and edge parts of the deep N-well at the first bias, median
    over the dies, against the published deep N-well model."""
    out = []
    for d in sorted({d for (st, d) in f if st == DEEP[0][0]}):
        ws = gather(f, DEEP, d)
        opens = [f.get((n, d)) for n in OPENS]
        if len(ws) < 2 or not any(opens):
            continue
        freq = min(r["freq_hz"] for r in ws[0][0].rows)
        oc = opens_at(opens, freq)
        v0 = ws[0][0].rows[0]["v_well_v"]
        pts = []
        for size in ws:
            a, p = geometry(size[0].structure)
            cs = [at(curve(w, freq), v0) for w in size]
            c0 = open_c(oc, v0)
            if None in cs or c0 is None:
                break
            pts.append((a, p, sum(cs) / len(cs) - c0))
        if len(pts) == 2:
            ca, cp, _ = fit(pts)
            out.append((ca * 1e12, cp * 1e6))     # F/m2 and F/m
    if not out:
        return None
    return {"dies": len(out), "ca": med([a for a, _ in out]),
            "cp": med([b for _, b in out]), "model": DNW_MODEL}


def six_volt(f):
    """CVNV over CVN2 on the same die, at each common bias, median over the
    dies: (ratio at the first bias, worst ratio, dies), or None."""
    per = []
    for d in sorted({d for (st, d) in f if st == SIX[0]}):
        if (SIX[1], d) not in f:
            continue
        a, b = f[(SIX[0], d)], f[(SIX[1], d)]
        freq = min(r["freq_hz"] for r in a.rows)
        oc = opens_at([f.get((n, d)) for n in OPENS], freq)
        ca, cb = curve(a, freq), curve(b, freq)
        rs = []
        for v, c in ca:
            c2, c0 = at(cb, v), open_c(oc, v) if oc else 0.0
            if c2 is not None and c0 is not None and c2 - c0 > 0:
                rs.append((c - c0) / (c2 - c0))
        if rs:
            per.append((rs[0], max(rs, key=lambda r: abs(r - 1))))
    if not per:
        return None
    return (med([p[0] for p in per]), med([p[1] for p in per]), len(per))


def open_spread(f):
    """|OPEN - OPENb| at the first bias, median over the dies, F."""
    ds = []
    for d in sorted({d for (st, d) in f if st == OPENS[0]}):
        if (OPENS[1], d) in f:
            a, b = (f[(n, d)].rows[0]["c_f"] for n in OPENS)
            ds.append(abs(a - b))
    return med(ds)


def reduce(sweeps):
    """{"pairs": [...], "deep": ..., "six": ..., "open": ..., "issues":
    [...], "call": L, D or None, "why": reason}."""
    f = first(sweeps)
    issues = [f"{st} on {d}: {p}" for (st, d), w in sorted(f.items())
              for p in checks(w)]
    pairs = [r for r in (reduce_set(f, s, issues) for s in SETS) if r]
    deep = deep_split(f, issues)
    six = six_volt(f)
    calls = {r["call"] for r in pairs if r["call"]}
    odd = [r for r in pairs if r["call"] == "neither"]
    held = [r for r in pairs if r.get("withheld")]
    label = lambda r: "/".join(r["pair"])  # noqa: E731
    if odd:
        call, why = None, "the area capacitance falls as under neither L " \
            "nor D (" + "; ".join(
                f"{label(r)}: {r['s']:.3f} at {r['v']:g} V, outside "
                f"{window(r['v'])}" for r in odd) + ")"
    elif len(calls) == 1:
        call = calls.pop()
        why = "the area capacitance falls as under " + call + " (" + \
            "; ".join(f"{label(r)}: {r['s']:.3f} at {r['v']:g} V against "
                      f"a threshold of {rules.layer_rule(r['v'])[2]:.3f}"
                      for r in pairs if r["call"]) + ")"
    elif calls:
        call, why = None, "the two sets of large wells disagree"
    else:
        call = None
        why = ("no set of large wells reduced to a bias where L and D "
               "separate" if pairs else "no P2 records of the large wells")
    if held:
        why += "; withheld for a residual above " + \
            f"{100 * rules.CAP_RESID:g} %: " + "; ".join(
                f"{label(r)} ({100 * r['resid']:.1f} %, would give "
                f"{r['withheld']})" for r in held)
    return {"pairs": pairs, "deep": deep, "six": six, "open": open_spread(f),
            "alone": [], "issues": issues, "call": call, "why": why}


def window(v):
    lo, thr, hi = rules.layer_window(v)
    return f"L {lo:.3f} to {thr:.3f} and D {thr:.3f} to {hi:.3f}"


def doping_factor(cap, deep):
    """Measured substrate doping over the reference doping of the deep
    layer, median over the pairs, or None."""
    ns = [r["n_sub"] for r in cap["pairs"] if r["n_sub"] is not None]
    if not ns or deep not in ("L", "D"):
        return None
    return statistics.median(ns) / reference_doping(deep)


def nat_effect(sweeps):
    """The mean of CVNA and CVNAb over CVN2 at the first bias, median over
    the dies, or None; the two sizes are equal, so the ratio shows what NAT
    changes."""
    f = first(sweeps)
    rs = []
    for d in sorted({d for (_, d) in f}):
        opens = [f[(n, d)] for n in OPENS if (n, d) in f]
        nat = [f[(n, d)] for n in ("CVNA", "CVNAb") if (n, d) in f]
        if not opens or not nat or ("CVN2", d) not in f:
            continue
        o = sum(w.rows[0]["c_f"] for w in opens) / len(opens)
        a = sum(w.rows[0]["c_f"] for w in nat) / len(nat) - o
        b = f[("CVN2", d)].rows[0]["c_f"] - o
        if b > 0:
            rs.append(a / b)
    return med(rs)

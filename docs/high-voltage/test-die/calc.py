"""Print the numbers the test-die pages quote in their worked examples.

Usage: uv run python docs/high-voltage/test-die/calc.py

Standard library only. Each section names the page and the equation it
supports. The published inputs are the gf180mcu N-well junction model
(nwp_6p0: 1.4914e-4 F/m^2, 5.8719e-10 F/m, 0.43905 V, grading 0.30525)
and the Metal1 and polysilicon capacitances to the substrate.

SPDX-License-Identifier: Apache-2.0
"""

import json
import math

import physics as ph
import tdkit


def head(s):
    print(f"\n== {s} ==")


def ionisation():
    head("1. predictions: ionisation integral of an abrupt junction")
    n = 1e16
    for v in (20, 30, 40, 50, 55, 60):
        w = ph.depletion_width(n, v)
        emax = ph.Q * n * w / ph.EPS
        print(f"  {v:3d} V: W = {w * 1e4:.2f} um, Emax = {emax:.3g} V/cm, "
              f"alpha_n(Emax) = {ph.alpha_n(emax):.3g} /cm, "
              f"alpha_p(Emax) = {ph.alpha_p(emax):.3g} /cm, "
              f"I_n = {ph.integral_abrupt(n, v):.3f}")
    for dop in (1e15, 3.5e15, 1e16, 1e17):
        bv = ph.breakdown_abrupt(dop)
        print(f"  N = {dop:.1e}: breakdown at {bv:.1f} V, "
              f"W = {ph.depletion_width(dop, bv) * 1e4:.2f} um")


def cv():
    head("2. method: capacitance of the large wells")
    structs, _ = tdkit.load()
    ca, cp, vbi, m = ph.NW_CA, ph.NW_CP, ph.NW_VBI, ph.NW_M   # F/m2, F/m
    got = {}
    for name in ("CVN", "CVN2", "CVN3"):
        p = structs[name]
        area, per = ph.octagon(p["half"], p["corner"])
        c = ca * area * 1e-12 + cp * per * 1e-6
        got[name] = (area, per, c)
        print(f"  {name}: area {area:.0f} um2, perimeter {per:.1f} um, "
              f"area part {ca * area * 1e-12 * 1e12:.3f} pF, edge part "
              f"{cp * per * 1e-6 * 1e12:.3f} pF, total {c * 1e12:.3f} pF")
    for name, (area, per, c) in got.items():
        print(f"  {name}: edge share {cp * per * 1e-6 / c * 100:.0f} %")
    import cv as cvmod
    pts = [got[n] for n in ("CVN", "CVN2", "CVN3")]
    fa, fp, res = cvmod.fit(pts)
    print(f"  three-size fit of the model values: Ca = {fa * 1e12:.4e} F/m2, "
          f"Cp = {fp * 1e6:.4e} F/m, worst residual {res * 100:.2f} %")
    off = pts[:2] + [(pts[2][0], pts[2][1], pts[2][2] * 1.05)]
    fa, fp, res = cvmod.fit(off)
    print(f"  with CVN3 5 % high: Ca = {fa * 1e12:.4e} F/m2, Cp = "
          f"{fp * 1e6:.4e} F/m, worst residual {res * 100:.2f} %")
    for name in ("CVD", "CVD2"):
        p = structs[name]
        area, per = ph.octagon(p["half"], p["corner"])
        print(f"  {name}: deep N-well model {2.2998e-4 * area * 1e-12 * 1e12:.3f}"
              f" pF area and {7.2369e-10 * per * 1e-6 * 1e12:.3f} pF edge")
    (a1, p1, c1), (a2, p2, c2) = got["CVN"], got["CVN2"]
    det = a1 * p2 - a2 * p1
    print(f"  solved back: Ca = {(c1 * p2 - c2 * p1) / det * 1e12:.4e} F/m2,"
          f" Cp = {(c2 * a1 - c1 * a2) / det * 1e6:.4e} F/m")
    # doping from the slope of 1/C^2 between 2 V and 10 V, area part of CVN
    area_cm2 = a1 * 1e-8
    cs = [ph.c_junction(ca * 1e-4, vbi, m, v) * area_cm2 for v in (2, 10)]
    slope = (1 / cs[1] ** 2 - 1 / cs[0] ** 2) / 8
    n = 2 / (ph.Q * ph.EPS * area_cm2 ** 2 * slope)
    print(f"  CVN area part: C(2 V) = {cs[0] * 1e12:.3f} pF, C(10 V) = "
          f"{cs[1] * 1e12:.3f} pF, slope of 1/C2 = {slope:.3e} F^-2/V, "
          f"N = {n:.2e} cm^-3")
    for v, c in zip((2, 10), cs):
        print(f"  depth at {v} V: {ph.EPS * area_cm2 / c * 1e4:.2f} um")
    print(f"  depth at 0 V: {ph.EPS / (ca * 1e-4) * 1e4:.2f} um")
    print(f"  Metal5 pad 100 x 100 um at 5.798 aF/um2: "
          f"{1e4 * 5.798e-18 * 1e15:.0f} fF")
    tee()


def tee(r=1e3, bias=60.0, level=30.0):
    """The bias tee of P2: stored energy, the short-circuit current, and
    the division of the signal by the series resistor r and the
    capacitance cs of the substrate node to the enclosure."""
    for c in (1e-6, 10e-9):
        print(f"  bias tee: {c * 1e9:g} nF at {bias:g} V holds "
              f"{0.5 * c * bias ** 2 * 1e6:.0f} uJ; "
              f"{1 / (2 * math.pi * 1e5 * c):.1f} ohm at 100 kHz")
    print(f"  short through {r:g} ohm: {bias / r * 1e3:.0f} mA, time "
          f"constant {r * 1e-6 * 1e3:g} ms")
    rc, c2 = 100.0, 10e-9       # the clamp resistor behind the 10 nF
    print(f"  clamp: {bias:g} V / {rc:g} ohm = {bias / rc:.1f} A for "
          f"{rc * c2 * 1e6:g} us, charge {c2 * bias * 1e6:.1f} uC")
    for cin in (30e-12, 100e-12):
        xs = [2 * math.pi * f * rc * cin for f in (1e5, 1e6)]
        print(f"  clamp with {cin * 1e12:g} pF behind it: wRC = {xs[0]:.4f} "
              f"at 100 kHz and {xs[1]:.4f} at 1 MHz: D reads low by that, C "
              f"high by that times D, {xs[1] * 0.1 * 100:.2f} % at D = 0.1")
    for rin in (1e5, 1e6):
        n = math.log(0.25 / (1e-3 * level * 1e-3))
        print(f"  input of {rin / 1e3:g} kohm: {rc:g} ohm lowers the sensed "
              f"voltage by {100 * rc / (rin + rc):.2f} %; 10 nF settles "
              f"with {rin * c2 * 1e3:g} ms, and a step of 0.25 V falls to "
              f"0.1 % of {level:g} mV in {n:.1f} time constants, "
              f"{n * rin * c2 * 1e3:.0f} ms (1 uF: {n * rin * 1e-6:.1f} s)")
    for cs in (100e-12, 300e-12, 1e-9):
        for f in (1e5, 1e6):
            x = 2 * math.pi * f * r * cs
            div = 1 / math.sqrt(1 + x * x)
            print(f"  Cs = {cs * 1e12:g} pF, {f / 1e3:g} kHz: wRCs = {x:.3f};"
                  f" sensed at the needle the signal is {div:.3f} of "
                  f"{level:g} mV = {level * div:.1f} mV and the reading is "
                  f"unchanged; sensed at the meter side the reading is "
                  f"{100 * (1 - 1 / (1 + x * x)):.1f} % low with D = {x:.2f}")


def gated():
    head("3. method: field threshold under a plate with the well biased")
    for layer, cox in (("Metal1", ph.COX["m1"]), ("poly", ph.COX["poly"])):
        for n in (3.0e15, 4.8e15):
            row = [ph.field_threshold(n, cox, vr, ph.VFB_ILLUSTRATION)
                   for vr in (0, 5, 10)]
            print(f"  {layer}, N = {n:.1e}: VT at VR = 0, 5, 10 V: "
                  + ", ".join(f"{v:.1f}" for v in row) + " V")
    n, cox = 3.0e15, 2.9304e-9
    f2 = 2 * ph.phi_f(n)
    print(f"  phi_F = {ph.phi_f(n):.3f} V, 2 phi_F = {f2:.3f} V")
    for vr in (0, 5):
        qd = math.sqrt(2 * ph.EPS * ph.Q * n * (f2 + vr))
        print(f"  VR = {vr}: Qdep = {qd:.3e} C/cm2, Qdep/Cox = "
              f"{qd / cox:.2f} V")
    print(f"  shift from 1e11 cm^-2 of oxide charge: Metal1 "
          f"{ph.Q * 1e11 / ph.COX['m1']:.1f} V, Metal2 "
          f"{ph.Q * 1e11 / ph.COX['m2']:.1f} V, poly "
          f"{ph.Q * 1e11 / ph.COX['poly']:.2f} V")


def currents():
    head("4. method: power, leakage and surface generation")
    print(f"  150 V x 10 uA = {150 * 10e-6 * 1e3:.1f} mW")
    print(f"  charge of one step: P1 at the 10 uA limit for 0.12 s "
          f"{10e-6 * 0.12 * 1e6:.1f} uC; P3 below 100 nA for 3.2 s at most "
          f"{1e-7 * 3.2 * 1e6:.2f} uC; 3.2 s at 10 uA would be "
          f"{10e-6 * 3.2 * 1e6:.0f} uC")
    structs, _ = tdkit.load()
    p = structs["NT20"]
    area, per = ph.octagon(p["half"], p["corner"])
    print(f"  NT20 well: area {area:.0f} um2, perimeter {per:.0f} um; "
          f"1 uA is {1e-6 / per * 1e9:.1f} nA per um of edge")
    r = structs["NR1S2"]
    gap, width = r["rings"][0]
    a_out, _ = ph.octagon(r["half"] + gap + width, r["corner"] + gap + width)
    a_in, _ = ph.octagon(r["half"] + gap, r["corner"] + gap)
    ring = a_out - a_in
    print(f"  NR1S2 ring 1: area {ring:.0f} um2; saturation current at "
          f"1.6119e-6 A/m2 = {1.6119e-6 * ring * 1e-12:.1e} A")
    g = structs["NGM1"]
    a_pl, _ = ph.octagon(g["half"] + g["plates"]["m1"],
                         g["corner"] + g["plates"]["m1"])
    a_w, _ = ph.octagon(g["half"], g["corner"])
    plate = a_pl - a_w
    for s0 in (1, 10, 100):
        i = ph.Q * ph.NI * s0 * plate * 1e-8
        print(f"  NGM1 plate beyond the well: {plate:.0f} um2; surface "
              f"generation at s0 = {s0} cm/s: {i * 1e15:.1f} fA")
    print(f"  plate capacitance to the surface: Metal1 "
          f"{plate * 0.0293:.1f} fF")
    print("  settling: 10 pF charged by 0.5 V at 1 pA takes "
          f"{10e-12 * 0.5 / 1e-12:.0f} s")
    print(f"  field in 0.32 um of trench oxide at 64 V: "
          f"{64 / 0.32e-4 / 1e6:.1f} MV/cm")
    import endsweeps
    for st in ("NGP4", "NGM1", "NGM2"):
        layer, t = endsweeps.thickness_um(st)
        print(f"  P6, {endsweeps.PLATE[layer]}: {t:.3f} um of oxide; "
              f"{endsweeps.OX_TOP:g} V is {endsweeps.OX_TOP / t / 100:.2f} "
              f"MV/cm, 57 V is {57 / t / 100:.2f} MV/cm; 6 and 10 MV/cm "
              f"need {6 * t * 100:.0f} V and {10 * t * 100:.0f} V")
    print(f"  ring left at 1 V: 1 pF x 1 V / 0.4 fA = "
          f"{1e-12 / 0.4e-15 / 60:.0f} minutes")


def agreement_rules():
    head("5. method: the agreement rules of P2 to P5 and the decision")
    import decide
    import pred_data as pd
    import rules
    for v in (5, 7, 10):
        r = rules.layer_rule(v)
        lv, dv = (c[v] / c[0] for c in (rules.CAP_L, rules.CAP_D))
        print(f"  P2 at {v:2d} V: L {lv:.4f}, D {dv:.4f}, separation "
              f"{dv - lv:.4f}: "
              + ("no call" if r is None else f"threshold {r[2]:.4f}"))
    c0 = ph.NW_CA * 1e-4
    print(f"  published model at 0 V: doping from the slope of 1/C2 "
          f"{ph.NW_VBI * c0 ** 2 / (ph.Q * ph.EPS * ph.NW_M):.2e} cm^-3")
    print(f"  substrate doping of the processes: "
          + ", ".join(f"{p} {n:.3g}" for p, n in sorted(rules.SUB.items())))
    vs = [0.25 * k for k in range(41)]
    ca = [ph.c_junction(ph.NW_CA * 1e-4, ph.NW_VBI, ph.NW_M, v) for v in vs]
    lcap = [c * rules.CAP_L[v] for v, c in zip(vs, ca) if v in rules.CAP_L]
    dcap = [c * rules.CAP_D[v] for v, c in zip(vs, ca) if v in rules.CAP_D]
    for name, cs, xs in (("model", ca, vs),
                         ("model times the L ratios", lcap,
                          sorted(rules.CAP_L)),
                         ("model times the D ratios", dcap,
                          sorted(rules.CAP_D))):
        n = [2 / (ph.Q * ph.EPS * (1 / c2 ** 2 - 1 / c1 ** 2) / (v2 - v1))
             for (v1, c1), (v2, c2) in zip(zip(xs, cs), zip(xs[1:], cs[1:]))
             if v1 >= 2 and v2 <= 5]
        print(f"  doping from 1/C2 between 2 V and 5 V, {name}: "
              f"{min(n):.2e} to {max(n):.2e} cm^-3")
    for v in (5, 7, 10):
        lo, thr, hi = rules.layer_window(v)
        print(f"  P2 at {v:2d} V: L from {lo:.3f} to {thr:.3f}, D from "
              f"{thr:.3f} to {hi:.3f}, neither outside")
    import cv
    import p1rules
    for deep in ("L", "D"):
        print(f"  P2 reduction of the simulated curve under {deep}: "
              f"{cv.reference_doping(deep):.3g} cm^-3")
    kp3 = rules.gap_fit("BL", "P3")[0]
    pts = rules.doping_points()
    v0 = dict(pts)[1.0]
    print(f"  doping scaling: edge shift {rules.EDGE_SHIFT:.3f} um per "
          f"e-fold; NR3_2 onsets " + ", ".join(
              f"{f:.3f} x nominal {v:.2f} V (proportional {v0 * f:.2f} V, "
              f"scaled {rules.pt_scaled(v0, f, kp3):.2f} V)" for f, v in pts))
    print(f"  doping range {rules.DOPE_RANGE[0]:.3f} to "
          f"{rules.DOPE_RANGE[1]:.3f} x nominal; die band 1 +- "
          f"{p1rules.DIE_BAND}; stand-ins within {p1rules.SAME_PRED}")
    for which in ("P5", "P3"):
        for fam in ("BL", "BD"):
            k, g0, f = rules.gap_fit(fam, which)
            print(f"  {which} under {f}: V = {k:.2f} V/um2 x (gap - "
                  f"{g0:.2f} um)^2 from " + ", ".join(
                      f"{g:g} um {v:.1f} V"
                      for g, v in sorted(set(rules.points(f, which)))))
    k = rules.gap_fit("BL", "P5")[0]
    for g, v in ((1.6, 1.4), (2.0, 3.8), (3.0, 13.2), (5.0, 55.1)):
        print(f"  {rules.GAP_TOL} um of gap at {g:g} um ({v} V): "
              f"{rules.widen_gap(v, k, -1):.1f} V to "
              f"{rules.widen_gap(v, k, 1):.1f} V")
    low = [pd.nominal(n, f) for f in ("AL", "AnL", "AnD", "BL", "BD")
           for n in ("NT20", "NW0", "NA0p6") if pd.nominal(n, f) < pd.REGIME]
    high = [pd.nominal(n, f) for f in ("AnL", "AnD", "BL", "BD")
            for n in ("NT20", "NA0p6") if pd.nominal(n, f) >= pd.REGIME]
    r = min(high) / max(low)
    print(f"  decision: heavy surface up to {max(low):.1f} V, light "
          f"substrate from {min(high):.1f} V: ratio {r:.2f}; geometric mean "
          f"with 1 + {decide.SAME[0]:g}: {math.sqrt(r * (1 + decide.SAME[0])):.2f}"
          f"; MUCH = {decide.MUCH:g}")


def bus_resistance(sheet=0.09, width=6.0):
    """Resistance between two substrate pads through the Metal1 buses of
    chip.py: six column buses joined by a bus along the south edge and by
    the bus under each band of large wells. The first column's bus starts
    north of the shuttle identification cell and meets the south bus
    through a strap 3.5 um wide east of that cell. Nodal analysis."""
    _, man = tdkit.load()
    cols, pitch, x0, ybot = 6, 300.0, 60.0, 190.0
    ytop = ybot + 30.0 + 28 * 150.0
    band = 300.0
    r = lambda length: sheet * length / width  # noqa: E731
    nodes = [("s", k) for k in range(cols)] + [("t", k) for k in range(cols)]
    nodes += [("u", 0), ("e1",), ("e2",), ("p1",)]
    edges = []
    x_id, y_id, strap = 90.5, 376.1, 3.5     # ID_X, ID_Y, FEED_W of chip.py
    for k in range(cols):
        if k:
            edges.append((("s", k), ("t", k), r(ytop - ybot)))
            edges.append((("t", k - 1), ("t", k), r(pitch)))
        else:       # ("s", 0) is the west end of the south bus, at x_id
            edges.append((("s", 0), ("t", 0), sheet * (y_id - ybot) / strap
                          + r(x_id - x0) + r(ytop - y_id)))
    edges.append((("s", 0), ("s", 1), r(pitch - (x_id - x0))))
    edges.append((("s", 1), ("p1",), r(100.0)))          # SUB1 is 100 um on
    edges.append((("p1",), ("s", 2), r(pitch - 100.0)))
    for k in range(3, cols):
        edges.append((("s", k - 1), ("s", k), r(pitch)))
    end = x0 + cols * pitch - 50.0          # the east substrate pads
    edges.append((("t", cols - 1), ("e1",), r(end - x0 - (cols - 1) * pitch)))
    edges.append((("t", 0), ("u", 0), r(band)))          # the west join
    edges.append((("u", 0), ("e2",), r(end - x0)))
    idx = {n: k for k, n in enumerate(nodes)}

    def between(a, b):
        n = len(nodes)
        g = [[0.0] * n for _ in range(n)]
        for u, v, res in edges:
            i, j = idx[u], idx[v]
            for x, y in ((i, i), (j, j)):
                g[x][y] += 1 / res
            g[i][j] -= 1 / res
            g[j][i] -= 1 / res
        rhs = [0.0] * n
        rhs[idx[a]] = 1.0                    # 1 A in at a, b held at 0 V
        keep = [k for k in range(n) if k != idx[b]]
        m = [[g[i][j] for j in keep] + [rhs[i]] for i in keep]
        for c in range(len(keep)):           # Gauss-Jordan
            piv = max(range(c, len(keep)), key=lambda q: abs(m[q][c]))
            m[c], m[piv] = m[piv], m[c]
            for q in range(len(keep)):
                if q != c:
                    f = m[q][c] / m[c][c]
                    m[q] = [x - f * y for x, y in zip(m[q], m[c])]
        return m[keep.index(idx[a])][-1] / m[keep.index(idx[a])][keep.index(
            idx[a])]
    return {"SUB1 to SUB6": between(("p1",), ("s", cols - 1)),
            "SUB1 to SUB7": between(("p1",), ("e1",)),
            "SUB1 to SUB8": between(("p1",), ("e2",))}


def timing():
    head("6. method: substrate bus and measuring time")
    for k, v in bus_resistance().items():
        print(f"  {k}: {v:.0f} ohm through the Metal1 buses at 90 mohm/sq")
    import decide
    structs, man = tdkit.load()
    names = [s["name"] for s in man["sites"]]
    large = [n for n in names if tdkit.large(n)]
    p1 = [n for n in names if not tdkit.large(n)]
    sense = [n for n in names if structs[n]["sense"]]
    gate = [n for n in names if structs[n]["gate"]]
    # assumptions (choices, not measurements): a P1 sweep of 300 steps of
    # 100 ms to 150 V; 60 s to place probes; P2 at 1 s of settling and, at
    # each of two frequencies, 16 readings of 0.2 s (4 on the wells 200 um
    # across) per step of 0.25 V; P3 3 s per step of 0.5 V to 70 V; P4 1 s
    # per step of 0.25 V over 80 V, twice, and four breakdown sweeps; the
    # avalanche light on five copies, 300 s of exposure and a sweep each;
    # a last P5 sweep on each contacted ring and a P6 sweep of 150 steps
    # with a check sweep of 10 steps on each gated diode;
    # four changes of range of 100 ms in a breakdown sweep; 30 min to heat
    # the chuck and 30 min to cool it; 10 min of open and short correction
    # and 3 min of contact checks per die; a contacted ring has two P1
    # sweeps after its P3 sweep, which is its first; P1 on the large wells
    # on one die of the five
    probe, sweep = 60.0, 300 * 0.1 + 4 * 0.1
    t1 = (3 * sweep + probe) / 60

    def cv_step(name=None):
        big = name is not None and structs[name]["half"] >= 100
        return 1.0 + 2 * (4 if big else 16) * 0.2

    def cv_time(name, steps):
        return (cv_step(name) * steps + probe) / 60

    t2 = cv_time(None, 41), cv_time(None, 241)
    light = 5 * (300 + sweep + probe) / 60
    t6 = (160 * 0.1 + 4 * 0.1 + probe) / 60
    t3 = (140 * 3 + 2 * probe) / 60
    t5 = (sweep + probe) / 60
    t4 = (2 * 320 * 1.0 + 4 * sweep + 2 * probe) / 60
    print(f"  per structure, minutes: P1 {t1:.1f} (three sweeps), P2 "
          f"{t2[0]:.1f} to 10 V and {t2[1]:.1f} to 60 V at 16 readings, "
          f"P3 {t3:.1f}, P4 {t4:.1f}, P5 {t5:.1f} per sweep, P6 {t6:.1f}; "
          f"avalanche light "
          f"{light:.0f} per die")
    hot = 7
    t4hot = (2 * 320 * 1.0 + probe) / 60
    tot = {"P1": (len(p1) - len(sense)) * t1 + len(sense) * (2 * sweep
                                                              + probe) / 60
           + len(large) * t1 / 5 + light,
           "P2": sum((cv_time(n, 41) + cv_time(n, 241)) / 2 for n in large)
           + 2 * t2[0] + 10,
           "P3": len(sense) * t3, "P4": len(gate) * t4,
           "P5": 2 * len(sense) * t5, "P6": len(gate) * t6,
           "85 C": 60 + hot * (sweep + probe) / 60 + len(gate) * t4hot,
           "checks": 3}
    print(f"  at 85 C, minutes: 60 to heat and cool, {hot} breakdown sweeps "
          f"and the first part of P4 on {len(gate)} gated diodes at "
          f"{t4hot:.1f} each")
    print(f"  structures: P1 {len(p1)}, P2 {len(large)} and 2 open, P3 "
          f"and P5 {len(sense)}, P4 {len(gate)}")
    print("  per die, hours: " + ", ".join(f"{k} {v / 60:.1f}"
                                          for k, v in tot.items())
          + f"; total {sum(tot.values()) / 60:.1f}")
    print(f"  five dies: {5 * sum(tot.values()) / 60:.0f} h")
    f1 = len(decide.FIRST_P1) * t1
    f2 = sum(cv_time(n, 41) for n in decide.FIRST_P2[:4]) + 2 * t2[0]
    print(f"  first pass: P1 on {len(decide.FIRST_P1)} structures and P2 on "
          f"{len(decide.FIRST_P2)}: {(f1 + f2) / 60:.1f} h per die, "
          f"{5 * (f1 + f2) / 60:.1f} h on five dies")


if __name__ == "__main__":
    ionisation()
    cv()
    gated()
    currents()
    agreement_rules()
    timing()
    print()
    print(json.dumps({"structures": len(tdkit.load()[0])}))

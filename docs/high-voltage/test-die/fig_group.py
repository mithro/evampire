"""Draw the trend graph of each catalogue group: predicted breakdown
against the dimension that the group varies.

catalogue/hvt-g-<group>.svg   one per group page.

A point is the lower of the straight-edge and corner values of one
structure under one process, from predictions.json through pred_data.py.
A structure with no resolved value has no point; an open triangle marks a
sweep that ended without breakdown. The capacitance graph of the large
wells is computed from the published N-well junction model. figures.py
calls this module through gen_catalogue.py.

SPDX-License-Identifier: Apache-2.0
"""

import physics as ph
import pred_data as pd
from fig_graphs import Axes
from fig_pred import COLOUR, marker
from svgdraw import GREY, line, polyline, svg, text

DASH = {"L": None, "D": "6 4"}


def point(name, proc):
    """(volts, kind) of a structure under a process, for the graphs."""
    if name not in pd.PRED["structures"] or not pd.known(name, proc):
        return None, None
    got = [pd.value(name, proc, s) for s in pd.SHAPES]
    nums = [v for v, k in got if k == "bv"]
    low = [v for v, k in got if k == "reached"]
    if nums and not (low and min(low) < min(nums)) \
            and not any(k == "failed" for _, k in got):
        return min(nums), "bv"
    return (min(low), "reached") if low else (None, None)


def ref_label(ax, y, s, data):
    """The label of a dashed reference line at height y, at the place along
    the line where the fewest points of the data lie under it."""
    wid = 5.4 * len(s)
    best = None
    for dy in (-4, 11):                 # above the line, then below it
        for frac in (1, 0, 0.5, 0.75, 0.25):
            x1 = ax.x0 + 4 + wid + (ax.w - 8 - wid) * frac
            hits = sum(1 for px, py in data
                       if x1 - wid - 6 < px < x1 + 6
                       and y + dy - 14 < py < y + dy + 6)
            if best is None or hits < best[0]:
                best = (hits, x1, y + dy)
    return text(best[1], best[2], s, anchor="end", size=10, fill=GREY)


def trend(title, xlabel, xticks, curves, note=""):
    """curves: (label, process, [(x, structure), ...]). xticks: (x, text)."""
    xs = [x for x, _ in xticks]
    pad = (max(xs) - min(xs)) * 0.08 or 1
    vals = [point(n, c[1])[0] for c in curves for _, n in c[2]]
    vmax = 20 * (int(max([v for v in vals if v] + [40]) / 20) + 1)
    w, h = 640, 400
    ax = Axes(80, 44, 400, 270, (min(xs) - pad, max(xs) + pad), (0, vmax),
              False, False)
    b = [text(20, 24, title, anchor="start", weight="bold")]
    b += ax.frame(xticks, [(v, str(v)) for v in range(0, int(vmax) + 1, 20)],
                  xlabel, "predicted breakdown (V)")
    refs, data = [], []
    for v, s in ((14, "published 14 V"), (57, "57 V")):
        if v < vmax:
            _, y = ax.px(xs[0], v)
            b.append(line(ax.x0, y, ax.x0 + ax.w, y, stroke=GREY, dash="5 4",
                          width=1))
            refs.append((y, s))
    seen = 0
    for label, proc, pts, *rest in curves:
        fam = pd.family(proc)
        col = rest[0] if rest else COLOUR.get(fam, GREY)
        got = [(x, *point(n, proc)) for x, n in pts]
        solid = [ax.px(x, v) for x, v, k in got if k == "bv"]
        if not any(k for _, _, k in got):
            continue
        if len(solid) > 1 and xlabel != "structure":
            b.append(polyline(solid, stroke=col, width=1.6,
                              dash=DASH.get(fam[-1])))
        for x, v, k in got:
            if k:
                b.append(marker(*ax.px(x, v), k, "edge", col))
                data.append(ax.px(x, v))
        if len(solid) > 1 and xlabel != "structure":
            for (xa, ya), (xb, yb) in zip(solid, solid[1:]):
                m = max(2, int(abs(xb - xa) / 4))
                data += [(xa + (xb - xa) * i / m, ya + (yb - ya) * i / m)
                         for i in range(m + 1)]
        y = ax.y0 + 14 + 18 * seen
        b.append(marker(ax.x0 + ax.w + 16, y - 4, "bv", "edge", col))
        b.append(text(ax.x0 + ax.w + 26, y, label, anchor="start", size=11))
        seen += 1
    for y, s in refs:
        b.append(ref_label(ax, y, s, data))
    if not seen:
        b.append(text(ax.x0 + ax.w / 2, ax.y0 + ax.h / 2,
                      "not yet simulated", size=13))
    b.append(text(20, h - 28, "Each point: the lower of the straight-edge "
                  "and corner values. Open triangle: a lower bound.",
                  anchor="start", size=11))
    b.append(text(20, h - 12, note, anchor="start", size=11))
    return svg(w, h, b)


def fams(pts, wanted=("AL", "AnL", "AnD", "BL", "BD")):
    return [(f, f, pts) for f in wanted if f in pd.PRED["processes"]]


def surround():
    pts = [(1, "NT1"), (2, "NT2"), (3, "NT3"), (5, "NT5"), (10, "NT10"),
           (20, "NT20")]
    return trend("Plain N-wells: breakdown against the distance to the P+ "
                 "ring", "distance from the well edge to the P+ ring (µm)",
                 [(x, str(x)) for x, _ in pts], fams(pts, ("AL", "BL", "BD")),
                 "A structure with no point has no resolved value under that "
                 "process.")


def corners():
    plain = [(0, "NC0"), (2, "NC2"), (4, "NC4"), (8, "NT20"), (15, "NC15")]
    nat = [(0, "NA0p6C0"), (2, "NA0p6C2"), (4, "NA0p6C4"), (8, "NA0p6")]
    curves = [(f"plain, {f}", f, plain) for f in ("AL", "BL", "BD")
              if f in pd.PRED["processes"]]
    curves += [(f"under NAT, {f}", f, nat, "#2e8b57") for f in ("AnL",)
               if f in pd.PRED["processes"]]
    return trend("Corners: breakdown against the corner radius",
                 "nominal corner radius (µm); 0 is a square corner",
                 [(x, str(x)) for x in (0, 2, 4, 8, 15)], curves,
                 "NH10 and NH35 have the section of NT20: one prediction "
                 "for every size.")


def pwell():
    pts = [(0, "NW0"), (1.5, "NW1p5"), (2, "NW2"), (3, "NW3"), (6, "NW6"),
           (10, "NW10")]
    return trend("Drawn P-well: breakdown against where the P-well starts",
                 "distance from the well edge to the drawn P-well (µm)",
                 [(x, f"{x:g}") for x, _ in pts],
                 fams(pts, ("AL", "BL", "BD")))


def nat():
    pts = [(0.6, "NA0p6"), (1, "NA1"), (2, "NA2"), (4, "NA4")]
    return trend("NAT beside an N-well: breakdown against where NAT starts",
                 "distance from the well edge to the NAT layer (µm)",
                 [(x, f"{x:g}") for x, _ in pts], fams(pts),
                 "The ring-distance and corner members are in the tables "
                 "of the entries.")


def dualgate():
    names = ["NT20V", "NT20Vw", "NT20Vt", "NW0V", "NA0p6V"]
    twins = ["NT20", "NT20", "NT20", "NW0", "NA0p6"]
    pts = list(enumerate(names))
    curves = []
    # The twin sits beside its structure, in a lighter tint of the colour
    # of the process, so that equal values do not hide each other.
    for f, tint in (("AL", "#e8a79f"), ("BL", "#a9cdf0")):
        if f in pd.PRED["processes"]:
            curves.append((f"6 V area, {f}", f,
                           [(k - 0.12, n) for k, n in pts]))
            curves.append((f"3.3 V area, {f}", f,
                           [(k + 0.12, n) for k, n in enumerate(twins)],
                           tint))
    return trend("6 V area: each structure against its twin in the 3.3 V "
                 "area", "structure", [(k, n) for k, n in pts], curves)


def plates():
    sets = [("polysilicon", [(1, "NP1"), (2, "NP2"), (4, "NP4"),
                             (6, "NP6")]),
            ("Metal1", [(1.5, "NM1_1p5"), (3, "NM1_3"), (6, "NM1_6"),
                        (10, "NM1_10"), (15, "NM1_15")]),
            ("Metal2", [(3, "NM2_3"), (6, "NM2_6"), (12, "NM2_12")])]
    cols = ("#8e44ad", COLOUR["BL"], "#16a085")
    curves = [(f"{lab}, BL", "BL", pts, col)
              for (lab, pts), col in zip(sets, cols)]
    every = [q for _, pts in sets for q in pts]
    curves += [(f"all layers, {proc}", proc, sorted(every))
               for proc in ("BD", "AL") if proc in pd.PRED["processes"]]
    return trend("Field plates: breakdown against plate length",
                 "length of the plate beyond the well edge (µm)",
                 [(x, str(x)) for x in (1, 2, 3, 4, 6, 10, 12, 15)], curves,
                 "NM1_1p5 lies at 1.5 µm, between the marks at 1 µm and "
                 "2 µm.")


def natplates():
    sets = [("Metal1", [(3, "NAM1_3"), (6, "NAM1_6"), (10, "NAM1_10"),
                        (15, "NAM1_15")]),
            ("Metal2", [(6, "NAM2_6"), (12, "NAM2_12")])]
    curves = [(f"{lab}, {f}", f, pts, col)
              for (lab, pts), col in zip(sets, (COLOUR["AnL"], "#16a085"))
              for f in ("AnL",) if f in pd.PRED["processes"]]
    curves += [(f"all, {f}", f, sorted(q for _, pts in sets for q in pts))
               for f in ("BL", "AL") if f in pd.PRED["processes"]]
    return trend("Plates under NAT: breakdown against plate length",
                 "length of the plate beyond the well edge (µm)",
                 [(x, str(x)) for x in (3, 6, 10, 12, 15)], curves,
                 "The stepped plate NAM12 is in the table of its entry.")


def rings():
    one = [(1.4, "NR1_1p4"), (2, "NR1_2"), (3, "NR1_3")]
    three = [(1.5, "NR3_1p5"), (2, "NR3_2"), (3, "NR3_3")]
    five = [(1.4, "NR5_1p4"), (2, "NR5_2")]
    cols = (COLOUR["BL"], "#16a085", "#8e44ad")
    curves = [(f"{lab}, BL", "BL", pts, col) for (lab, pts), col in zip(
        (("one ring", one), ("three rings", three), ("five rings", five)),
        cols)]
    curves += [(f"all, {proc}", proc, sorted(one + three + five))
               for proc in ("BD", "AL") if proc in pd.PRED["processes"]]
    return trend("Floating rings: breakdown against the first gap",
                 "gap from the well edge to ring 1 (µm)",
                 [(x, f"{x:g}") for x in (1.4, 1.5, 2, 3)], curves,
                 "NR2_2, with two rings, and NR4S, with four, are in the tables "
                 "of their entries.")


def natrings():
    pts = [(1, "NAR1_2"), (2, "NAR2_2"), (3, "NAR3_2"), (5, "NAR5_2")]
    return trend("Floating rings under NAT: breakdown against the number "
                 "of rings", "number of rings, first gap 2 µm",
                 [(x, str(x)) for x, _ in pts], fams(pts),
                 "NAR1_3 and NAR3M1 are in the tables of their entries.")


def contact():
    plain = [(2, "NR1S2"), (3, "NR1S3"), (4, "NR1S4"), (5, "NR1S5"),
             (6.5, "NR1S6p5"), (8, "NR1S8")]
    nat = [(2, "NAR1S2"), (3, "NAR1S3"), (4, "NAR1S4"), (5, "NAR1S5"),
           (6.5, "NAR1S6p5"), (8, "NAR1S8")]
    curves = [(f"plain, {f}", f, plain) for f in ("AL", "BL")
              if f in pd.PRED["processes"]]
    curves += [(f"under NAT, {f}", f, nat, "#2e8b57") for f in ("AnL",)
               if f in pd.PRED["processes"]]
    return trend("Contacted rings, floating: breakdown against the gap",
                 "gap from the well edge to ring 1 (µm)",
                 [(x, f"{x:g}") for x, _ in plain], curves,
                 "With ring 1 at 0 V the prediction is in Table hvt-p5.")


def gated():
    names = ["NGP4", "NGM1", "NGM2", "NAGM1", "NAGM2", "DGM1"]
    pts = list(enumerate(names))
    curves = []
    for base, dark in (("BL", "#7f8c8d"), ("BD", "#34495e"),
                       ("AL", "#d98880")):
        if base in pd.PRED["processes"]:
            curves.append((f"joined, {base}", base, pts))
        if "G" + base in pd.PRED["processes"]:
            curves.append((f"plate at 0 V, {base}", "G" + base, pts, dark))
    return trend("Gated diodes: plate joined to the well against plate at "
                 "0 V", "structure", [(k, n) for k, n in pts], curves)


def dnw():
    pts = [(2.6, "DT2p6"), (5, "DT5"), (10, "DT10"), (20, "DT20")]
    return trend("Deep N-wells: breakdown against the distance to the P+ "
                 "ring", "distance from the well edge to the P+ ring (µm)",
                 [(x, f"{x:g}") for x, _ in pts],
                 fams(pts, ("AL", "AD", "BL", "BD")))


def large():
    """Capacitance of CVN and CVN2 from the published N-well model."""
    ca, cp = 1.4914e-4, 5.8719e-10
    w, h = 640, 400
    ax = Axes(80, 44, 400, 270, (0, 10), (0, 7), False, False)
    b = [text(20, 24, "Large N-wells: capacitance expected from the "
              "published model", anchor="start", weight="bold")]
    b += ax.frame([(v, str(v)) for v in range(0, 11, 2)],
                  [(v, str(v)) for v in range(0, 8)],
                  "reverse voltage (V)", "capacitance (pF)")
    for k, (name, half, col) in enumerate((("CVN", 100, COLOUR["BL"]),
                                           ("CVN2 and CVNA", 50,
                                            COLOUR["AL"]))):
        area, per = ph.octagon(half, 20)

        def c(v, area=area, per=per):
            return (ph.c_junction(ca * area * 1e-12, 0.43905, 0.30525, v)
                    + ph.c_junction(cp * per * 1e-6, 0.48991, 0.21757, v)
                    ) * 1e12

        b.append(ax.curve(c, 0, 10, stroke=col, width=2.2))
        b.append(text(ax.x0 + ax.w + 12, ax.px(10, c(10))[1] + 4, name,
                      anchor="start", size=11, fill=col))
    b.append(text(20, h - 28, "Area part with grading 0.305 and edge part "
                  "with grading 0.218, from the N-well diode model.",
                  anchor="start", size=11))
    b.append(text(20, h - 12, "CVNA follows the CVN2 curve if the NAT layer "
                  "changes nothing at its edge.", anchor="start", size=11))
    return svg(w, h, b)


_BV = ("predicted breakdown voltage, the lower of the straight-edge and "
       "corner values, against ")
_END = (", one curve per process, with dashed lines at the published 14 V "
        "and at 57 V and an open triangle where a sweep ended without "
        "breakdown")
ALT = {
    "surround": _BV + "the distance from the well edge to the P+ ring, "
                "from 1 µm to 20 µm" + _END,
    "corners": _BV + "the nominal corner radius, 0, 2, 4, 8 and 15 µm, "
               "for plain wells and for wells under NAT" + _END,
    "pwell": _BV + "the distance at which the drawn P-well starts, from "
             "0 µm to 10 µm" + _END,
    "nat": _BV + "the distance at which the NAT layer starts, 0.6 µm, "
           "1 µm, 2 µm and 4 µm" + _END,
    "dualgate": _BV + "the plain well with the 6 V area over the whole "
                "structure, the well only and the termination only, the "
                "well against a drawn P-well and the well under NAT, each "
                "beside its twin in the 3.3 V area" + _END,
    "plates": _BV + "plate length from 1 µm to 15 µm, with separate curves "
              "for polysilicon, Metal1 and Metal2 plates" + _END,
    "natplates": _BV + "plate length from 3 µm to 15 µm under NAT, with "
                 "separate curves for Metal1 and Metal2" + _END,
    "rings": _BV + "the gap from the well to ring 1, from 1.4 µm to 3 µm, "
             "with separate curves for one, three and five rings" + _END,
    "natrings": _BV + "the number of floating rings under NAT, one to "
                "five" + _END,
    "contact": _BV + "the gap from the well to the contacted ring 1, from "
               "2 µm to 8 µm with a step at 6.5 µm, plain and under NAT, "
               "with ring 1 floating" + _END,
    "gated": _BV + "six of the eight gated diodes, the two copies left "
             "out, with the plate joined to the well and with the plate at "
             "0 V" + _END,
    "dnw": _BV + "the distance from the edge of the deep N-well to the P+ "
           "ring, from 2.6 µm to 20 µm" + _END,
    "large": "the capacitance of the N-wells 200 µm and 100 µm across "
             "against reverse voltage from 0 V to 10 V, computed "
             "from the published junction model",
}

FIGURES = {"surround": surround, "corners": corners, "pwell": pwell,
           "nat": nat, "dualgate": dualgate, "plates": plates,
           "natplates": natplates, "rings": rings, "natrings": natrings,
           "contact": contact, "gated": gated, "dnw": dnw, "large": large}

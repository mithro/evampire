"""Draw the structure figures of the test-structures page.

hvt-site.svg      one site in plan view, to scale: structure, lead, pad
                  and substrate bus.
hvt-section.svg   the reference structure NT20 in cross-section.
hvt-<group>.svg   what varies in each group of structures, and
                  hvt-corners.svg the corner and size series.

Every dimension comes from silicon/hvtest/structures.json and the site
constants of the layout generator's chip.py, repeated in SITE. figures.py
calls this module; it writes no files itself.

SPDX-License-Identifier: Apache-2.0
"""

import tdkit
from tdkit import PWELL, Section, num, plan
from svgdraw import (ARROW, GREY, INK, METAL, NWELL, POLY, PPLUS, line,
                     rect, svg, text)

# chip.py: site pitch, pad side and opening, bus width, structure centre and
# pad centre measured from the west edge of the site.
SITE = {"w": 300.0, "h": 150.0, "pad": 100.0, "open": 90.0, "bus": 6.0,
        "cx": 72.0, "px": 230.0, "lead": 6.0, "margin": 3.0}

STRUCTS, MAN = tdkit.load()


def block_half(p):
    return p["half"] + p["term"] + p["ncomp_w"] + SITE["margin"]


def site():
    """One standard site and the second pad of a two-pad structure."""
    s = 1.5
    w, h = 640, 530
    x0, y0 = 20, 40 + 2 * SITE["h"] * s    # south-west corner of the lower site
    p = STRUCTS["NR1S2"]
    b = [ARROW]
    b.append(text(20, 24, "One site, 300 µm × 150 µm, and the site above it "
                  "used by a second pad", anchor="start", weight="bold"))
    for k in (0, 1):
        b.append(rect(x0, y0 - (k + 1) * SITE["h"] * s, SITE["w"] * s,
                      SITE["h"] * s, "none", stroke=GREY, dash="4 4"))
    cx, cy = x0 + SITE["cx"] * s, y0 - SITE["h"] * s / 2
    bh = block_half(p) * s
    b.append(rect(cx - bh, cy - bh, 2 * bh, 2 * bh, "#f4f4f4", stroke=GREY,
                  dash="2 3"))
    b.append(rect(x0, y0 - 2 * SITE["h"] * s, SITE["bus"] * s,
                  2 * SITE["h"] * s, METAL))
    b.append(rect(x0, cy - 3, cx - (p["half"] + p["term"]) * s - x0, 6,
                  METAL))
    b += plan(p, cx, cy, s)
    px = x0 + SITE["px"] * s
    half_pad = SITE["pad"] * s / 2
    lead_x = cx + (p["half"] - p["inset"] - p["ncomp_w"] / 2) * s
    b.append(rect(lead_x, cy - SITE["lead"] * s / 2, px - half_pad - lead_x,
                  SITE["lead"] * s, METAL))
    for k, label in ((0, "well pad"), (1, "second pad")):
        py = cy - k * SITE["h"] * s
        b.append(rect(px - half_pad, py - half_pad, 2 * half_pad,
                      2 * half_pad, METAL))
        o = SITE["open"] * s / 2
        b.append(rect(px - o, py - o, 2 * o, 2 * o, "#c4ccd4", stroke=INK,
                      dash="3 3"))
        b.append(text(px, py - 4, label, size=13, weight="bold"))
        b.append(text(px, py + 14, "100 µm Metal5,", size=12))
        b.append(text(px, py + 30, "90 µm opening", size=12))
    # the second lead: Metal2 north from ring 1, then east
    ay = cy - SITE["h"] * s
    ring_y = cy - (p["half"] + p["rings"][0][0] + 1.0) * s
    b.append(rect(cx - 2.4, ay - 2.4, 4.8, ring_y - ay + 2.4, "#6f7d8c",
                  stroke="none"))
    b.append(rect(cx - 2.4, ay - 2.4, px - half_pad - cx + 6, 4.8, "#6f7d8c",
                  stroke="none"))
    b.append(text(cx + 8, ay + 18, "Metal2 lead from", anchor="start",
                  size=12))
    b.append(text(cx + 8, ay + 34, "ring 1 or the plate", anchor="start",
                  size=12))
    b.append(text(x0 + 18, y0 - 2 * SITE["h"] * s + 40, "Metal1",
                  anchor="start", size=12))
    b.append(text(x0 + 18, y0 - 2 * SITE["h"] * s + 56, "substrate bus",
                  anchor="start", size=12))
    b.append(text(x0 + 14, cy + bh + 16, "fill blocked inside the dotted "
                  "square", anchor="start", size=12))
    b.append(text(lead_x + 60, cy - 12, "Metal5 lead", anchor="start",
                  size=12))
    ya = y0 + 16
    b.append(line(x0 + 1, ya, x0 + SITE["w"] * s - 1, ya, marker=True,
                  start=True, width=1.2))
    b.append(text(x0 + SITE["w"] * s / 2, ya + 16, "300 µm", size=12))
    xa = x0 + SITE["w"] * s + 12
    b.append(line(xa, y0 - 1, xa, y0 - SITE["h"] * s + 1, marker=True,
                  start=True, width=1.2))
    b.append(text(xa + 6, y0 - SITE["h"] * s / 2 + 4, "150", anchor="start",
                  size=12))
    b.append(text(w - 6, 24, "north ↑", anchor="end", size=12, fill=GREY))
    return svg(w, h, b)


def section():
    """NT20 in cross-section with every part named."""
    p = STRUCTS["NT20"]
    w, h = 640, 330
    sec = Section(p, 30, 150, 580)
    b = [ARROW]
    b.append(text(20, 24, "Cross-section along a radius of NT20, to scale "
                  "along the surface only", anchor="start", weight="bold"))
    b += sec.silicon() + sec.metal()
    b.append(text(sec.x(9), 150 - 12, "trench oxide, 0.32 µm", size=12))
    b.append(text(sec.x(-3) + 6, 150 - 39, "+V", anchor="start", size=12,
                  weight="bold"))
    b.append(text(sec.x(9), 150 - 50, "dielectric: 0.86 µm to Metal1, "
                  "5.76 µm to Metal5", size=12))
    b += sec.dim(-p["inset"], 0, "2", 0)
    b += sec.dim(0, p["term"], "termination zone, 20 µm", 0)
    b += sec.dim(p["term"], p["term"] + p["ncomp_w"], "2", 0)
    b.append(text(sec.x(0), 150 + sec.DEPTH + 62, "well edge", size=12))
    b.append(line(sec.x(0), 150 + sec.DEPTH + 48, sec.x(0),
                  150 + sec.DEPTH + 34, width=1, marker=True))
    return svg(w, h, b)


def panels(title, rows, height=250, top=118, legend=()):
    """A figure of stacked cross-sections. rows: (name, caption, pwell
    spans, dims, lead) with dims as (a, b, label)."""
    w = 640
    h = 40 + height * len(rows) + (22 if legend else 0)
    b = [ARROW, text(20, 24, title, anchor="start", weight="bold")]
    right = max(STRUCTS[r[0]]["term"] for r in rows) + 5.0
    for k, (name, caption, pwell, dims, lead) in enumerate(rows):
        y0 = 40 + k * height + top
        p = STRUCTS[name]
        sec = Section(p, 30, y0, 580, right=right)
        b.append(text(30, y0 - top + 16, f"{name}: {caption}",
                      anchor="start", size=13))
        b += sec.silicon(pwell) + sec.nat() + sec.metal(lead)
        for a, e, label in dims:
            b += sec.dim(a, e, label)
    x = 30
    for fill, label in legend:
        b.append(rect(x, h - 20, 16, 12, fill))
        b.append(text(x + 22, h - 9, label, anchor="start", size=12))
        x += 40 + 7 * len(label)
    return svg(w, h, b)


def surround():
    w, h = 640, 300
    p = STRUCTS["NT5"]
    b = [ARROW, text(20, 24, "Distance from the well edge to the P+ ring "
                     "(T)", anchor="start", weight="bold")]
    sec = Section(p, 30, 150, 580, right=12.0)
    b.append(text(30, 56, "NT5 in cross-section: the P+ ring 5 µm from "
                  "the well edge", anchor="start"))
    b += sec.silicon() + sec.metal(False)
    b += sec.dim(0, p["term"], "T = 1, 2, 3, 5, 10 or 20 µm")
    return svg(w, h, b)


def corners():
    """The corner series and the size series in plan, to one scale."""
    w, h = 640, 560
    s = 1.6
    b = [ARROW, text(20, 24, "Corner radius (C) and size of the well, in "
                     "plan view to one scale", anchor="start",
                     weight="bold")]
    b.append(text(20, 52, "Corner series: well 30 µm across", anchor="start",
                  size=13))
    for k, name in enumerate(("NC0", "NC2", "NC4", "NT20", "NC15")):
        q = STRUCTS[name]
        cx = 72 + k * 124
        b += plan(q, cx, 135, s)
        b.append(text(cx, 216, name, size=12, weight="bold"))
        b.append(text(cx, 232, f"C = {num(q['corner'])} µm", size=12))
    b.append(text(20, 270, "Size series: corner radius 8 µm", anchor="start",
                  size=13))
    for name, cx in (("NH10", 90), ("NT20", 240), ("NH35", 450)):
        q = STRUCTS[name]
        r = (q["half"] + q["term"] + q["ncomp_w"]) * s
        b += plan(q, cx, 390, s)
        b.append(text(cx, 390 + r + 16, name, size=12, weight="bold"))
        b.append(text(cx, 390 + r + 32, f"{num(2 * q['half'])} µm across",
                      size=12))
    b.append(text(w - 8, 270, "N+ ring inside the well, P+ ring outside",
                  anchor="end", size=12, fill=GREY))
    return svg(w, h, b)


def pwell():
    far = STRUCTS["NW0"]["term"] + 3.0  # P+ ring plus 1 um, as drawn
    return panels(
        "A drawn P-well that starts a set distance W from the well edge",
        [("NW0", "the drawn P-well touches the well", [(0, far, "drawn "
          "P-well")], [], False),
         ("NW3", "the drawn P-well starts 3 µm out", [(3, far, "drawn "
          "P-well")], [(0, 3, "W = 3")], False)],
        height=215, top=70, legend=((PWELL, "P-well drawn on the layout"),))


def nat():
    return panels(
        "The NAT layer, which marks silicon that receives no P-well",
        [("NA0p6", "NAT from 0.6 µm, the nearest that rule NAT.3 allows",
          [], [(0, 0.6, "0.6")], False),
         ("NA4", "NAT from 4 µm: a wider strip of silicon without NAT",
          [], [(0, 4, "A = 4")], False)],
        height=215, top=70)


def natplates():
    return panels(
        "Metal plates over the NAT layer; no polysilicon may lie under NAT",
        [("NAM1_6", "NAT from 0.6 µm under a Metal1 plate 6 µm long", [],
          [(0, 6, "M1 = 6")], False),
         ("NAM12", "stepped: Metal1 to 5 µm and Metal2 to 9 µm over NAT",
          [], [(0, 9, "5 and 9 µm")], False)],
        height=230, top=96, legend=((METAL, "metal"),))


def natrings():
    p = STRUCTS["NAR3_2"]
    g = [r[0] for r in p["rings"]]
    return panels(
        "Floating rings under NAT, which is cut 0.6 µm clear of every ring",
        [("NAR1_2", "one ring 2 µm from the well, NAT in strips", [],
          [(0, 2, "2 µm")], False),
         ("NAR3_2", f"three rings, gaps {num(g[0])}, {num(g[1])} and "
          f"{num(g[2])} µm, NAT in strips", [], [(0, g[0], f"{num(g[0])} µm")],
          False)],
        height=215, top=70, legend=((NWELL, "N-well"), (PPLUS, "P+ ring")))


def contact():
    """NR1S5 and NAR1S5, with the Metal2 lead from the contact on ring 1."""
    w, height, top = 640, 215, 70
    rows = (("NR1S5", "ring 1 at 5 µm, its contact on a Metal2 lead"),
            ("NAR1S5", "the same gap with NAT in strips"))
    h = 40 + height * len(rows) + 22
    b = [ARROW, text(20, 24, "A contacted ring: ring 1 brought out to a "
                     "second pad", anchor="start", weight="bold")]
    right = max(STRUCTS[n]["term"] for n, _ in rows) + 5.0
    for k, (name, caption) in enumerate(rows):
        y0 = 40 + k * height + top
        p = STRUCTS[name]
        sec = Section(p, 30, y0, 580, right=right)
        b.append(text(30, y0 - top + 16, f"{name}: {caption}",
                      anchor="start", size=13))
        b += sec.silicon() + sec.nat() + sec.metal(False)
        g, rw = p["rings"][0]
        xr = sec.x(g + rw / 2)
        b.append(rect(xr - 2, y0 - 34, 4, 34, "#6f7d8c", stroke="none"))
        b.append(text(xr + 8, y0 - 22, "Metal2 lead to the second pad",
                      anchor="start", size=12))
        b += sec.dim(0, g, f"{num(g)} µm")
    x = 30
    for fill, label in ((NWELL, "N-well"), (PPLUS, "P+ ring")):
        b.append(rect(x, h - 20, 16, 12, fill))
        b.append(text(x + 22, h - 9, label, anchor="start", size=12))
        x += 40 + 7 * len(label)
    return svg(w, h, b)


def dualgate():
    """NT20V, NT20Vw and NT20Vt: where the layer of the 6 V area lies."""
    w, height, top = 640, 175, 64
    rows = ("NT20V", "NT20Vw", "NT20Vt")
    what = {True: "over the whole structure",
            "well": "over the well and 0.5 µm beyond its edge",
            "term": "over the termination, from 0.5 µm beyond the edge"}
    h = 40 + height * len(rows) + 10
    b = [ARROW, text(20, 24, "Where the layer of the 6 V area (Dualgate) "
                     "lies", anchor="start", weight="bold")]
    for k, name in enumerate(rows):
        p = STRUCTS[name]
        y0 = 40 + k * height + top
        sec = Section(p, 30, y0, 580)
        b.append(text(30, y0 - top + 16, f"{name}: {what[p['dualgate']]}",
                      anchor="start", size=13))
        b += sec.silicon() + sec.metal(False)
        a0, a1 = {True: (sec.left, sec.right), "well": (sec.left, 0.5),
                  "term": (0.5, sec.right)}[p["dualgate"]]
        b.append(rect(sec.x(a0), y0 - 8, (a1 - a0) * sec.s, 70, "none",
                      stroke=INK, dash="5 3"))
        b.append(text(sec.x((a0 + a1) / 2), y0 + 80, "6 V area", size=12))
    return svg(w, h, b)


def dnw():
    return panels(
        "A deep N-well in place of the N-well",
        [("DT20", "P+ ring 20 µm from the edge of the deep N-well", [],
          [(0, 20, "T = 2.6, 5, 10 or 20 µm")], False),
         ("DAo1", "the NAT layer overlaps the edge of the deep N-well by "
          "1 µm", [], [(-1, 0, "1")], False)],
        height=215, top=70)


def plates():
    return panels(
        "Field plates tied to the well: polysilicon, Metal1, Metal2 and "
        "stepped",
        [("NP2", "polysilicon on the trench oxide, 2 µm beyond the edge",
          [], [(0, 2, "P = 2")], False),
         ("NM1_6", "Metal1, 6 µm beyond the edge", [],
          [(0, 6, "M1 = 6")], False),
         ("NPM12", "stepped: polysilicon 2 µm, Metal1 5 µm, Metal2 9 µm",
          [], [(0, 9, "2, 5 and 9 µm")], False)],
        height=240, top=96,
        legend=((POLY, "polysilicon"), (METAL, "metal")))


def rings():
    p = STRUCTS["NR3_2"]
    g = [r[0] for r in p["rings"]]
    return panels(
        "Floating N-well rings between the well and the P+ ring",
        [("NR1_2", "one ring, 2 µm wide, 2 µm from the well", [],
          [(0, 2, "2 µm")], False),
         ("NR3_2", f"three rings, gaps {num(g[0])}, {num(g[1])} and "
          f"{num(g[2])} µm", [], [(0, g[0], f"{num(g[0])} µm"),
                                  (g[0] + 2, g[0] + 2 + g[1],
                                   f"{num(g[1])} µm")],
          False)],
        height=215, top=70, legend=((NWELL, "N-well"), (PPLUS, "P+ ring")))


def gated():
    w, h = 640, 300
    p = STRUCTS["NGM1"]
    sec = Section(p, 30, 150, 580)
    b = [ARROW, text(20, 24, "NGM1: a Metal1 plate over the well edge with "
                     "its own pad", anchor="start", weight="bold")]
    b += sec.silicon() + sec.metal(True)
    xm = sec.x(2.5)
    b.append(rect(xm - 2, 150 - 60, 4, 24, "#6f7d8c", stroke="none"))
    b.append(rect(xm - 2, 150 - 66, 90, 6, "#6f7d8c", stroke="none"))
    b.append(text(xm + 94, 150 - 60, "Metal2 lead to the plate pad",
                  anchor="start", size=12))
    b.append(text(sec.x(-3) + 6, 150 - 39, "+V", anchor="start", size=12,
                  weight="bold"))
    b += sec.dim(0, p["plates"]["m1"], "plate, 6 µm beyond the edge")
    return svg(w, h, b)


def large():
    """The large wells and the open reference, in plan to one scale, in
    the two bands of the die."""
    w, h = 640, 560
    s = 0.42
    b = [ARROW, text(20, 24, "Large wells and the open reference, to one "
                     "scale", anchor="start", weight="bold")]
    bands = (("Band 2, north", 150, (("CVD2", "deep N-well"),
                                     ("CVN3", "no NAT"),
                                     ("CVNA3", "NAT"), ("CVNb", "copy"),
                                     ("CVNV", "6 V area"),
                                     ("CVNAb", "NAT, copy"))),
             ("Band 1, south", 410, (("CVN", "no NAT"),
                                     ("CVD", "deep N-well"),
                                     ("CVN2", "no NAT"), ("CVNA", "NAT"),
                                     ("CVNA2", "NAT"))))
    for title, cy, wells in bands:
        b.append(text(20, cy - 70, title, anchor="start", size=13))
        x = 24
        for name, note in wells:
            p = STRUCTS[name]
            r = (p["half"] + p["term"] + p["ncomp_w"]) * s
            cx = x + r
            b += plan(p, cx, cy, s)
            b.append(text(cx, cy + 66, name, size=11, weight="bold"))
            b.append(text(cx, cy + 82, f"{num(2 * p['half'])} µm", size=11))
            b.append(text(cx, cy + 98, note, size=11))
            x = cx + max(r, 26) + 14
    ox, oy = 470, 410
    b.append(rect(ox, oy - 1.5, 30, 3, METAL))
    b.append(rect(ox + 30, oy - 21, 42, 42, METAL))
    b.append(text(ox + 51, oy + 4, "pad", size=11))
    b.append(text(ox + 40, oy + 66, "OPEN, OPENb", size=11, weight="bold"))
    b.append(text(ox + 40, oy + 82, "lead and pad,", size=11))
    b.append(text(ox + 40, oy + 98, "no well", size=11))
    return svg(w, h, b)


FIGURES = {"hvt-site.svg": site, "hvt-section.svg": section,
           "hvt-surround.svg": surround, "hvt-pwell.svg": pwell,
           "hvt-corners.svg": corners, "hvt-nat.svg": nat,
           "hvt-natplates.svg": natplates, "hvt-natrings.svg": natrings,
           "hvt-contact.svg": contact, "hvt-dualgate.svg": dualgate,
           "hvt-dnw.svg": dnw, "hvt-plates.svg": plates,
           "hvt-rings.svg": rings, "hvt-gated.svg": gated,
           "hvt-large.svg": large}

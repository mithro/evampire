"""Draw the floor plan of the test die from manifest.json, in two halves.

hvt-floorplan.svg        the southern half: the identification cells in
                         the south-west corner, the substrate pads along
                         the south edge and rows 0 to 13 of the sites.
hvt-floorplan-north.svg  the northern half: rows 14 to 27 and the two
                         bands of large wells with their substrate pads.
hvt-id-cells.svg         the south-west corner: the identification cells,
                         the substrate bus round them and the first site.

Every structure, pad and substrate pad is drawn at its position, with the
groups coloured. The die is 5122 µm tall, so one figure at a scale that
leaves the names legible would be too tall for a page; the halves share
one scale. figures.py calls this module; it writes no files itself.

SPDX-License-Identifier: Apache-2.0
"""

import tdkit
from svgdraw import GREY, INK, METAL, NWELL, PPLUS, line, rect, svg, text

S = 0.22               # pixels per micrometre
X0 = 14                # west edge of the die on the page
SPLIT = 2320.0         # µm: between rows 13 and 14
SUB = "#7fa7d6"
IDCELL = "#b8b8b8"
ID_LABEL = {"qrcode_id": "QR", "shuttle_id": "shuttle", "project_id": "project"}
COLOUR = {"surround": "#fbd9b5", "corners": "#f3c08a", "pwell": "#aac6e6",
          "nat": "#bfe3c8", "dnw": "#f5b46e", "dualgate": "#d8d8d8",
          "plates": "#c9a0dc", "natplates": "#9fd3b0", "rings": "#f6d5d1",
          "natrings": "#d6eec0", "contact": "#f0a8a0", "gated": "#ffe98a",
          "large": "#e0c9a6", "open": "#ffffff"}


def fit(name):
    """Font size of a pad name: smaller for the long ones, so that the names
    of neighbouring sites do not touch."""
    return 10 if len(name) <= 7 else 8.5 if len(name) <= 8 else 7.5


def half(north):
    structs, man = tdkit.load()
    dw, dh = man["die"]
    y_lo, y_hi = (SPLIT, dh) if north else (0.0, SPLIT)
    top = 46
    w = int(X0 + dw * S + 46)
    legend_rows = (len(COLOUR) + (1 if north else 2) + 2) // 3
    h = int(top + (y_hi - y_lo) * S + 30 + 18 * legend_rows + 24)

    def px(x, y):
        return X0 + x * S, top + (y_hi - y) * S

    def inside(y):
        return y_lo <= y < y_hi

    title = ("Northern half: rows 14 to 27 and the large wells" if north
             else "Southern half: substrate pads and rows 0 to 13")
    b = [text(X0, 18, title, anchor="start", weight="bold", size=12),
         text(X0, 34, "North up; x and y in µm from the south-west corner",
              anchor="start", size=11, fill=GREY)]
    b.append(rect(X0, top, dw * S, (y_hi - y_lo) * S, "#fafafa"))
    pad = 100 * S
    for site in man["sites"]:
        if not inside(site["pad"][1]):
            continue
        name = site["name"]
        p = structs[name]
        key = tdkit.group_of(name, p)
        cx, cy = px(*site["centre"])
        r = (p["half"] + p["term"] + p["ncomp_w"]) * S
        if p["kind"] != "open":
            b.append(rect(cx - r, cy - r, 2 * r, 2 * r, COLOUR[key]))
        x, y = px(*site["pad"])
        b.append(rect(cx, cy - 0.7, x - cx, 1.4, METAL, stroke="none"))
        b.append(rect(x - pad / 2, y - pad / 2, pad, pad, COLOUR[key]))
        b.append(text(x, y - pad / 2 - 3, name, size=fit(name)))
        if "aux_pad" in site:
            x, y = px(*site["aux_pad"])
            b.append(rect(x - pad / 2, y - pad / 2, pad, pad, COLOUR[key],
                          dash="3 2"))
            aux = f"{name}.{site['aux_role'][0].upper()}"
            b.append(text(x, y - pad / 2 - 3, aux, size=fit(aux)))
    k = 0
    for n, (x, y) in enumerate(man["sub_pads"]):
        if not inside(y):
            continue
        x, y = px(x, y)
        b.append(rect(x - pad / 2, y - pad / 2, pad, pad, SUB))
        b.append(text(x, y - pad / 2 - 2, f"SUB{n + 1}", size=10))
        k += 1
    for cell in man["id_cells"]:
        x0, y0, x1, y1 = cell["bbox"]
        if not inside(y0):
            continue
        (ax, ay), (bx, by) = px(x0, y1), px(x1, y0)
        b.append(rect(ax, ay, bx - ax, by - ay, IDCELL))
        label = ID_LABEL[cell["name"].rsplit("__", 1)[1]]
        tall = by - ay > 1.5 * (bx - ax)
        b.append(text((ax + bx) / 2 - (3 if tall else 0),
                      (ay + by) / 2 + (0 if tall else 3), label, size=8,
                      rotate=90 if tall else None))
    for v in range(0, int(dw) + 1, 500):
        x, y = px(v, y_lo)
        b.append(text(x, y + 13, str(v), size=10, fill=GREY))
    for v in range(0, int(dh) + 1, 500):
        if inside(v) or (v == int(y_lo) and v):
            x, y = px(dw, v)
            b.append(text(x + 4, y + 3, str(v), anchor="start", size=10,
                          fill=GREY))
    titles = {key: t for key, t, _ in tdkit.GROUPS}
    y = top + (y_hi - y_lo) * S + 34
    items = [(COLOUR[key], titles[key], None) for key in COLOUR]
    items.append((SUB, "Substrate pad", None))
    if not north:
        items.append((IDCELL, "Identification cell", None))
    for k, (fill, label, _) in enumerate(items):
        x = X0 + (k % 3) * 146
        yy = y + (k // 3) * 18
        b.append(rect(x, yy - 10, 12, 10, fill, stroke=INK))
        b.append(text(x + 16, yy, label, anchor="start", size=10))
    b.append(text(X0, y + 18 * legend_rows + 6, "Dashed: second pads, .R "
                  "for ring 1 and .G for the plate.", anchor="start",
                  size=10))
    return svg(w, h, b)


def corner():
    """The south-west corner of the die, 700 um by 520 um. The boxes of the
    identification cells and the pads come from manifest.json; the bus, the
    strap and the fill block repeat the dimensions of silicon/hvtest/chip.py
    and idcells.py."""
    structs, man = tdkit.load()
    s, top, wx, wy = 0.9, 44, 700.0, 520.0
    clear, ndmy_space, bus, seal = 5.0, 20.0, 6.0, 26.0
    cells = {c["name"].rsplit("__", 1)[1]: c["bbox"] for c in man["id_cells"]}
    sx0, sy0, sx1, sy1 = cells["shuttle_id"]
    id_x, id_y = sx1 + clear, sy1 + clear
    site = next(v for v in man["sites"] if v["name"] == "NR1S2")
    p = structs["NR1S2"]
    cx, cy = site["centre"]
    ring = p["half"] + p["term"] + p["ncomp_w"]
    bh = ring + 3.0
    y_bus = 190.0

    def px(x, y):
        return X0 + x * s, top + (wy - y) * s

    def box(x0, y0, x1, y1, fill, **kw):
        (ax, ay), (bx, by) = px(x0, y1), px(x1, y0)
        return rect(ax, ay, bx - ax, by - ay, fill, **kw)

    b = [text(X0, 18, "South-west corner: identification cells and "
              "substrate bus", anchor="start", weight="bold", size=12),
         text(X0, 34, "North up; x and y in µm from the south-west corner",
              anchor="start", size=11, fill=GREY),
         box(0, 0, wx, wy, "#fafafa"),
         box(0, 0, seal, wy, "#e4e4e4", stroke="none"),
         box(0, 0, wx, seal, "#e4e4e4", stroke="none")]
    b.append(text(px(330, 9)[0], px(330, 9)[1], "seal ring, 26 µm wide",
                  size=10, fill=GREY))
    for x0, y0, x1, y1 in cells.values():       # the 5 um kept clear
        b.append(box(x0 - clear, max(y0 - clear, seal), x1 + clear,
                     y1 + clear, "none", stroke=GREY, dash="3 2"))
    # the NDMY that NR1S2 keeps, and the outline of its whole fill block
    b.append(box(sx1 + ndmy_space, cy - bh, cx + bh, cy + bh, "#e3efd3",
                 stroke="none"))
    b.append(box(cx - bh, cy - bh, cx + bh, cy + bh, "none", stroke=GREY))
    # Metal1: south bus, strap, the jog and the two column buses
    for x0, y0, x1, y1 in ((id_x, y_bus - bus, wx, y_bus),
                           (id_x, y_bus - bus, id_x + 3.5, id_y + bus),
                           (60, id_y, id_x + 3.5, id_y + bus),
                           (60, id_y, 60 + bus, wy),
                           (360, y_bus, 360 + bus, wy),
                           (660, y_bus, 660 + bus, wy),
                           (id_x, cy - 1.5, cx - ring + 2, cy + 1.5)):
        b.append(box(x0, y0, x1, y1, METAL, stroke="none"))
    b.append(box(cx - ring, cy - ring, cx + ring, cy + ring, "none",
                 stroke=PPLUS))
    b.append(box(cx - p["half"], cy - p["half"], cx + p["half"],
                 cy + p["half"], NWELL))
    for name, bb in cells.items():
        b.append(box(*bb, IDCELL))
        (ax, ay), (bx, by) = px(bb[0], bb[3]), px(bb[2], bb[1])
        tall = by - ay > 1.5 * (bx - ax)
        b.append(text((ax + bx) / 2 - (4 if tall else 0),
                      (ay + by) / 2 + (0 if tall else 4), name, size=11,
                      rotate=90 if tall else None))
    pad = 100.0
    for label, (x, y), fill in (
            ("NR1S2", site["pad"], COLOUR["contact"]),
            ("NR1S2.R", site["aux_pad"], COLOUR["contact"]),
            ("SUB1", man["sub_pads"][0], SUB), ("SUB2", man["sub_pads"][1], SUB)):
        if fill == SUB:                         # the stack up to the south bus
            b.append(box(x - 10, y, x + 10, y_bus, SUB, stroke="none"))
        else:                                   # the lead from the structure
            b.append(box(cx, y - 0.8, x, y + 0.8, METAL, stroke="none"))
            b.append(box(cx - 0.8, cy, cx + 0.8, y, METAL, stroke="none"))
        b.append(box(x - pad / 2, y - pad / 2, x + pad / 2, y + pad / 2, fill))
        b.append(text(*px(x, y - 4), label, size=11))
    # the 20 um between the NDMY of the shuttle cell and that of NR1S2
    (ax, ay), (bx, _) = px(sx1, cy + bh + 12), px(sx1 + ndmy_space, 0)
    b.append(line(ax, ay, bx, ay, width=1))
    b.append(line(ax, ay - 4, ax, ay + 4, width=1))
    b.append(line(bx, ay - 4, bx, ay + 4, width=1))
    b.append(text(bx + 5, ay + 4, "20 µm without NDMY", anchor="start",
                  size=10))
    for label, x, y in (("strap, 3.5 µm wide", id_x + 9, 222),
                        ("south bus", 250, 196),
                        ("bus of column 1", 70, 470),
                        ("bus of column 2", 370, 215),
                        ("fill block of NR1S2", cx - bh + 2, cy - bh - 12)):
        b.append(text(*px(x, y), label, anchor="start", size=10))
    for v in range(0, int(wx) + 1, 100):
        x, y = px(v, 0)
        b.append(text(x, y + 13, str(v), size=10, fill=GREY))
    for v in range(100, int(wy) + 1, 100):
        x, y = px(wx, v)
        b.append(text(x + 4, y + 3, str(v), anchor="start", size=10,
                      fill=GREY))
    y = top + wy * s + 36
    items = [(IDCELL, "Identification cell"), (METAL, "Metal1 substrate bus"),
             (SUB, "Substrate pad"), (COLOUR["contact"], "Pad of NR1S2"),
             ("#e3efd3", "NDMY of NR1S2"), (NWELL, "N-well of NR1S2")]
    for k, (fill, label) in enumerate(items):
        x = X0 + (k % 3) * 200
        yy = y + (k // 3) * 18
        b.append(rect(x, yy - 10, 12, 10, fill, stroke=INK))
        b.append(text(x + 16, yy, label, anchor="start", size=10))
    b.append(text(X0, y + 42, "Dashed: the 5 µm kept clear round each cell. "
                  "Blue outline: the P+ ring of NR1S2.", anchor="start",
                  size=10))
    return svg(int(X0 + wx * s + 40), int(y + 54), b)


FIGURES = {"hvt-floorplan.svg": lambda: half(False),
           "hvt-floorplan-north.svg": lambda: half(True),
           "hvt-id-cells.svg": corner}

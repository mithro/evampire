"""Draw the floor plan of the test die from manifest.json, in two halves.

hvt-floorplan.svg        the southern half: the substrate pads along the
                         south edge and rows 0 to 13 of the sites.
hvt-floorplan-north.svg  the northern half: rows 14 to 27 and the two
                         bands of large wells with their substrate pads.

Every structure, pad and substrate pad is drawn at its position, with the
groups coloured. The die is 5122 µm tall, so one figure at a scale that
leaves the names legible would be too tall for a page; the halves share
one scale. figures.py calls this module; it writes no files itself.

SPDX-License-Identifier: Apache-2.0
"""

import tdkit
from svgdraw import GREY, INK, METAL, rect, svg, text

S = 0.22               # pixels per micrometre
X0 = 14                # west edge of the die on the page
SPLIT = 2320.0         # µm: between rows 13 and 14
SUB = "#7fa7d6"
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
    legend_rows = (len(COLOUR) + 1 + 2) // 3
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
    for k, (fill, label, _) in enumerate(items):
        x = X0 + (k % 3) * 146
        yy = y + (k // 3) * 18
        b.append(rect(x, yy - 10, 12, 10, fill, stroke=INK))
        b.append(text(x + 16, yy, label, anchor="start", size=10))
    b.append(text(X0, y + 18 * legend_rows + 6, "Dashed: second pads, .R "
                  "for ring 1 and .G for the plate.", anchor="start",
                  size=10))
    return svg(w, h, b)


FIGURES = {"hvt-floorplan.svg": lambda: half(False),
           "hvt-floorplan-north.svg": lambda: half(True)}

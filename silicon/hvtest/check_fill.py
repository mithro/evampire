"""Check that the dummy fill stays out of the structures and the identification cells.

    uv run --with klayout python silicon/hvtest/check_fill.py FILLED.gds MANIFEST.json

FILLED.gds is a layout after the PDK's fill script (filled.gds or hvtest.oas of flow.py).
The fill script draws its squares on datatype 4 of COMP, Poly2 and Metal1 to Metal5. The
layout keeps them away with the layers NDMY and PMNDMY, and this script looks at the result
instead of the markers:

  1. no dummy shape of any layer lies inside the fill block of a standard structure (the
     square out to 3 um beyond its P+ ring), or over the termination zone of a large well
     that blocks the fill there;
  2. no dummy Poly2 or metal lies inside the box of an identification cell (the precheck
     writes Metal1 to Metal5 there), and no dummy COMP inside a text cell.

The NDMY of a structure named under "ndmy_trimmed" in the manifest stops short of a text
cell (idcells.py), and the fill script puts dummy COMP in the corners of the strip it
leaves. There the script accepts dummy COMP on two conditions, and reports it as a NOTE:
the squares lie outside the P+ ring that ends the structure (outside the outline of its
drawn COMP), and no closer to drawn COMP than the 3.5 um the fill script keeps (DCF.4).
Dummy shapes of any other layer, or dummy COMP that fails a condition, count as found.
It prints the shapes it finds and exits non-zero if there are any.
"""

from __future__ import annotations

import json
import sys

import klayout.db as kdb

import idcells
import junction
import layers as L

FILL = 4  # datatype of the dummy shapes
DCF4 = 3.5  # um the fill script keeps between dummy COMP and drawn COMP
COMP_POLY = [L.COMP, L.POLY2]
ALL = COMP_POLY + L.METALS


def main(argv):
    layout = kdb.Layout()
    layout.read(argv[0])
    man = json.load(open(argv[1]))
    top, dbu = layout.top_cell(), layout.dbu
    found = 0

    def dummies(what, zone: kdb.Region, layers, trimmed=False):
        nonlocal found
        box = zone.bbox()
        for layer, _ in layers:
            li = layout.find_layer(layer, FILL)
            if li is None:
                continue
            tiles = kdb.Region(top.begin_shapes_rec_overlapping(li, box))
            hit = tiles & zone
            if trimmed and (layer, 0) == L.COMP and not hit.is_empty():
                # whole squares that reach into the zone, against the structure's drawn COMP
                squares = tiles.interacting(zone)
                drawn = kdb.Region(top.begin_shapes_rec_overlapping(layout.find_layer(*L.COMP), box))
                near = squares & drawn.sized(round((DCF4 - 0.01) / dbu))  # as the fill script sizes it
                inside = squares & drawn.hulls()
                if near.is_empty() and inside.is_empty():
                    print(f"NOTE {what}: {squares.count()} dummy COMP square(s) in the corners of "
                          f"the strip without NDMY, at {hit.bbox().to_dtype(dbu)}: outside the "
                          f"P+ ring and {DCF4} um or more from drawn COMP")
                    continue
            if not hit.is_empty():
                found += hit.count()
                print(f"FILL {what}: {hit.count()} shape(s) on {layer}/{FILL} at {hit.bbox().to_dtype(dbu)}")

    def square(cx, cy, half):
        return kdb.Region(kdb.DBox(cx - half, cy - half, cx + half, cy + half).to_itype(dbu))

    blocks = 0
    for s in man["sites"]:
        p = s["params"]
        if not p["block"]:
            continue
        zone = square(*s["centre"], junction.block_half(p))
        if p["block"] == "ring":  # the well itself receives fill
            zone -= square(*s["centre"], p["half"] - 1.0)
        dummies(s["name"], zone, ALL, s["name"] in man.get("ndmy_trimmed", ()))
        blocks += 1
    for c in man.get("id_cells", []):
        zone = kdb.Region(kdb.DBox(*c["bbox"]).to_itype(dbu))
        text_cell = c["name"] in idcells.NDMY_CELLS
        dummies(c["name"], zone, ALL if text_cell else [L.POLY2] + L.METALS)
    print(f"{blocks} fill blocks and {len(man.get('id_cells', []))} identification cells checked, "
          f"{found} dummy shape(s) inside")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

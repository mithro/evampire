"""Assemble the test die: sites of (structure, pad) on a grid, substrate bus, labels.

    uv run --with klayout python silicon/hvtest/chip.py OUT.gds [MANIFEST.json]

The site list comes from structures.py. Each site is a junction cell with its Metal5
pad to the east; the P+ rings join a Metal1 substrate bus that runs up the west side of
every column to substrate pads. The wafer.space identification cells (idcells.py) take the
south-west corner, and the bus and the substrate pads keep clear of them. MANIFEST.json
records every site's name, parameters and pad centre, for the test method, and the boxes
of the identification cells under "id_cells".
"""

from __future__ import annotations

import json
import sys

import klayout.db as kdb

import geom
import idcells
import junction
import layers as L
import structures

DIE_W, DIE_H = 1936.0, 5122.0  # wafer.space slot 0p5x1
EDGE = 60.0  # keep-out from the die edge (seal ring 26 um, guideline 30 um to pads)
PAD = 100.0  # Metal5 pad side
PAD_OPEN = 90.0
SITE_W, SITE_H = 300.0, 150.0  # site pitch
LARGE_BAND = 300.0  # height of one band at the top for wells too big for a site
BUS_W = 6.0
LABEL_H = 20.0  # line height of the Metal5 labels; the capitals are 17.5 um high
# The shuttle ID cell stands on the first column's bus corridor. Substrate metal stays east
# of ID_X and, west of that, north of ID_Y.
ID_X = idcells.BOX[idcells.PREFIX + "shuttle_id"][2] + idcells.CLEAR
ID_Y = idcells.BOX[idcells.PREFIX + "shuttle_id"][3] + idcells.CLEAR
FEED_W = 3.5  # the strap that feeds the first column's bus past the shuttle ID cell


def pad_cell(layout):
    c = layout.create_cell("pad")
    c.shapes(layout.layer(*L.METAL5)).insert(geom.box(-PAD / 2, -PAD / 2, PAD / 2, PAD / 2))
    h = PAD_OPEN / 2
    c.shapes(layout.layer(*L.PAD)).insert(geom.box(-h, -h, h, h))
    return c


def label(top, layout, s, x, y):
    """A Metal5 text label with its lower-left corner at (x, y), kept clear of dummy metal."""
    reg = geom.text(layout, s, LABEL_H, x, y)
    top.shapes(layout.layer(*L.METAL5)).insert(reg)
    box = reg.bbox().enlarged(geom.nm(2.0), geom.nm(2.0))
    top.shapes(layout.layer(*L.PMNDMY)).insert(box)


def place(top, cell, x, y):
    top.insert(kdb.CellInstArray(cell.cell_index(), kdb.Trans(geom.nm(x), geom.nm(y))))


def build(sites, large=()):
    """sites: [(name, params)]; large: bands of [(name, params)], the first band lowest."""
    layout = kdb.Layout()
    layout.dbu = geom.DBU
    top = layout.create_cell("hvtest")
    pad = pad_cell(layout)
    m1, m2, m5 = layout.layer(*L.METAL1), layout.layer(*L.METAL2), layout.layer(*L.METAL5)
    up = layout.create_cell("m2_to_m5")  # via stack from Metal2 to Metal5
    sq = geom.box(-2.0, -2.0, 2.0, 2.0)
    for metal in L.METALS[1:]:
        up.shapes(layout.layer(*metal)).insert(sq)
    for via in L.VIAS[1:]:
        up.shapes(layout.layer(*via)).insert(geom.contacts(sq, junction.VIA, junction.VIA_PITCH, 0.3))
    cols = int((DIE_W - 2 * EDGE) // SITE_W)
    # the bottom strip holds the bus pads, the top band the large structures
    rows = int((DIE_H - 2 * EDGE - 160.0 - LARGE_BAND * len(large)) // SITE_H)
    taken = set()
    manifest = {"die": [DIE_W, DIE_H], "sites": []}
    trimmed = []  # structures whose NDMY fill block is cut back from a text ID cell
    y_bus = EDGE + 130.0
    slot = 0
    for name, params in sites:
        col, row = slot % cols, slot // cols
        two = params.get("sense") or params.get("gate")
        slot += 1
        if two:  # the site above in the same column holds the second pad
            if row % 2 == 1 or (col, row + 1) in taken:
                raise ValueError(f"{name}: two-pad structures must sit in an even row")
            taken.add((col, row + 1))
        while (slot % cols, slot // cols) in taken:
            slot += 1
        x0 = EDGE + col * SITE_W  # west edge of the site
        cy = y_bus + 30.0 + SITE_H / 2 + row * SITE_H
        p = {**junction.DEFAULTS, **params}
        bh = junction.block_half(p)
        cx = x0 + BUS_W + 4.0 + 62.0  # structure centre: room for the largest block
        cell = junction.build(layout, f"s_{name}", params)
        place(top, cell, cx, cy)
        if idcells.trim_ndmy(layout, cell, cx, cy, L.NDMY):
            trimmed.append(name)
        # Metal1 from the cell's west tab to the column bus, or to the strap that stands in
        # for the bus beside the shuttle ID cell
        tab_x0 = x0
        if x0 < ID_X and cy - 1.5 < ID_Y:
            tab_x0 = ID_X
            if not ID_X < cx - bh <= ID_X + FEED_W:
                raise ValueError(f"{name}: its substrate tab does not meet the strap at {ID_X}")
        top.shapes(m1).insert(geom.box(tab_x0, cy - 1.5, cx - bh, cy + 1.5))
        # pad to the east, Metal5 lead from the cell edge
        px = x0 + SITE_W - 20.0 - PAD / 2
        place(top, pad, px, cy)
        top.shapes(m5).insert(geom.box(cx + bh, cy - junction.LEAD_W / 2, px - PAD / 2, cy + junction.LEAD_W / 2))
        label(top, layout, name, px - PAD / 2, cy + PAD / 2 + 5.0)
        site = {"name": name, "params": p, "pad": [px, cy], "centre": [cx, cy]}
        if p["sense"] or p["gate"]:
            # second pad in the site above: Metal2 north, then east, then up to Metal5
            ay = cy + SITE_H
            top.shapes(m2).insert(geom.box(cx - 1.2, cy + bh, cx + 1.2, ay + 1.2))
            top.shapes(m2).insert(geom.box(cx - 1.2, ay - 1.2, px - PAD / 2 + 4.0, ay + 1.2))
            place(top, up, px - PAD / 2 + 2.0, ay)
            place(top, pad, px, ay)
            role = "ring1" if p["sense"] else "gate"
            label(top, layout, f"{name}.{role[0].upper()}", px - PAD / 2, ay + PAD / 2 + 5.0)
            site["aux_pad"] = [px, ay]
            site["aux_role"] = role
        manifest["sites"].append(site)
    # large structures in bands above the sites, each with its pad to the east
    y_top = y_bus + 30.0 + rows * SITE_H
    for band, wells in enumerate(large):
        y_band = y_top + band * LARGE_BAND
        x_next = EDGE + BUS_W + 4.0
        for name, params in wells:
            p = {**junction.DEFAULTS, **params}
            bh = junction.block_half(p)
            cx = x_next + bh
            cy = y_band + LARGE_BAND / 2
            px = cx + bh + 20.0 + PAD / 2
            x_next = px + PAD / 2 + 20.0
            if px + PAD / 2 > DIE_W - EDGE or bh > 125.0:
                raise ValueError(f"{name}: does not fit the large band")
            cell = junction.build(layout, f"s_{name}", params)
            place(top, cell, cx, cy)
            if idcells.trim_ndmy(layout, cell, cx, cy, L.NDMY):
                trimmed.append(name)
            place(top, pad, px, cy)
            top.shapes(m5).insert(geom.box(cx + bh, cy - junction.LEAD_W / 2, px - PAD / 2, cy + junction.LEAD_W / 2))
            label(top, layout, name, px - PAD / 2, cy + PAD / 2 + 5.0)
            # substrate: a strap straight down from the bottom of the P+ ring to the band's bus
            ring_bottom = cy - (p["half"] + p["term"])
            top.shapes(m1).insert(geom.box(cx - BUS_W / 2, y_band, cx + BUS_W / 2, ring_bottom))
            manifest["sites"].append({"name": name, "params": p, "pad": [px, cy], "centre": [cx, cy]})
    if (slot - 1) // cols >= rows:
        raise ValueError(f"sites need {(slot - 1) // cols + 1} rows; {rows} fit")
    # column buses and the bottom bus on Metal1, with substrate pads
    for col in range(cols):
        x0 = EDGE + col * SITE_W
        top.shapes(m1).insert(geom.box(x0, ID_Y if x0 < ID_X else y_bus, x0 + BUS_W, y_top))
    # the first column's bus starts north of the shuttle ID cell; a strap east of the cell
    # joins it to the bottom bus and takes the tab of the structure it passes
    top.shapes(m1).insert(geom.box(ID_X, y_bus - BUS_W, ID_X + FEED_W, ID_Y + BUS_W))
    top.shapes(m1).insert(geom.box(EDGE, ID_Y, ID_X + FEED_W, ID_Y + BUS_W))
    for band in range(len(large)):  # a bus under each band, which its wells strap down to
        y_band = y_top + band * LARGE_BAND
        top.shapes(m1).insert(geom.box(EDGE, y_band, EDGE + cols * SITE_W, y_band + BUS_W))
        if band:  # joined to the bus below along the west edge
            top.shapes(m1).insert(geom.box(EDGE, y_band - LARGE_BAND, EDGE + BUS_W, y_band + BUS_W))
    top.shapes(m1).insert(geom.box(ID_X, y_bus - BUS_W, EDGE + cols * SITE_W, y_bus))
    stack = layout.create_cell("sub_pad")
    place(stack, pad, 0, 0)
    sq = geom.box(-10, PAD / 2 - 20, 10, PAD / 2 + 14)
    for metal in L.METALS:
        stack.shapes(layout.layer(*metal)).insert(sq)
    for via in L.VIAS:
        stack.shapes(layout.layer(*via)).insert(geom.contacts(sq, junction.VIA, junction.VIA_PITCH, 0.3))
    manifest["sub_pads"] = []
    py = y_bus - BUS_W - 8.0 - PAD / 2
    for col in range(cols):
        px = EDGE + col * SITE_W + 100.0
        if col == 0:
            # the QR code takes the first column's place: its pad stands between the next
            # two, clear of the label of the pad to its west, with its own label above it,
            # north of the bus
            px += SITE_W + 160.0
            label(top, layout, "SUB", px - PAD / 2, y_bus + 6.0)
        else:
            label(top, layout, "SUB", px + PAD / 2 + 8.0, py - LABEL_H / 2)
        place(top, stack, px, py)
        manifest["sub_pads"].append([px, py])
    manifest["sub_pads"].sort()  # west to east: SUB1 to SUB6 in the documentation
    for band in range(len(large)):  # one more substrate pad at the right end of each band's bus
        px, py = EDGE + cols * SITE_W - PAD / 2, y_top + band * LARGE_BAND + BUS_W + 8.0 + PAD / 2
        top.insert(kdb.CellInstArray(stack.cell_index(), kdb.Trans(2, False, geom.nm(px), geom.nm(py))))
        manifest["sub_pads"].append([px, py])
        label(top, layout, "SUB", px - PAD / 2, py + PAD / 2 + 5.0)
    manifest["id_cells"] = idcells.place(layout, top)
    manifest["ndmy_trimmed"] = trimmed
    return layout, manifest


if __name__ == "__main__":
    layout, manifest = build(structures.SITES, structures.BANDS)
    opts = kdb.SaveLayoutOptions()
    opts.write_context_info = False
    layout.write(sys.argv[1], opts)
    if len(sys.argv) > 2:
        json.dump(manifest, open(sys.argv[2], "w"), indent=1)
    print(f"{len(structures.SITES)} + {len(structures.LARGE)} sites written to {sys.argv[1]}")

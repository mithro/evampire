"""The wafer.space identification cells of the test die.

wafer.space writes an identification into every die: a QR code of the eight-character
project ID, and the two halves of the ID as text (shuttle, then project). Its precheck
(scripts/klayout/generate_id.py of wafer-space/gf180mcu-precheck, tag 1.8.1) looks for
cells of the names below, requires each to have the bounding box of the cell it generates,
clears it and copies the generated shapes (Metal1 to Metal5, with fill-block boxes) into
it. The cells in ip/ are the placeholders of the wafer.space project template (see
ip/SOURCE.md); they are placed here where the template places them, which is also where
the precheck requires them for chip-on-board projects:

  cell         orientation   lower-left corner   box (um)
  qrcode_id    N (R0)        (26, 26)            26, 26 to 168.8, 168.8
  shuttle_id   E (R270)      (26, 175.6)         26, 175.6 to 85.5, 371.1
  project_id   N (R0)        (175.6, 26)         175.6, 26 to 371.1, 85.5

N and E are the DEF orientations of the template's macro list
(librelane/macros/macros_*.yaml): E turns the cell a quarter turn clockwise, so the
shuttle text reads from north to south.

The fourth cell of the template, gf180mcu_ws_ip__marker (245 um square, 36 um in from the
north-east corner), is an alignment mark for chip-on-board assembly, and the precheck
requires it only with its --cob switch. On this die its box, (1655, 4841) to (1900, 5086),
covers part of the signal pad of the large well CVNAb, so the layout does not hold it.

Nothing else of the layout may lie within CLEAR of a cell's box, on any layer: the shapes
the precheck writes may fill the box to its edge. check_nets.py enforces this.

The two text cells hold a box on NDMY, the layer that blocks dummy COMP fill, and rule DE.4
wants 20 um between two NDMY shapes (or one merged shape, which rule DE.3 limits to
15000 um2; a text cell is 11632 um2 already). The fill block of the structure NR1S2 starts
6.5 um east of the shuttle ID cell, so chip.py cuts the NDMY of any structure back to
NDMY_SPACE from a text cell (trim_ndmy). Only that marker layer changes: the structure's
own layers and its PMNDMY block, which keeps dummy Poly2 and metal out, stay as drawn.
"""

from __future__ import annotations

import pathlib

import klayout.db as kdb

import geom

IP = pathlib.Path(__file__).resolve().parent / "ip"
PREFIX = "gf180mcu_ws_ip__"
MARKER = PREFIX + "marker"
MARKER_SIZE, MARKER_INSET = 245.0, 36.0
CLEAR = 5.0  # um kept free of every other shape around each cell
NDMY_SPACE = 20.0  # um between the NDMY box of a text cell and any other NDMY (rule DE.4)

# name, DEF orientation, box of the placed cell (x0, y0, x1, y1) in um
CELLS = [
    (PREFIX + "qrcode_id", "N", (26.0, 26.0, 168.8, 168.8)),
    (PREFIX + "shuttle_id", "E", (26.0, 175.6, 85.5, 371.1)),
    (PREFIX + "project_id", "N", (175.6, 26.0, 371.1, 85.5)),
]
BOX = {name: box for name, _, box in CELLS}
NDMY_CELLS = [PREFIX + "shuttle_id", PREFIX + "project_id"]  # the cells that hold NDMY


def marker_box(die_w: float, die_h: float):
    """Where the template puts the marker on a die of this size."""
    x1, y1 = die_w - MARKER_INSET, die_h - MARKER_INSET
    return (x1 - MARKER_SIZE, y1 - MARKER_SIZE, x1, y1)


def trans(cell: kdb.Cell, orient: str, box) -> kdb.Trans:
    """The placement that puts `cell`, turned to `orient`, with its box at `box`."""
    rot = {"N": 0, "W": 1, "S": 2, "E": 3}[orient]
    turned = kdb.Trans(rot, False, 0, 0) * cell.bbox()
    return kdb.Trans(rot, False, geom.nm(box[0]) - turned.left, geom.nm(box[1]) - turned.bottom)


def trim_ndmy(layout: kdb.Layout, cell: kdb.Cell, x: float, y: float, ndmy) -> bool:
    """Cut the NDMY of `cell`, placed at (x, y), back to NDMY_SPACE from the text cells.
    Returns True if anything was cut."""
    li = layout.layer(*ndmy)
    drawn = kdb.Region(cell.shapes(li))
    keep = drawn
    for name in NDMY_CELLS:
        x0, y0, x1, y1 = BOX[name]
        d = NDMY_SPACE
        keep = keep - geom.box(x0 - d - x, y0 - d - y, x1 + d - x, y1 + d - y)
    if (keep ^ drawn).is_empty():
        return False
    cell.shapes(li).clear()
    cell.shapes(li).insert(keep)
    return True


def place(layout: kdb.Layout, top: kdb.Cell) -> list[dict]:
    """Read the three cells from ip/ and place one instance of each in `top`."""
    placed = []
    for name, orient, box in CELLS:
        layout.read(str(IP / f"{name}.gds"))
        cell = layout.cell(name)
        inst = top.insert(kdb.CellInstArray(cell.cell_index(), trans(cell, orient, box)))
        got = inst.dbbox()
        if (got.left, got.bottom, got.right, got.top) != box:
            raise ValueError(f"{name}: placed at {got}, not at {box}")
        placed.append({"name": name, "bbox": list(box), "orientation": orient})
    return placed

"""Check the identification cells of a layout the way the wafer.space precheck does.

    uv run --with klayout python silicon/hvtest/check_id.py LAYOUT [--die W H] [--cob]

The precheck step "Generate ID" (scripts/klayout/generate_id.py of
wafer-space/gf180mcu-precheck, tag 1.8.1) replaces the contents of four cells, where they
exist, by the QR code, the two texts and the marker of the project's ID. Before it replaces
a cell it asserts that the cell's bounding box equals that of the generated one. With its
chip-on-board switch (--cob) it also requires all four cells, one instance of each, and
each instance at a fixed place. This script makes the same tests without the precheck
image, so that a layout can be checked before the long run:

  1. the database unit is 1 nm, the unit of the layout the precheck generates (it compares
     the boxes in database units);
  2. the cells qrcode_id, shuttle_id and project_id exist; the marker too with --cob;
  3. each cell that exists has the bounding box of the generated cell, which is also that
     of its file in ip/: 142.8 um square for the QR code, 195.5 um by 59.5 um for a text
     and 245 um square for the marker;
  4. each cell that exists is placed exactly once, and in the top cell;
  5. each instance has the box that generate_id.py requires with --cob (idcells.CELLS; the
     marker 36 um in from the north-east corner of the die).

Tests 2, 4 and 5 are stricter than the precheck without --cob, which requires no cell and
no position. The die is W by H micrometres (the half slot 0p5x1 unless --die is given):
the precheck takes it from the box of the top cell, which is the die only once the seal
ring is in the layout. LAYOUT may be the output of chip.py or a later stage. The script
prints one line per test and exits non-zero if any fails.
"""

from __future__ import annotations

import sys

import klayout.db as kdb

import idcells

# the boxes of the cells that generate_id.py builds (um), lower-left corner at the origin
GENERATED = {
    idcells.PREFIX + "qrcode_id": (142.8, 142.8),  # 21 pixels of 142.8 / 21 um
    idcells.PREFIX + "shuttle_id": (195.5, 59.5),
    idcells.PREFIX + "project_id": (195.5, 59.5),
    idcells.MARKER: (idcells.MARKER_SIZE, idcells.MARKER_SIZE),
}


def check(layout: kdb.Layout, die, cob: bool):
    """Yield (passed, text) for every test."""
    yield layout.dbu == 0.001, f"database unit is {layout.dbu} um (the precheck compares boxes at 0.001)"
    top = layout.top_cell()
    yield top.dbbox() == kdb.DBox(0, 0, *die), (
        f"note: the box of {top.name} is {top.dbbox()}; the precheck takes the die size from it, "
        f"so the marker position is right only once it is (0,0;{die[0]:g},{die[1]:g})")
    where = {**idcells.BOX, idcells.MARKER: idcells.marker_box(*die)}
    for name, (w, h) in GENERATED.items():
        short = name.removeprefix(idcells.PREFIX)
        cell = layout.cell(name)
        needed = cob or name != idcells.MARKER
        if cell is None:
            yield not needed, f"{short}: cell {'missing' if needed else 'absent (required only with --cob)'}"
            continue
        yield True, f"{short}: cell present"
        ref = kdb.Layout()
        ref.read(str(idcells.IP / f"{name}.gds"))
        want = kdb.DBox(0, 0, w, h)
        yield cell.dbbox() == want and ref.cell(name).dbbox() == want, (
            f"{short}: bounding box {cell.dbbox()}, generated {want}, ip/ file {ref.cell(name).dbbox()}")
        parents = list(cell.each_parent_inst())
        once = len(parents) == 1 and parents[0].child_inst().size() == 1
        yield once, f"{short}: placed {len(parents)} time(s)"
        if not once:
            continue
        yield parents[0].parent_cell_index() == top.cell_index(), f"{short}: placed in the top cell {top.name}"
        got = parents[0].child_inst().dbbox()
        yield got == kdb.DBox(*where[name]), f"{short}: instance at {got}, required {kdb.DBox(*where[name])}"


def main(argv):
    args = list(argv)
    cob = "--cob" in args
    if cob:
        args.remove("--cob")
    die = (1936.0, 5122.0)
    if "--die" in args:
        k = args.index("--die")
        die = (float(args[k + 1]), float(args[k + 2]))
        del args[k : k + 3]
    layout = kdb.Layout()
    layout.read(args[0])
    failed = 0
    for ok, text in check(layout, die, cob):
        if text.startswith("note:"):
            if not ok:
                print("NOTE", text[6:])
            continue
        failed += not ok
        print("PASS" if ok else "FAIL", text)
    mode = "chip-on-board rules (--cob)" if cob else "bare-die rules, three cells required"
    print(f"check_id: {'FAIL' if failed else 'PASS'} ({mode}; {failed} failed)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

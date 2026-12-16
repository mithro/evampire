"""Check the die's electrical connections by extracting nets from the layout.

    uv run --with klayout python silicon/hvtest/check_nets.py RAW.gds MANIFEST.json

DRC cannot see an open circuit or a wrong connection, so this checks, from the geometry
alone: every well pad reaches the N+ ring of its own well and nothing else's; no two pads
share a net; no pad is on the substrate net; every P+ ring and every substrate pad is on
one substrate net; a ring-sense pad reaches ring 1; a gate pad reaches its plate and not
the well. It also checks the identification cells of idcells.py: each is placed once, at
its box, with the bounding box of its file in ip/, and no other shape of the layout, on any
layer, lies within idcells.CLEAR of that box, so that no shape written into a cell can
touch a pad net or the substrate net; and no other NDMY shape lies within
idcells.NDMY_SPACE of a text cell (rule DE.4). It exits non-zero and lists the problems
if any check fails.
"""

from __future__ import annotations

import json
import sys

import klayout.db as kdb

import idcells
import layers as L

STACK = [(L.CONTACT, L.METAL1), (L.METAL1, L.VIA1), (L.VIA1, L.METAL2), (L.METAL2, L.VIA2),
         (L.VIA2, L.METAL3), (L.METAL3, L.VIA3), (L.VIA3, L.METAL4), (L.METAL4, L.VIA4),
         (L.VIA4, L.METAL5)]  # fmt: skip
PLATE_LAYER = {"poly": L.POLY2, "m1": L.METAL1, "m2": L.METAL2}


def extract(layout):
    top = layout.top_cell()
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(layout, top, []))
    lay = {}
    for spec in (L.COMP, L.NPLUS, L.PPLUS, L.NWELL, L.DNWELL, L.POLY2, L.CONTACT,
                 *L.METALS, *L.VIAS):  # fmt: skip
        lay[spec] = l2n.make_layer(layout.layer(*spec), f"l{spec[0]}_{spec[1]}")
    wells = lay[L.NWELL] + lay[L.DNWELL]
    ntap = (lay[L.COMP] & lay[L.NPLUS]) & wells
    ptap = (lay[L.COMP] & lay[L.PPLUS]) - wells
    l2n.register(ntap, "ntap")
    l2n.register(ptap, "ptap")
    for region in (lay[L.NWELL], lay[L.DNWELL], ntap, ptap, lay[L.POLY2], lay[L.CONTACT],
                   *(lay[m] for m in L.METALS), *(lay[v] for v in L.VIAS)):  # fmt: skip
        l2n.connect(region)
    l2n.connect(lay[L.NWELL], ntap)
    l2n.connect(lay[L.DNWELL], ntap)
    l2n.connect(lay[L.DNWELL], lay[L.NWELL])
    for a in (ntap, ptap, lay[L.POLY2]):
        l2n.connect(a, lay[L.CONTACT])
    for a, b in STACK:
        l2n.connect(lay[a], lay[b])
    l2n.extract_netlist()
    return l2n, lay, ptap


def id_cells(layout, man):
    """Problems with the identification cells: presence, box, and isolation."""
    problems = []
    top, dbu = layout.top_cell(), layout.dbu
    want = [(c["name"], tuple(c["bbox"])) for c in man.get("id_cells", [])]
    if want != [(name, box) for name, _, box in idcells.CELLS]:
        problems.append("the manifest's id_cells differ from idcells.CELLS")
    ids = [layout.cell(name).cell_index() for name, _, _ in idcells.CELLS if layout.cell(name)]
    for name, _, box in idcells.CELLS:
        cell = layout.cell(name)
        if cell is None:
            problems.append(f"{name}: no such cell")
            continue
        ref = kdb.Layout()
        ref.read(str(idcells.IP / f"{name}.gds"))
        if cell.dbbox() != ref.cell(name).dbbox():
            problems.append(f"{name}: bounding box {cell.dbbox()} is not that of ip/{name}.gds")
        parents = list(cell.each_parent_inst())
        insts = [q.child_inst() for q in parents]
        if len(insts) != 1 or parents[0].parent_cell_index() != top.cell_index() or insts[0].size() != 1:
            problems.append(f"{name}: placed {len(insts)} times; it must be placed once, in {top.name}")
            continue
        if insts[0].dbbox() != kdb.DBox(*box):
            problems.append(f"{name}: placed at {insts[0].dbbox()}, not at {box}")
        # every shape that does not belong to an identification cell stays CLEAR away
        for li in layout.layer_indexes():
            info = layout.get_info(li)
            wide = (info.layer, info.datatype) == L.NDMY and name in idcells.NDMY_CELLS
            d = idcells.NDMY_SPACE if wide else idcells.CLEAR
            zone = kdb.DBox(*box).enlarged(d, d).to_itype(dbu)
            it = kdb.RecursiveShapeIterator(layout, top, li, zone, False)
            it.unselect_cells(ids)
            near = kdb.Region(it) & kdb.Region(zone)
            # a shape that only touches the zone's edge is d away, and is allowed
            if not near.is_empty():
                problems.append(f"{name}: layer {info.layer}/{info.datatype} has a shape within "
                                f"{d} um, at {near.bbox().to_dtype(dbu)}")
    return problems


def main(argv):
    layout = kdb.Layout()
    layout.read(argv[0])
    man = json.load(open(argv[1]))
    l2n, lay, ptap = extract(layout)

    def net(layer, x, y):
        n = l2n.probe_net(lay[layer] if not isinstance(layer, kdb.Region) else layer, kdb.DPoint(x, y))
        # cluster numbers repeat from cell to cell, so a net is named by its cell as well
        return None if n is None else (n.circuit().name, n.cluster_id)

    problems = id_cells(layout, man)
    subs = {net(L.METAL5, x, y) for x, y in man["sub_pads"]}
    if len(subs) != 1 or None in subs:
        problems.append(f"substrate pads are on {len(subs)} nets")
    sub = next(iter(subs))
    sub_net = l2n.probe_net(lay[L.METAL5], kdb.DPoint(*man["sub_pads"][0]))
    off = ptap.merged() - l2n.shapes_of_net(sub_net, ptap, True)
    for poly in off.each():
        problems.append(f"P+ not on the substrate net at {poly.bbox()}")
    seen = {}
    for s in man["sites"]:
        name, p = s["name"], s["params"]
        cx, cy = s["centre"]
        pad = net(L.METAL5, *s["pad"])
        if pad is None or pad == sub:
            problems.append(f"{name}: pad is unconnected or on the substrate net")
        if pad in seen:
            problems.append(f"{name}: pad shares a net with {seen[pad]}")
        seen[pad] = name
        if p["kind"] != "open":
            well = net(L.DNWELL if p["kind"] == "dnw" else L.NWELL, cx, cy)
            if well is None or well != pad:
                problems.append(f"{name}: pad does not reach its well")
        if "aux_pad" in s:
            aux = net(L.METAL5, *s["aux_pad"])
            if aux is None or aux in (pad, sub) or aux in seen:
                problems.append(f"{name}: second pad is unconnected or shorted")
            seen[aux] = name + " (second pad)"
            if s["aux_role"] == "ring1":
                gap, width = p["rings"][0]
                want = net(L.NWELL, cx, cy - (p["half"] + gap + width / 2))
            else:
                layer, length = next(iter(p["plates"].items()))
                want = net(PLATE_LAYER[layer], cx, cy - (p["half"] + length - 0.3))
            if want is None or want != aux:
                problems.append(f"{name}: second pad does not reach its {s['aux_role']}")
        # every ring other than a sensed ring 1 floats: its net holds no pad and no P+ ring
        d = 0.0
        for k, (gap, width) in enumerate(p["rings"]):
            d += gap
            for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                r = p["half"] + d + width / 2
                ring = net(L.NWELL, cx + dx * r, cy + dy * r)
                sensed = k == 0 and p["sense"]
                if ring is None or (not sensed and (ring == pad or ring == sub or ring in seen)):
                    problems.append(f"{name}: ring {k + 1} is missing or connected")
                if sensed and ring != net(L.METAL5, *s["aux_pad"]):
                    problems.append(f"{name}: ring 1 is not continuous to its pad")
            d += width
        # a plate that is not gated is tied to the well, on every side
        if not p["gate"]:
            for layer, length in p["plates"].items():
                for dx, dy in ((0, -1), (0, 1), (-1, 0)):
                    r = p["half"] + length - 0.3
                    if net(PLATE_LAYER[layer], cx + dx * r, cy + dy * r) != pad:
                        problems.append(f"{name}: {layer} plate is not tied to the well")
    for line in problems:
        print("PROBLEM", line)
    print(f"{len(man['sites'])} sites and {len(man.get('id_cells', []))} identification cells checked, "
          f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

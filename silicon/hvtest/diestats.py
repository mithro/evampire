"""The numbers of the layout page, measured on the submission file, and two figures of them.

Helper of dieviews.py. Writes hvt-l-area.csv and .svg (where the area of the die goes),
hvt-l-layers.csv (the use of each layer, without and with the dummy fill), and hvt-l-pads.csv
and .svg (the pad openings by what each pad connects to). The connections come from manifest.json, which
check_nets.py compares with the layout; the openings come from the layout, and a manifest pad
without its opening stops the script.

SPDX-License-Identifier: Apache-2.0
"""

import csv
import io

import klayout.db as kdb

import dieshapes as ds
from closeups import GREY, INK, text

ROLES = [("well", "Well of a structure", "#c98544"),
         ("ring1", "Ring 1 of a contacted ring", "#2e8b57"),
         ("plate", "Plate of a gated diode", "#8e44ad"),
         ("open", "Lead with no structure", "#8a8a8a"),
         ("sub", "Substrate, through every P+ ring", "#3d6294")]
SEAL = 26.0     # um: width of the seal ring along each edge


def table(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def pads(die, man):
    """[(name, role, x, y)] of every pad, each found as an opening in the layout."""
    out = []
    for s in man["sites"]:
        role = "open" if s["params"]["kind"] == "open" else "well"
        out.append((s["name"], role, *s["pad"]))
        if "aux_pad" in s:
            aux = "ring1" if s["aux_role"] == "ring1" else "plate"
            out.append((s["name"] + (".R" if aux == "ring1" else ".G"), aux, *s["aux_pad"]))
    out += [(f"SUB{i}", "sub", *xy) for i, xy in enumerate(man["sub_pads"], 1)]
    k = die.dbu
    found = {}
    for poly in die.region("pad").each():
        b = poly.bbox()
        if b.width() * k < 200:     # the seal ring has an opening round the whole die
            found[(round(b.center().x * k, 2), round(b.center().y * k, 2))] = b.width() * k
    want = {(round(x, 2), round(y, 2)) for _, _, x, y in out}
    if set(found) != want:
        raise SystemExit(f"pad openings and manifest differ: {sorted(set(found) ^ want)[:4]}")
    return out, sorted(set(found.values()))


def pad_map(die, man, rows):
    """pads.svg: the openings to scale on the outline of the die, turned to lie on its side."""
    s, left, top = 0.2, 12, 34
    w, h = man["die"][1] * s, man["die"][0] * s
    colour = {k: c for k, _, c in ROLES}
    b = [text(left, 20, "Pad openings of the die; north to the right", 14, weight="bold"),
         f'<rect x="{left}" y="{top}" width="{w:.1f}" height="{h:.1f}" fill="#f7f9fb" '
         f'stroke="{INK}"/>']
    for s_ in man["sites"]:
        p = s_["params"]
        if p["kind"] == "open":
            continue
        r = (p["half"] + p["term"]) * s
        x, y = left + s_["centre"][1] * s, top + s_["centre"][0] * s
        b.append(f'<rect x="{x - r:.1f}" y="{y - r:.1f}" width="{2 * r:.1f}" height="{2 * r:.1f}" '
                 'fill="#e3e8ed" stroke="#b4bec8" stroke-width="0.6"/>')
    for name, role, x, y in rows:
        b.append(f'<rect x="{left + (y - 45) * s:.1f}" y="{top + (x - 45) * s:.1f}" '
                 f'width="{90 * s:.1f}" height="{90 * s:.1f}" fill="{colour[role]}">'
                 f"<title>{name}: {x:g}, {y:g} µm</title></rect>")
    y = top + h + 20
    b.append(f'<rect x="{left}" y="{y - 7}" width="{500 * s:.1f}" height="5" fill="{INK}"/>')
    b.append(text(left + 500 * s + 8, y, "500 µm", 12))
    x = left + 190
    for key, name, c in ROLES:
        n = sum(r == key for _, r, _, _ in rows)
        label = f"{name}: {n}"
        wide = 22 + len(label) * 6.5 + 16
        if x + wide > left + w:
            x, y = left + 190, y + 20
        b.append(f'<rect x="{x}" y="{y - 10}" width="12" height="12" fill="{c}"/>')
        b.append(text(x + 18, y, label, 12))
        x += wide
    b.append(text(left, y + 24, "grey squares: the structures, out to the P+ ring", 12, fill=GREY))
    return svg(w + 2 * left, y + 34, b)


def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h:.0f}" '
            f'viewBox="0 0 {w:.0f} {h:.0f}" font-family="sans-serif">\n'
            f'<rect width="{w:.0f}" height="{h:.0f}" fill="white"/>\n' + "\n".join(body)
            + "\n</svg>\n")


def areas(die, man, rows):
    """[(name, um2, colour)] of parts that share no area and add up to the die."""
    def square(x, y, r):
        return kdb.Region(die.box(x - r, y - r, x + r, y + r))

    def outline(sites):
        """The structures out to the edge of their P+ rings, as the rings are drawn."""
        out = kdb.Region()
        for s in sites:
            ring = die.region("pplus", die.ly.cell("s_" + s["name"])).hulls()
            t = kdb.Vector(round(s["centre"][0] / die.dbu), round(s["centre"][1] / die.dbu))
            out += ring.moved(t)
        return out.merged()

    whole = kdb.Region(die.box(0, 0, *man["die"]))
    w, h = man["die"]
    pad = kdb.Region()
    for _, _, x, y in rows:
        pad += square(x, y, 50)
    ids = kdb.Region()
    for c in man["id_cells"]:
        ids += kdb.Region(die.box(*c["bbox"]))
    real = [s for s in man["sites"] if s["params"]["kind"] != "open"]
    big = [s for s in real if s["name"].startswith("CV")]
    metal = kdb.Region()
    for m in ds.METALS:
        metal += die.region(m)
    parts = [("Seal ring", whole - kdb.Region(die.box(SEAL, SEAL, w - SEAL, h - SEAL)), "#666666"),
             ("Probe pads", pad, "#dcc57c"),
             ("Large capacitance wells", outline(big), "#c98544"),
             ("Standard structures", outline([s for s in real if s not in big]), "#fbd9b5"),
             ("Identification cells", ids, "#8e44ad"),
             ("Leads, labels and substrate bus", metal, "#7f97d8")]
    known = {"Probe pads": len(rows) * 100.0 ** 2,
             "Identification cells": sum((c["bbox"][2] - c["bbox"][0])
                                         * (c["bbox"][3] - c["bbox"][1])
                                         for c in man["id_cells"])}
    for part, sites in (("Large capacitance wells", big),
                        ("Standard structures", [s for s in real if s not in big])):
        known[part] = sum(die.um2(outline([s])) for s in sites)    # one by one: no overlap
    left, out = whole, []
    for name, region, colour in parts:
        got = left & region
        # only the metal may lie over another part; the rest must be whole and on the die
        full = known.get(name, die.um2(region.merged()))
        if region is not metal and abs(die.um2(got) - full) > 1:
            raise SystemExit(f"{name}: {die.um2(got):.0f} um2 of {full:.0f} um2 lie on the "
                             "die and clear of the other parts")
        out.append((name, die.um2(got), colour))
        left = left - region
    out.append(("Spacing, with dummy fill", die.um2(left), "#e3e8ed"))
    return out


def area_bar(parts):
    w, left, top = 640, 10, 34
    total, x = sum(a for _, a, _ in parts), left
    b = [text(left, 20, f"Where the {total / 1e6:.2f} mm² of the die go", 14, weight="bold")]
    for _, a, c in parts:
        wide = (w - 2 * left) * a / total
        b.append(f'<rect x="{x:.1f}" y="{top}" width="{wide:.1f}" height="44" fill="{c}" '
                 'stroke="white" stroke-width="1"/>')
        if wide > 34:
            dark = c in ("#666666", "#8e44ad", "#c98544")
            b.append(text(x + wide / 2, top + 27, f"{100 * a / total:.0f} %", 13, "middle",
                          "white" if dark else INK))
        x += wide
    y = top + 68
    for i, (name, a, c) in enumerate(parts):
        col, row = i % 2, i // 2
        px, py = left + col * 315, y + row * 22
        b.append(f'<rect x="{px}" y="{py - 11}" width="13" height="13" fill="{c}" '
                 f'stroke="{GREY}" stroke-width="0.6"/>')
        b.append(text(px + 20, py, f"{name}: {a / 1e6:.2f} mm²", 12))
    return svg(w, y + ((len(parts) + 1) // 2) * 22, b)


def layer_rows(die, man):
    """Use of each layer: shapes and share of the die drawn, and the share with the fill."""
    use = {"dnwell": "Deep N-well structures and two large wells",
           "nwell": "Wells, floating rings, and the contact band of a deep N-well",
           "pwell": "The drawn P-well series, NW0V and DW1p5",
           "nat": "Silicon kept free of P-well",
           "dualgate": "Thick-oxide area of the 6 V group and CVNV",
           "nplus": "Contact of each well", "pplus": "Substrate ring of each structure",
           "poly": "Field plates and the gate of NGP4",
           "contact": "Silicon and polysilicon to Metal1",
           "metal1": "Plates, rings, substrate bus", "metal2": "Plates and second-pad leads",
           "metal3": "Via stacks of the pads and leads",
           "metal4": "Via stacks of the pads and leads",
           "metal5": "Pads, names and well leads"}
    use = {"active": "N+ contacts, P+ rings and the taps of contacted rings", **use}
    frame = [c for c in die.ly.each_cell()
             if c.name == "sealring" or c.name.startswith("gf180mcu_ws_ip__")]
    if len(frame) != 1 + len(man["id_cells"]):
        raise SystemExit(f"seal ring and identification cells: found {len(frame)}")
    whole = man["die"][0] * man["die"][1]
    rows = [["Layer", "Drawn for, in the structures", "Shapes", "Drawn (% of the die)",
             "In the seal ring and ID cells (% of the die)", "With dummy fill (%)"]]
    for key, what in use.items():
        r = die.region(key)
        filled = key in ds.METALS + ("poly", "active")
        full = die.um2(die.region(key, fill=True)) if filled else None
        name = "active silicon" if key == "active" else ds.STYLES[key][2]
        edge = kdb.Region()
        for c in frame:
            for i in die.top.each_inst():
                if i.cell.name == c.name:
                    edge += die.region(key, c).transformed(i.cplx_trans)
        rows.append([name[0].upper() + name[1:], what, f"{r.count():,}".replace(",", " "),
                     f"{100 * die.um2(r) / whole:.2f}",
                     f"{100 * die.um2(edge.merged()) / whole:.2f}",
                     "–" if full is None else f"{100 * full / whole:.1f}"])
    return rows


def files(die, man):
    rows, sizes = pads(die, man)
    parts = areas(die, man, rows)
    total = sum(a for _, a, _ in parts)
    return {
        "hvt-l-pads.svg": pad_map(die, man, rows),
        "hvt-l-pads.csv": table([["Pad connects to", "Pads", "Opening (µm)"]]
                          + [[name, sum(r == key for _, r, _, _ in rows),
                              " and ".join(f"{s:g} × {s:g}" for s in sizes)]
                             for key, name, _ in ROLES]),
        "hvt-l-area.svg": area_bar(parts),
        "hvt-l-area.csv": table([["Part of the die", "Area (mm²)", "Share (%)"]]
                          + [[n, f"{a / 1e6:.3f}", f"{100 * a / total:.1f}"] for n, a, _ in parts]
                          + [["Whole die", f"{total / 1e6:.3f}", "100.0"]]),
        "hvt-l-layers.csv": table(layer_rows(die, man)),
    }

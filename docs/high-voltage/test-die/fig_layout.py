"""The catalogue's figures of the submitted layout, and the table of groups.

Helper of figures.py. The pictures themselves are drawn by silicon/hvtest/dieviews.py into
layout/, from the submission file; this module writes the directives that show them. Standard
library only.

SPDX-License-Identifier: Apache-2.0
"""

import csv
import hashlib
import io

import catalogue as cat
import tdkit
from tdkit import num

STRUCTS, MAN = tdkit.load()


def check_source():
    """Stop if the renders in layout/ were drawn from another hvtest.oas."""
    oas = tdkit.HERE.parents[2] / "silicon" / "hvtest" / "hvtest.oas"
    now = hashlib.sha256(oas.read_bytes()).hexdigest()
    if now not in (tdkit.HERE / "layout" / "hvt-l-source.txt").read_text():
        raise SystemExit("layout/ was rendered from another hvtest.oas: run "
                         "silicon/hvtest/dieviews.py first")


def original(name):
    """The structure that a name is a copy of (NT20c: NT20), or the name."""
    return name[:-1] if name[-1] in "bcd" and name[:-1] in STRUCTS else name


def alt(name):
    p = STRUCTS[name]
    if p["kind"] == "open":
        return (f"Two views of {name} from above, drawn from the submission "
                "file. The silicon is empty. In the metal a Metal5 lead "
                "enters from the east and ends over bare silicon.")
    kind = "N-well" if p["kind"] == "nw" else "deep N-well"
    inside = [f"a square {kind} {num(2 * p['half'])} µm across with a ring of "
              "N+ contacts inside its edge"]
    if p["rings"]:
        n = len(p["rings"])
        inside.append(f"{n} floating ring{'s' * (n > 1)} round it")
    if "poly" in p["plates"]:
        inside.append("a polysilicon plate over its edge")
    if p["nat_gap"] is not None:
        inside.append("the dashed outline of the NAT layer")
    if p["pwell_gap"] is not None:
        inside.append("a drawn P-well outside it")
    if p["dualgate"]:
        inside.append("the dotted outline of the 6 V area")
    metal = ["Metal1 over the contacts of the well and of the P+ ring"]
    plates = [f"Metal{k[1]}" for k in ("m1", "m2") if k in p["plates"]]
    if plates:
        metal.append(" and ".join(plates) + " plate over the well edge"
                     + (", with the Metal1 under the Metal2 as a dashed "
                        "outline" if "m2" in p["plates"] and not p["gate"]
                        else ""))
    if p["sense"] or p["gate"]:
        metal.append("a Metal2 lead to the north for the second pad")
    metal.append("the Metal5 lead to the east")
    return (f"Two views of {name} from above, drawn from the submission "
            f"file. Silicon: {'; '.join(inside)}; and the P+ ring round "
            f"all. Metal: {'; '.join(metal)}. A red line from the centre to "
            "the east marks the cross-section.")


def figure(name, slug):
    """(lines of the figure directive or none, sentence that refers to it)."""
    first = original(name)
    ref = f":numref:`fig-hvt-l-{slug(first)}`"
    if first != name:
        return [], (f" Its layout is that of {{{first}}}, shape for shape, "
                    f"shown in {ref}.")
    cut = "" if STRUCTS[name]["kind"] == "open" else \
        ", with the line A to A′ of the cross-section"
    return [f".. figure:: ../layout/hvt-l-{name}.svg",
            f"   :name: fig-hvt-l-{slug(name)}", ":alt:" + alt(name), "",
            f"   {name} in the submitted layout{cut}.", ""], (
        f" {ref} shows it in the submitted layout.")


def group_table():
    """hvt-tab-groups.csv: the numbers on the render of the die."""
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["No.", "Group", "Structures", "Varies"])
    vary = {"surround": "Distance from the well to the P+ ring",
            "corners": "Corner cut and size of the well",
            "pwell": "Distance of a drawn P-well",
            "nat": "Width of the strip between the well and NAT",
            "dnw": "Edge, plates and surroundings of a deep N-well",
            "dualgate": "The 6 V area over all or part of a structure",
            "plates": "Layer and length of a field plate",
            "natplates": "The same under NAT",
            "rings": "Number, gap and width of floating rings",
            "natrings": "The same under NAT",
            "contact": "Gap to a ring with a pad of its own",
            "gated": "Layer and length of a plate with a pad of its own",
            "large": "Kind and size of a well for capacitance",
            "open": "Pad and lead alone"}
    for i, (key, _, _) in enumerate(tdkit.GROUPS, 1):
        page = "large" if key == "open" else key
        g = cat.GROUPS[page]
        title = {"open": "Open references", "large": "Large wells"}.get(
            key, g["title"])
        w.writerow([i, f":doc:`{title} <catalogue/{g['file']}>`",
                    len(tdkit.members(STRUCTS, MAN, key)), vary[key]])
    return f.getvalue()


def tables():
    check_source()
    return {"hvt-tab-groups.csv": group_table()}

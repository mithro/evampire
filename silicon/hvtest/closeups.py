"""One SVG close-up per structure, drawn from its cell in the submission file.

Helper of dieviews.py. Each figure has two panels of the same square, north up: the silicon
with the polysilicon and the contacts, and the metal with the vias. The colours of the silicon
are those of the cross-sections of the catalogue. The line A to A' is where the cross-section
of the same catalogue entry is cut. A copy has the cell shapes of its original, which is
checked here, and gets no figure of its own.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import klayout.db as kdb

import dieshapes as ds

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "docs/high-voltage/test-die"))
import tdkit  # noqa: E402  (the groups of the structures page)

INK, GREY, PAPER = "#222222", "#666666", "#f7f9fb"
SIDE, GAP, LEFT, TOP = 306, 12, 8, 46
UNDER = "#1f3fa8"
BARS = (2, 5, 10, 20, 50, 100)


def large(site):
    return tdkit.large(site["name"])


def group_numbers(man):
    """{structure: number of its group, from 1, in the order of the structures page}."""
    keys = [k for k, _, _ in tdkit.GROUPS]
    return {s["name"]: 1 + keys.index(tdkit.group_of(s["name"], s["params"]))
            for s in man["sites"]}


def original(name, names):
    """The structure a name is a copy of (NT20c: NT20), or None."""
    return name[:-1] if name[-1] in "bcd" and name[:-1] in names else None


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


class Panel:
    def __init__(self, die, cell, half, x0):
        self.die, self.cell, self.half, self.x0 = die, cell, half, x0
        self.s = SIDE / (2 * half)
        self.window = kdb.Region(die.box(-half, -half, half, half))

    def pt(self, p):
        k = self.die.dbu
        return (f"{self.x0 + (p.x * k + self.half) * self.s:.1f}",
                f"{TOP + (self.half - p.y * k) * self.s:.1f}")

    def region(self, name):
        return self.die.region(name, self.cell) & self.window

    def path(self, region):
        out = []
        for poly in region.each():
            loops = [list(poly.each_point_hull())] + [
                list(poly.each_point_hole(i)) for i in range(poly.holes())]
            for pts in loops:
                xy = [",".join(self.pt(p)) for p in pts]
                out.append("M" + "L".join(xy) + "Z")
        return "".join(out)

    def shapes(self, name, stroke, extra=""):
        r = self.region(name)
        if r.is_empty():
            return ""
        return (f'<path d="{self.path(r)}" fill="{ds.STYLES[name][1]}" stroke="{stroke}" '
                f'stroke-width="0.8" fill-rule="evenodd"{extra}/>')

    def outline(self, name, dash):
        r = self.region(name)
        if r.is_empty():
            return ""
        return (f'<path d="{self.path(r)}" fill="{ds.STYLES[name][1]}" fill-opacity="0.12" '
                f'stroke="{ds.STYLES[name][1]}" stroke-width="1.4" stroke-dasharray="{dash}" '
                'fill-rule="evenodd"/>')

    def dots(self, name):
        """Contacts or vias: equal squares, as one path of points with square caps."""
        r = self.region(name)
        if r.is_empty():
            return ""
        pts, k = [], self.die.dbu
        for poly in r.each():
            b = poly.bbox()
            pts.append((b.center().x, b.center().y, b.width()))
        pts.sort()
        d, last = [], None
        for x, y, _ in pts:
            px = self.x0 + (x * k + self.half) * self.s
            py = TOP + (self.half - y * k) * self.s
            now = (round(px * 10), round(py * 10))
            # each point is a step of 1 (0.1 px), since some viewers drop one of no length
            d.append(f"M{now[0]} {now[1]}h1" if last is None
                     else f"m{now[0] - last[0] - 1} {now[1] - last[1]}h1")
            last = now
        width = max(sorted(w for _, _, w in pts)[len(pts) // 2] * k * self.s, 0.5)
        return (f'<path transform="scale(.1)" d="{"".join(d)}" fill="none" '
                f'stroke="{ds.STYLES[name][1]}" stroke-width="{width * 10:.1f}" '
                'stroke-linecap="square"/>')


def text(x, y, s, size=12, anchor="start", fill=INK, weight="", halo=False):
    w = f' font-weight="{weight}"' if weight else ""
    if halo:
        w += ' stroke="white" stroke-width="3" paint-order="stroke"'
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{fill}"{w}>{esc(s)}</text>')


def legend(items, y):
    out, x = [], LEFT
    for key in items:
        _, colour, name = ds.STYLES.get(key, ("", UNDER, "Metal1 under Metal2"))
        wide = 22 + len(name) * 6.6 + 16
        if x + wide > 2 * SIDE + GAP + 2 * LEFT:
            x, y = LEFT, y + 20
        if key in ("nat", "dualgate", "under"):
            box = f'fill="none" stroke="{colour}" stroke-width="1.4" stroke-dasharray="4 2"'
        else:
            box = f'fill="{colour}" stroke="{GREY}" stroke-width="0.8"'
        out.append(f'<rect x="{x:.1f}" y="{y - 10:.1f}" width="15" height="11" {box}/>')
        out.append(text(x + 20, y, name, 12))
        x += wide
    return out, y


def closeup(die, site):
    """The SVG of one structure."""
    name, p = site["name"], site["params"]
    cell = die.ly.cell("s_" + name)
    half = p["half"] + p["term"] + p["ncomp_w"] + 4 if p["kind"] != "open" else 40
    a = Panel(die, cell, half, LEFT)
    b = Panel(die, cell, half, LEFT + SIDE + GAP)
    w = 2 * SIDE + GAP + 2 * LEFT
    body = []
    for q, title in ((a, "Silicon, polysilicon and contacts"), (b, "Metal and vias")):
        body.append(text(q.x0, TOP - 8, title, 12))
        body.append(f'<rect x="{q.x0}" y="{TOP}" width="{SIDE}" height="{SIDE}" '
                    f'fill="{PAPER}" stroke="{GREY}" stroke-width="0.8"/>')
    used = []
    for key in ("pwell", "dnwell", "nwell", "pplus", "nplus", "poly"):
        got = a.shapes(key, INK)
        if got:
            body.append(got)
            used.append(key)
    for key, dash in (("nat", "5 3"), ("dualgate", "2 3")):
        got = a.outline(key, dash)
        if got:
            body.append(got)
            used.append(key)
    got = a.dots("contact")
    if got:
        body.append(got)
        used.append("contact")
    # the silicon behind the metal, faint, to place one panel against the other
    ghost = [b.shapes(k, GREY) for k in ("nwell", "dnwell", "pplus")]
    body.append('<g opacity="0.3">' + "".join(ghost) + "</g>")
    for i, key in enumerate(ds.METALS):
        seen = b.region(key)        # a via stack hides its lower metals
        for above in ds.METALS[i + 1:]:
            seen = seen - b.region(above)
        got = b.shapes(key, INK)
        if got and die.um2(seen) > 0.5:
            body.append(got)
            used.append(key)
    under = b.region("metal1")      # a plate or contact ring that a Metal2 plate covers
    under = kdb.Region([x for x in under.each() if 2 * (
        kdb.Region(x) & b.region("metal2")).area() > x.area()])
    if not under.is_empty() and "m2" in p["plates"]:
        body.append(f'<path d="{b.path(under)}" fill="none" stroke="{UNDER}" '
                    'stroke-width="1.5" stroke-dasharray="4 2.5"/>')
        used.append("under")
    got = b.dots("via")
    if got:
        body.append(got)
        used.append("via")
    if p["kind"] != "open":
        y, x1 = TOP + SIDE / 2, a.x0 + SIDE
        body.append(f'<path d="M{a.x0 + SIDE / 2:.1f},{y}H{x1}" stroke="#c0392b" '
                    'stroke-width="1.3" stroke-dasharray="7 3" fill="none"/>')
        body.append(text(a.x0 + SIDE / 2 - 3, y + 4, "A", 13, "end", "#c0392b", "bold",
                         halo=True))
        body.append(text(x1 - 4, y - 5, "A′", 13, "end", "#c0392b", "bold", halo=True))
    y = TOP + SIDE + 16
    um = max(v for v in BARS if v * a.s <= SIDE / 2.5)
    body.append(f'<rect x="{LEFT}" y="{y - 8}" width="{um * a.s:.1f}" height="5" fill="{INK}"/>')
    body.append(text(LEFT + um * a.s + 8, y - 1, f"{um} µm", 12))
    rows, y = legend(used, y + 22)
    body += rows
    body.insert(0, text(LEFT, 18, f"{name}, drawn from the submission file; north up", 14,
                        weight="bold"))
    h = y + 10
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h:.0f}" '
            f'viewBox="0 0 {w} {h:.0f}" font-family="sans-serif">\n'
            f'<rect width="{w}" height="{h:.0f}" fill="white"/>\n' + "\n".join(body) + "\n</svg>\n")


def files(die, man):
    """{file name: SVG} of every structure that is not a copy."""
    names, out = {s["name"] for s in man["sites"]}, {}
    for s in man["sites"]:
        first = original(s["name"], names)
        if first is None:
            out[f"hvt-l-{s['name']}.svg"] = closeup(die, s)
            continue
        for li in die.ly.layer_indexes():
            x = kdb.Region(die.ly.cell("s_" + s["name"]).begin_shapes_rec(li))
            y = kdb.Region(die.ly.cell("s_" + first).begin_shapes_rec(li))
            if not (x ^ y).is_empty():
                raise SystemExit(f"{s['name']} is not a copy of {first}: "
                                 f"they differ on {die.ly.get_info(li)}")
    return out

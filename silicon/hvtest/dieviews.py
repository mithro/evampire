"""Render the die and its structures from the submission file, for the documentation.

    uv run --with klayout==0.30.14 --with pillow==13.0.0 python silicon/hvtest/dieviews.py [OUTDIR]

Reads silicon/hvtest/hvtest.oas and manifest.json and writes into OUTDIR, by default
docs/high-voltage/test-die/layout/:

  hvt-l-die.png         the wells, implants, polysilicon and metals of the die without the dummy
                        fill, with the number of its group at each structure; the 6 V area, the
                        contacts and the vias are in the close-ups alone
  hvt-l-die-layers.png  three views of the die: silicon, metal, and the file with its dummy fill
  hvt-l-corner-sw.png   the south-west corner: contacted rings, second pads, identification cells
  hvt-l-corner-nw.png   the north-west corner: the large wells
  hvt-l-pads.svg        every pad opening, coloured by what the pad connects to
  hvt-l-area.svg        where the area of the die goes
  hvt-l-area.csv, hvt-l-layers.csv, hvt-l-pads.csv   the numbers of those figures, and the
                        use of each layer
  hvt-l-source.txt      the checksum of the file read, which figures.py compares
  hvt-l-NAME.svg        one close-up per structure, copies excepted (closeups.py)

A close-up or table of an earlier run that is not written again is removed from OUTDIR.
The same file gives the same output on every run. The font is the one built into Pillow.

SPDX-License-Identifier: Apache-2.0
"""

import hashlib
import json
import pathlib
import sys

import klayout.db as kdb
from PIL import Image, ImageDraw, ImageFont

import closeups
import dieshapes as ds
import diestats

HERE = pathlib.Path(__file__).resolve().parent
DOCS = HERE.parents[1] / "docs/high-voltage/test-die"
BACK, PAPER = "#10161c", "#f4f4f4"
OVER = 2    # drawn at this multiple of the size and scaled down, which smooths the edges
ALL = ds.SILICON + ds.METALS


def rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def font(px):
    return ImageFont.load_default(size=px)


class View:
    """A box of the die drawn to an image at `scale` pixels per micrometre."""

    def __init__(self, die, box, scale, over=OVER):
        self.die, self.box, self.s, self.over = die, box, scale * over, over
        self.w = round((box[2] - box[0]) * self.s)
        self.h = round((box[3] - box[1]) * self.s)
        self.img = Image.new("RGB", (self.w, self.h), BACK)
        self.d = ImageDraw.Draw(self.img)

    def xy(self, x, y):
        return (x - self.box[0]) * self.s, (self.box[3] - y) * self.s

    def draw(self, region, colour):
        k = self.die.dbu
        region = region & kdb.Region(self.die.box(*self.box))
        for poly in region.decompose_convex_to_region().each():
            pts = [self.xy(p.x * k, p.y * k) for p in poly.each_point_hull()]
            self.d.polygon(pts, fill=colour, outline=colour)

    def outline(self, region, colour, width):
        k = self.die.dbu
        for poly in region.each():
            pts = [self.xy(p.x * k, p.y * k) for p in poly.each_point_hull()]
            self.d.line(pts + pts[:2], fill=colour, width=width * self.over, joint="curve")

    def layers(self, names, fill=False):
        for n in names:
            self.draw(self.die.region(n, fill=fill), ds.STYLES[n][0])
        if "metal5" in names:
            self.outline(self.die.region("pad"), ds.STYLES["pad"][0], 1)

    def done(self):
        return self.img.resize((self.w // self.over, self.h // self.over), Image.LANCZOS)


def scale_bar(d, x, y, um, scale, size):
    d.rectangle([x, y, x + um * scale, y + 5], fill=PAPER)
    d.text((x + um * scale + 10, y + 2), f"{um / 1000:g} mm", font=font(size), fill=PAPER,
           anchor="lm")     # the built-in font has no micro sign


def legend(d, names, x, y, right, size):
    """Swatches from x, wrapped at `right`; returns the y below the last row."""
    x0 = x
    for n in names:
        dark, _, text = ds.STYLES[n]
        wide = size + 8 + d.textlength(text, font=font(size)) + 26
        if x + wide > right:
            x, y = x0, y + size + 12
        if n == "pad":
            d.rectangle([x, y, x + size, y + size], outline=dark, width=2)
        else:
            d.rectangle([x, y, x + size, y + size], fill=dark)
        d.text((x + size + 8, y + size / 2), text, font=font(size), fill=PAPER, anchor="lm")
        x += wide
    return y + size + 12


def framed(panels, names, um, scale, size=20, gap=24):
    """Panels [(title or None, image)] side by side, over a scale bar and one legend."""
    top = size + 24 if panels[0][0] else 0
    w = sum(i.width for _, i in panels) + gap * (len(panels) - 1)
    out = Image.new("RGB", (w, panels[0][1].height + top + 500), BACK)
    d, x = ImageDraw.Draw(out), 0
    for title, img in panels:
        if title:
            d.text((x + 6, top / 2), title, font=font(size + 4), fill=PAPER, anchor="lm")
        out.paste(img, (x, top))
        x += img.width + gap
    y = top + panels[0][1].height + 16
    scale_bar(d, 10, y, um, scale, size)
    y = legend(d, names, 10, y + 24, w - 6, size)
    return out.crop((0, 0, w, y + 4))


def save(img, path):
    """A palette image. The colours of the layers are entries of their own, so that a layer
    with few pixels keeps its colour; the rest of the palette holds the blends at edges."""
    base = [c for s in ds.STYLES.values() for c in rgb(s[0])] + list(
        rgb(BACK)) + list(rgb(PAPER))
    n = 256 - len(base) // 3
    cut = img.quantize(n, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    pal = Image.new("P", (1, 1))
    pal.putpalette((base + cut.getpalette()[:3 * n] + [0] * 768)[:768])
    img.quantize(palette=pal, dither=Image.Dither.NONE).save(path, optimize=True)


def numbered(die, man, groups):
    """die.png: the layers of ALL, and the group number beside each structure."""
    scale = 1.0
    v = View(die, (0, 0, *man["die"]), scale)
    v.layers(ALL)
    r = 15 * v.s
    for s in man["sites"]:
        if closeups.large(s):
            x, y = s["pad"][0], s["pad"][1] - 70
        else:
            x, y = s["pad"][0] - 72, s["centre"][1] - 34
        cx, cy = v.xy(x, y)
        v.d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAPER, outline=BACK)
        v.d.text((cx, cy), str(groups[s["name"]]), font=font(round(20 * v.s)), fill=BACK,
                 anchor="mm")
    return framed([(None, v.done())], ALL + ("pad",), 500, scale, size=27)


def three(die, man):
    """die-layers.png: silicon, metal, and the file as submitted, side by side."""
    scale, parts = 0.38, []
    for title, names, fill in (("Silicon and polysilicon", ds.SILICON, False),
                               ("Metal and pad openings", ds.METALS, False),
                               ("As submitted, with dummy fill", ds.FILLED, True)):
        # the dummy squares are 1 to 5 um wide, and a drawn edge adds up to one pixel
        v = View(die, (0, 0, *man["die"]), scale, 8 if fill else OVER)
        v.layers(names, fill)
        parts.append((title, v.done()))
    return framed(parts, ds.FILLED + ("pad",), 500, scale, size=22)


def corner(die, box, scale):
    v = View(die, box, scale)
    v.layers(ALL)
    return framed([(None, v.done())], ALL + ("pad",), 100, scale)


def main(argv):
    out = pathlib.Path(argv[0]) if argv else DOCS / "layout"
    out.mkdir(parents=True, exist_ok=True)
    man = json.loads((HERE / "manifest.json").read_text())
    die = ds.Die(HERE / "hvtest.oas")
    size = die.top.dbbox()
    if [round(size.width(), 3), round(size.height(), 3)] != [float(x) for x in man["die"]]:
        raise SystemExit("hvtest.oas and manifest.json differ in die size")
    groups = closeups.group_numbers(man)
    texts = {**diestats.files(die, man), **closeups.files(die, man)}
    texts["hvt-l-source.txt"] = "hvtest.oas sha256 " + hashlib.sha256(
        (HERE / "hvtest.oas").read_bytes()).hexdigest() + "\n"
    for old in out.iterdir():
        if old.name.startswith("hvt-l-") and old.suffix in (".svg", ".csv") \
                and old.name not in texts:     # a structure no longer on the die
            old.unlink()
    for name, text in sorted(texts.items()):
        (out / name).write_text(text, encoding="utf-8")
    save(numbered(die, man, groups), out / "hvt-l-die.png")
    save(three(die, man), out / "hvt-l-die-layers.png")
    save(corner(die, (0, 0, 740, 560), 2.0), out / "hvt-l-corner-sw.png")
    save(corner(die, (20, 4400, 860, 5122), 1.8), out / "hvt-l-corner-nw.png")
    print(f"{len(texts) + 4} files written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

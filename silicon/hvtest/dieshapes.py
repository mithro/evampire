"""Shapes of the submission file, by meaning, for the renders of dieviews.py.

Reads hvtest.oas. The dummy shapes are those of the fill cells (*_FILL), which the precheck
leaves as cells of their own; every other shape is drawn by chip.py or is the seal ring or an
identification cell. N+ and P+ are the active silicon (COMP) under their implant layers.

SPDX-License-Identifier: Apache-2.0
"""

import klayout.db as kdb

import layers as L

# name: (colour on the dark die views, colour in the light close-ups, legend)
STYLES = {
    "dnwell": ("#7d4a22", "#eec08f", "deep N-well"),
    "nwell": ("#c98544", "#fbd9b5", "N-well"),
    "pwell": ("#39618f", "#aac6e6", "drawn P-well"),
    "nat": ("#2c5c46", "#2e8b57", "NAT layer"),
    "nplus": ("#ff8f2e", "#f5b46e", "N+ contact"),
    "pplus": ("#a9d0ff", "#7fa7d6", "P+ ring"),
    "dummy": ("#8d95a3", "#b3b9c0", "dummy active silicon"),
    "poly": ("#d66bf0", "#c9a0dc", "polysilicon"),
    "dualgate": ("#d8d8d8", "#8a8a8a", "6 V area"),
    "contact": ("#333333", "#333333", "contact"),
    "metal1": ("#3f66d6", "#7f97d8", "Metal1"),
    "metal2": ("#2fa79d", "#7cc5bf", "Metal2"),
    "metal3": ("#63a544", "#a3cd8f", "Metal3"),
    "metal4": ("#b8433a", "#d98f88", "Metal4"),
    "metal5": ("#dcc57c", "#e6d498", "Metal5"),
    "via": ("#333333", "#333333", "via"),
    "pad": ("#ffffff", "#222222", "pad opening"),
}
DRAWN = {"dnwell": L.DNWELL, "nwell": L.NWELL, "pwell": L.LVPWELL, "nat": L.NAT,
         "poly": L.POLY2, "dualgate": L.DUALGATE, "contact": L.CONTACT, "metal1": L.METAL1,
         "metal2": L.METAL2, "metal3": L.METAL3, "metal4": L.METAL4, "metal5": L.METAL5,
         "pad": L.PAD}
SILICON = ("dnwell", "nwell", "pwell", "nat", "pplus", "nplus", "poly")
METALS = ("metal1", "metal2", "metal3", "metal4", "metal5")
FILLED = SILICON[:-1] + ("dummy",) + SILICON[-1:] + METALS    # with the dummy fill


class Die:
    """The layout, with a Region per meaning in database units."""

    def __init__(self, path):
        self.ly = kdb.Layout()
        self.ly.read(str(path))
        self.top = self.ly.top_cell()
        self.dbu = self.ly.dbu
        self.fill_cells = [c for c in self.ly.each_cell() if c.name.endswith("_FILL")]
        if len(self.fill_cells) != 7:
            raise SystemExit(f"{len(self.fill_cells)} fill cells, expected 7")
        self.cache = {}

    def layer(self, cell, pair):
        li = self.ly.find_layer(*pair)
        return kdb.Region() if li is None else kdb.Region(cell.begin_shapes_rec(li))

    def fill(self, pair):
        """The dummy shapes of one drawn layer; dummy active silicon is on datatype 4."""
        out = kdb.Region()
        for c in self.fill_cells:
            for dt in (0, 4):
                out += self.layer(c, (pair[0], dt))
        return out

    def region(self, name, cell=None, fill=False):
        """Merged shapes of a meaning in a cell (the die by default), without the dummy fill."""
        cell = cell or self.top
        key = (name, cell.name, fill)
        if key not in self.cache:
            self.cache[key] = self._region(name, cell, fill)
        return self.cache[key]

    def _region(self, name, cell, fill):
        if name in ("nplus", "pplus"):
            comp = self.layer(cell, L.COMP)
            return (comp & self.layer(cell, L.NPLUS if name == "nplus" else L.PPLUS)).merged()
        if name == "dummy":
            return self.fill(L.COMP).merged()
        if name == "active":
            got = self.layer(cell, L.COMP)
            return (got + self.fill(L.COMP) if fill else got).merged()
        if name == "via":
            got = kdb.Region()
            for v in L.VIAS:
                got += self.layer(cell, v)
            return got.merged()
        got = self.layer(cell, DRAWN[name])
        if cell is self.top and not fill and name in METALS + ("poly",):
            got -= self.fill(DRAWN[name])
        return got.merged()

    def um2(self, region):
        return region.area() * self.dbu * self.dbu

    def box(self, x0, y0, x1, y1):
        return kdb.DBox(x0, y0, x1, y1).to_itype(self.dbu)

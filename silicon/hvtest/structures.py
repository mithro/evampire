"""The test structures on the die: (name, junction parameters), in placement order.

Naming: N = N-well, D = deep N-well, then the feature that varies and its size in
micrometres (a "p" stands for the decimal point). Unless a name says otherwise the well is
30 um across with 8 um corners and the P+ substrate ring is 20 um from the well edge.

  T   distance to the P+ ring          C   corner radius of the well
  W   drawn P-well starting at         A   NAT (no P-well) starting at ("o1": overlapping
                                           the well edge by 1 um)
  P / M1 / M2   field plate of poly / Metal1 / Metal2, length beyond the well edge
  R   floating rings (number, then first gap)
  G   gated diode: the plate has its own pad      S  ring 1 has its own pad
  b, c, d  further copies                          L  wide Metal5 lead
  V   in the 6 V (Dualgate) area; Vw the well and its edge only, Vt the termination only
  H   half the side of the well

The first 78 sites (rows 0 to 12) are the die as first laid out for the quarter slot. The
sites after them (MORE_ONE_PAD_FIRST onwards) fill the rest of the half slot 0p5x1: variants
that the first set lacked, and second copies placed far from their originals.

The P+ ring of a ring structure is at least 15 um beyond its last ring, so that the rings
and not the P+ ring limit it.
"""

BASE = {"half": 15.0, "corner": 8.0, "term": 20.0}


def s(**kw):
    return {**BASE, **kw}


def rings(*gaps, width=2.0):
    return [[g, width] for g in gaps]


# Two-pad structures come first: each also takes the site above it.
TWO_PAD = [
    ("NR1S2", s(rings=rings(2.0), sense=True)),
    ("NR1S3", s(rings=rings(3.0), sense=True)),
    ("NR4S", s(rings=rings(1.6, 2.0, 2.5, 3.0), term=35.0, sense=True)),
    # one contacted ring further out: the spacing at which a neighbouring well at another
    # voltage is reached (punch-through), for wells up to the full working voltage; 4 um
    # lies where the punch-through voltage rises most steeply with the gap
    ("NR1S5", s(rings=rings(5.0), term=25.0, sense=True)),
    ("NR1S8", s(rings=rings(8.0), term=28.0, sense=True)),
    ("NR1S4", s(rings=rings(4.0), term=24.0, sense=True)),
    ("NGP4", s(plates={"poly": 4.0}, gate=True)),
    ("NGM1", s(plates={"m1": 6.0}, gate=True)),
    ("NAGM1", s(plates={"m1": 6.0}, gate=True, nat_gap=0.6)),
    # a contacted ring under NAT: the spacing to a neighbouring well where no P-well lies
    # between the two
    ("NAR1S3", s(rings=rings(3.0), sense=True, nat_gap=0.6)),
    ("NAR1S8", s(rings=rings(8.0), term=28.0, sense=True, nat_gap=0.6)),
]

ONE_PAD = [
    # the second copy of the deep N-well reference, at the other end of the die from the first
    ("DT20b", s(kind="dnw")),
    # what surrounds a plain N-well: distance to the P+ ring, and the corner
    ("NT1", s(term=1.0)), ("NT5", s(term=5.0)), ("NT20", s()), ("NW0b", s(pwell_gap=0.0)),
    ("NC0", s(corner=0.0)), ("NC15", s(corner=15.0)),
    # a drawn P-well at a set distance
    ("NW0", s(pwell_gap=0.0)), ("NW1p5", s(pwell_gap=1.5)),
    ("NW3", s(pwell_gap=3.0)), ("NW6", s(pwell_gap=6.0)),
    # NAT keeps the generated P-well away
    ("NA0p6", s(nat_gap=0.6)), ("NC0b", s(corner=0.0)), ("NA0p6T10", s(nat_gap=0.6, term=10.0)),

    ("NA0p6C0", s(nat_gap=0.6, corner=0.0)),
    ("NAM1_3", s(nat_gap=0.6, plates={"m1": 3.0})), ("NAM1_6", s(nat_gap=0.6, plates={"m1": 6.0})),
    ("NAM1_10", s(nat_gap=0.6, plates={"m1": 10.0})),
    ("NAM2_12", s(nat_gap=0.6, plates={"m2": 12.0})),
    # field plates on a plain N-well
    ("NP1", s(plates={"poly": 1.0})), ("NP2", s(plates={"poly": 2.0})), ("NP4", s(plates={"poly": 4.0})),
    ("NM1_3", s(plates={"m1": 3.0})), ("NM1_6", s(plates={"m1": 6.0})), ("NM1_10", s(plates={"m1": 10.0})),
    ("NM2_6", s(plates={"m2": 6.0})), ("NM2_12", s(plates={"m2": 12.0})),
    ("NPM12", s(plates={"poly": 2.0, "m1": 5.0, "m2": 9.0})),
    # floating rings
    ("NR1_1p4", s(rings=rings(1.4))), ("NR1_2", s(rings=rings(2.0))), ("NR1_3", s(rings=rings(3.0))),
    ("NR3_1p5", s(rings=rings(1.5, 2.0, 2.5), term=30.0)), ("NR3_2", s(rings=rings(2.0, 2.5, 3.0), term=30.0)),
    ("NR3W1", s(rings=rings(2.0, 2.5, 3.0, width=1.0), term=30.0)),
    ("NR3W3", s(rings=rings(2.0, 2.5, 3.0, width=3.0), term=35.0)),
    ("NR5_1p4", s(rings=rings(1.4, 1.7, 2.0, 2.4, 2.8), term=36.0)),
    ("NR5_2", s(rings=rings(2.0, 2.5, 3.0, 3.5, 4.0), term=40.0)),
    ("NR3M1", s(rings=rings(2.0, 2.5, 3.0), plates={"m1": 3.0}, term=30.0)),
    # deep N-well
    ("DT2p6", s(kind="dnw", term=2.6)),
    ("DT20", s(kind="dnw")),
    ("DC0", s(kind="dnw", corner=0.0)),
    ("DM1_6", s(kind="dnw", plates={"m1": 6.0})),
    # deep N-well with NAT overlapping its edge: no P-well can lie beside the junction
    ("DAo1", s(kind="dnw", nat_gap=-1.0)),
    # floating rings under NAT: what rings do where no P-well lies between them
    ("NAR1_2", s(rings=rings(2.0), nat_gap=0.6)),
    ("NAR3_2", s(rings=rings(2.0, 2.5, 3.0), term=30.0, nat_gap=0.6)),
    ("DAo1M1_6", s(kind="dnw", nat_gap=-1.0, plates={"m1": 6.0})),
    # references: a pad and lead with no junction; second copies of three structures, placed
    # far from the first, for the spread across the die; and a plain well whose Metal5 lead
    # is 30 um wide, to show what the lead itself does to the junction it crosses
    ("OPEN", s(kind="open")), ("NT20b", s()),
    ("NA0p6b", s(nat_gap=0.6)), ("NT20L", s(lead_w=30.0)),
    # more copies of the two structures whose ratio decides whether a deep P layer lies
    # under N-well (a plate gains about a quarter over the plain well, or nothing), the
    # wide-lead control on the plate structure, and the plate on a square-cornered well:
    # whether a plate rescues a 90-degree vertex
    ("NT20c", s()), ("NM1_6b", s(plates={"m1": 6.0})),
    ("NM1_6L", s(plates={"m1": 6.0}, lead_w=30.0)),
    ("NM1_6C0", s(plates={"m1": 6.0}, corner=0.0)),
    ("NR1_2L", s(rings=rings(2.0), lead_w=30.0)),
    # the plain well in the 6 V area: the PDK models give the N-well 14 V there and 11 V
    # in the 3.3 V area (where every other structure is) with the same capacitance
    ("NT20V", s(dualgate=True)),
]

# --- the second half of the die -------------------------------------------------------------
# Row 13 is odd, so it takes single-pad structures: the ones the quarter slot had no room for.
MORE_ONE_PAD_FIRST = [
    ("NT10", s(term=10.0)), ("NA2", s(nat_gap=2.0)),
    ("DW1p5", s(kind="dnw", pwell_gap=1.5)), ("DM1_10", s(kind="dnw", plates={"m1": 10.0})),
    ("DPM12", s(kind="dnw", plates={"poly": 2.0, "m1": 5.0, "m2": 9.0})),
    ("DAo1C0", s(kind="dnw", nat_gap=-1.0, corner=0.0)),
]

MORE_TWO_PAD = [
    # contacted rings under NAT at the gaps the plain series has: the spacing rule for
    # neighbouring wells where no P-well lies between them
    ("NAR1S2", s(rings=rings(2.0), sense=True, nat_gap=0.6)),
    ("NAR1S5", s(rings=rings(5.0), term=25.0, sense=True, nat_gap=0.6)),
    ("NAR1S4", s(rings=rings(4.0), term=24.0, sense=True, nat_gap=0.6)),
    # gated diodes: a Metal2 plate (thicker oxide), the same under NAT, and the deep N-well.
    # Polysilicon may not lie under NAT (rules NAT.9 and NAT.12), so no plate there is poly.
    ("NGM2", s(plates={"m2": 6.0}, gate=True)),
    ("NAGM2", s(plates={"m2": 6.0}, gate=True, nat_gap=0.6)),
    ("DGM1", s(kind="dnw", plates={"m1": 6.0}, gate=True)),
    # a gap between 5 um and 8 um, where the spacing for a neighbour at the working voltage
    # is expected to fall, plain and under NAT; and second copies far from the first
    ("NR1S6p5", s(rings=rings(6.5), term=27.0, sense=True)),
    ("NR1S5b", s(rings=rings(5.0), term=25.0, sense=True)),
    ("NAR1S6p5", s(rings=rings(6.5), term=27.0, sense=True, nat_gap=0.6)),
    ("NGM1b", s(plates={"m1": 6.0}, gate=True)),
    ("NAGM1b", s(plates={"m1": 6.0}, gate=True, nat_gap=0.6)),
]

MORE_ONE_PAD = [
    # corners: cuts between the square corner and the standard 8 um, plain and under NAT, and
    # a plate on a square corner under NAT
    ("NC2", s(corner=2.0)), ("NC4", s(corner=4.0)),
    ("NA0p6C2", s(nat_gap=0.6, corner=2.0)), ("NA0p6C4", s(nat_gap=0.6, corner=4.0)),
    ("NAM1_6C0", s(nat_gap=0.6, plates={"m1": 6.0}, corner=0.0)),
    # the 6 V area: the P-well reference and NAT beside the plain well NT20V, and the plain
    # well with only its well and edge, or only its termination, in that area
    ("NW0V", s(pwell_gap=0.0, dualgate=True)), ("NT20Vw", s(dualgate="well")),
    ("NA0p6V", s(nat_gap=0.6, dualgate=True)), ("NT20Vt", s(dualgate="term")),
    # drawn P-well and P+ ring distances between the first set's steps; NAT further out
    ("NW2", s(pwell_gap=2.0)), ("NW10", s(pwell_gap=10.0)),
    ("NT2", s(term=2.0)), ("NT3", s(term=3.0)), ("NA0p6T5", s(nat_gap=0.6, term=5.0)),
    ("NA1", s(nat_gap=1.0)), ("NA4", s(nat_gap=4.0)),
    # plates: longer Metal1 (with the P+ ring moved out, so that the plate end stays 15 um
    # from it), the shortest Metal2 plate (NM2_3) and the shortest Metal1 plate (NM1_1p5),
    # both below the first set's lengths, where the series still rise, longer polysilicon,
    # and the stepped plate of the two metals with no polysilicon; the longest Metal1 plate,
    # Metal2 at 6 um and the stepped plate again under NAT, where no plate may be polysilicon
    ("NM1_15", s(plates={"m1": 15.0}, term=30.0)), ("NM2_3", s(plates={"m2": 3.0})),
    ("NP6", s(plates={"poly": 6.0})), ("NM12", s(plates={"m1": 5.0, "m2": 9.0})),
    ("NAM1_15", s(nat_gap=0.6, plates={"m1": 15.0}, term=30.0)),
    ("NM1_1p5", s(plates={"m1": 1.5})),
    ("NAM2_6", s(nat_gap=0.6, plates={"m2": 6.0})),
    ("NAM12", s(nat_gap=0.6, plates={"m1": 5.0, "m2": 9.0})),
    # rings: two rings, three rings at wider gaps; under NAT one ring at
    # 3 um, two, five, and three with a plate
    ("NR2_2", s(rings=rings(2.0, 2.5), term=25.0)),
    ("NR3_3", s(rings=rings(3.0, 3.5, 4.0), term=32.0)),
    ("NAR1_3", s(rings=rings(3.0), nat_gap=0.6)),
    ("NAR2_2", s(rings=rings(2.0, 2.5), term=25.0, nat_gap=0.6)),
    ("NAR5_2", s(rings=rings(2.0, 2.5, 3.0, 3.5, 4.0), term=40.0, nat_gap=0.6)),
    ("NAR3M1", s(rings=rings(2.0, 2.5, 3.0), plates={"m1": 3.0}, term=30.0, nat_gap=0.6)),
    # the size of the well: its eight vertices stay, its straight edges shrink or grow
    ("NH10", s(half=10.0)), ("NH35", s(half=35.0)),
    # deep N-well: the P+ ring between 2.6 um and 20 um
    ("DT5", s(kind="dnw", term=5.0)), ("DT10", s(kind="dnw", term=10.0)),
    # the wide lead where no P-well shields the surface from it
    ("NA0p6L", s(nat_gap=0.6, lead_w=30.0)),
    # second copies, far from the first: the references of every group and the structures
    # the decisions rest on
    ("OPENb", s(kind="open")), ("NT20d", s()), ("NW0c", s(pwell_gap=0.0)),
    ("NA0p6c", s(nat_gap=0.6)), ("NM1_6c", s(plates={"m1": 6.0})), ("NC0c", s(corner=0.0)),
    ("NT20Vb", s(dualgate=True)), ("DT20c", s(kind="dnw")),
    ("NAM1_6b", s(nat_gap=0.6, plates={"m1": 6.0})),
    ("NR1_2b", s(rings=rings(2.0))), ("NAR1_2b", s(rings=rings(2.0), nat_gap=0.6)),
    ("NP4b", s(plates={"poly": 4.0})), ("NM2_12b", s(plates={"m2": 12.0})),
    ("NC15b", s(corner=15.0)), ("NT1b", s(term=1.0)), ("NT5b", s(term=5.0)),
    ("NW1p5b", s(pwell_gap=1.5)), ("NW3b", s(pwell_gap=3.0)), ("NW6b", s(pwell_gap=6.0)),
    ("NA0p6C0b", s(nat_gap=0.6, corner=0.0)), ("NM1_6C0b", s(plates={"m1": 6.0}, corner=0.0)),
    ("NPM12b", s(plates={"poly": 2.0, "m1": 5.0, "m2": 9.0})),
    ("NAM2_12b", s(nat_gap=0.6, plates={"m2": 12.0})),
    ("DM1_6b", s(kind="dnw", plates={"m1": 6.0})), ("DAo1b", s(kind="dnw", nat_gap=-1.0)),
    ("NR3_2b", s(rings=rings(2.0, 2.5, 3.0), term=30.0)),
    ("NAR3_2b", s(rings=rings(2.0, 2.5, 3.0), term=30.0, nat_gap=0.6)),
]

SITES = TWO_PAD + ONE_PAD + MORE_ONE_PAD_FIRST + MORE_TWO_PAD + MORE_ONE_PAD

# Wells too large for a standard site; no fill block (it would exceed the NDMY size limit).
BIG = {"corner": 20.0, "term": 6.0, "block": False}
# The first band, lowest: the wells of the quarter-slot die.
BAND_1 = [
    ("CVN", {"half": 100.0, **BIG}),
    ("CVD", {"kind": "dnw", "half": 100.0, **BIG}),
    # no fill block either, so that the two sizes differ in size alone
    ("CVN2", {"half": 50.0, **BIG}),

    # with NAT around it and the P+ ring 20 um out, so that the capacitance sweep can go
    # past the 14 V of a well with a P-well beside it
    ("CVNA", {"half": 50.0, "corner": 20.0, "term": 20.0, "nat_gap": 0.6, "block": "ring"}),
    # a second size, to separate its area from its edge capacitance; the P+ ring is 11 um
    # out, the most that keeps the fill block over the termination under 15000 um2
    ("CVNA2", {"half": 100.0, "corner": 20.0, "term": 11.0, "nat_gap": 0.6, "block": "ring"}),
]

# The second band: the deep N-well's second size (its area against its edge), a third and
# smaller size of the N-well and of the N-well under NAT, a second copy of CVN, the N-well in
# the 6 V area and a second copy of CVNA.
BAND_2 = [
    ("CVD2", {"kind": "dnw", "half": 50.0, **BIG}),
    ("CVN3", {"half": 38.0, **BIG}),
    ("CVNA3", {"half": 38.0, "corner": 20.0, "term": 20.0, "nat_gap": 0.6, "block": "ring"}),
    ("CVNb", {"half": 100.0, **BIG}),
    # the N-well in the 6 V area, and a second copy of the well under NAT
    ("CVNV", {"half": 50.0, "dualgate": True, **BIG}),
    ("CVNAb", {"half": 50.0, "corner": 20.0, "term": 20.0, "nat_gap": 0.6, "block": "ring"}),
]
BANDS = [BAND_1, BAND_2]
LARGE = BAND_1 + BAND_2

"""Catalogue texts: the NAT layer beside an N-well and plates under NAT.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- NAT -------------------------------------------------------------------
E["NA0p6"] = dict(
    p="The main test of the NAT layer: NAT as close to an N-well as the "
      "rules allow.",
    w="NAT covers the termination zone from 0.6 µm outwards. If it "
      "blocks the P-well, bare substrate lies beside the well except in "
      "a strip 0.6 µm wide. That strip is at the foundry's minimum P-well "
      "width, so the generated mask may leave it out.",
    c=[("NT20", "NAT over the termination zone in place of none"),
       ("NA1", "an uncovered strip of 0.6 µm in place of 1 µm"),
       ("NAR1_2", "no ring in place of one floating ring under NAT"),
       ("NAM1_6", "no plate in place of a Metal1 plate over NAT"),
       ("NA0p6b", "nothing: a second copy"),
       ("NA0p6c", "nothing: a third copy, at the north of the die")],
    m="Swept again at 85 °C.",
    r="Much higher than {NT20} while {NT20} is near 14 V: NAT clears the "
      "edge (assumption An), and the plates and rings under NAT show what "
      "can be built on it. Equal to {NT20} at a low value: either the "
      "strip is filled or NAT blocks nothing (A). Equal to {NT20} at a "
      "high value: no P-well is generated anywhere (B), so NAT has "
      "nothing to block, which the simulation gives as well. The mean of "
      "this structure and its two copies is the group 4 value of the "
      "decision and, under An, the reference of every structure under "
      "NAT.",
    l="A strip always remains, so the structure never has NAT against "
      "the junction. Its strip is the narrowest on the die; {NA1}, {NA2} "
      "and {NA4} widen it.")
E["NA0p6T10"] = dict(
    p="Repeats the ring-distance check under NAT with the P+ ring at "
      "10 µm.",
    w="NAT ends 0.5 µm short of the P+ ring, so here it is 8.9 µm wide. "
      "If NAT clears the P-well, the depletion region spreads through "
      "that width and the P+ ring is the first heavily doped region it "
      "can meet.",
    c=[("NA0p6", "the ring is at 10 µm in place of 20 µm"),
       ("NA0p6T5", "the ring is at 10 µm in place of 5 µm"),
       ("NT10", "NAT over the termination zone in place of none")],
    m="",
    r="Equal to {NA0p6}: a NAT region 9 µm wide is enough. Below it: the "
      "depletion region reaches the P+ ring before breakdown, and the "
      "value at 20 µm is a lower bound for the structures that share "
      "that distance.",
    l="It tests the ring distance only if NAT clears the edge. "
      "Otherwise P-well limits it as it limits {NT20}.")
E["NA0p6C0"] = dict(
    p="Measures the cost of a square corner when NAT, not P-well, lies "
      "beside the well.",
    w="The well has four 90° vertices and the NAT outline follows them "
      "at 0.6 µm. If NAT clears the edge, the vertices carry the highest "
      "field, as in {NC0}.",
    c=[("NA0p6", "four 90° vertices in place of eight of 135°"),
       ("NA0p6C4", "no cut in place of the cut of a 4 µm radius"),
       ("NC0", "NAT over the termination zone in place of none"),
       ("NAM1_6C0", "no plate in place of a Metal1 plate"),
       ("NA0p6C0b", "nothing: a second copy")],
    m="",
    r="Below {NA0p6} by the same amount as {NC0} is below {NT20}: the "
      "silicon under NAT behaves as bare substrate does.",
    l="The corner section is a cylinder of 1 µm radius, as for {NC0}, "
      "so the corner prediction is probably pessimistic: the measured "
      "value may be higher. The NAT outline is square too, so its own "
      "corners leave the uncovered strip no wider at the vertices.")
E["NA0p6b"] = dict(
    p="Gives the spread across the die for a well under NAT: a second "
      "copy of {NA0p6}.",
    w="The drawing is identical to {NA0p6}. A well whose edge is cleared "
      "by NAT depends on the alignment of the NAT mask to the well, "
      "which a plain well does not, so its spread may be larger.",
    c=[("NA0p6", "nothing but the position on the die"),
       ("NA0p6c", "nothing but the position on the die"),
       ("NT20b", "the same check on a plain well")],
    m="Swept with the same settings as {NA0p6} and in the same session.",
    r="A spread larger than that of the plain copies points to the "
      "0.6 µm strip, whose width is set by two masks. It is one of the "
      "three members of the NA0p6 mean.",
    l="Three copies give a spread, not a distribution.")

# ---- plates under NAT ------------------------------------------------------
# Rules NAT.9 and NAT.12 forbid polysilicon under NAT, so every plate under
# NAT is metal.
E["NAM1_3"] = dict(
    p="The shortest Metal1 plate over NAT: 3 µm beyond the edge.",
    w="The plate crosses the 0.6 µm strip and 2.4 µm of NAT. It widens "
      "the depletion region under itself, but ends inside the width that "
      "the region would reach unaided, so it moves the field peak only "
      "part of the way.",
    c=[("NA0p6", "a Metal1 plate of 3 µm in place of none"),
       ("NAM1_6", "a plate of 3 µm in place of 6 µm"),
       ("NAM2_6", "Metal1 to 3 µm in place of Metal2 to 6 µm"),
       ("NM1_3", "NAT under the plate in place of none")],
    m="",
    r="Above {NA0p6}: a plate works on the silicon under NAT.",
    l="If the strip beside the well holds P-well, the plate covers it "
      "and cannot help, as under assumption A.")
E["NAM1_6"] = dict(
    p="The Metal1 plate of middle length over NAT. If NAT is what "
      "clears an N-well edge, this is the termination a circuit would "
      "use.",
    w="The plate ends 6 µm out, a little beyond the unaided depletion "
      "width. The surface under it is depleted to its end, the field at "
      "the well's curved edge is relieved, and the peak moves to the "
      "plate's end, where 1.18 µm of oxide keeps it moderate.",
    c=[("NAM1_3", "a plate of 6 µm in place of 3 µm"),
       ("NAM1_10", "a plate of 6 µm in place of 10 µm"),
       ("NAM2_6", "Metal1 in place of Metal2 at the same length"),
       ("NM1_6", "NAT under the plate in place of none"),
       ("NAM1_6b", "nothing: a second copy, at the north of the die")],
    m="",
    r="Equal to {NM1_6} under assumption B: NAT changes nothing that a "
      "plate cares about. Under An the mean of this structure and "
      "{NAM1_6b}, over the mean of {NA0p6} and its copies, is the "
      "breakdown ratio that bears on whether a deep P layer lies under "
      "the N-wells.",
    l="Polysilicon may not lie under NAT, so the thinner-oxide plate "
      "that gains most elsewhere cannot be combined with it.")
E["NAM1_10"] = dict(
    p="A Metal1 plate of 10 µm over NAT, to see whether length beyond "
      "6 µm adds anything.",
    w="Once the plate reaches past the depletion region it has nothing "
      "more to deplete. The extra length only moves the plate's end "
      "towards the P+ ring, which shortens the silicon left to hold the "
      "voltage.",
    c=[("NAM1_6", "a plate of 10 µm in place of 6 µm"),
       ("NAM1_15", "a plate of 10 µm in place of 15 µm"),
       ("NM1_10", "NAT under the plate in place of none")],
    m="",
    r="Equal to {NAM1_6}: 6 µm is long enough.",
    l="The plate's end is 10 µm from the P+ ring. A lower value than "
      "{NAM1_6} could come from that distance and not from the plate.")
E["NAM2_12"] = dict(
    p="A Metal2 plate over NAT, 12 µm long: the longest of the Metal2 "
      "plates under NAT.",
    w="Metal2 lies over 2.33 µm of oxide, so it draws the depletion "
      "region out more weakly than Metal1 and leaves a lower field at "
      "its own end. It needs more length for the same effect.",
    c=[("NAM2_6", "a plate of 12 µm in place of 6 µm"),
       ("NAM1_10", "Metal2 to 12 µm in place of Metal1 to 10 µm"),
       ("NM2_12", "NAT under the plate in place of none"),
       ("NAM2_12b", "nothing: a second copy, at the north of the die")],
    m="",
    r="Above {NAM2_6}: Metal2 under NAT wants more length than 6 µm. "
      "Equal to it, which the simulation predicts: 6 µm of Metal2 is "
      "already enough. Above {NAM1_10}: thicker oxide is the better trade "
      "under NAT.",
    l="The plate's end is 8 µm from the P+ ring, so a loss against "
      "{NAM2_6} could come from that distance and not from the length.")

"""Catalogue texts: field plates joined to an N-well and floating rings under NAT, second set.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- field plates joined to an N-well -------------------------------------
E["NM1_15"] = dict(
    p="The longest Metal1 plate, 15 µm: whether length beyond 10 µm gains "
      "anything once the plate's end keeps its distance from the P+ ring.",
    w="The P+ ring is 30 µm out, so the plate's end stays 15 µm from it, "
      "as the end of a shorter plate on a standard well does. Beyond the "
      "depletion width the plate has nothing more to deplete; the extra "
      "length only moves the field peak further out over silicon that "
      "holds little voltage.",
    c=[("NM1_10", "a plate of 15 µm in place of 10 µm, and the P+ ring at "
                  "30 µm in place of 20 µm"),
       ("NAM1_15", "no NAT under the plate in place of NAT")],
    m="",
    r="Equal to {NM1_10}: the gain has stopped by 10 µm. Higher: a "
      "Metal1 plate keeps gaining with length when its end stays clear "
      "of the P+ ring.",
    l="Its P+ ring is further out than that of {NM1_10}, so the two "
      "differ in two dimensions; the distance from plate end to ring is "
      "kept, which is the one that matters.")
E["NM2_3"] = dict(
    p="The shortest Metal2 plate, 3 µm: the rising part of the Metal2 "
      "length series, below the lengths from which the simulation "
      "predicts no further gain.",
    w="Over 2.33 µm of oxide the plate couples to the surface about half "
      "as strongly as Metal1. At 3 µm it ends inside the unaided "
      "depletion width, so it relieves the curved edge only in part, and "
      "its end stands over silicon that still holds much of the voltage.",
    c=[("NM2_6", "a plate of 3 µm in place of 6 µm"),
       ("NM1_3", "Metal2 in place of Metal1 at the same length"),
       ("NT20", "a Metal2 plate of 3 µm in place of none")],
    m="",
    r="Below {NM2_6}, which the simulation predicts by 0.8 V at the "
      "straight edge and 3.2 V at the corner section under BL: the Metal2 "
      "series still rises between 3 µm and 6 µm. Equal to it: 3 µm of "
      "Metal2 is already enough.",
    l="The plate's end is 17 µm from the P+ ring. Its inner part lies "
      "above the Metal1 of the contact ring, as for {NM2_6}. No "
      "structure under NAT repeats this length.")
E["NM1_1p5"] = dict(
    p="The shortest Metal1 plate, 1.5 µm: the rising part of the Metal1 "
      "length series, below {NM1_3}.",
    w="Metal1 lies over 1.18 µm of oxide, so a plate of 1.5 µm reaches "
      "little further out than its own height above the silicon. It "
      "holds only the innermost part of the surface beside the curved "
      "edge near the well's potential, well inside the unaided depletion "
      "width.",
    c=[("NM1_3", "a plate of 1.5 µm in place of 3 µm"),
       ("NT20", "a Metal1 plate of 1.5 µm in place of none"),
       ("NP1", "Metal1 over 1.18 µm in place of polysilicon over "
               "0.32 µm at a similar length")],
    m="",
    r="Below {NM1_3} by about 2 V, which the simulation predicts, 86.6 V "
      "against 88.5 V at the edge under BL: a Metal1 plate has nearly "
      "its full gain within 1.5 µm. Half-way between {NT20} and {NM1_3}: "
      "the gain grows with length below 3 µm.",
    l="From 3 µm to 15 µm the simulated Metal1 series rises by about "
      "2 V more, so the whole series is nearly flat, and the 2 V to "
      "{NM1_3} is far inside the 15 % tolerance of a ratio. No structure "
      "under NAT repeats this length.")
E["NM12"] = dict(
    p="A stepped plate of two metals on a plain well: Metal1 to 5 µm and "
      "Metal2 to 9 µm, with no polysilicon and no NAT.",
    w="Each layer ends where the next, over thicker oxide, takes over, "
      "so the surface potential falls in two stages. It is {NPM12} "
      "without its polysilicon step, and {NAM12} without NAT, so it "
      "separates the two differences between those structures.",
    c=[("NPM12", "no polysilicon step in place of polysilicon to 2 µm"),
       ("NAM12", "no NAT in place of NAT under the plates"),
       ("NM2_6", "Metal1 to 5 µm under a Metal2 plate of 9 µm in place "
                 "of Metal2 alone to 6 µm")],
    m="",
    r="Equal to {NPM12}: the polysilicon step adds nothing, and the "
      "plate that NAT allows loses nothing. Below it, which the "
      "simulation predicts by a little: the polysilicon step is worth "
      "its oxide stress. Against {NAM12}, what NAT changes under the "
      "same plate.",
    l="Under assumption A the P-well beside the well limits it, as every "
      "plate on a plain well.")
E["NP6"] = dict(
    p="The longest polysilicon plate, 6 µm: whether polysilicon gains "
      "beyond 4 µm, and what its oxide holds over a longer edge.",
    w="The plate reaches past the unaided depletion width. At its end "
      "the silicon is near the substrate's potential while the plate is "
      "at the well's, so almost the whole voltage stands across 0.32 µm "
      "of oxide, as under {NP4}, along a longer outline.",
    c=[("NP4", "a plate of 6 µm in place of 4 µm"),
       ("NM1_6", "polysilicon over 0.32 µm in place of Metal1 over "
                 "1.18 µm at the same length")],
    m="A second sweep straight after the first shows whether the oxide "
      "survived.",
    r="Equal to {NP4}: polysilicon gains nothing beyond 4 µm. Higher, "
      "which the simulation predicts by a little: it still gains. A "
      "short on the second sweep: the oxide failed before the junction "
      "did.",
    l="The oxide limit and the junction limit are close, so a failure "
      "here cannot tell which length would have held more. Polysilicon "
      "is not allowed under NAT, so no NAT structure repeats it.")

# ---- second copies of plates, far to the north ----------------------------
_FAR = ("A gradient along the die, such as a dose or oxide thickness "
        "that changes from south to north, shows as a copy that holds "
        "more, or less, than its original on most dies, in the same "
        "direction as the other far pairs. Random spread scatters both "
        "ways.")
_PAIR = ("The analysis gives the median over the dies of this copy over "
         "its original on the same die, which agrees when it lies within "
         "15 % of 1, the tolerance of a ratio.")
E["NM1_6c"] = dict(
    p="A third copy of the Metal1 plate of 6 µm, 2.6 mm north of "
      "{NM1_6} and 1.8 mm north of {NM1_6b}: the plated half of the "
      "deep-layer ratio sampled across the die.",
    w="The drawing is identical to {NM1_6}. " + _FAR,
    c=[("NM1_6", "nothing but the position on the die"),
       ("NM1_6b", "nothing but the position on the die"),
       ("NT20d", "the plated half of the ratio, in place of the plain "
                 "half, in the same part of the die")],
    m="Swept with the same settings as {NM1_6} and in the same session.",
    r="Under B the mean of {NM1_6}, {NM1_6b} and this copy, over the "
      "group 1 value, the mean of {NT20}, {NT20b}, {NT20c} and {NT20d}, "
      "is compared with the predicted ratio. A mean over both ends of the "
      "die cancels a gradient to first order. " + _PAIR,
    l="Three copies give a spread, not a distribution.")
E["NP4b"] = dict(
    p="A second copy of the polysilicon plate {NP4}, far to the north: the "
      "spread of a plate over thin oxide.",
    w="The drawing is identical to {NP4}. A plate over 0.32 µm of oxide "
      "depends strongly on that thickness, so it is the plate most "
      "likely to show a gradient. " + _FAR,
    c=[("NP4", "nothing but the position on the die"),
       ("NM2_12b", "the same check on the thickest-oxide plate")],
    m="Swept with the same settings as {NP4}, after every other "
      "breakdown sweep of the die.",
    r=_PAIR + " A difference larger than that of the Metal2 pair points "
      "to the thin oxide.",
    l="An oxide failure on either copy ends the comparison on that die.")
E["NM2_12b"] = dict(
    p="A second copy of the Metal2 plate {NM2_12}, far to the north: the "
      "spread of a plate over thick oxide.",
    w="The drawing is identical to {NM2_12}. A weakly coupled plate "
      "depends little on the oxide thickness, so a gradient seen here "
      "points to the silicon rather than the dielectric. " + _FAR,
    c=[("NM2_12", "nothing but the position on the die"),
       ("NP4b", "the same check on the thinnest-oxide plate")],
    m="Swept with the same settings as {NM2_12} and in the same session.",
    r=_PAIR,
    l="One pair, as for the other copies.")
E["NM1_6C0b"] = dict(
    p="A second copy of {NM1_6C0}, the plate on a square-cornered well, "
      "far to the north.",
    w="The drawing is identical to {NM1_6C0}. Its breakdown is set at "
      "four 90° vertices under the plate, small volumes whose rounding "
      "by the implant may vary more across the die than a straight edge. "
      + _FAR,
    c=[("NM1_6C0", "nothing but the position on the die"),
       ("NC0c", "the same check without the plate")],
    m="Swept with the same settings as {NM1_6C0} and in the same "
      "session.",
    r="The mean of {NM1_6C0} and this copy is the value of the rescued "
      "vertex. " + _PAIR,
    l="Two copies give a difference, not a distribution.")
E["NPM12b"] = dict(
    p="A second copy of the stepped plate {NPM12}, far to the north.",
    w="The drawing is identical to {NPM12}. Three layers end at three "
      "distances, so a gradient in any one oxide moves this structure. "
      + _FAR,
    c=[("NPM12", "nothing but the position on the die"),
       ("NP4b", "the same check on polysilicon alone")],
    m="Swept with the same settings as {NPM12}, after every other "
      "breakdown sweep of the die.",
    r=_PAIR,
    l="Its polysilicon step carries the oxide risk of {NP4}, so a short "
      "on either copy ends the comparison on that die.")

# ---- floating rings under NAT ---------------------------------------------
E["NAR1_3"] = dict(
    p="One floating ring under NAT at a gap of 3 µm: with {NAR1_2}, the "
      "gap series of a single ring where no P-well lies between ring and "
      "well.",
    w="NAT covers the gap from 0.6 µm to 0.6 µm short of the ring, a "
      "strip 1.8 µm wide. The ring picks up later than at 2 µm, so the "
      "well's edge holds a larger step and the ring's outer edge less.",
    c=[("NAR1_2", "a gap of 3 µm in place of 2 µm"),
       ("NR1_3", "NAT round the ring in place of none")],
    m="",
    r="The order of {NAR1_2} and this structure gives the side of the "
      "best gap under NAT. Equal to {NA0p6} at a low value: P-well fills "
      "the strips.",
    l="Three uncovered strips 0.6 µm wide lie beside the ring and the "
      "well, as for {NAR1_2}.")
E["NAR2_2"] = dict(
    p="Two floating rings under NAT, at gaps of 2 µm and 2.5 µm: the "
      "middle of the count series {NAR1_2}, this structure, {NAR3_2} and "
      "{NAR5_2}.",
    w="The rings repeat those of {NR2_2}, with the P+ ring 25 µm out. "
      "NAT lies in three strips round the two rings. Ring 2 picks up from "
      "ring 1 once the depletion region crosses the second gap.",
    c=[("NAR1_2", "two rings in place of one"),
       ("NAR3_2", "two rings in place of three"),
       ("NR2_2", "NAT round the rings in place of none")],
    m="",
    r="Between {NAR1_2} and {NAR3_2}: each ring under NAT takes a share. "
      "Equal to {NAR1_2}: ring 2 is not reached. Equal to {NAR3_2}, "
      "which the simulation predicts: ring 3 adds nothing to two rings.",
    l="Five uncovered strips lie beside the rings and the well.")
E["NAR5_2"] = dict(
    p="Five floating rings under NAT, from a gap of 2 µm: the longest "
      "termination under NAT, matching {NR5_2}.",
    w="The gaps widen from 2 µm to 4 µm and the P+ ring is 40 µm out. "
      "NAT is cut into six strips. The outer rings sit at low "
      "potentials, where a wide gap may be more than the depletion region "
      "crosses before breakdown.",
    c=[("NAR3_2", "five rings in place of three"),
       ("NR5_2", "NAT round the rings in place of none")],
    m="",
    r="Equal to {NAR3_2}, which the simulation predicts: the outer "
      "rings are never reached, as {NR5_2} would show in bare substrate.",
    l="Eleven uncovered strips lie beside the rings and the well, so it "
      "is the structure most exposed to P-well in a narrow strip. Its "
      "corner section under BL is not resolved, and its edge section "
      "with oxide charge gave no result; the table marks both.")
E["NAR3M1"] = dict(
    p="Three floating rings under NAT with a Metal1 plate over the first "
      "gap: {NR3M1} where no P-well lies between the rings.",
    w="The plate, joined to the well, extends 3 µm and covers the first "
      "gap and half of ring 1. Metal1 may lie over NAT; polysilicon may "
      "not (rules NAT.9 and NAT.12). The plate holds the surface of the "
      "first gap at a known potential against charge on the oxide.",
    c=[("NAR3_2", "a Metal1 plate of 3 µm in place of none"),
       ("NR3M1", "NAT round the rings in place of none")],
    m="Three sweeps matter here: less walk-out than {NAR3_2} is the "
      "plate's benefit.",
    r="Equal to {NAR3_2} with less walk-out: the plate stabilises the "
      "first gap under NAT without changing the breakdown.",
    l="Under the plate NAT covers only the strip from 0.6 µm to 1.4 µm, "
      "so the plate acts mostly on uncovered silicon.")
E["NAR1_2b"] = dict(
    p="A second copy of {NAR1_2}, far to the north: the spread of a ring "
      "under NAT.",
    w="The drawing is identical to {NAR1_2}. Its strips are set by the "
      "NAT mask aligned to the well, so alignment that varies across the "
      "die moves it where a plain ring would not move. " + _FAR,
    c=[("NAR1_2", "nothing but the position on the die"),
       ("NR1_2b", "the same check on a ring without NAT")],
    m="Swept with the same settings as {NAR1_2} and in the same session.",
    r=_PAIR + " A difference larger than that of the plain ring pair "
      "points to the strips.",
    l="Two copies give a difference, not a distribution.")
E["NAR3_2b"] = dict(
    p="A second copy of {NAR3_2}, far to the north: the spread of the "
      "multi-ring termination under NAT.",
    w="The drawing is identical to {NAR3_2}. Seven uncovered strips set by "
      "the NAT mask make it the most alignment-sensitive pair on the die. " + _FAR,
    c=[("NAR3_2", "nothing but the position on the die"),
       ("NR3_2b", "the same check on rings without NAT")],
    m="Swept with the same settings as {NAR3_2} and in the same session.",
    r=_PAIR,
    l="Two copies give a difference, not a distribution.")

"""Catalogue texts: the NAT layer beside an N-well and plates under NAT, second set.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- width of the strip beside the well ------------------------------------
# NAT starts further out than the 0.6 um of NA0p6, so the strip of silicon
# that NAT leaves uncovered beside the well is wider.
E["NA1"] = dict(
    p="Widens the uncovered strip between the well and NAT to 1 µm: the "
      "first step of the strip-width series.",
    w="NAT covers the termination zone from 1 µm outwards. If the "
      "foundry generates P-well wherever its mask leaves room for a "
      "printable shape, a strip only just above the minimum width may "
      "receive it while the 0.6 µm strip of {NA0p6} does not. P-well in "
      "the strip touches the well, as in {NW0}.",
    c=[("NA0p6", "a strip of 1 µm in place of 0.6 µm"),
       ("NA2", "a strip of 1 µm in place of 2 µm")],
    m="",
    r="Equal to {NA0p6}: the strip stays empty at 1 µm as well. Equal to "
      "{NW0} while {NA0p6} is much higher: P-well fills a strip of 1 µm, "
      "and NAT must start closer than that.",
    l="The strip width is set by two masks aligned separately, so its "
      "true width varies from die to die by the alignment error. Under "
      "assumption A every width is filled, and the series shows nothing "
      "beyond {NA0p6}. No simulated process fills a wide strip and leaves "
      "a narrow one empty, so the prediction is that of {NA0p6} under "
      "every process.")
E["NA2"] = dict(
    p="An uncovered strip of 2 µm between the well and NAT: the middle "
      "of the strip-width series.",
    w="NAT covers the termination zone from 2 µm outwards. A strip this "
      "wide is far above any minimum P-well width, so a generation rule "
      "that fills open gaps would fill it. Bare substrate in the strip "
      "instead behaves as under NAT.",
    c=[("NA1", "a strip of 2 µm in place of 1 µm"),
       ("NA4", "a strip of 2 µm in place of 4 µm"),
       ("NW1p5", "NAT from 2 µm with nothing drawn in the strip, in place "
                 "of a drawn P-well from 1.5 µm")],
    m="",
    r="Equal to {NA0p6}: NAT clears the edge whatever the strip width, "
      "and the P-well is generated only outside NAT and away from the "
      "N-well. Low while {NA0p6} is high: the strip width at which "
      "P-well appears lies between those of the two structures.",
    l="As for {NA1}.")
E["NA4"] = dict(
    p="The widest uncovered strip, 4 µm: the end of the strip-width "
      "series.",
    w="NAT covers the termination zone from 4 µm outwards. Under "
      "assumption B the strip is bare substrate and the depletion region "
      "crosses it into the silicon under NAT, so the well behaves as "
      "{NA0p6}. A generated P-well in the strip would touch the well and "
      "limit it as in {NW0}.",
    c=[("NA2", "a strip of 4 µm in place of 2 µm"),
       ("NA0p6", "a strip of 4 µm in place of 0.6 µm"),
       ("NW3", "NAT from 4 µm with nothing drawn in the strip, in place "
               "of a drawn P-well from 3 µm")],
    m="",
    r="With {NA0p6} high and this structure low, the generated P-well "
      "appears in wide strips and not in narrow ones, and {NA1} and "
      "{NA2} locate the width. Equal to {NA0p6} at a high value: the "
      "strip stays empty at every width the die has.",
    l="As for {NA1}. If P-well fills only part of the strip, away from "
      "the edge, the result reads as the drawn P-well series does, and "
      "the structure alone cannot tell where in the strip it lies.")

# ---- P+ ring distance and corners under NAT --------------------------------
E["NA0p6T5"] = dict(
    p="The P+ ring 5 µm from a well under NAT: the shortest step of the "
      "ring-distance series under NAT, with {NA0p6T10} and {NA0p6}.",
    w="NAT runs from 0.6 µm to 0.5 µm short of the ring, 3.9 µm of "
      "silicon. If NAT clears the P-well and the depletion region of the "
      "well reaches the heavily doped P+ ring before the well breaks "
      "down, the field then rises faster with every further volt.",
    c=[("NA0p6T10", "the ring is at 5 µm in place of 10 µm"),
       ("NT5", "NAT over the termination zone in place of none")],
    m="",
    r="Below {NA0p6T10}: the depletion region of a well under NAT "
      "reaches 5 µm before breakdown. Equal to it, which the simulation "
      "predicts: it does not, and 5 µm is enough. The three distances "
      "give the spacing a P+ guard ring needs from a well under NAT.",
    l="It tests the ring distance only if NAT clears the edge. Under A "
      "P-well limits it before the ring is reached.")
E["NA0p6C4"] = dict(
    p="A corner cut for a 4 µm radius under NAT: between the square "
      "corner of {NA0p6C0} and the standard corner of {NA0p6}.",
    w="The cut takes 2.3 µm off each side, so the eight 135° vertices "
      "stand closer together than on {NA0p6}. If NAT clears the edge, "
      "the field at each vertex is set by bare substrate, as for {NC4}.",
    c=[("NA0p6C2", "a cut of 2.3 µm in place of 1.2 µm"),
       ("NA0p6", "a cut of 2.3 µm in place of 4.7 µm"),
       ("NC4", "NAT over the termination zone in place of none")],
    m="",
    r="The corner series under NAT, {NA0p6C0}, {NA0p6C2}, this structure "
      "and {NA0p6}, follows the plain series {NC0}, {NC2}, {NC4} and "
      "{NT20} if silicon under NAT behaves as bare substrate.",
    l="Its corner section is an arc of the nominal radius and its "
      "vertices are not simulated, so the prediction is optimistic at "
      "the vertices. Under A the strip's P-well hides the corner.")
E["NA0p6C2"] = dict(
    p="A corner cut for a 2 µm radius under NAT: the step after the "
      "square corner of {NA0p6C0} in the corner series under NAT.",
    w="The cut takes 1.2 µm off each side, so the eight 135° vertices "
      "stand close together, near the point where the square corner had "
      "its single 90° vertex. If NAT clears the edge, the field at each "
      "vertex is set by bare substrate, as for {NC2}.",
    c=[("NA0p6C0", "eight 135° vertices in place of four of 90°"),
       ("NA0p6C4", "a cut of 1.2 µm in place of 2.3 µm"),
       ("NC2", "NAT over the termination zone in place of none")],
    m="",
    r="Above {NA0p6C0} by as much as {NC2} is above {NC0}: the silicon "
      "under NAT behaves as bare substrate at the corners too.",
    l="As for {NA0p6C4}.")
E["NA0p6L"] = dict(
    p="Shows whether the Metal5 lead changes a well under NAT, where no "
      "P-well shields the surface from it.",
    w="The lead is at the well's voltage, 5.76 µm above the silicon. "
      "Over bare substrate it acts as a weak field plate and depletes "
      "the surface it crosses, which a heavily doped P-well would resist. "
      "Here it is 30 µm wide and covers the whole east side and both its "
      "vertices.",
    c=[("NA0p6", "a lead 30 µm wide in place of 6 µm"),
       ("NT20L", "NAT over the termination zone in place of none")],
    m="",
    r="Equal to {NA0p6}: leaving the lead out of the simulation costs "
      "nothing under NAT either. Lower: the lead harms the junction where "
      "NAT clears the edge, and every structure under NAT carries that "
      "over 6 µm.",
    l="A lead that helps is hidden by the three sides it does not cover. "
      "The simulation has no lead, so its prediction is that of "
      "{NA0p6}.")

# ---- plates under NAT ------------------------------------------------------
# Rules NAT.9 and NAT.12 forbid polysilicon under NAT, so every plate here
# is metal.
E["NAM1_6C0"] = dict(
    p="Shows whether a Metal1 plate rescues a square corner under NAT, "
      "the form of the corner question for a circuit that relies on NAT.",
    w="The Metal1 plate follows the square outline and extends 6 µm "
      "beyond each side and each 90° vertex, over the strip and NAT. "
      "Over a vertex it spreads the depletion region outwards in every "
      "direction at once, which relieves the crowding of the field there.",
    c=[("NA0p6C0", "a Metal1 plate of 6 µm in place of none"),
       ("NAM1_6", "four 90° vertices in place of eight of 135°"),
       ("NM1_6C0", "NAT under the plate in place of none")],
    m="",
    r="Between {NA0p6C0} and {NAM1_6}, as {NM1_6C0} lies between {NC0} "
      "and {NM1_6}: the plate rescues part of the corner under NAT as "
      "it does in bare substrate.",
    l="The plate's own outline has 90° corners over the oxide. The "
      "corner section is a cylinder of 1 µm radius, as for {NC0}, so the "
      "corner prediction is probably pessimistic.")
E["NAM1_15"] = dict(
    p="The longest Metal1 plate under NAT, 15 µm: the end of the Metal1 "
      "length series under NAT.",
    w="The plate reaches well past the depletion region of the well, so "
      "it has nothing more to deplete. The P+ ring is 30 µm out, so the "
      "plate's end stays 15 µm from it, as the shorter plates' ends stay "
      "clear of theirs.",
    c=[("NAM1_10", "a plate of 15 µm in place of 10 µm, and the P+ ring "
                   "at 30 µm in place of 20 µm"),
       ("NM1_15", "NAT under the plate in place of none")],
    m="",
    r="Equal to {NAM1_10}: the gain stopped before 10 µm. Higher: a plate "
      "over NAT keeps gaining with length.",
    l="Its P+ ring is further out than that of {NAM1_10}, so the two "
      "differ in two dimensions; the distance from plate end to ring is "
      "the one kept.")
E["NAM2_9"] = dict(
    p="A Metal2 plate of 9 µm under NAT, between {NAM2_6} and {NAM2_12}: "
      "the length of the Metal2 step of {NAM12}.",
    w="Metal2 lies over 2.33 µm of oxide, about twice that under Metal1, "
      "so it couples to the surface about half as strongly and needs more "
      "length. At 9 µm it reaches past the unaided depletion width over "
      "NAT and spreads the surface potential further.",
    c=[("NAM2_6", "a plate of 9 µm in place of 6 µm"),
       ("NAM2_12", "a plate of 9 µm in place of 12 µm"),
       ("NAM12", "Metal2 alone in place of Metal1 to 5 µm under it"),
       ("NM2_9", "NAT under the plate in place of none")],
    m="",
    r="Between {NAM2_6} and {NAM2_12}: the Metal2 series under NAT rises "
      "with length. Equal to both, which the simulation predicts here "
      "and on a plain well: 6 µm of Metal2 is already enough.",
    l="The Metal2 plate starts over the well's Metal1 contact ring, which "
      "screens its innermost part from the silicon.")
E["NAM2_6"] = dict(
    p="A Metal2 plate of 6 µm under NAT: the same length as {NAM1_6} "
      "over twice the oxide.",
    w="The weaker coupling depletes the surface less than Metal1 does at "
      "the same length, and leaves a lower field in the oxide and in the "
      "silicon under the plate's end. The pair {NAM1_6} and this "
      "structure separates layer from length.",
    c=[("NAM1_6", "Metal2 in place of Metal1 at the same length"),
       ("NAM2_9", "a plate of 6 µm in place of 9 µm"),
       ("NAM2_12", "a plate of 6 µm in place of 12 µm"),
       ("NM2_6", "NAT under the plate in place of none")],
    m="",
    r="Below {NAM1_6}: at this length Metal1 is the better plate under "
      "NAT, as it is on a plain well against {NM2_6}.",
    l="As for {NAM2_9}.")
E["NAM12"] = dict(
    p="A stepped plate under NAT: Metal1 to 5 µm and Metal2 to 9 µm, "
      "with no polysilicon step.",
    w="Each layer ends where the next, over thicker oxide, takes over, "
      "so the surface potential falls in two stages and no single plate "
      "end carries the whole field peak. Rules NAT.9 and NAT.12 forbid "
      "polysilicon under NAT, so the first step of {NPM12} is left out.",
    c=[("NM12", "NAT under the plates in place of none"),
       ("NPM12", "NAT and no polysilicon step in place of no NAT and a "
                 "polysilicon step to 2 µm"),
       ("NAM1_6", "a stepped plate of two metals in place of Metal1 "
                  "alone"),
       ("NAM2_6", "a stepped plate of two metals in place of Metal2 "
                  "alone")],
    m="",
    r="Above every single-metal plate under NAT: stepping is worth its "
      "area there. Equal to the best of them: one metal is enough. The "
      "simulation predicts it equal to {NAM1_6}.",
    l="Against {NPM12} the NAT layer and the missing polysilicon step "
      "change together; {NM12}, the same plate without NAT, separates "
      "them.")

# ---- second copies, far from the first -------------------------------------
E["NA0p6c"] = dict(
    p="A third copy of {NA0p6}, about 2.9 mm north of it, for the spread "
      "and any gradient along the die of a well under NAT.",
    w="The drawing is identical to {NA0p6}. Implant doses, oxide "
      "thickness and mask alignment can change smoothly across a die "
      "5 mm tall. A copy far from its original sees that change, while "
      "copies close together see only random spread.",
    c=[("NA0p6", "nothing but the position on the die"),
       ("NA0p6b", "nothing but the position on the die"),
       ("NT20d", "the same check on a plain well")],
    m="Swept with the same settings as {NA0p6} and in the same session.",
    r="The mean of {NA0p6}, {NA0p6b} and this copy is the group 4 value "
      "of the decision and, under An, the reference of every structure "
      "under NAT. The analysis also gives, for the original and this "
      "copy, the median over the dies of copy over original on the same "
      "die, which agrees within 15 %. A gradient shows as such ratios on "
      "the same side of 1 across most pairs on the die, larger for pairs "
      "further apart. Random spread scatters them both ways.",
    l="One pair of positions samples a gradient at two points, so its "
      "direction across the die is read from all the pairs together, not "
      "from this one.")
E["NA0p6C0b"] = dict(
    p="A second copy of {NA0p6C0}, about 3 mm north of it: the spread of "
      "a square corner under NAT.",
    w="The drawing is identical to {NA0p6C0}. A vertex concentrates the "
      "field on a small volume, so its breakdown depends on how the "
      "implant rounds that one point and on where the NAT outline lands "
      "beside it, and may vary more than an edge does.",
    c=[("NA0p6C0", "nothing but the position on the die"),
       ("NC0c", "the same check without NAT")],
    m="Swept with the same settings as {NA0p6C0} and in the same "
      "session.",
    r="The mean of the two is the square-corner value under NAT. Their "
      "ratio joins the comparison of originals and far copies described "
      "for {NA0p6c}.",
    l="As for {NA0p6C0}: the corner prediction is probably pessimistic.")
E["NAM1_6b"] = dict(
    p="A second copy of {NAM1_6}, about 2.7 mm north of it. Under An it "
      "is half of the ratio that decides whether a deep P layer lies "
      "under N-wells.",
    w="The drawing is identical to {NAM1_6}. A plate raises the "
      "breakdown voltage of an edge and does nothing for a bottom, so a "
      "plated well under NAT that equals the plain one points to a deep "
      "P layer. Two copies far apart average out a gradient.",
    c=[("NAM1_6", "nothing but the position on the die"),
       ("NM1_6c", "the same check without NAT")],
    m="Swept with the same settings as {NAM1_6} and in the same session.",
    r="Under An the mean of {NAM1_6} and this copy, over the mean of "
      "{NA0p6}, {NA0p6b} and {NA0p6c}, is compared with the predicted "
      "ratio. The pair also joins the comparison of originals and far "
      "copies described for {NA0p6c}.",
    l="Two copies give a difference, not a distribution.")
E["NAM2_12b"] = dict(
    p="A second copy of {NAM2_12}, about 3.2 mm north of it: the spread "
      "of the longest Metal2 plate under NAT.",
    w="The drawing is identical to {NAM2_12}. The thick oxide under "
      "Metal2 and the distance of the plate's end from the P+ ring both "
      "change little across a die, so the pair tests the spread of a "
      "termination that does not depend on a thin layer.",
    c=[("NAM2_12", "nothing but the position on the die"),
       ("NM2_12b", "the same check without NAT")],
    m="Swept with the same settings as {NAM2_12} and in the same "
      "session.",
    r="The mean of the two is the value of the plate. Their ratio joins "
      "the comparison of originals and far copies described for "
      "{NA0p6c}.",
    l="Two copies give a difference, not a distribution.")

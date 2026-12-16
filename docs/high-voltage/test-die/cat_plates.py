"""Catalogue texts: field plates joined to an N-well.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- field plates ----------------------------------------------------------
E["NP1"] = dict(
    p="The shortest polysilicon plate: 1 µm beyond the well edge.",
    w="Polysilicon lies on the trench oxide, 0.32 µm from the silicon, "
      "so it controls the surface almost as a gate would. One micrometre "
      "is much less than the depletion width, so the plate relieves only "
      "the innermost part of the curved edge.",
    c=[("NT20", "a polysilicon plate of 1 µm in place of none"),
       ("NP2", "a plate of 1 µm in place of 2 µm")],
    m="",
    r="Above {NT20}: even a short plate over thin oxide helps.",
    l="The plate carries the well's voltage over oxide thinner than any "
      "the foundry rates for it; the manual's advisory limit is 6 V.")
E["NP2"] = dict(
    p="A polysilicon plate of 2 µm, the middle of the polysilicon "
      "series.",
    w="The plate holds the first 2 µm of surface at nearly the well's "
      "potential. The voltage then has to fall in the silicon beyond "
      "the plate's end, where the field peak now sits.",
    c=[("NP1", "a plate of 2 µm in place of 1 µm"),
       ("NP4", "a plate of 2 µm in place of 4 µm"),
       ("NPM12", "polysilicon alone in place of three stepped layers")],
    m="",
    r="Between {NP1} and {NP4}: the gain grows with length over this "
      "range.",
    l="As for {NP1}.")
E["NP4"] = dict(
    p="A polysilicon plate of 4 µm, most of the depletion width.",
    w="The plate depletes nearly the whole width that the region would "
      "reach unaided. At its end, the silicon is near the substrate's "
      "potential while the plate is at the well's, so almost the full "
      "voltage stands across the oxide, 0.31 µm thick by its extraction "
      "capacitance: about 2.9 MV/cm at 90 V.",
    c=[("NP2", "a plate of 4 µm in place of 2 µm"),
       ("NM1_6", "polysilicon over 0.32 µm in place of Metal1 over "
                 "1.18 µm"),
       ("NGP4", "the plate joined to the well in place of on its own "
                "pad"),
       ("NP6", "a plate of 4 µm in place of 6 µm"),
       ("NP4b", "nothing: a second copy far to the north")],
    m="A second sweep straight after the first shows whether the oxide "
      "survived.",
    r="Above {NP2} and equal to {NP6}: the gain of polysilicon has "
      "stopped near 4 µm, if the oxide holds. The simulation puts {NP6} "
      "a little higher still.",
    l="The oxide may fail before the silicon does. A sweep that cannot "
      "be repeated is an oxide failure, not a junction breakdown.")
E["NM1_3"] = dict(
    p="A Metal1 plate of 3 µm beyond the well edge, the second step of "
      "the Metal1 series.",
    w="Metal1 lies over 1.18 µm of oxide. Its hold on the surface is "
      "about a quarter of polysilicon's, so at 3 µm it widens the "
      "depletion region only a little beyond the curved edge.",
    c=[("NT20", "a Metal1 plate of 3 µm in place of none"),
       ("NM1_1p5", "a plate of 3 µm in place of 1.5 µm"),
       ("NM1_6", "a plate of 3 µm in place of 6 µm"),
       ("NM2_3", "Metal1 in place of Metal2 at the same length"),
       ("NP2", "Metal1 in place of polysilicon at a similar length")],
    m="",
    r="Above {NT20}: Metal1 alone is a usable plate.",
    l="None beyond those of the group.")
E["NM1_6"] = dict(
    p="The Metal1 plate of middle length, 6 µm: the plate that every "
      "other Metal1 structure on the die repeats.",
    w="The plate, at the well's voltage over 1.18 µm of oxide, depletes "
      "the surface out to its end, a little beyond the unaided "
      "depletion width. The peak field moves from the well's curved "
      "edge to under the plate's end.",
    c=[("NM1_3", "a plate of 6 µm in place of 3 µm"),
       ("NM1_10", "a plate of 6 µm in place of 10 µm"),
       ("NM1_6b", "nothing: a second copy"),
       ("NM1_6c", "nothing: a third copy, far to the north"),
       ("NGM1", "the plate joined to the well in place of on its own "
                "pad"),
       ("NAM1_6", "no NAT in place of NAT under the plate")],
    m="Swept again at 85 °C.",
    r="Above {NT20} by more than {NM1_3} is: length up to the depletion "
      "width is worth having.",
    l="None beyond those of the group.")
E["NM1_10"] = dict(
    p="The longest Metal1 plate, 10 µm: shows whether the gain stops "
      "once the plate passes the depletion width.",
    w="The surface under the first 5 µm to 6 µm is already depleted by "
      "the junction. Beyond that the plate adds depleted surface that "
      "holds little voltage, and brings its end nearer the P+ ring.",
    c=[("NM1_6", "a plate of 10 µm in place of 6 µm"),
       ("NM1_15", "a plate of 10 µm in place of 15 µm")],
    m="",
    r="Equal to {NM1_6}: the gain has stopped, and area spent on a "
      "longer plate is wasted.",
    l="The plate's end is 10 µm from the P+ ring, so a loss could come "
      "from that distance. {NM1_15} keeps its end 15 µm from its ring, "
      "so the pair does not show how such a loss grows.")
E["NM2_6"] = dict(
    p="A Metal2 plate of 6 µm: the same length as {NM1_6} over twice the "
      "oxide.",
    w="Over 2.33 µm of oxide the plate couples to the surface half as "
      "strongly as Metal1. It depletes the surface less, and leaves a "
      "lower field at its own end and in the oxide.",
    c=[("NM1_6", "Metal2 in place of Metal1 at the same length"),
       ("NM2_3", "a plate of 6 µm in place of 3 µm"),
       ("NM2_12", "a plate of 6 µm in place of 12 µm")],
    m="",
    r="Below {NM1_6}: at this length the thinner oxide wins.",
    l="The Metal2 plate needs a via from the well's Metal1, and its "
      "edge lies above Metal1 of the contact ring, which screens the "
      "innermost part.")
E["NM2_12"] = dict(
    p="A Metal2 plate of 12 µm: tests whether length makes up for the "
      "thicker oxide.",
    w="A weakly coupled plate spreads the surface potential over a "
      "longer distance. With twice the length of {NM2_6}, the voltage "
      "under the plate has room to fall more gradually before the "
      "plate's end.",
    c=[("NM2_6", "a plate of 12 µm in place of 6 µm"),
       ("NM1_10", "Metal2 in place of Metal1 at a similar length"),
       ("NM2_12b", "nothing: a second copy far to the north"),
       ("NAM2_12", "no NAT under the plate in place of NAT")],
    m="",
    r="Above {NM2_6}: Metal2 wants more length than Metal1. Equal to "
      "it, which the simulation predicts: 6 µm of Metal2 is already "
      "enough.",
    l="The plate's end is 8 µm from the P+ ring, the closest of any "
      "plate on a plain well.")
E["NPM12"] = dict(
    p="A stepped plate of three layers: polysilicon to 2 µm, Metal1 to "
      "5 µm and Metal2 to 9 µm.",
    w="Each layer ends where the next, over thicker oxide, takes over. "
      "The surface potential is stepped down in three stages, so no "
      "single plate end carries the whole field peak, and the oxide "
      "under the polysilicon sees only the first part of the voltage.",
    c=[("NM12", "a polysilicon step to 2 µm in place of none"),
       ("NP2", "three stepped layers in place of polysilicon alone"),
       ("NM1_6", "three stepped layers in place of Metal1 alone"),
       ("NAM12", "a polysilicon step and no NAT in place of two metal "
                 "steps over NAT"),
       ("DPM12", "an N-well in place of a deep N-well"),
       ("NPM12b", "nothing: a second copy far to the north")],
    m="",
    r="Above every single-layer plate: stepping is worth its "
      "complexity. Equal to the best single plate: it is not. The "
      "simulation puts it below the polysilicon plates {NP4} and {NP6}, "
      "and above every other plate.",
    l="The lengths of its steps are not varied: its copy and the stepped "
      "plates on {NAM12} and {DPM12} keep the same metal steps.")
E["NM1_6b"] = dict(
    p="A second copy of the Metal1 plate of 6 µm, one of the three "
      "plated wells whose ratio to the plain wells is the first "
      "breakdown ratio of the deep-layer question.",
    w="The drawing is identical to {NM1_6}. A plate raises the breakdown "
      "voltage of an edge and does nothing for a bottom. If a deep P "
      "layer makes the bottom fail first, the plated wells equal the "
      "plain ones; if not, they exceed them by an amount close to the "
      "agreement limit, so one well is not enough.",
    c=[("NM1_6", "nothing but the position on the die"),
       ("NM1_6c", "nothing but the position on the die"),
       ("NT20c", "the plated half of the ratio, in place of the plain "
                 "half")],
    m="Swept with the same settings as {NM1_6} and in the same session.",
    r="Under B the mean of {NM1_6}, this copy and {NM1_6c}, divided by "
      "the group 1 value, the mean of {NT20}, {NT20b}, {NT20c} and "
      "{NT20d}, is compared with the predicted ratio.",
    l="Three copies on one die give a spread, not a distribution; the "
      "dies supply the rest.")
E["NM1_6L"] = dict(
    p="Shows whether the Metal5 lead changes a well that has a Metal1 "
      "plate.",
    w="The Metal1 plate lies between the lead and the silicon over the "
      "first 6 µm and screens the surface there from the lead. Beyond the "
      "plate's end, where the field now peaks, a lead 30 µm wide covers "
      "the whole east side in place of a strip 6 µm wide.",
    c=[("NM1_6", "a lead 30 µm wide in place of 6 µm"),
       ("NT20L", "a Metal1 plate under the lead in place of none")],
    m="",
    r="Equal to {NM1_6}: the lead does not disturb the plate's end. "
      "Lower: it does, on every plated structure.",
    l="As for {NT20L}, a lead that helps is hidden by the three sides it "
      "does not cover. The simulation has no lead, so its prediction is "
      "that of {NM1_6}.")
E["NM1_6C0"] = dict(
    p="Shows whether a field plate rescues a square corner. A product's "
      "wells must have vertices, so this is the practical form of the "
      "corner question.",
    w="The Metal1 plate follows the square outline and extends 6 µm "
      "beyond each side and each 90° vertex. Over a vertex the plate "
      "spreads the depletion region outwards in every direction at "
      "once, which relieves exactly the crowding that makes a vertex "
      "weak.",
    c=[("NC0", "a Metal1 plate of 6 µm in place of none"),
       ("NM1_6", "four 90° vertices in place of eight of 135°"),
       ("NAM1_6C0", "no NAT in place of NAT round the square corner"),
       ("NM1_6C0b", "nothing: a second copy far to the north")],
    m="The light of the avalanche, photographed at the current limit, "
      "shows whether the vertices still fail first.",
    r="The simulation puts it between the two: the plate lifts the "
      "square corner above the 57 V working voltage, but not to the "
      "value of the plate on a cut corner. If the measurement agrees, a "
      "product's wells need cut corners and plates together.",
    l="The plate's own outline has 90° corners over the oxide, where "
      "the field in the oxide is highest. The corner section is a "
      "cylinder of 1 µm radius, as for {NC0}, so the corner prediction "
      "is probably pessimistic: the measured value may be higher.")

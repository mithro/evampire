"""Catalogue texts: floating and contacted rings and gated diodes, second set.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# A far copy stands 2.1 mm to 3 mm north of its original. A gradient along
# the die shows as copy-over-original ratios on one side of 1 in most pairs,
# larger where the pair is further apart; random spread scatters both ways.
_FAR = ("A gradient along the die, in implant dose, oxide thickness or "
        "the printed width of a gap, would move every far copy the same "
        "way, and further for pairs that stand further apart. Random "
        "spread moves the copies either way.")
_PAIR = ("The analysis reports the median over the dies of this copy over "
         "{orig} on the same die, which agrees when it lies within 15 % of "
         "1.")
_TWO = "Two copies give a difference, not a distribution."

# ---- floating rings --------------------------------------------------------
E["NR2_2"] = dict(
    p="Two rings at gaps of 2 µm and 2.5 µm: what the second ring adds "
      "to {NR1_2}, between one ring and three.",
    w="Ring 1 picks up as in {NR1_2}. Once its own depletion region "
      "reaches ring 2, the voltage that ring 1 held at its outer edge is "
      "shared with a second step. The P+ ring is 25 µm out, 16.5 µm "
      "beyond ring 2.",
    c=[("NR1_2", "two rings in place of one"),
       ("NR3_2", "two rings in place of three, with the same first gaps"),
       ("NAR2_2", "no NAT round the rings in place of NAT")],
    m="",
    r="Between {NR1_2} and {NR3_2}: each ring takes a share. Equal to "
      "{NR3_2}, which the simulation predicts: the third ring is never "
      "reached, and two rings suffice.",
    l="With only the count changing between {NR1_2}, this structure and "
      "{NR3_2}, a gain from a ring cannot be told from one of the longer "
      "termination that it brings.")
E["NR3_3"] = dict(
    p="Three rings at gaps of 3 µm, 3.5 µm and 4 µm: the multi-ring "
      "series at wider gaps.",
    w="Each ring picks up later than in {NR3_2}, so each step between "
      "neighbours is larger. The inner edges then hold more of the "
      "voltage and the outer edges less. Whether that balance is better "
      "depends on the doping, which sets how far a depletion region "
      "reaches at each voltage.",
    c=[("NR3_2", "gaps from 3 µm in place of from 2 µm"),
       ("NR1_3", "three rings in place of one, from the same first gap")],
    m="",
    r="Above {NR3_2}: wider gaps share the voltage better. Below: the "
      "outer rings are reached too late. The simulation puts it below, "
      "equal to the single ring {NR1_3}.",
    l="Its P+ ring is 32 µm from the well. Under assumption A the P-well "
      "in the wider gaps limits it as it limits the other rings.")
E["NR1_2b"] = dict(
    p="A second copy of the reference ring {NR1_2}, far to its north, for "
      "the spread across the die.",
    w="The drawing is identical to {NR1_2}. A floating ring depends on "
      "the printed gap as well as on the doping, so it may vary across "
      "the die differently from a plain well. " + _FAR,
    c=[("NR1_2", "nothing but the position on the die: 2.7 mm apart"),
       ("NT20d", "the same check on a plain well")],
    m="Swept with the same settings as {NR1_2} and in the same session.",
    r=_PAIR.format(orig="{NR1_2}"),
    l=_TWO)
E["NR3_2b"] = dict(
    p="A second copy of {NR3_2}, the reference of the multi-ring "
      "structures, far to its north.",
    w="The drawing is identical to {NR3_2}. Three gaps each print with "
      "their own error, so a multi-ring termination may spread more "
      "across the die than a single ring. " + _FAR,
    c=[("NR3_2", "nothing but the position on the die: 3 mm apart"),
       ("NR1_2b", "the same check on one ring")],
    m="Swept with the same settings as {NR3_2} and in the same session.",
    r=_PAIR.format(orig="{NR3_2}"),
    l=_TWO)

# ---- contacted rings -------------------------------------------------------
E["NAR1S2"] = dict(
    p="A contacted ring under NAT 2 µm from the well: the narrowest gap "
      "of the spacing series where no P-well lies between two wells.",
    w="It is {NR1S2} with NAT over the gap and the termination zone, cut "
      "0.6 µm clear of the well and of each side of the ring. With the "
      "ring pad at 0 V the ring is a neighbouring well, and the current "
      "between the two is punch-through through bare substrate.",
    c=[("NR1S2", "NAT over the gap in place of none"),
       ("NAR1S3", "a gap of 2 µm in place of 3 µm"),
       ("NAR1_2", "a contact and lead on the ring in place of none")],
    m="As for {NR1S2}.",
    r="Under An the onset and the punch-through follow {NR1S2} under B. "
      "Under A, P-well in the strips limits both, as for {NR1S2}.",
    l="Of its 2 µm gap, 1.2 µm is the two uncovered strips, so NAT "
      "covers only 0.8 µm. A P-well in the strips would leave almost no "
      "bare substrate between the two wells.")
E["NAR1S5"] = dict(
    p="A contacted ring under NAT 5 µm from the well: the spacing two "
      "wells at different voltages need where NAT clears the P-well.",
    w="It is {NR1S5} with NAT over the gap. The depletion region crosses "
      "5 µm of bare substrate at a voltage that rises roughly with the "
      "square of the gap, and ring current then flows. The P+ ring is "
      "25 µm out.",
    c=[("NR1S5", "NAT over the gap in place of none"),
       ("NAR1S4", "a gap of 5 µm in place of 4 µm"),
       ("NAR1S6p5", "a gap of 5 µm in place of 6.5 µm")],
    m="As for {NR1S5}: {P5} is the main procedure.",
    r="The well voltage at which ring current starts is what two wells "
      "5 µm apart under NAT can differ by.",
    l="As for {NAR1S3}. If NAT does not clear the strips, the structure "
      "repeats {NR1S5} under assumption A.")
E["NAR1S4"] = dict(
    p="A contacted ring under NAT 4 µm from the well: the gap between "
      "3 µm and 5 µm of the spacing series where no P-well lies between "
      "two wells.",
    w="It is {NR1S4} with NAT over the gap, cut 0.6 µm clear of the well "
      "and of the ring, so NAT covers 2.8 µm of the 4 µm. If NAT clears "
      "the P-well, the depletion region crosses the gap in bare "
      "substrate, and the punch-through voltage lies on the steep part "
      "of its curve against the gap.",
    c=[("NR1S4", "NAT over the gap in place of none"),
       ("NAR1S3", "a gap of 4 µm in place of 3 µm"),
       ("NAR1S5", "a gap of 4 µm in place of 5 µm")],
    m="As for {NR1S5}: {P5} is the main procedure. {P1} is here the "
      "sweep of a single floating ring at 4 µm under NAT.",
    r="Under An the simulation predicts the values of {NR1S4} under B: "
      "ring current from 29.5 V, and 89.6 V at the edge with the ring "
      "floating. With {NAR1S3} and {NAR1S5} it gives the shape of the "
      "curve under NAT. Under A, P-well in the strips limits it, as for "
      "{NR1S3}.",
    l="As for {NAR1S3}. If NAT does not clear the strips, the structure "
      "repeats {NR1S4} under assumption A.")
E["NR1S6p5"] = dict(
    p="A contacted ring 6.5 µm from the well: the gap between 5 µm and "
      "8 µm, where the spacing to a neighbour at the working voltage is "
      "expected to fall.",
    w="With its pad at 0 V the ring is a neighbouring well. The well's "
      "depletion region must cross 6.5 µm of substrate before current "
      "flows to it, at a voltage that rises roughly with the square of "
      "the gap. The P+ ring is 27 µm out, 18.5 µm beyond the ring.",
    c=[("NR1S5", "a gap of 6.5 µm in place of 5 µm"),
       ("NR1S8", "a gap of 6.5 µm in place of 8 µm"),
       ("NAR1S6p5", "no NAT over the gap in place of NAT")],
    m="As for {NR1S5}: {P5} is the main procedure, and {P3} records the "
      "floating potential.",
    r="Ring current before breakdown here, and none at {NR1S8}: the "
      "spacing for wells at different voltages lies between 6.5 µm and "
      "8 µm. Substrate current first, which the simulation predicts: "
      "6.5 µm is already enough, and the spacing lies between 5 µm and "
      "6.5 µm.",
    l="As for {NR1S5}: under assumption A the P-well in the gap fails "
      "first. Its P+ ring is further out than that of {NR1S5}.")
E["NR1S5b"] = dict(
    p="A second copy of {NR1S5}, far to its north: the spread of the "
      "spacing between wells at a gap of 5 µm.",
    w="The drawing is identical to {NR1S5}. Punch-through depends on the "
      "printed gap more than on anything else, so a gradient in "
      "lithography shows in it as a shift of the equivalent gap. " + _FAR,
    c=[("NR1S5", "nothing but the position on the die: 2.5 mm apart")],
    m="As for {NR1S5}, with the same settings and in the same session.",
    r="A difference in punch-through is read as a difference in "
      "equivalent gap, by the equation of {P3}. A shift beyond the 0.6 µm "
      "tolerance of {P3} and {P5} points to a gradient in the printed "
      "gap, or to the doping if the same shift in volts appears on the "
      "other copies.",
    l=_TWO)
E["NAR1S6p5"] = dict(
    p="A contacted ring under NAT 6.5 µm from the well: the gap between "
      "5 µm and 8 µm where NAT clears the P-well.",
    w="It is {NR1S6p5} with NAT over the gap, cut 0.6 µm clear of the "
      "well and of the ring. If NAT clears the P-well, the depletion "
      "region crosses 6.5 µm of bare substrate before ring current "
      "flows.",
    c=[("NR1S6p5", "NAT over the gap in place of none"),
       ("NAR1S5", "a gap of 6.5 µm in place of 5 µm"),
       ("NAR1S8", "a gap of 6.5 µm in place of 8 µm")],
    m="As for {NR1S5}: {P5} is the main procedure.",
    r="With {NAR1S5} and {NAR1S8}, the spacing for wells at different "
      "voltages where NAT clears the edge, to within 1.5 µm.",
    l="As for {NAR1S3}. If NAT does not clear the strips, the structure "
      "repeats {NR1S6p5} under assumption A.")
# ---- gated diodes ----------------------------------------------------------
E["NGM2"] = dict(
    p="A Metal2 plate on its own pad beside a plain N-well: a second "
      "oxide thickness for the gated diode, to separate the charge in "
      "the oxide from the doping.",
    w="The plate lies over 2.33 µm of oxide, from 0.5 µm inside the well "
      "edge to 6 µm outside it. Its capacitance per area is about half "
      "that of Metal1, so the same surface needs about twice the plate "
      "voltage to deplete and invert. Charge in the oxide moves the "
      "flat-band voltage in inverse proportion to that capacitance.",
    c=[("NGM1", "Metal2 over 2.33 µm in place of Metal1 over 1.18 µm"),
       ("NM2_6", "the plate on its own pad in place of joined to the "
                 "well"),
       ("NAGM2", "no NAT in place of NAT under the plate")],
    m="As for {NGM1}. Its Metal2 plate starts 1.2 µm from the Metal2 of "
      "the well's via stack, the same gap as the Metal1 plate of "
      "{NGM1}.",
    r="The work function of the plate is the same on both, so the "
      "difference between the flat-band voltages of {NGM1} and this "
      "structure gives the oxide charge alone. A threshold out of range "
      "here while {NGM1} has one points to a surface doped near the "
      "limit of the range.",
    l="Charge in the dielectric between Metal1 and Metal2 acts on this "
      "plate and not on {NGM1}, so the two flat-band voltages see "
      "slightly different charge. The threshold over P-well is out of "
      "reach, as for {NGM1}.")
E["NAGM2"] = dict(
    p="A Metal2 plate on its own pad over NAT: the second oxide "
      "thickness over the surface that NAT may clear.",
    w="It is {NGM2} with NAT from 0.6 µm. Polysilicon may not lie under "
      "NAT (rules NAT.9 and NAT.12), so the gated plates under NAT are "
      "Metal1 and Metal2. The pair gives the oxide charge over NAT "
      "separately from the doping there, as {NGM1} and {NGM2} do beside "
      "a plain well.",
    c=[("NAGM1", "Metal2 in place of Metal1, both over NAT"),
       ("NGM2", "NAT under the plate in place of none"),
       ("NAM2_6", "the plate on its own pad in place of joined to the "
                  "well")],
    m="As for {NGM2}.",
    r="The difference between the flat-band voltages of {NAGM1} and this "
      "structure is the oxide charge over NAT. Equal to that of {NGM1} "
      "and {NGM2}: NAT does not change the oxide.",
    l="As for {NAGM1}: the plate also covers the strip beside the well, "
      "and the reading mixes it with the silicon under NAT.")
E["DGM1"] = dict(
    p="A Metal1 plate on its own pad over the edge of a deep N-well: "
      "reads the surface beside a deep N-well, and whether its breakdown "
      "moves with the plate.",
    w="The plate covers the edge of the deep N-well and 6 µm of "
      "termination zone. Under assumption A a generated P-well starts "
      "1.5 µm from the edge, so the plate covers bare substrate and then "
      "P-well. If the bottom of the well limits, no plate voltage "
      "changes the breakdown.",
    c=[("DM1_6", "the plate on its own pad in place of joined to the "
                 "well"),
       ("NGM1", "a deep N-well in place of an N-well"),
       ("DT20", "a Metal1 plate on its own pad in place of none")],
    m="In the second part of {P4} a plate at −10 V strengthens the field "
      "at the edge and one at +20 V relieves it, so the spread of the "
      "breakdown over the plate voltages is the result.",
    r="A breakdown that stays near that of {DT20} at every plate voltage: "
      "the bottom limits, the strongest test of the deep-layer picture "
      "on the die. One that falls with a negative plate: the edge "
      "limits, as on an N-well.",
    l="The threshold reading mixes the bare strip with the P-well beyond "
      "it under A. The simulated deep N-well has almost no donors at the "
      "surface, so the gated predictions there rest on that model.")
E["NGM1b"] = dict(
    p="A second copy of {NGM1}, far to its north: the spread of the "
      "flat-band voltage and the threshold across the die.",
    w="The drawing is identical to {NGM1}. Oxide charge and surface "
      "doping both vary across a wafer, and the plate voltages read them "
      "directly. " + _FAR,
    c=[("NGM1", "nothing but the position on the die: 2.2 mm apart"),
       ("NAGM1b", "the same check over NAT")],
    m="As for {NGM1}, with the same settings and in the same session.",
    r="A flat-band voltage that differs from {NGM1} by more than the "
      "spread between dies points to oxide charge that varies across "
      "the die. " + _PAIR.format(orig="{NGM1}"),
    l=_TWO)
E["NAGM1b"] = dict(
    p="A second copy of {NAGM1}, far to its north: the spread of the "
      "surface under NAT across the die.",
    w="The drawing is identical to {NAGM1}. The reading under NAT also "
      "depends on the alignment of the NAT mask to the well, which can "
      "drift across the die. " + _FAR,
    c=[("NAGM1", "nothing but the position on the die: 2.2 mm apart"),
       ("NGM1b", "the same check without NAT")],
    m="As for {NAGM1}, with the same settings and in the same session.",
    r="A threshold that differs from {NAGM1} while {NGM1b} agrees with "
      "{NGM1}: the surface under NAT varies across the die. "
      + _PAIR.format(orig="{NAGM1}"),
    l=_TWO)

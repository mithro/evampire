"""Catalogue texts: deep N-wells, capacitance wells and the open reference, second set.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- deep N-wells ----------------------------------------------------------
E["DT5"] = dict(
    p="A deep N-well with its P+ ring 5 µm away: the second step of the "
      "ring-distance series 2.6 µm, 5 µm, 10 µm and 20 µm.",
    w="If the edge held the voltage, its depletion region would spread "
      "several micrometres along the surface before breakdown, and a "
      "ring at 5 µm would stop it. If the bottom fails first, the "
      "region at the edge never needs that room.",
    c=[("DT2p6", "the ring is at 5 µm in place of 2.6 µm"),
       ("DT10", "the ring is at 5 µm in place of 10 µm"),
       ("NT5", "a deep N-well in place of an N-well")],
    m="",
    r="Equal to {DT20}: the bottom limits at this distance too. Between "
      "{DT2p6} and {DT20}: the edge limits, and the series shows the "
      "distance at which the ring stops mattering.",
    l="Under assumption A a generated P-well starts 1.5 µm from the "
      "edge and acts before the ring.")
E["DT10"] = dict(
    p="A deep N-well with its P+ ring 10 µm away, between {DT5} and the "
      "reference {DT20}.",
    w="Ten micrometres is wider than the depletion region of an edge "
      "that fails near 30 V in substrate of the estimated doping. A "
      "value equal to {DT20} is expected whether the edge or the bottom "
      "limits.",
    c=[("DT5", "the ring is at 10 µm in place of 5 µm"),
       ("DT20", "the ring is at 10 µm in place of 20 µm"),
       ("NT10", "a deep N-well in place of an N-well")],
    m="",
    r="Equal to {DT20}: the series has reached its end. Lower: the "
      "depletion region at the edge is wider than a flat junction's, "
      "and the edge limits.",
    l="It tells little on its own; with {DT2p6} and {DT5} it closes the "
      "series. It also stands in for {DT20} where the copies are lost "
      "and its prediction is the same.")
E["DW1p5"] = dict(
    p="A deep N-well with a drawn P-well 1.5 µm from its edge, the "
      "closest that rule LPW.11 allows: the P-well that assumption A "
      "generates round every deep N-well, drawn on purpose.",
    w="The depletion region at the edge crosses the 1.5 µm of substrate "
      "at a low voltage and then meets the P-well, where it stops. From "
      "there the field at the edge rises faster with every further "
      "volt. If the bottom breaks down first, the edge never reaches "
      "that field.",
    c=[("DT20", "a drawn P-well from 1.5 µm in place of none"),
       ("NW1p5", "a deep N-well in place of an N-well"),
       ("DT2p6", "a P-well at 1.5 µm in place of a P+ ring at 2.6 µm")],
    m="",
    r="Equal to {DT20}: a P-well at the rule's distance costs a deep "
      "N-well nothing, so the generated P-well of assumption A does not "
      "limit it either. Lower: under A every deep N-well is limited by "
      "its generated P-well, and {DT20} then shows that limit itself.",
    l="Under assumption A the generated P-well already lies at 1.5 µm, "
      "and the drawn one adds nothing. The gap is set by two masks "
      "aligned separately, so its width varies from die to die.")
E["DM1_10"] = dict(
    p="A deep N-well with a Metal1 plate of 10 µm, beyond the 6 µm of "
      "{DM1_6}.",
    w="A longer plate depletes more surface at the edge, and moves its "
      "own end towards the P+ ring. If the bottom fails first, no plate "
      "length changes the result; if the edge limits, the gain follows "
      "the same trend as on an N-well.",
    c=[("DM1_6", "a plate of 10 µm in place of 6 µm"),
       ("NM1_10", "a deep N-well in place of an N-well"),
       ("DT20", "a Metal1 plate of 10 µm in place of none")],
    m="",
    r="Equal to {DT20} and {DM1_6}: the bottom limits, and the length "
      "of a plate is irrelevant on this well.",
    l="The plate's end is 10 µm from the P+ ring, so a lower value "
      "could come from that distance and not from the plate.")
E["DPM12"] = dict(
    p="A deep N-well with the stepped plate of three layers: polysilicon "
      "to 2 µm, Metal1 to 5 µm and Metal2 to 9 µm.",
    w="It is the strongest plate the die draws, repeated from {NPM12}. "
      "Each layer ends where the next, over thicker oxide, takes over, "
      "so the surface potential steps down in three stages. If even this "
      "plate leaves the deep N-well where {DT20} is, the edge is not "
      "what limits it.",
    c=[("DM1_6", "three stepped layers in place of Metal1 alone"),
       ("NPM12", "a deep N-well in place of an N-well"),
       ("DT20", "a stepped plate in place of none")],
    m="",
    r="Equal to {DT20}: the bottom limits. Above it by the gain that "
      "{NPM12} shows over {NT20}: the edge limits after all.",
    l="The polysilicon lies on trench oxide at the well's voltage, as on "
      "{NP2}. A failure of that oxide would look like a breakdown on the "
      "first sweep and like a short on the next.")
E["DAo1C0"] = dict(
    p="A deep N-well with square corners and NAT over its edge: the "
      "vertex where no P-well can lie beside it.",
    w="NAT starts 1 µm inside the edge and follows the square outline, "
      "so the four 90° vertices face bare substrate. If the edge limited "
      "a deep N-well, the vertices would carry the highest field and "
      "fail first, as on {NC0}.",
    c=[("DC0", "NAT over the edge in place of none"),
       ("DAo1", "four 90° vertices in place of eight of 135°"),
       ("NA0p6C0", "a deep N-well with NAT over its edge in place of an "
                   "N-well with NAT from 0.6 µm")],
    m="",
    r="Equal to {DT20} and {DC0}: neither the vertex nor the P-well "
      "beside it matters, and the bottom limits.",
    l="The corner section is a cylinder of 1 µm radius, as for {NC0}, "
      "so an edge-limited corner would read pessimistic. Whether the "
      "foundry accepts NAT here is not known, as for {DAo1}.")
E["DT20c"] = dict(
    p="A third copy of the reference deep N-well, in the north half of "
      "the die, about 2.3 mm from {DT20}.",
    w="The drawing is identical to {DT20}. The three copies stand near "
      "the south edge, in the middle and in the north half, so they span "
      "most of the die's 5 mm length.",
    c=[("DT20", "nothing but the position on the die"),
       ("DT20b", "nothing but the position on the die"),
       ("NT20d", "the same check on an N-well")],
    m="Swept with the same settings as {DT20} and in the same session.",
    r="The mean of {DT20}, {DT20b} and this copy is the reference of "
      "every deep N-well. The analysis also reports the median over the "
      "dies of this copy over {DT20} on the same die. A breakdown at "
      "the bottom depends on implant doses, so a ratio away from 1 that "
      "the other far copies share points to an implant that varies "
      "along the die.",
    l="Three points on one die show a trend along it, but cannot tell "
      "a smooth gradient from a local defect.")
E["DM1_6b"] = dict(
    p="A second copy of {DM1_6}, far from the first: the spread of the "
      "deep N-well with a plate.",
    w="The drawing is identical to {DM1_6}. If the bottom limits, the "
      "plated well equals the plain one everywhere on the die, and the "
      "two copies give that equality at two places.",
    c=[("DM1_6", "nothing but the position on the die: about 2.6 mm "
                 "north of it"),
       ("DT20c", "a Metal1 plate in place of none")],
    m="Swept with the same settings as {DM1_6} and in the same session.",
    r="The analysis reports the median over the dies of this copy over "
      "{DM1_6} on the same die, which agrees within 15 %. A ratio on the "
      "same side of 1 as that of {DT20c} over {DT20} is a gradient of "
      "the deep N-well itself, not of the plate.",
    l="Two copies give a difference, not a distribution.")
E["DAo1b"] = dict(
    p="A second copy of {DAo1}, far from the first: the spread of the "
      "deep N-well whose edge NAT clears.",
    w="The drawing is identical to {DAo1}. NAT over the edge removes "
      "any dependence on a generated P-well, so the remaining spread is "
      "that of the deep implant alone.",
    c=[("DAo1", "nothing but the position on the die: about 2.6 mm "
                "north of it"),
       ("DT20c", "NAT over the edge in place of none")],
    m="Swept with the same settings as {DAo1} and in the same session.",
    r="The analysis reports the median over the dies of this copy over "
      "{DAo1} on the same die. A spread smaller than that of {DT20} and "
      "its copies would point to the generated P-well as a source of "
      "spread on the plain deep N-well.",
    l="Two copies give a difference, not a distribution.")

# ---- capacitance wells and open reference ---------------------------------
E["CVD2"] = dict(
    p="The smaller deep N-well: 100 µm across, to separate the "
      "capacitance of the deep N-well's edge from that of its bottom.",
    w="Its area is a quarter of that of {CVD} and its perimeter about "
      "half. By the published model the edge is about 11 % of its "
      "capacitance at 0 V, against 6 % for {CVD}. Two sizes give two "
      "equations, which solve exactly for the area and edge parts.",
    c=[("CVD", "100 µm across in place of 200 µm"),
       ("CVN2", "a deep N-well in place of an N-well")],
    m="As for {CVD}.",
    r="With {CVD}, the capacitance per area and per length of edge of "
      "the deep N-well at each bias, each set beside the published "
      "model. The area part against voltage gives the doping under the "
      "deep N-well without the edge mixed in.",
    l="Two sizes leave no residual, so a third part, such as the N-well "
      "band under the contact, is counted as edge. It has no fill block.")
E["CVN3"] = dict(
    p="The smallest N-well: 76 µm across, the third size of the plain "
      "N-wells.",
    w="By the published model its edge supplies about 17 % of its "
      "capacitance at 0 V, the largest share of the three sizes. A third "
      "size turns the two equations of a pair into a fit of two "
      "unknowns to three values, and the residual shows whether the "
      "capacitance is area and edge alone.",
    c=[("CVN2", "76 µm across in place of 100 µm"),
       ("CVNA3", "no NAT and a ring at 6 µm in place of NAT and a ring "
                 "at 20 µm")],
    m="As for {CVN}. Its capacitance at 10 V is about 0.4 pF by the "
      "published model, so each reading is averaged until its scatter is "
      "below 2 fF.",
    r="A residual above 2.5 % of a well's capacitance withholds the "
      "layer call of the plain wells: the area cannot then be separated "
      "within the error that the call allows.",
    l="The OPEN subtraction weighs more here than on any larger well. "
      "Its corners cut 11.7 µm off each 76 µm side, a larger share of "
      "the outline than on the larger wells, so a part that grows at "
      "the vertices would show in the residual.")
E["CVNA3"] = dict(
    p="The smallest N-well with NAT: 76 µm across, the third size of the "
      "wells under NAT.",
    w="It repeats {CVNA} at about 57 % of the area, with the same NAT "
      "from 0.6 µm and the same P+ ring 20 µm out. Its edge supplies the "
      "largest share of the three sizes, so it weighs most in the edge "
      "part of the fit.",
    c=[("CVNA", "76 µm across in place of 100 µm"),
       ("CVN3", "NAT and a ring at 20 µm in place of neither")],
    m="As for {CVNA}, with readings averaged as for {CVN3}.",
    r="With {CVNA}, {CVNAb} and {CVNA2}, the area and edge parts under "
      "NAT and the residual of that fit, read as for {CVN3}.",
    l="As for {CVN3}, the OPEN subtraction weighs most here. Like "
      "{CVNA}, it blocks fill over its termination zone only. Its P+ "
      "ring is 20 µm out, as on {CVNA}, while {CVNA2} has its ring at "
      "11 µm, the most the fill-block limit allows on the largest well, "
      "so the fit under NAT mixes two edges.")
E["CVNb"] = dict(
    p="A second copy of {CVN}, in the second band, about 0.8 mm "
      "from the first.",
    w="The drawing is identical to {CVN}. The largest well carries most "
      "of the weight in the area part of the fit, so a second copy "
      "halves the effect of a misplaced probe or a stray reading on it.",
    c=[("CVN", "nothing but the position on the die")],
    m="As for {CVN}, in the same session.",
    r="On each die the mean of {CVN} and this copy is the point of the "
      "largest size in the fit. The report uses that mean and lists neither of the "
      "two readings, so they are compared in the records. A difference "
      "beyond 2.5 % at 0 V means one of them is not to be trusted, and "
      "both wells are measured again.",
    l="The two copies are less than 1 mm apart, so they sample the "
      "reading rather than a gradient along the die.")
E["CVNAb"] = dict(
    p="A second copy of {CVNA}, in the second band.",
    w="The drawing is identical to {CVNA}. The NAT wells are the ones "
      "whose sweep can reach the deep P layer, and the copy keeps that "
      "sweep if the first is lost or limited by an early breakdown.",
    c=[("CVNA", "nothing but the position on the die")],
    m="As for {CVNA}, in the same session.",
    r="On each die the mean of {CVNA} and this copy is the middle point "
      "of the fit under NAT. A copy whose breakdown, from {P1} on "
      "the one die that sweeps the large wells, lies far from that of {CVNA} shows the NAT edge "
      "varying along the die.",
    l="The two copies are about 0.5 mm apart, so, as for {CVNb}, "
      "they sample the reading rather than a gradient.")
E["CVNV"] = dict(
    p="An N-well of 100 µm in the 6 V area: whether the thick-oxide area "
      "changes the well itself, as well as its surroundings.",
    w="The foundry's two N-well diode models have the same capacitance "
      "per area and per edge and different breakdown voltages, 11 V in "
      "the 3.3 V area and 14 V in the 6 V area. Equal capacitance means "
      "the same well doping, so any difference in breakdown would lie "
      "beside the well.",
    c=[("CVN2", "the 6 V area in place of the 3.3 V area"),
       ("NT20V", "a well 100 µm across in place of 30 µm")],
    m="As for {CVN}, and directly after {CVN2} on the same die.",
    r="Its capacitance over that of {CVN2}, bias by bias, after OPEN is "
      "subtracted from both. A ratio of 1 within 2.5 % agrees with the "
      "models. A larger difference means the 6 V area changes the "
      "doping of the well or under it.",
    l="The thick-oxide layer covers the termination zone too, so a "
      "difference cannot be placed in the well or beside it. It has no "
      "partner of another size, so its edge is not separated.")
E["OPENb"] = dict(
    p="A second copy of {OPEN}, in the north half of the die, about "
      "1.8 mm from the first and nearer the large wells.",
    w="The drawing is identical to {OPEN}. The capacitance of a pad "
      "depends on the dielectric under it and the fill below, which may "
      "vary along the die, and its leakage on the passivation round it.",
    c=[("OPEN", "nothing but the position on the die")],
    m="Swept to the full 150 V on every die, as {OPEN} is.",
    r="The mean of the two copies, on the same die, is subtracted from "
      "every large well, and their difference is reported as the "
      "uncertainty of that subtraction. At each voltage the larger of "
      "the two currents is the floor of the current check.",
    l="Two pads give a difference, not a gradient. A difference far "
      "above the meter's 10 fF would point to a probe fault rather than "
      "the die.")

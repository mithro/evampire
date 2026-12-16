"""Catalogue texts: the introduction of each group.

catalogue.py joins these modules; its docstring describes the fields:
what the group is for, its shared mechanism (works), how its results
read together (read) and its shared limits. The copies (suffix b, c or
d) belong to the group of their original.

SPDX-License-Identifier: Apache-2.0
"""

_LEAD = ("The Metal5 lead crosses the termination zone of every member, and "
         "only the members with a wide lead vary it. ")
GROUPS = {
    "surround": dict(
        file="plain", title="Plain N-wells",
        what="The plain wells have nothing drawn between the well and the "
             "P+ ring. They show what the process itself puts beside an "
             "N-well, and every other group is read against them.",
        works="A reverse-biased well empties the more lightly doped silicon "
              "beside it of carriers. That depletion region widens with "
              "voltage, and the field at the well's edge rises with it "
              "until avalanche starts. Anything that stops the depletion "
              "region early forces the same voltage across less silicon, "
              "so the field reaches its limit sooner. The P+ ring at 1 µm, "
              "2 µm, 3 µm, 5 µm, 10 µm and 20 µm is such a stop.",
        read="If the foundry generates P-well against the well, every "
             "member breaks down near the published 14 V, whatever its "
             "ring distance. If only substrate lies beside the well, the "
             "values are much higher and fall only when the P+ ring comes "
             "within reach, which the series locates between two of its "
             "steps. If a deep P layer lies under the well, the values "
             "with a distant ring all stop at the breakdown of the well's "
             "flat bottom. {NT20} and its three copies, one of them in the "
             "northern half of the die, give the group 1 value as their "
             "mean.",
        limits=_LEAD + "The copies and the lead control have the simulated "
               "section of {NT20}, because a two-dimensional section cannot "
               "contain the lead or the position on the die."),
    "corners": dict(
        file="corners", title="Corners and well size",
        what="The corner series cuts the corners of the plain well by "
             "different lengths, and the size series changes the length of "
             "its straight edges. Together they show where along the "
             "outline a well breaks down.",
        works="At a vertex the depletion region wraps round a point, so "
              "the field is higher there than along a straight edge at the "
              "same voltage. The design rules allow only 45° edges on a "
              "well, so a corner is a 45° cut whose length the nominal "
              "radius sets, or no cut at all. A larger well keeps the same "
              "eight vertices and lengthens only its straight edges.",
        read="The radii 0 µm, 2 µm, 4 µm, 8 µm ({NT20}) and 15 µm are read "
             "against the simulated corner sections of "
             ":numref:`tab-hvt-mc-radius`. A breakdown that rises with the "
             "cut and then stops shows where the vertices stop limiting. "
             "In the size series {NH10}, {NT20} and {NH35}, a breakdown "
             "voltage that does not move with size is set by the edge "
             "section, or by the vertices equally in all three; leakage "
             "should scale with perimeter and area.",
        limits="Every corner on the die is a 45° cut. A cut corner is "
               "simulated as an arc of the nominal radius, and its 135° "
               "vertices are not modelled, so its prediction is optimistic. "
               "A square corner is simulated as a cylinder of 1 µm radius, "
               "a thin post far smaller than the depletion region, so its "
               "prediction is probably pessimistic. The sections of "
               ":numref:`tab-hvt-mc-radius` are the corner predictions of "
               "{NC0}, {NC2}, {NC4}, {NT20} and {NC15} themselves. The simulation "
               "has one section for every size of well, so {NH10} and "
               "{NH35} share the prediction of {NT20}."),
    "pwell": dict(
        file="p-well", title="Drawn P-well",
        what="A drawn P-well stands in for the P-well that the foundry may "
             "generate, at a distance that the layout sets.",
        works="A P-well is assumed to be about a hundred times more "
              "heavily doped than the substrate, so the depletion region "
              "enters it by only a fraction of a micrometre. A P-well at a "
              "distance from the well edge therefore holds the depletion "
              "region to about that distance, and the field at the edge "
              "rises to its limit at a lower voltage.",
        read="If the foundry already generates P-well against every "
             "N-well, the drawn one changes nothing and every member equals "
             "{NT20}. If it does not, the breakdown voltage rises with the "
             "distance, 0 µm to 10 µm, and reaches the {NT20} value where "
             "the P-well stops mattering.",
        limits="Under assumption A the group shows nothing beyond {NT20}, "
               "and {NW0} with its copies {NW0b} and {NW0c} becomes the "
               "reference that every N-well is divided by. The doping of "
               "the drawn P-well is not published, so the distance at "
               "which it stops mattering is known only from the "
               "simulation's assumed profile."),
    "nat": dict(
        file="nat", title="NAT layer",
        what="The NAT layer marks where a native transistor keeps the bare "
             "substrate as its channel. These structures test whether it "
             "also keeps a generated P-well away from an N-well edge.",
        works="The design manual says the P-well implant is blocked under "
              "NAT. If that holds with no transistor present, the silicon "
              "under NAT is bare substrate, and the well's depletion "
              "region can spread through it as under assumption B. Rule "
              "NAT.3 keeps NAT at least 0.5 µm from an N-well, so a strip "
              "of unprotected silicon always remains beside the edge. "
              "{NA1}, {NA2} and {NA4} widen that strip.",
        read="If NAT blocks the P-well and the strip stays empty, the "
             "members equal their counterparts without NAT under "
             "assumption B. If P-well fills the strip, or NAT blocks "
             "nothing, they equal {NT20} under assumption A. A member that "
             "falls as its strip widens shows the width at which the "
             "generated P-well appears. The mean of {NA0p6}, {NA0p6b} and "
             "{NA0p6c} is the group 4 value of the decision.",
        limits="No member has NAT touching the N-well, because the rules "
               "forbid it. Under A no simulated process tells a filled "
               "strip from a NAT layer that blocks nothing, and the group "
               "cannot either. No simulated process fills a wide strip and "
               "leaves a narrow one empty, so {NA1}, {NA2} and {NA4} have "
               "the prediction of {NA0p6} under every process. No "
               "polysilicon may lie under NAT."),
    "natplates": dict(
        file="nat-plates", title="Plates under NAT",
        what="These wells have NAT from 0.6 µm and a metal field plate "
             "joined to the well over it. If NAT is what clears an N-well "
             "edge, they are the terminations a circuit would use.",
        works="Over bare substrate a plate at the well's voltage widens "
              "the depletion region under itself and moves the field peak "
              "from the well's curved edge to the plate's end. Rules NAT.9 "
              "and NAT.12 forbid polysilicon under NAT, so every plate here "
              "is Metal1, over 1.18 µm of oxide, or Metal2, over 2.33 µm, "
              "and the stepped plate {NAM12} has no polysilicon step.",
        read="Under An each plate raises the breakdown voltage above "
             "{NA0p6} as the same plate without NAT does under B. Under A "
             "the strip beside the well holds P-well and no plate helps. "
             "The mean of {NAM1_6} and {NAM1_6b} over the group 4 value is "
             "the deep-layer ratio under An.",
        limits="The plates cover the 0.6 µm strip, whose doping may differ "
               "from that under NAT. A plate's length and the distance from "
               "its end to the P+ ring change together."),
    "dnw": dict(
        file="deep-n-well", title="Deep N-wells",
        what="The deep N-well structures are a reference group. They "
             "repeat the edge variations of the other groups on a well "
             "that is expected to break down at its bottom: the ring "
             "distance, a drawn P-well, the square corner, plates, and NAT "
             "over the edge.",
        works="The published capacitance and breakdown of the deep N-well "
              "fit only if a heavily doped P layer lies just under it. The "
              "depletion region under the flat bottom is then held to a "
              "fraction of a micrometre, and the bottom reaches the "
              "critical field near 30 V. That is below what any edge of "
              "the well would hold, so nothing drawn at the edge changes "
              "the result.",
        read="If the picture is right, every member breaks down near "
             "30 V, the published model value, whatever its ring "
             "distance, corner, P-well, NAT or plate. A member that holds "
             "much more than the plain {DT20} shows that the edge limits "
             "after all, and the deep-layer picture is wrong for it. The "
             "mean of {DT20}, {DT20b} and {DT20c} is the reference of the "
             "group.",
        limits="The group is partly circular. The deep N-well profile was "
               "fitted to the published 30.48 V model parameter with the "
               "same ionisation integral, so the value predicted for {DT20} "
               "is a fit and not a prediction. The simulated deep N-well "
               "is a buried layer with almost no donors at the surface, so "
               "its indifference to the edge is partly built into the "
               "model. If the real well is N-type up to the surface, the "
               "members with a close ring, a P-well or NAT would differ. If "
               "the bottom does limit, the deep N-well is not a way to hold "
               "57 V."),
    "dualgate": dict(
        file="six-volt", title="6 V area",
        what="These structures lie under the Dualgate layer, which marks "
             "the area of the thick-oxide 6 V transistors, wholly or in "
             "part. They repeat the plain well, the drawn P-well and NAT "
             "of the 3.3 V area, where every other structure lies.",
        works="The foundry's two N-well diode models have the same "
              "capacitance and different breakdown voltages, 11 V in the "
              "3.3 V area and 14 V in the 6 V area. Equal capacitance "
              "suggests the same well, so a difference would lie in what "
              "surrounds it: a P-well, or a surface implant, that differs "
              "between the two areas.",
        read="The mean of {NT20V} and {NT20Vb} against the group 1 value "
             "says whether the area matters at all. {NT20Vw}, with the "
             "layer over the well and its edge only, and {NT20Vt}, with it "
             "over the termination only, say which of the two carries a "
             "difference. {NW0V} against {NW0} says whether the area "
             "changes the N-well to P-well junction that under A sets "
             "every N-well, and {NA0p6V} against {NA0p6} whether NAT acts "
             "alike. The large well {CVNV} checks the equal capacitance.",
        limits="The layer's edge on {NT20Vw} and {NT20Vt} lies 0.5 µm "
               "beyond the well's edge, inside the depletion region, so a "
               "change confined to that strip shows in both. No member "
               "has a copy but {NT20V}, and the members are simulated "
               "with the sections of their twins."),
    "plates": dict(
        file="field-plates", title="Field plates",
        what="A field plate is a conductor joined to the well that extends "
             "over the oxide beyond the well's edge. These structures "
             "measure what a plate of each layer and length gains on a "
             "plain N-well.",
        works="The plate is at the well's voltage, so it pushes holes away "
              "from the silicon surface beneath it and widens the "
              "depletion region there. The field at the well's curved edge "
              "falls, and a new peak forms under the plate's end. The "
              "oxide under the plate sets the balance: 0.32 µm under "
              "polysilicon, 1.18 µm under Metal1 and 2.33 µm under Metal2. "
              "Thin oxide acts strongly and puts a high field at the "
              "plate's end; thick oxide acts weakly over a longer reach.",
        read="Under assumption A no plate helps, because the junction to "
             "the P-well at the surface fails first. Under B each plate "
             "raises the breakdown voltage above {NT20} by an amount that "
             "depends on layer and length. With a deep P layer under the "
             "well, every plate stops at the same voltage as the plain "
             "well. The mean of {NM1_6}, {NM1_6b} and {NM1_6c} over the "
             "group 1 value is the deep-layer ratio under B.",
        limits="A plate tied to the well cannot be biased separately; the "
               "gated diodes do that. Oxide breakdown under a polysilicon "
               "plate would look like junction breakdown on the first "
               "sweep and like a short on the second. The plates on a deep "
               "N-well are in the :doc:`deep N-well group <deep-n-well>`."),
    "rings": dict(
        file="floating-rings", title="Floating rings",
        what="Floating rings are N-well rings round the well that connect "
             "to nothing. These structures find the gap at which a ring "
             "starts to take voltage, and what more rings add.",
        works="The well's depletion region spreads outwards until it "
              "reaches ring 1. From then on the ring's potential rises "
              "with the well's, a fixed step below it. The well's own edge "
              "sees only that step. The rest of the voltage falls between "
              "the ring's outer edge and the substrate, where the next "
              "ring repeats the process.",
        read="Under assumption A the P-well between well and ring fails "
             "before the ring acts, and the members equal {NT20}. The "
             "simulation gives one exception, {NR1_1p4}, a few volts "
             "higher. Under An the same holds, since no member has NAT. "
             "Under B a ring raises the breakdown voltage by an amount set "
             "by the gap, and a second ring raises it further. At a first "
             "gap of 2 µm the simulation gives a third to a fifth ring "
             "nothing more. With a deep P layer under the well, all stop "
             "at the plain well's value.",
        limits="Rule NW.2b forbids a gap below 1.4 µm. The simulation ends "
               "its ionisation path at a ring, so the ring predictions are "
               "the weakest on the die. Under A, {NR3_1p5} and {NR5_1p4} "
               "are not resolved, and three five-ring cases with oxide "
               "charge gave no result; the tables of the entries mark "
               "them. Rings under NAT are in the "
               ":doc:`group of their own <nat-rings>`, and rings with a pad "
               "in the :doc:`contacted rings <contacted-rings>`."),
    "natrings": dict(
        file="nat-rings", title="Floating rings under NAT",
        what="These structures repeat the floating rings with NAT over the "
             "gaps and the zone beyond the last ring. If NAT is what clears "
             "an N-well edge, the ordinary rings are still limited by "
             "P-well, and these are the rings that matter.",
        works="Rings are N-well too, so rules NAT.3 and NAT.10 cut the NAT "
              "layer into strips that keep 0.6 µm from the well and from "
              "each side of every ring. If NAT clears the P-well and the "
              "strips stay empty, each ring picks up from the one inside "
              "it in bare substrate, as under assumption B.",
        read="Under An the members equal the rings without NAT under B. "
             "Under A, P-well in the strips limits them as it limits the "
             "plain well, and every member equals {NT20}.",
        limits="Every uncovered strip is 0.6 µm wide, and a structure with "
               "more rings has more of them; the structures cannot tell "
               "which strip failed. The edge section of {NAR5_2} with oxide "
               "charge gave no result, and the table of its entry marks it."),
    "contact": dict(
        file="contacted-rings", title="Contacted rings",
        what="A contacted ring has an N+ contact on ring 1 and a second "
             "pad. Floating, it gives the ring's potential directly; held "
             "at 0 V, it is a neighbouring well, and the gap is the "
             "spacing two wells at different voltages need.",
        works="A meter that draws no current reads the ring's potential "
              "while the well is swept ({P3}). Held at 0 V instead, the "
              "ring takes current once the well's depletion region reaches "
              "it, and that punch-through voltage rises roughly with the "
              "square of the gap ({P5}). The plain series has gaps of "
              "2 µm, 3 µm, 4 µm, 5 µm, 6.5 µm and 8 µm, and the series under "
              "NAT repeats them.",
        read="Under B the plain series and under An the series under NAT "
             "give the spacing rule. Under A the P-well in the gap fails "
             "before the ring is reached, and every member shows only "
             "that. The simulation gives punch-through before breakdown "
             "at gaps up to 5 µm, and none at 6.5 µm or beyond. The copy "
             "{NR1S5b} shows whether the gap prints alike across the die.",
        limits="The pad, its lead and the meter's cable load the ring with "
               "capacitance and leakage that a floating ring does not "
               "have. The predictions with ring 1 at 0 V are in "
               ":numref:`tab-hvt-p5`."),
    "gated": dict(
        file="gated-diodes", title="Gated diodes",
        what="A gated diode has a plate over the well edge that is not "
             "joined to the well and has its own pad. The plate's voltage "
             "sets the state of the silicon surface while the junction is "
             "measured.",
        works="A negative plate attracts holes to the surface beside the "
              "well and strengthens the field at the edge. A positive "
              "plate first depletes that surface, then inverts it. The "
              "plate voltages at which the well current steps up and falls "
              "back give the flat-band voltage and the field threshold, "
              "and from them the oxide charge and the surface doping. "
              "Plates of polysilicon, Metal1 and Metal2 put three oxide "
              "thicknesses over the same surface.",
        read="A surface of bare substrate inverts at a few tens of volts "
             "under Metal1. A surface of P-well does not invert within the "
             "plate's range, because its threshold is several times "
             "higher. The threshold therefore shows what silicon lies "
             "beside the well, without breaking the junction down. "
             "{DGM1} shows whether the breakdown of a deep N-well moves "
             "with the plate at all.",
        limits="The plate starts 0.5 µm inside the well edge. Its metal is "
               "1.2 µm from the well's own metal in the same layer, so the "
               "voltage between plate and well stays within 80 V, which is "
               "0.67 MV/cm across that gap. On the polysilicon plate it "
               "stays within 60 V, 1.92 MV/cm across the 0.312 µm of oxide "
               "that the extraction capacitance gives. The current step of "
               "the first part may be only tens of femtoamperes. Over "
               "P-well the first part gives the flat-band voltage only."),
    "large": dict(
        file="capacitance-wells", title="Capacitance wells and open "
        "references",
        what="Eleven wells are large enough for their capacitance to be "
             "measured: N-wells at three sizes, N-wells under NAT at three "
             "sizes, deep N-wells at two, an N-well in the 6 V area, and "
             "copies of two of them. Two more structures have a pad and a "
             "lead with no well. Together they give the doping under the "
             "wells and the part of every reading that the pad "
             "contributes.",
        works="The capacitance of a reverse-biased junction is that of a "
              "slab of silicon as thick as the depletion region. As the "
              "voltage rises the region widens and the capacitance falls. "
              "How fast it falls at each voltage gives the doping at the "
              "edge of the region, so a sweep reads the doping profile "
              "downwards from the junction. Wells of three sizes separate "
              "the flat bottom from the edge by a fit that also has a "
              "residual.",
        read="A capacitance that keeps falling means lightly doped "
             "silicon continues below the well. A capacitance that stops "
             "falling means the depletion region has met a heavily doped "
             "layer. For an N-well that would be the deep P layer of "
             "assumption D.",
        limits="The sweep cannot go beyond the breakdown voltage of the "
               "well's own edge. Every large well receives dummy fill "
               "inside the well. Series resistance in the well and the "
               "substrate distorts the reading at high frequency. The "
               "smallest wells, 76 µm across, have the least capacitance, "
               "so the meter's resolution weighs most on them."),
}

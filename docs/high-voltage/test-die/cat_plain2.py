"""Catalogue texts: plain N-wells, corners and well size, drawn P-well and the 6 V area, second set.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# A far copy stands 2 mm to 3.3 mm north of its original. A gradient along
# the die shows as copy-over-original ratios on one side of 1 in most pairs,
# larger for the pairs further apart; random spread scatters both ways.
_FAR = ("A gradient along the die, in implant dose or oxide thickness, would "
        "move every far copy the same way against its original, and the "
        "pairs further apart the most. Random spread scatters the ratios "
        "both ways. The report gives the median over the dies of this "
        "copy over {orig} on the same die, which agrees within 15 %.")

# ---- plain N-wells: P+ ring distance ---------------------------------------
E["NT2"] = dict(
    p="Puts the P+ ring 2 µm from the well, the second step of the "
      "ring-distance series.",
    w="The depletion region in the substrate meets the P+ ring after "
      "widening by 2 µm. From then on the voltage falls across a fixed "
      "width of lightly doped silicon, as in a punch-through diode, and "
      "the field at the well edge rises faster with every further volt.",
    c=[("NT1", "the P+ ring is at 2 µm in place of 1 µm"),
       ("NT3", "the P+ ring is at 2 µm in place of 3 µm")],
    m="",
    r="Under B the steps {NT1}, this structure, {NT3} and {NT5} trace "
      "the breakdown voltage against the width the depletion region may "
      "use. Under A all equal {NT20}, because P-well hides the ring.",
    l="Under assumption A the P-well reaches the well edge before the P+ "
      "ring does and hides the ring's effect.")
E["NT3"] = dict(
    p="Puts the P+ ring 3 µm from the well, between {NT2} and {NT5}.",
    w="Three micrometres is about the flat depletion width in the "
      "substrate at a few tens of volts. The ring therefore stops the "
      "region part-way through the sweep, and the breakdown voltage lies "
      "between those of the closer and the further rings.",
    c=[("NT2", "the P+ ring is at 3 µm in place of 2 µm"),
       ("NT5", "the P+ ring is at 3 µm in place of 5 µm"),
       ("NW3", "a P+ ring in place of a P-well at the same distance")],
    m="",
    r="Against {NW3}: a P+ ring and a P-well at the same distance that "
      "give the same value show that the depletion region stops at "
      "either. A lower value here shows that the more heavily doped P+ "
      "costs more. The simulation gives a value a few per cent higher "
      "here, so that the P-well costs slightly more.",
    l="As for {NT2}.")
E["NT10"] = dict(
    p="Puts the P+ ring 10 µm from the well, so that the distance at "
      "which the ring stops mattering is found between {NT5} and "
      "{NT20}.",
    w="In substrate doped at 3.5 × 10\\ :sup:`15` cm\\ :sup:`-3` a flat "
      "depletion region is about 5 µm wide at 70 V. Along the surface "
      "beside a curved edge it reaches further. If it reaches 10 µm "
      "before avalanche, the ring limits it; if not, the well holds what "
      "{NT20} holds.",
    c=[("NT5", "the P+ ring is at 10 µm in place of 5 µm"),
       ("NT20", "the P+ ring is at 10 µm in place of 20 µm"),
       ("NA0p6T10", "no NAT in place of NAT, with the ring at 10 µm in "
                    "both")],
    m="",
    r="Equal to {NT20}: 10 µm of termination is enough and the ring "
      "check of :numref:`tab-hvt-inconclusive` passes for plain wells. "
      "The simulation gives that. Below {NT20}: the depletion region still reaches 10 µm, and the "
      "value at 20 µm may itself be a lower bound.",
    l="As for {NT2}. No plain well has a ring beyond 20 µm.")
E["NT1b"] = dict(
    p="A second copy of {NT1}, near the north of the die, for the spread "
      "of a well limited by a close P+ ring.",
    w="The drawing is identical to {NT1}. The 1 µm between the well and "
      "the P+ ring is set by two mask edges, so the breakdown voltage "
      "depends on their alignment, which may vary across the die. "
      + _FAR.format(orig="{NT1}"),
    c=[("NT1", "nothing but the position on the die")],
    m="Swept with the same settings as {NT1} and in the same session. "
      "The value of NT1 in the decision is the mean of the two.",
    r="A ratio to {NT1} far from 1 that the other far pairs do not "
      "share points to the alignment of this gap.",
    l="Two copies give a difference, not a distribution.")
E["NT5b"] = dict(
    p="A second copy of {NT5}, near the north of the die.",
    w="The drawing is identical to {NT5}. Whether the ring at 5 µm limits "
      "the well depends on the substrate doping, which sets how far the "
      "depletion region reaches. " + _FAR.format(orig="{NT5}"),
    c=[("NT5", "nothing but the position on the die")],
    m="Swept with the same settings as {NT5} and in the same session. "
      "The value of NT5 in the decision is the mean of the two.",
    r="A copy lower than {NT5} while the far copy of {NT20} is not points "
      "to more heavily doped substrate in the north.",
    l="Two copies give a difference, not a distribution.")
E["NT20d"] = dict(
    p="The fourth copy of the reference well, in the northern half of "
      "the die, about 3 mm from {NT20}.",
    w="The drawing is identical to {NT20}. The other three copies stand "
      "in the southern half. " + _FAR.format(orig="{NT20}"),
    c=[("NT20", "nothing but the position on the die"),
       ("NT20b", "nothing but the position on the die")],
    m="Swept with the same settings as {NT20} and in the same session.",
    r="The group 1 value, against which every other group is read, is "
      "the mean of the four copies, so a gradient is averaged over the "
      "die and not taken at one end of it.",
    l="One copy in the north gives the gradient at one point; the other "
      "far pairs show whether it is shared.")

# ---- corners and well size -------------------------------------------------
E["NC2"] = dict(
    p="The shortest corner cut: that of a 2 µm radius, 1.2 µm along each "
      "side.",
    w="Each 90° corner becomes two vertices of 135° only 1.2 µm apart. "
      "The depletion region at breakdown is several micrometres wide, so "
      "it may still see the pair as one sharp corner, or already as two "
      "blunt ones.",
    c=[("NC0", "a cut of 1.2 µm in place of none"),
       ("NC4", "a cut of 1.2 µm in place of 2.3 µm")],
    m="The light of the avalanche, photographed at the current limit, "
      "shows whether the vertices still light first.",
    r="The series {NC0}, this structure, {NC4}, {NT20} and {NC15} is "
      "read against the sections of several radii in "
      ":numref:`tab-hvt-mc-radius`. A value near {NC0}: a cut this short "
      "gains nothing. A value near {NT20}: any cut recovers the loss.",
    l="Its corner section is an arc of 2 µm radius, and its 135° vertices "
      "are not simulated, so the prediction is optimistic at the "
      "vertices: the measured value may be lower.")
E["NC4"] = dict(
    p="A corner cut of a 4 µm radius, 2.3 µm along each side: half the "
      "standard cut.",
    w="The vertices stand 2.3 µm apart, about half the width of the "
      "depletion region at breakdown. The field at each vertex is lower "
      "than at a square corner, because each turns the edge by 45° and "
      "not 90°.",
    c=[("NC2", "a cut of 2.3 µm in place of 1.2 µm"),
       ("NT20", "a cut of 2.3 µm in place of 4.7 µm")],
    m="",
    r="Equal to {NT20}: half the standard cut is enough, and a product "
      "can save the area. Below: the cut length still matters at this "
      "size. The arc sections of the simulation put it below.",
    l="As for {NC2}: the prediction is optimistic at the vertices.")
E["NC0c"] = dict(
    p="The third copy of the square-cornered well {NC0}, near the north "
      "of the die.",
    w="The drawing is identical to {NC0}. A vertex concentrates the "
      "field on a small volume, so its breakdown depends on how the "
      "implant rounds one point. " + _FAR.format(orig="{NC0}"),
    c=[("NC0", "nothing but the position on the die"),
       ("NC0b", "nothing but the position on the die")],
    m="Swept with the same settings as {NC0} and in the same session.",
    r="The square-corner value is the mean of the three copies.",
    l="As for {NC0}: the corner prediction is probably pessimistic.")
E["NC15b"] = dict(
    p="A second copy of {NC15}, the longest corner cut, near the north "
      "of the die.",
    w="The drawing is identical to {NC15}. With the corners set by "
      "vertices of 135°, its pair with {NC15} and that of {NC0} with "
      "{NC0c} show whether a gradient acts on corners and straight edges "
      "alike. " + _FAR.format(orig="{NC15}"),
    c=[("NC15", "nothing but the position on the die")],
    m="Swept with the same settings as {NC15} and in the same session.",
    r="The value of the longest cut is the mean of the two copies.",
    l="As for {NC15}: the prediction is optimistic at the vertices.")
E["NH10"] = dict(
    p="A well 20 µm across in place of 30 µm, with the same corners: the "
      "small end of the size series.",
    w="The corner cut stays that of an 8 µm radius, so the eight vertices "
      "keep their shape while each straight edge shrinks from 20.6 µm to "
      "10.6 µm. A breakdown set at the vertices or along the edge section "
      "is the same at every size; leakage scales with perimeter and "
      "area.",
    c=[("NT20", "a well 20 µm across in place of 30 µm"),
       ("NH35", "a well 20 µm across in place of 70 µm")],
    m="The leakage below breakdown is compared too: in proportion to the "
      "perimeter it comes from the edge, in proportion to the area from "
      "the bottom.",
    r="A breakdown voltage equal to {NT20} and {NH35}: size does not "
      "matter, and the result applies to wells of any size. One that "
      "rises with size: a small well carries more of a three-dimensional "
      "field concentration than its sections show.",
    l="The two-dimensional simulation has the same section for every "
      "size, so its prediction is that of {NT20}. The series cannot tell "
      "the vertices from the edge, since both stay the same; the corner "
      "series does that.")
E["NH35"] = dict(
    p="A well 70 µm across in place of 30 µm: the large end of the size "
      "series.",
    w="The straight edges grow to 60.6 µm while the eight vertices stay "
      "those of {NT20}. A longer edge has more places where a defect or "
      "a local doping peak can start avalanche, so a weak spot shows as "
      "a lower value or a softer knee.",
    c=[("NT20", "a well 70 µm across in place of 30 µm"),
       ("NH10", "a well 70 µm across in place of 20 µm")],
    m="As for {NH10}.",
    r="Equal to {NT20}: the edge is uniform and the vertices limit as "
      "before. Lower: the longer edge holds a weaker spot, and a product's "
      "larger wells would hold less than the standard well.",
    l="As for {NH10}: the prediction is that of {NT20}.")

# ---- drawn P-well ----------------------------------------------------------
E["NW2"] = dict(
    p="A drawn P-well from 2 µm, between {NW1p5} and {NW3}.",
    w="The depletion region crosses the 2 µm of substrate and then stops "
      "against the P-well. Each step of the series moves the point in "
      "the sweep at which it stops, and so the voltage lost.",
    c=[("NW1p5", "the P-well starts at 2 µm in place of 1.5 µm"),
       ("NW3", "the P-well starts at 2 µm in place of 3 µm"),
       ("NT2", "a P-well in place of a P+ ring at the same distance")],
    m="",
    r="With {NW0}, {NW1p5}, {NW3}, {NW6} and {NW10}, the breakdown "
      "voltage against the clearance a high-voltage well needs from "
      "P-well.",
    l="As for {NW1p5}: the gap is set by two masks aligned separately.")
E["NW10"] = dict(
    p="A drawn P-well from 10 µm: the far end of the P-well series.",
    w="Ten micrometres is about twice the flat depletion width at the "
      "plain well's breakdown voltage. The region should never reach the "
      "P-well, and the well should break down as {NT20} does.",
    c=[("NW6", "the P-well starts at 10 µm in place of 6 µm"),
       ("NT20", "a P-well from 10 µm in place of none"),
       ("NT10", "a P-well in place of a P+ ring at the same distance")],
    m="",
    r="Equal to {NT20}: the series has an end point. Still below {NT20}: "
      "either a P-well acts from further than the depletion region "
      "reaches, which no picture predicts, or the drawn P-well brings "
      "generated P-well with it.",
    l="Under assumption A it equals {NT20} like every member.")
E["NW0c"] = dict(
    p="The third copy of {NW0}, near the north of the die.",
    w="The drawing is identical to {NW0}. Under assumption A the mean of "
      "{NW0}, {NW0b} and this copy is the reference of every N-well, so "
      "the reference spans the die. " + _FAR.format(orig="{NW0}"),
    c=[("NW0", "nothing but the position on the die"),
       ("NW0b", "nothing but the position on the die")],
    m="Swept with the same settings as {NW0} and in the same session.",
    r="A junction of two heavily doped wells depends on implant doses, "
      "not on substrate doping, so a gradient seen here and not in the "
      "plain wells points to the P-well implant.",
    l="As for {NW0}.")
E["NW1p5b"] = dict(
    p="A second copy of {NW1p5}, near the north of the die.",
    w="The drawing is identical to {NW1p5}. The 1.5 µm gap is set by two "
      "masks aligned separately, so a change of alignment across the "
      "die moves it. " + _FAR.format(orig="{NW1p5}"),
    c=[("NW1p5", "nothing but the position on the die")],
    m="Swept with the same settings as {NW1p5} and in the same session. "
      "Its point in the P-well series is the mean of the two.",
    r="A ratio to {NW1p5} that differs from the far pairs of {NW3} and "
      "{NW6} points to alignment, which matters most at the narrowest "
      "gap.",
    l="Two copies give a difference, not a distribution.")
E["NW3b"] = dict(
    p="A second copy of {NW3}, near the north of the die.",
    w="The drawing is identical to {NW3}. " + _FAR.format(orig="{NW3}"),
    c=[("NW3", "nothing but the position on the die")],
    m="Swept with the same settings as {NW3} and in the same session. "
      "Its point in the P-well series is the mean of the two.",
    r="With {NW1p5b} and {NW6b} it repeats the P-well series in the "
      "north at three distances.",
    l="Two copies give a difference, not a distribution.")
E["NW6b"] = dict(
    p="A second copy of {NW6}, near the north of the die.",
    w="The drawing is identical to {NW6}. " + _FAR.format(orig="{NW6}"),
    c=[("NW6", "nothing but the position on the die")],
    m="Swept with the same settings as {NW6} and in the same session. "
      "Its point in the P-well series is the mean of the two.",
    r="As for {NW3b}.",
    l="Two copies give a difference, not a distribution.")

# ---- the 6 V area ------------------------------------------------------------
_DG = ("The Dualgate layer, which marks where the thick gate oxide of the "
       "6 V transistors is grown, covers the whole structure. ")
E["NT20Vb"] = dict(
    p="A second copy of {NT20V}, the plain well in the 6 V area.",
    w=_DG + "The drawing is identical to {NT20V}. "
      + _FAR.format(orig="{NT20V}"),
    c=[("NT20V", "nothing but the position on the die"),
       ("NT20d", "the 6 V area in place of the 3.3 V area")],
    m="Swept with the same settings as {NT20V} and in the same session.",
    r="The mean of the two is compared with the group 1 value; a "
      "difference counts only if it exceeds the spread of the copies of "
      "{NT20}.",
    l="As for {NT20V}.")
E["NW0V"] = dict(
    p="The N-well touching a drawn P-well, in the 6 V area: whether the "
      "junction that sets every N-well under assumption A changes there.",
    w=_DG + "The two N-well diode models of the PDK give 11 V in the "
      "3.3 V area and 14 V in the 6 V area with the same capacitance. If "
      "the difference lies in the P-well against the edge, it shows "
      "here, at the junction of the two wells.",
    c=[("NW0", "the 6 V area in place of the 3.3 V area"),
       ("NT20V", "a drawn P-well against the edge in place of none")],
    m="",
    r="Above {NW0} by about the difference of the models: the 6 V area "
      "has a different P-well, or a different N-well edge. Equal to {NW0} "
      "while {NT20V} differs from {NT20}: the difference lies elsewhere.",
    l="Under assumption B it lies in the other regime from {NT20V}, as "
      "{NW0} does from {NT20}. The simulation has no 6 V section, so its "
      "prediction is that of {NW0}.")
E["NT20Vw"] = dict(
    p="The plain well with only the well and its edge in the 6 V area: "
      "half of the pair that locates where the 6 V area changes the "
      "junction.",
    w="The Dualgate layer, which marks where the thick gate oxide of the "
      "6 V transistors is grown, covers the well and ends 0.5 µm beyond "
      "its edge; the termination zone lies in the 3.3 V area. If the "
      "6 V area changes the N-well itself or its edge, this structure "
      "carries the change; if it changes what lies beside the well, "
      "{NT20Vt} does.",
    c=[("NT20", "the well and its edge in the 6 V area in place of "
                "nothing"),
       ("NT20V", "the layer over the well and its edge only in place of "
                 "over the whole structure"),
       ("NT20Vt", "the layer over the well in place of over the "
                  "termination")],
    m="",
    r="Equal to {NT20V} and different from {NT20}: the well or its edge "
      "carries the difference. Equal to {NT20}: the termination does, "
      "and {NT20Vt} should equal {NT20V}.",
    l="The layer's edge 0.5 µm beyond the well's edge lies inside the "
      "depletion region, so a change confined to that strip shows in "
      "either structure. It has no copy, and the simulation has no 6 V "
      "section, so its prediction is that of {NT20}.")
E["NA0p6V"] = dict(
    p="NAT from 0.6 µm in the 6 V area.",
    w=_DG + "NAT blocks the P-well implant for native transistors, which "
      "the PDK offers in both areas. If the P-well of the 6 V area "
      "differs, NAT may block it differently.",
    c=[("NA0p6", "the 6 V area in place of the 3.3 V area"),
       ("NT20V", "NAT over the termination zone in place of none")],
    m="",
    r="Equal to {NA0p6}: NAT acts the same in both areas.",
    l="As for {NA0p6}: a strip of 0.6 µm always remains beside the well. "
      "The simulation has no 6 V section, so its prediction is that of "
      "{NA0p6}.")
E["NT20Vt"] = dict(
    p="The plain well with only its termination in the 6 V area: the "
      "other half of the pair with {NT20Vw}.",
    w="The Dualgate layer covers everything outside a line 0.5 µm beyond "
      "the well's edge, out to the edge of the fill block; the well and "
      "its edge lie in the 3.3 V area. A P-well or a surface implant "
      "that the 6 V area places beside a well acts here and not in "
      "{NT20Vw}.",
    c=[("NT20", "the termination in the 6 V area in place of nothing"),
       ("NT20V", "the layer over the termination only in place of over "
                 "the whole structure"),
       ("NT20Vw", "the layer over the termination in place of over the "
                  "well")],
    m="",
    r="Equal to {NT20V} and different from {NT20}: what surrounds the "
      "well in the 6 V area carries the difference, and {NW0V} and "
      "{NA0p6V} show which surrounding.",
    l="As for {NT20Vw}. A difference that neither structure carries "
      "alone needs the layer over both the well and its surroundings, "
      "as in {NT20V}.")

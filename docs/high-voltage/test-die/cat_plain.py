"""Catalogue texts: plain N-wells and drawn P-well.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- plain N-wells ---------------------------------------------------------
E["NT1"] = dict(
    p="Tests whether a P+ region 1 µm from an N-well, with no P-well, is "
      "enough to explain the published 14 V.",
    w="The P+ ring is so heavily doped that the depletion region cannot "
      "enter it. With the ring 1 µm from the edge, the whole voltage falls "
      "across 1 µm of substrate, and the field reaches its limit at a far "
      "lower voltage than with a distant ring.",
    c=[("NT2", "the P+ ring is at 1 µm in place of 2 µm"),
       ("NT5", "the P+ ring is at 1 µm in place of 5 µm"),
       ("NW1p5", "a P+ ring in place of a P-well at a similar distance"),
       ("NT1b", "nothing: a second copy")],
    m="The knee is expected well below that of the other plain wells, so "
      "a sweep that ends early is not a fault. Its value in the decision "
      "is the mean of this structure and {NT1b}.",
    r="The simulation gives two readings. Under A it equals the other "
      "plain wells, because P-well hides the ring. Under B it lies far "
      "below {NT20} and well above the published 14 V "
      "(:numref:`tab-hvt-sp-nt1`). A value near 14 V here while the other "
      "plain wells are much higher would therefore disagree with the "
      "model, and would mean that a P+ region this close can produce the "
      "published value without any P-well. A value near the B prediction "
      "means it cannot. If every plain well is near 14 V, this structure "
      "adds nothing.",
    l="Under assumption A the P-well reaches the well edge before the P+ "
      "ring does and hides the ring's effect.")
E["NT5"] = dict(
    p="Finds whether a P+ ring 5 µm away already limits the well.",
    w="In substrate doped at 3.5 × 10\\ :sup:`15` cm\\ :sup:`-3` a flat "
      "depletion region is about 5 µm wide at 70 V. If the region reaches "
      "the ring before avalanche, it can spread no further and the field "
      "rises faster from then on.",
    c=[("NT3", "the ring is at 5 µm in place of 3 µm"),
       ("NT10", "the ring is at 5 µm in place of 10 µm"),
       ("NT20", "the ring is at 5 µm in place of 20 µm"),
       ("NT5b", "nothing: a second copy")],
    m="Its value in the decision is the mean of this structure and "
      "{NT5b}.",
    r="A value below {NT20} means the depletion region reaches 5 µm "
      "before breakdown. An equal value means the region at the surface "
      "is shorter than under a flat junction. The simulation gives the "
      "equal value under B.",
    l="Between 5 µm and 20 µm the series has only {NT10}, so the "
      "distance at which the ring stops mattering is located to within "
      "a step of 5 µm or 10 µm.")
E["NT20"] = dict(
    p="The reference structure of the die: a plain N-well with the "
      "default dimensions, against which every termination is read.",
    w="Nothing is drawn in its 20 µm of termination zone, so what the "
      "process puts there decides the result: P-well against the edge, or "
      "bare substrate. In bare substrate the curved edge and the vertices "
      "concentrate the field and break down before the flat bottom, "
      "unless a deep P layer makes the bottom fail first.",
    c=[("NT20b", "nothing: a second copy elsewhere on the die"),
       ("NT20c", "nothing: a third copy"),
       ("NT20d", "nothing: a fourth copy, near the north of the die"),
       ("NT20L", "the Metal5 lead is 6 µm wide in place of 30 µm"),
       ("NT20V", "the 3.3 V area in place of the 6 V area"),
       ("NT10", "the ring is at 20 µm in place of 10 µm"),
       ("NH10", "a well 30 µm across in place of 20 µm"),
       ("NC4", "a corner radius of 8 µm in place of 4 µm")],
    m="It is the first structure swept on each die, and is swept again at "
      "85 °C. The light of its avalanche is photographed on a copy, "
      "{NT20c} or {NT20d}, so that this well is not held in avalanche. "
      "The group 1 value "
      "that other groups are compared with is the mean of this structure "
      "and its three copies.",
    r="Near 14 V: P-well lies against the well. Much higher: it does not, "
      "and the other groups then show what each termination gains.",
    l="A single plain well cannot tell an edge that fails from a bottom "
      "that fails; the plates and rings do that, and the capacitance of "
      "{CVNA} shows the deep layer directly.")
E["NC0"] = dict(
    p="Measures what a square corner costs against a corner cut at 45°.",
    w="At a vertex the depletion region wraps round a point, so field "
      "lines converge from more directions than along a straight side and "
      "the field is higher at the same voltage. A 90° vertex is the "
      "sharpest the layout can draw. Diffusion of the implant rounds it "
      "to a radius of about the well's lateral spread.",
    c=[("NC2", "no cut in place of the cut of a 2 µm radius"),
       ("NT20", "four 90° vertices in place of eight of 135°"),
       ("NC15", "no cut in place of the longest cut"),
       ("NM1_6C0", "no plate in place of a Metal1 plate"),
       ("NC0b", "nothing: a second copy"),
       ("NC0c", "nothing: a third copy, near the north of the die")],
    m="Swept again at 85 °C. The light of the avalanche is photographed "
      "at the current limit on a copy, {NC0b} or {NC0c}; the four "
      "vertices should light first.",
    r="Below {NT20}: the vertices set the breakdown, and a cut is worth "
      "having. Equal: something other than the corner limits both. The "
      "series {NC2}, {NC4} and {NT20} shows how short a cut already "
      "recovers the loss, and is read against the sections of several "
      "radii in :numref:`tab-hvt-mc-radius`.",
    l="The corner section is a cylinder of 1 µm radius, and the "
      "depletion region at breakdown is 4 µm to 6 µm wide. The section "
      "therefore models a thin post whose field converges from all round, "
      "while a 90° vertex is a wedge with less convergence. The corner "
      "prediction is probably pessimistic: the measured value may be "
      "higher. Under assumption A the surface junction fails first and "
      "hides the corner.")
E["NC15"] = dict(
    p="Tells whether the length of the corner cut matters once the vertex "
      "is 135°.",
    w="The cut for a 15 µm radius takes 8.8 µm off each side and leaves an "
      "almost regular octagon. Its vertices have the same angle as those "
      "of {NT20} and stand further apart. If the corners behaved like arcs "
      "of the nominal radius, a larger radius would hold more.",
    c=[("NT20", "a cut of 8.8 µm in place of 4.7 µm"),
       ("NC4", "a cut of 8.8 µm in place of 2.3 µm"),
       ("NC0", "the longest cut in place of none"),
       ("NC15b", "nothing: a second copy, near the north of the die")],
    m="The light of the avalanche is photographed at the current limit "
      "on the copy {NC15b}, to see whether it sits at the eight vertices.",
    r="Equal to {NT20}: the vertex angle decides and the nominal radius "
      "means little. Higher: the cut length matters as a radius would.",
    l="The well cannot be rounder than this at 30 µm across, so a trend "
      "that continues has no further point. Its corner section is an arc "
      "of the nominal radius and its 135° vertices are not simulated, so "
      "the prediction is optimistic at the vertices: the measured value "
      "may be lower.")
E["NC0b"] = dict(
    p="A second copy of the square-cornered well {NC0}, for the spread of "
      "a breakdown set at a vertex.",
    w="The drawing is identical to {NC0}. A vertex concentrates the field "
      "on a small volume, so its breakdown depends on how the implant "
      "rounds that one point, and may vary more across the die than an "
      "edge does.",
    c=[("NC0", "nothing but the position on the die"),
       ("NT20b", "the same check on a well with cut corners")],
    m="Swept with the same settings as {NC0} and in the same session.",
    r="The mean of {NC0}, this copy and {NC0c} is the square-corner "
      "value. A spread larger than that of the copies of {NT20} points to "
      "the vertices.",
    l="As for {NC0}: the corner prediction is probably pessimistic. It "
      "stands close to {NC0}, so it shows the spread between neighbours "
      "and not across the die; {NC0c} does that.")
E["NT20b"] = dict(
    p="Gives the spread across one die: a second copy of the reference "
      "well, about 1.2 mm from the first.",
    w="The drawing is identical to {NT20}. Any difference between the two "
      "comes from the process varying across the die, or from the "
      "measurement not repeating.",
    c=[("NT20", "nothing but the position on the die"),
       ("NT20d", "nothing but the position on the die")],
    m="Swept with the same settings as {NT20} and in the same session.",
    r="The spread of the four copies is the smallest difference between "
      "any two structures that can be called real.",
    l="It stands in the southern half of the die with {NT20} and "
      "{NT20c}; only {NT20d} lies in the northern half.")
E["NT20L"] = dict(
    p="Shows whether the Metal5 lead changes the junction it crosses.",
    w="The lead is at the well's voltage, 5.76 µm above the silicon, and "
      "acts as a weak field plate over the strip it crosses. Here it is "
      "30 µm wide in place of 6 µm, so it covers the whole east side of "
      "the well and both of that side's vertices.",
    c=[("NT20", "a lead 30 µm wide in place of 6 µm")],
    m="",
    r="Equal to {NT20}: leaving the lead out of the simulation costs "
      "nothing. Lower: the lead harms the junction, and every structure "
      "carries that harm over 6 µm.",
    l="A lead that helps cannot show here, because the three sides it "
      "does not cover still break down at the unchanged voltage. The "
      "structure bounds the effect on a plain well only.")
E["NT20V"] = dict(
    p="Shows whether an N-well in the 6 V area breaks down differently "
      "from one in the 3.3 V area.",
    w="The layer that selects the thick gate oxide covers the whole "
      "structure. The foundry's two N-well diode models have the same "
      "capacitance and different breakdown voltages, 11 V for the 3.3 V "
      "area and 14 V for the 6 V area. Equal capacitance suggests the same "
      "well, so the difference would lie in what surrounds it.",
    c=[("NT20", "the 6 V area in place of the 3.3 V area"),
       ("NT20Vb", "nothing: a second copy"),
       ("NW0V", "no drawn P-well in place of one against the edge"),
       ("NT20Vw", "the layer over the whole structure in place of over "
                  "the well and its edge only")],
    m="It is compared as the mean of this structure and {NT20Vb} against "
      "the group 1 value.",
    r="A difference in the direction of the models, of about the 3 V "
      "between their published values, confirms that the surroundings of "
      "the well differ between the two areas. {NT20Vw} and {NT20Vt} then "
      "show whether the well or its termination carries the difference, "
      "and {NW0V} and {NA0p6V} which surrounding.",
    l="The layer covers the termination zone as well as the well, so "
      "this structure alone cannot assign a difference to either; the "
      "split pair does. A difference counts only if it exceeds the "
      "spread of the copies of {NT20}. The simulation has no 6 V "
      "section, so its prediction is that of {NT20}.")

# ---- drawn P-well ----------------------------------------------------------
E["NW0"] = dict(
    p="Reproduces on purpose the junction suspected of setting the "
      "published 14 V: an N-well touching a P-well.",
    w="Both sides of the junction are heavily doped at the surface, so "
      "the depletion region is a fraction of a micrometre wide on each "
      "side. The field reaches its limit after a few volts, at the "
      "surface, along the whole edge.",
    c=[("NT20", "a drawn P-well against the edge in place of none"),
       ("NW1p5", "the P-well starts at 0 µm in place of 1.5 µm"),
       ("NW0V", "the 3.3 V area in place of the 6 V area"),
       ("NW0b", "nothing: a second copy"),
       ("NW0c", "nothing: a third copy, near the north of the die")],
    m="Swept again at 85 °C. The knee is expected early and sharp.",
    r="Equal to {NT20}: the foundry already puts P-well against a plain "
      "well. Far below {NT20}: it does not, and this junction is what "
      "the published value describes.",
    l="If the drawn and a generated P-well overlap, the layout cannot "
      "tell whether the implant is applied once or the doping is the "
      "same.")
E["NW0b"] = dict(
    p="A second copy of {NW0}, the reference of the ratios when P-well "
      "lies against every N-well.",
    w="The drawing is identical to {NW0}. Under assumption A every "
      "N-well structure is divided by the mean of {NW0}, this copy and "
      "{NW0c}, so the reference carries the spread of three sites, not "
      "one.",
    c=[("NW0", "nothing but the position on the die"),
       ("NT20b", "the same check on a plain well")],
    m="Swept with the same settings as {NW0} and in the same session.",
    r="The mean of the three copies is the reference under A. Under B "
      "it is not a reference: {NW0} then lies in the other regime from "
      "the wells it would divide.",
    l="It stands in the same row as {NW0}, so the two show the spread "
      "between neighbours; {NW0c} shows it across the die.")
E["NW1p5"] = dict(
    p="Tests whether 1.5 µm of clearance from a P-well is enough for an "
      "N-well. It is the clearance the rules give a deep N-well.",
    w="The depletion region crosses the 1.5 µm of substrate at a moderate "
      "voltage and then meets the P-well, where it stops. From there the "
      "field at the well edge rises with every further volt as it would "
      "against a wall.",
    c=[("NW0", "the P-well starts at 1.5 µm in place of 0 µm"),
       ("NW2", "the P-well starts at 1.5 µm in place of 2 µm"),
       ("NT1", "a P-well in place of a P+ ring at a similar distance"),
       ("NW1p5b", "nothing: a second copy")],
    m="Its point in the P-well series is the mean of this structure and "
      "{NW1p5b}.",
    r="Well above {NW0} and below {NT20}: a P-well this close costs part "
      "of the voltage, and a generated P-well kept 1.5 µm away would too.",
    l="The gap is set by two mask edges that are aligned separately, so "
      "its true width varies from die to die by the alignment error. "
      "The copy, 3 mm away, shows whether that error changes across the "
      "die.")
E["NW3"] = dict(
    p="Locates the distance at which a P-well stops lowering the "
      "breakdown voltage.",
    w="Three micrometres is a little less than the width the depletion "
      "region needs at the plain well's breakdown voltage. The P-well "
      "stops the region only near the end of the sweep, so little of the "
      "voltage is lost.",
    c=[("NW2", "the P-well starts at 3 µm in place of 2 µm"),
       ("NW6", "the P-well starts at 3 µm in place of 6 µm"),
       ("NW3b", "nothing: a second copy")],
    m="Its point in the P-well series is the mean of this structure and "
      "{NW3b}.",
    r="Close to {NT20}: a clearance of 3 µm recovers most of the plain "
      "well's voltage.",
    l="Its difference from {NW6} is expected to be small, of the order of "
      "the spread between dies.")
E["NW6"] = dict(
    p="Confirms that a P-well 6 µm away no longer matters.",
    w="Six micrometres is wider than the depletion region at the plain "
      "well's breakdown voltage. The region never reaches the P-well, and "
      "the well breaks down as if the P-well were absent.",
    c=[("NW3", "the P-well starts at 6 µm in place of 3 µm"),
       ("NW10", "the P-well starts at 6 µm in place of 10 µm"),
       ("NT20", "a P-well from 6 µm in place of none"),
       ("NW6b", "nothing: a second copy")],
    m="Its point in the P-well series is the mean of this structure and "
      "{NW6b}.",
    r="Equal to {NT20}: 6 µm is a safe clearance. Higher than {NT20} "
      "while {NT20} is near 14 V: drawing a P-well keeps the generated "
      "one away, and a distant drawn P-well is itself a remedy.",
    l="Only {NW10} has a P-well further away, so a value still below "
      "{NT20} there has no end point.")
E["NT20c"] = dict(
    p="A third copy of the reference well. The plain well is one half of "
      "the breakdown ratio that bears on whether a deep P layer lies "
      "under N-wells.",
    w="The drawing is identical to {NT20}. Whether a plate raises the "
      "breakdown voltage is read from the plated wells divided by the "
      "plain ones. Four plain wells give a mean, and a spread to set "
      "against a predicted difference that is not much larger than the "
      "agreement limit.",
    c=[("NT20", "nothing but the position on the die"),
       ("NT20b", "nothing but the position on the die"),
       ("NM1_6b", "the plain half of the ratio, in place of the plated "
                  "half")],
    m="Swept with the same settings as {NT20} and in the same session.",
    r="The mean of the four plain wells is the denominator of the "
      "plate ratio.",
    l="It stands in the southern half of the die, as {NT20} does, so "
      "only {NT20d} separates a gradient along the die from random "
      "variation.")

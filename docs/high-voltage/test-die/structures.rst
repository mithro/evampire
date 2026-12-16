.. _hv-test-structures:

Test structures
===============

The test die holds 146 standard structures and 11 large wells on one
gf180mcu die of 1936 µm by 5122 µm. Each structure is a well with one kind
of edge termination, and differs from its neighbours in one drawn
dimension. The layout comes from a generator, ``silicon/hvtest`` in the
evampire repository, so every dimension quoted here is a parameter of that
generator. The :ref:`structure catalogue <hvt-catalogue>` has an entry for
each structure, and the names in the tables of the groups link to
them.

Unknowns behind the structures
------------------------------

A circuit island that connects to an Ethernet cable must sit up to 57 V
above the substrate (:ref:`poe-limits`). The published breakdown of an
N-well to the substrate is 10 V minimum and 14 V typical
[HV-GF180-EP-5]_, while a flat junction in the estimated substrate doping
would hold 90 V to 270 V (:ref:`hv-junctions`). Something at the edge of the
well sets the published value, and the public documents do not say what.

The most likely cause is the :term:`P-well`. The P-well is a generated
layer in this process: the foundry derives its mask from the other layers,
by an algorithm that is not public [HV-GF180-DRM]_ (Section 4.4). The
design rules let a P-well touch an N-well, since rule NW.4 sets their
spacing to 0 [HV-GF180-DRM]_ (Section 7.4). If the foundry places P-well
against every N-well edge, the published value is the breakdown of an
N-well to P-well junction at the surface, not of the substrate.

Five things are not known: where the generated P-well lands, whether a
heavily doped P layer lies a few micrometres under the wells, the doping
profiles of the substrate and the wells, the charge in the oxide, and what
each termination gains. The structures are grouped to answer these in
order (:numref:`tab-hvt-questions`). Groups 1 to 6 find out what silicon
surrounds a well. Groups 7 to 12 then measure terminations in that
silicon, and groups 13 and 14 supply the doping and the reference for the
instruments.

.. list-table:: Questions and the structure groups that answer them
   :name: tab-hvt-questions
   :header-rows: 1
   :widths: 6 22 36 36

   * - Group
     - Structures
     - Question
     - Comparison that answers it
   * - 1
     - Plain N-well
     - What does an N-well with nothing drawn around it hold?
     - Breakdown against the distance to the P+ ring; copies across the
       die; the same well under a wide lead
   * - 2
     - Corners and well size
     - Where along its outline does a well break down?
     - Breakdown against the corner cut, and against the length of the
       straight edges
   * - 3
     - Drawn P-well
     - Does a P-well near the edge lower the breakdown, and from what
       distance?
     - Breakdown against the distance at which a drawn P-well starts
   * - 4
     - NAT layer
     - Does the NAT layer keep the generated P-well away from the edge?
     - Breakdown with NAT against group 1, at several widths of the strip
       that NAT leaves uncovered
   * - 5
     - Deep N-well
     - Does a deep N-well break down at its bottom, whatever surrounds its
       edge?
     - The ring distance, P-well, corner, plates and NAT on a deep N-well
   * - 6
     - 6 V area
     - Does the area of the 6 V transistors change what surrounds a well?
     - Each structure against its twin in the 3.3 V area
   * - 7
     - Field plates
     - How much does a plate of each layer and length raise the
       breakdown?
     - Breakdown against plate layer and length
   * - 8
     - Plates under NAT
     - What does a plate gain where NAT clears the edge?
     - Breakdown against the length of a metal plate over NAT
   * - 9
     - Floating rings
     - At what gap does a ring start to take voltage, and how many rings
       help?
     - Breakdown against gap, count and width
   * - 10
     - Floating rings under NAT
     - What do rings gain where no P-well lies between them?
     - Breakdown against gap and count under NAT
   * - 11
     - Contacted rings
     - How far apart must two wells at different voltages be?
     - Ring potential on a pad, and punch-through to the ring held at
       0 V, against the gap, plain and under NAT
   * - 12
     - Gated diodes
     - What are the doping and the oxide charge at the surface beside the
       well?
     - Well current and breakdown against the voltage of a separate plate
   * - 13
     - Large wells
     - What is the doping profile under a well?
     - Capacitance against voltage at three well sizes, with NAT round
       the well, on a deep N-well and in the 6 V area
   * - 14
     - Open references
     - How much of a reading is the pad, the lead and the probe?
     - The same measurement with no junction

Structure anatomy
-----------------

Every structure is concentric. From the centre outwards it has the well,
an N+ contact ring just inside the well's edge, the termination zone, and
a P+ ring that contacts the substrate (:numref:`fig-hvt-section`). The
termination zone is where the structures differ. It holds bare field,
a drawn P-well, the NAT layer, floating rings or field plates.

.. figure:: hvt-section.svg
   :name: fig-hvt-section
   :alt: Cross-section along a radius of structure NT20. On the left an
         N-well with an N+ contact ring 2 µm wide, 2 µm inside the well
         edge, joined by a metal stack to a Metal5 lead at +V. Trench
         oxide 0.32 µm thick covers the silicon surface between the
         contact rings. A termination zone of 20 µm of P substrate
         separates the well edge from a P+ ring 2 µm wide, held at 0 V.
         The dielectric is 0.86 µm thick under Metal1 and 5.76 µm under
         Metal5.

   The reference structure NT20 in cross-section, to scale along the
   surface only.

The surface between the two contact rings is :term:`field oxide`, a trench
0.32 µm deep filled with oxide. Metal1 lies 0.86 µm above the silicon,
Metal2 2.01 µm and Metal5 5.76 µm [HV-GF180-IA-343]_. The well's lead
leaves on Metal5, the highest layer, so that the lead itself acts on the
termination zone as little as a conductor can.

In plan view the well is a square with each corner cut once at 45°
(:numref:`fig-hvt-site`). The "corner radius" of a structure sets the
length of that cut: 0.586 times the radius, which makes the outline touch
the arc of that radius at its middle. The outline is therefore not a
smooth arc. A radius of 0 leaves four vertices of 90°, and any other
radius leaves eight vertices of 135° whose spacing grows with the radius.
The die tests the vertex angle and the cut length, not a smooth radius.

A rounder well cannot be drawn. The foundry's rule check accepts only
edges at multiples of 45° on the well, active and implant layers. The
check is in the file ``klayout/drc/rule_decks/geom.rb`` of the rule decks
[HV-GF180-PV]_. No smoother corner can serve as a reference in this
process, and a high-voltage island in a product would have the same 135°
vertices. The die therefore measures the corner that a product would
have.

Every outline further out is offset from the well's, so a ring or plate
keeps a constant distance from the well edge round the corner. Where a
Metal2 lead leaves a structure to the north, the P+ ring keeps its doping
but has no Metal1 and no contacts for 8 µm under the lead. Only 0.6 µm of
oxide separates Metal1 from Metal2, and the lead can be at the well's
voltage. :numref:`tab-hvt-common` lists the dimensions that the structures
share.

.. figure:: hvt-site.svg
   :name: fig-hvt-site
   :alt: Plan view, to scale, of one site 300 µm wide and 150 µm high and
         the site north of it. In the lower site a structure with one
         floating ring sits at the west, inside a dotted square where
         dummy fill is blocked. A Metal1 tab joins its P+ ring to a
         substrate bus that runs up the west edge of the sites. A Metal5
         lead runs east from the well to a pad 100 µm square with a 90 µm
         opening. A Metal2 lead runs north from the ring into the upper
         site and east to a second pad of the same size.

   One site of the die, with the second pad that a two-pad structure has
   in the site above it.

.. list-table:: Dimensions shared by the standard structures
   :name: tab-hvt-common
   :header-rows: 1
   :widths: 50 20 30

   * - Dimension
     - Value (µm)
     - Exceptions
   * - Side of the well
     - 30
     - Size series: 20 and 70; large wells: 76, 100 and 200
   * - Corner radius of the well
     - 8
     - Corner series: 0, 2, 4 and 15; large wells: 20
   * - N+ contact ring: distance inside the well edge, and width
     - 2 and 2
     - None
   * - Distance from the well edge to the P+ ring
     - 20
     - Each table below; large wells: 6, but 11 on CVNA2 and 20 on the
       other wells under NAT
   * - Width of the P+ ring
     - 2
     - None
   * - Fill block beyond the P+ ring
     - 3
     - The large wells without NAT have none; those under NAT block their
       termination zone only
   * - Width of the Metal5 lead
     - 6
     - NT20L, NM1_6L, NR1_2L and NA0p6L: 30 where it crosses the
       termination zone
   * - Pad, and its opening in the passivation
     - 100 and 90
     - None
   * - Site pitch, east and north
     - 300 and 150
     - Large wells stand side by side in two bands, 300 µm apart

Naming scheme
-------------

A structure's name states what it varies (:numref:`tab-hvt-names`). The
first letter is N for an N-well or D for a deep N-well. Letters for the
feature follow, then its size in micrometres, with "p" for the decimal
point. NW1p5 is an N-well with a drawn P-well that starts 1.5 µm from its
edge. A dimension the name does not mention has the value in
:numref:`tab-hvt-common`. The Metal5 letters on the die are capitals
only, so every lower-case letter of a name appears there as a capital:
NA0P6 for NA0p6, NR3_2B for NR3_2b, CVNAB for CVNAb and NT20VW for
NT20Vw. No two names differ in case alone, so a name read from the die
identifies one structure, and the analysis script takes either form
(:ref:`hv-test-method`).

.. list-table:: Letters in a structure name
   :name: tab-hvt-names
   :header-rows: 1
   :widths: 16 54 30

   * - Letters
     - Meaning of the number that follows
     - Example
   * - T
     - Distance from the well edge to the P+ ring
     - NT5, DT2p6
   * - C
     - Corner radius of the well
     - NC0, NC15
   * - W
     - Distance at which a drawn P-well starts
     - NW1p5
   * - A
     - Distance at which the NAT layer starts. "o1" means NAT overlaps
       the edge of a deep N-well by 1 µm. With no number, NAT starts at
       0.6 µm and the letters that follow name the rest
     - NA0p6, DAo1, NAM1_6, NAR1_2
   * - P, M1, M2
     - Length of a polysilicon, Metal1 or Metal2 field plate beyond the
       well edge
     - NP2, NM1_6, NM2_12
   * - PM12
     - None: a stepped plate of polysilicon, Metal1 and Metal2
     - NPM12
   * - R
     - Number of floating rings, then the first gap after an underscore;
       W and a number sets the ring width
     - NR3_1p5, NR3W3
   * - G
     - None: the plate that follows has its own pad
     - NGM1
   * - S
     - None, or the first gap: ring 1 has its own pad
     - NR1S2, NR4S
   * - H
     - Half the side of the well
     - NH10, NH35
   * - CV
     - None: a large well for capacitance. N, D or NA for an N-well, a
       deep N-well or an N-well under NAT; 2 and 3 mark the second and
       third size, from the largest down
     - CVN, CVD2, CVNA3, CVNV
   * - b, c, d, L, V
     - None, at the end of a name: a second, third and fourth copy, a
       Metal5 lead 30 µm wide, and a structure in the 6 V area. Vw and Vt
       have only the well and its edge, or only the termination, in that
       area
     - NT20b, NW0c, NT20d, NM1_6L, NT20V, NT20Vw

Plain N-well surroundings
-------------------------

Group 1 varies what lies around an N-well that has nothing drawn in its
termination zone (:numref:`fig-hvt-surround`,
:numref:`tab-hvt-surround`). The T series puts the P+ ring at 1 µm, 2 µm,
3 µm, 5 µm, 10 µm and 20 µm. If the substrate alone surrounds the well,
the breakdown voltage rises with that distance until the :term:`depletion
region` no longer reaches the ring. If P-well surrounds the well, the
distance changes nothing. NT1, with the ring 1 µm away, tests another
explanation of the published 14 V: a P+ region close to the well.

NT20 has three copies elsewhere on the die, NT20b, NT20c and NT20d, and
NT1 and NT5 one each. The die is 5 mm tall, and the far copies on it
stand 1.7 mm to 3.3 mm from their originals. A gradient of the process
along the die moves every such copy the same way against its original,
and by more for the pairs further apart; random spread scatters them both
ways. NT20L has a Metal5 lead 30 µm wide in place of 6 µm where it crosses
the termination zone, which shows what the lead itself does to the
junction below it.

.. figure:: hvt-surround.svg
   :name: fig-hvt-surround
   :alt: A cross-section of structure NT5: an N-well, a bare termination
         zone and a P+ ring 5 µm from the well edge, with the distance T
         marked as 1, 2, 3, 5, 10 or 20 µm.

   The dimension that group 1 varies: the distance to the P+ ring.

.. csv-table:: Group 1, plain N-wells
   :name: tab-hvt-surround
   :file: hvt-tab-surround.csv
   :header-rows: 1

Corners and well size
---------------------

Group 2 changes the outline of the plain well (:numref:`fig-hvt-corners`,
:numref:`tab-hvt-corners`). The C series cuts the corners for a nominal
radius of 0 µm, 2 µm, 4 µm and 15 µm, beside the 8 µm of NT20, which shows
how much of the breakdown is set at the vertices (:ref:`hv-junctions`).
The simulated corner sections at radii from 0.5 µm to 8 µm
(:numref:`tab-hvt-mc-radius`) give the trend the series is read against.
NC0b and NC0c are copies of the square-cornered NC0, and NC15b of NC15.

NH10 and NH35 have sides of 20 µm and 70 µm in place of 30 µm, with the
same corners. Their eight vertices stay while their straight edges change
length. A breakdown voltage that does not move with size is therefore set
by the straight edge, or by the vertices equally in all three, and the
leakage below breakdown should scale with perimeter and area. The
simulation has one section for every size, so the two share the
prediction of NT20.

.. figure:: hvt-corners.svg
   :name: fig-hvt-corners
   :alt: Plan views to one scale. Top row, five wells 30 µm across inside
         identical P+ rings: NC0 with square corners, then NC2, NC4, NT20
         and NC15 with corner cuts for radii of 2, 4, 8 and 15 µm. Bottom
         row, NH10, NT20 and NH35, wells 20, 30 and 70 µm across with the
         same 8 µm corners.

   The corner series and the size series of group 2.

.. csv-table:: Group 2, corners and well size
   :name: tab-hvt-corners
   :file: hvt-tab-corners.csv
   :header-rows: 1

Drawn P-well distance
---------------------

Group 3 draws a P-well that starts a set distance from the well edge and
covers the rest of the termination zone, out to 1 µm beyond the P+ ring
(:numref:`fig-hvt-pwell`, :numref:`tab-hvt-pwell`). At 0 µm the two wells
touch, which is the junction suspected of setting the published 14 V. The
series then steps the P-well out through 1.5 µm, 2 µm, 3 µm and 6 µm to
10 µm. The distance at which the breakdown stops rising is the clearance
a high-voltage well needs from P-well, if the foundry adds no P-well of
its own in the gap. NW0 has two copies, NW0b and NW0c, because under
assumption A the three together are the reference that every N-well is
divided by (:ref:`hv-test-method`). NW1p5, NW3 and NW6 have one copy each.

.. figure:: hvt-pwell.svg
   :name: fig-hvt-pwell
   :alt: Two cross-sections. In NW0 a drawn P-well touches the N-well edge
         and runs under the trench oxide past the P+ ring. In NW3 the
         drawn P-well starts 3 µm from the well edge, leaving 3 µm of
         substrate at the surface beside the well.

   A drawn P-well touching the well, and starting 3 µm from it.

.. csv-table:: Group 3, N-wells with a drawn P-well
   :name: tab-hvt-pwell
   :file: hvt-tab-pwell.csv
   :header-rows: 1

NAT layer distance
------------------

The NAT layer marks the area of a :term:`native transistor`, whose channel
is the bare substrate. The design manual says the P-well implant is
blocked there after the P-well mask is generated [HV-GF180-DRM]_ (Section
4.4). Group 4 covers the termination zone with NAT from a set distance
outwards, to 0.5 µm short of the P+ ring (:numref:`fig-hvt-nat`,
:numref:`tab-hvt-nat`). Rule NAT.3 keeps NAT 0.5 µm from an N-well
[HV-GF180-DRM]_ (Section 10.5), so the nearest start is 0.6 µm. A strip of
silicon that NAT does not cover therefore always remains beside the well.

Whether the foundry generates P-well in so narrow a strip is not known.
NA1, NA2 and NA4 widen the strip to 1 µm, 2 µm and 4 µm, so that the
width at which a generated P-well appears in it can be found. The group
repeats the ring-distance and corner variations of groups 1 and 2 under
NAT, has the wide-lead control NA0p6L, and has two copies of NA0p6, NA0p6b
and NA0p6c.

.. figure:: hvt-nat.svg
   :name: fig-hvt-nat
   :alt: Two cross-sections. In NA0p6 a dashed outline marks the NAT layer
         from 0.6 µm beyond the well edge to just short of the P+ ring.
         In NA4 the NAT layer starts 4 µm from the well edge, leaving a
         wider strip of uncovered silicon beside the well.

   The NAT layer from 0.6 µm and from 4 µm.

.. csv-table:: Group 4, N-wells with the NAT layer
   :name: tab-hvt-nat
   :file: hvt-tab-nat.csv
   :header-rows: 1

Deep N-well
-----------

Group 5 replaces the N-well with a :term:`deep N-well`
(:numref:`fig-hvt-dnw`, :numref:`tab-hvt-dnw`). A band of N-well lies
under its N+ contact ring, 0.3 µm wider than the ring on each side. The
deep N-well alone is lightly doped at the surface, and the N-well makes
the contact a known one.

The only published breakdown for this junction is the fitted value of
30.48 V in its diode model [HV-GF180-MODELS]_. The simulation reproduces
that value only with a heavily doped P layer under the deep N-well, and
the junction then breaks down at the bottom of the well, where no edge
termination acts (:ref:`hv-test-predictions`). The group is therefore a
reference. Every member is expected to break down near 30 V, whatever is
drawn round it. A member that holds far more would show that the picture
of a deep layer is wrong. The profile was fitted to the published value
with the same ionisation integral, so the prediction for DT20 is a fit:
the group tests only that nothing drawn at the edge changes the result.

The group repeats the ring-distance and corner variations of groups 1
and 2 and the plates of group 7 on a deep N-well. Rule DF.18 keeps P+ in
the substrate 2.5 µm from a deep N-well, and rule LPW.11 keeps a drawn
P-well 1.5 µm from it [HV-GF180-DRM]_ (Sections 7.5 and 7.3). The nearest
P+ ring is therefore at 2.6 µm, then 5 µm, 10 µm and 20 µm, and DW1p5
draws the P-well that a generated one would be under assumption A. DT20
has two copies, DT20b and DT20c, at opposite ends of the die.

Four structures cover the edge of the deep N-well with NAT, which the
rule check allows on a deep N-well and not on an N-well
(:numref:`tab-hvt-rules`). NAT starts 1 µm inside the edge, so no strip of
uncovered silicon remains beside the junction. They repeat the plain
edge, its copy, the square corner and the Metal1 plate.

.. figure:: hvt-dnw.svg
   :name: fig-hvt-dnw
   :alt: Two cross-sections of a deep N-well, drawn deeper than an N-well,
         with an N+ contact ring. In DT20 the P+ ring is 20 µm from the
         edge, and the distance T is 2.6, 5, 10 or 20 µm in the group. In
         DAo1 a dashed outline marks the NAT layer from 1 µm inside the
         edge of the deep N-well to just short of the P+ ring. A band of
         N-well lies under the N+ ring in both.

   A deep N-well with a bare termination zone, and with the NAT layer over
   its edge.

.. csv-table:: Group 5, deep N-wells
   :name: tab-hvt-dnw
   :file: hvt-tab-dnw.csv
   :header-rows: 1

6 V area
--------

Group 6 lies under the layer that marks the area of the 6 V transistors
(:numref:`fig-hvt-dualgate`, :numref:`tab-hvt-dualgate`). The two N-well diode models of the PDK have
the same capacitance and different breakdown voltages, 11 V in the 3.3 V
model and 14 V in the 6 V model [HV-GF180-MODELS]_. Equal capacitance
suggests the same well, so a difference would lie in what surrounds it.

NT20V and its copy NT20Vb are the plain well with the layer over the
whole structure. NT20Vw has it over the well and its edge only, to 0.5 µm
beyond the edge, and NT20Vt over the termination only, outside that line.
With NT20, which has none, the four locate where the 6 V area changes the
junction. NW0V, the well against a drawn P-well, and NA0p6V, the well
under NAT, are each compared with their twin in the 3.3 V area. The large
well CVNV checks the equal capacitance (group 13).

.. figure:: hvt-dualgate.svg
   :name: fig-hvt-dualgate
   :alt: Three cross-sections of the plain well, an N-well with its N+
         ring and a P+ ring 20 µm out. A dashed band marks the layer of the
         6 V area: over the whole structure in NT20V, over the well and
         0.5 µm beyond its edge in NT20Vw, and over the rest, from 0.5 µm
         beyond the edge outwards, in NT20Vt.

   The 6 V area over the whole structure, over the well only, and over
   the termination only.

.. csv-table:: Group 6, structures in the 6 V area
   :name: tab-hvt-dualgate
   :file: hvt-tab-dualgate.csv
   :header-rows: 1

Field plates
------------

Group 7 adds a :term:`field plate` joined to the well, on an N-well
(:numref:`fig-hvt-plates`, :numref:`tab-hvt-plates`). Polysilicon lies on
the trench oxide, 0.32 µm from the silicon, and acts strongly over a short
length. Metal1 and Metal2 lie further up and act more weakly over a longer
one. The stepped plates combine the layers, each reaching further than the
one below it (:ref:`hv-grading`). Every plate length is the distance the
plate extends beyond the well edge. The plates on a deep N-well are in
group 5, and the plates over NAT in group 8.

The Metal1 plate of 6 µm has two copies, NM1_6b and NM1_6c, because the
plated well against the plain well is the first breakdown ratio of the
deep-layer question (:numref:`tab-hvt-deep`), and the spread on the die
matters there. NM1_6L has the lead 30 µm wide.
NM1_6C0 and its copy put the plate on a well with square corners, to see
whether a plate rescues a 90° vertex.

.. figure:: hvt-plates.svg
   :name: fig-hvt-plates
   :alt: Three cross-sections of an N-well with a field plate joined to
         the well. NP2 has a polysilicon plate on the trench oxide that
         extends 2 µm beyond the well edge. NM1_6 has a Metal1 plate that
         extends 6 µm. NPM12 has three plates in steps: polysilicon to
         2 µm, Metal1 to 5 µm and Metal2 to 9 µm.

   Field plates of polysilicon, of Metal1, and stepped over three layers.

.. csv-table:: Group 7, N-wells with field plates joined to the well
   :name: tab-hvt-plates
   :file: hvt-tab-plates.csv
   :header-rows: 1

Plates under NAT
----------------

Group 8 puts metal plates over NAT from 0.6 µm (:numref:`fig-hvt-natplates`,
:numref:`tab-hvt-natplates`). If NAT is what clears an N-well edge, every
plate of group 7 is still limited by P-well, and these are the
terminations that matter. Rules NAT.9 and NAT.12 forbid polysilicon under
NAT [HV-GF180-DRM]_ (Section 10.5), so no member has a polysilicon plate,
and the stepped plate NAM12 has Metal1 to 5 µm and Metal2 to 9 µm only.
NAM1_6 has a copy, NAM1_6b, because under assumption An the two decide
the deep-layer question. NAM12 against NM12 shows what NAT changes under
the same stepped plate, and NAM1_15, like NM1_15, has its P+ ring 30 µm
out.

.. figure:: hvt-natplates.svg
   :name: fig-hvt-natplates
   :alt: Two cross-sections with a dashed NAT outline from 0.6 µm beyond
         the well edge. NAM1_6 has a Metal1 plate joined to the well that
         extends 6 µm. NAM12 has a Metal1 plate to 5 µm and a Metal2
         plate above it to 9 µm.

   Metal plates over the NAT layer.

.. csv-table:: Group 8, N-wells with plates over NAT
   :name: tab-hvt-natplates
   :file: hvt-tab-natplates.csv
   :header-rows: 1

Floating rings
--------------

Group 9 places :term:`floating field rings <floating field ring>` of
N-well between the well and the P+ ring (:numref:`fig-hvt-rings`,
:numref:`tab-hvt-rings`). One series has a single ring at gaps of 1.4 µm,
2 µm and 3 µm, which finds the gap at which the ring starts to take
voltage.
Others have two, three and five rings with gaps that widen outwards,
rings 1 µm and 3 µm wide, and three rings under a Metal1 plate. The P+
ring is at least 15 µm beyond the last ring, so that the rings and not
the P+ ring limit the structure.

.. figure:: hvt-rings.svg
   :name: fig-hvt-rings
   :alt: Two cross-sections. NR1_2 has one floating N-well ring 2 µm wide,
         2 µm from the well edge. NR3_2 has three rings, numbered 1 to 3
         outwards, separated by gaps of 2, 2.5 and 3 µm, between the well
         and the P+ ring.

   One floating ring, and three rings with gaps that widen outwards.

.. csv-table:: Group 9, N-wells with floating rings
   :name: tab-hvt-rings
   :file: hvt-tab-rings.csv
   :header-rows: 1

Floating rings under NAT
------------------------

Group 10 repeats the rings with NAT over the gaps and beyond the last ring
(:numref:`fig-hvt-natrings`, :numref:`tab-hvt-natrings`). A ring is
N-well, so NAT is cut into strips that keep 0.6 µm from the well and from
each side of every ring. If NAT is what clears an N-well edge, every ring
of group 9 is still limited by P-well, and these measure rings where it
matters: one ring at 2 µm and 3 µm, two, three and five rings, and three
rings with a Metal1 plate.

.. figure:: hvt-natrings.svg
   :name: fig-hvt-natrings
   :alt: Two cross-sections. In NAR1_2 one floating ring stands 2 µm from
         the well, and dashed outlines mark the NAT layer in strips: from
         0.6 µm beyond the well edge to 0.6 µm short of the ring, and from
         0.6 µm beyond the ring to just short of the P+ ring. NAR3_2 has
         three rings with NAT in a strip between each pair.

   Floating rings with the NAT layer in strips between them.

.. csv-table:: Group 10, N-wells with floating rings under NAT
   :name: tab-hvt-natrings
   :file: hvt-tab-natrings.csv
   :header-rows: 1

Contacted rings
---------------

Group 11 brings ring 1 out to a second pad through an N+ contact, so that
its potential can be measured directly (:numref:`fig-hvt-contact`,
:numref:`tab-hvt-contact`). Held at 0 V through its pad, a contacted ring
is a neighbouring well, and the gap is the spacing that a well at the
working voltage needs from a well at another voltage. The plain series
has a single ring at 2 µm, 3 µm, 4 µm, 5 µm, 6.5 µm and 8 µm, and NR4S
has four rings. The series under NAT repeats the six gaps. NR1S5 has one
copy, NR1S5b, 2.5 mm to its north.

.. figure:: hvt-contact.svg
   :name: fig-hvt-contact
   :alt: Two cross-sections. NR1S5 has one N-well ring 5 µm from the well,
         with a Metal2 lead rising from its contact to the second pad.
         NAR1S5 is the same with dashed outlines of the NAT layer in
         strips either side of the ring.

   A contacted ring, plain and under NAT.

.. csv-table:: Group 11, contacted rings
   :name: tab-hvt-contact
   :file: hvt-tab-contact.csv
   :header-rows: 1

Gated diodes
------------

Group 12 has a plate that is not joined to the well. The plate starts
0.5 µm inside the well edge, extends over the termination zone, and has
its own pad (:numref:`fig-hvt-gated`, :numref:`tab-hvt-gated`). Such a
structure is a :term:`gated diode`: the plate's voltage sets the state of
the silicon surface beside the junction while the well is measured. The
plate's metal is 1.2 µm from the metal of the well's via stack in the same
layer, which limits the voltage between plate and well
(:ref:`hv-test-method`). The plates are of polysilicon, Metal1 and Metal2
on an N-well, of Metal1 and Metal2 over NAT, and of Metal1 on a deep
N-well. NGM1 and NAGM1 have one copy each.

.. figure:: hvt-gated.svg
   :name: fig-hvt-gated
   :alt: Cross-section of structure NGM1. A Metal1 plate starts above the
         N-well, 0.5 µm inside its edge, and extends 6 µm beyond the edge
         over the termination zone. A Metal2 lead joins the plate to its
         own pad. The well's N+ ring has a separate Metal5 lead to the
         well pad, and the P+ ring is at 0 V.

   The gated diode NGM1, whose Metal1 plate has its own pad.

.. csv-table:: Group 12, gated diodes
   :name: tab-hvt-gated
   :file: hvt-tab-gated.csv
   :header-rows: 1

Large wells and open references
-------------------------------

Group 13 has eleven wells large enough for their capacitance to be
measured (:numref:`fig-hvt-large`, :numref:`tab-hvt-large`). A plain
N-well comes at sides of 200 µm, 100 µm and 76 µm: CVN with its copy CVNb,
CVN2 and CVN3. Three sizes separate the capacitance of the flat bottom
from that of the edge, with a residual that checks the separation
(:ref:`hv-test-method`). Their P+ ring is 6 µm from the well edge, to keep
the resistance of the substrate path low, and none has a fill block, so
the sizes differ in size alone. CVD and CVD2 are deep N-wells of 200 µm
and 100 µm, which separate the two parts for the deep N-well as well.

CVNA2, CVNA with its copy CVNAb, and CVNA3 are N-wells of 200 µm, 100 µm
and 76 µm with NAT round them from 0.6 µm. If NAT clears the P-well from
their edges, they break down later than the plain wells, and their
capacitance can be followed to a higher voltage and so to a greater
depth. That depth is where a deep P layer under the N-well would show.
Their fill is blocked over the termination zone only. Their P+ ring is
20 µm out, except on CVNA2, where 11 µm is the most that keeps the fill
block over its termination under the 15000 µm² that rule DE.3 allows; the
fit under NAT therefore mixes two edges. CVNb and CVNAb stand in the
second band, under 1 mm from their originals, so they measure
repeatability and not a gradient. CVNV is an N-well of
100 µm in the 6 V area. The PDK models give it the capacitance of CVN2,
which it is compared with.

Group 14 is OPEN and its copy OPENb: a Metal5 lead and a pad on a
standard site, with no junction (:numref:`tab-hvt-open`). They give the
capacitance and the leakage of a pad, its lead and the probe, which every
other reading includes.

.. figure:: hvt-large.svg
   :name: fig-hvt-large
   :alt: Plan views to one scale, in two bands. The northern band holds
         CVD2, a deep N-well 100 µm across; CVN3 and CVNA3, wells 76 µm
         across without and with NAT; CVNb, 200 µm across; CVNV, 100 µm
         across in the 6 V area; and CVNAb, 100 µm across with NAT. The
         southern band holds CVN and CVD, 200 µm across; CVN2, 100 µm;
         CVNA, 100 µm with NAT; and CVNA2, 200 µm with NAT. Beside them, a
         short Metal5 lead and a pad with no well: OPEN and OPENb.

   The large wells in their two bands, and the open references.

.. csv-table:: Group 13, large wells
   :name: tab-hvt-large
   :file: hvt-tab-large.csv
   :header-rows: 1

.. csv-table:: Group 14, the open references
   :name: tab-hvt-open
   :file: hvt-tab-open.csv
   :header-rows: 1

Die floor plan
--------------

The die is the half slot 0p5x1 of wafer.space, 1936 µm by 5122 µm
[HV-WS-PRECHECK]_. The standard structures stand on a grid of six columns
and 28 rows, 168 sites, and each has its pad to its east
(:numref:`fig-hvt-floorplan` and :numref:`fig-hvt-floorplan-north`). The
name of the structure is written above the pad in Metal5 letters 17.5 µm
high. The letters are small, so a map of the die drawn from the pad
positions helps to find a structure under the microscope.

The 22 two-pad structures stand in rows 0, 2, 14 and 16, counted from the
south, and each has its second pad in the site to its north, so that the
146 structures fill the 168 sites. Rows 0 to 13 are the southern half
(:numref:`fig-hvt-floorplan`), and rows 14 to 27 the northern half
(:numref:`fig-hvt-floorplan-north`). The northern half holds the far
copies except DT20b, most of the variants between the steps of each
series, and the 6 V area except NT20V. The large wells form two bands
along the north edge, each well with a Metal1 strap from its P+ ring down
to a bus along the bottom of its band.

Every P+ ring joins a Metal1 bus that runs up the west side of its column.
The six column buses join along the south edge, where six substrate pads
connect to them. Five of the six stand 100 µm east of a column bus, under
columns 2 to 6. The identification cells take the place under column 1
(`Identification cells`_), so the sixth pad, SUB2, stands between SUB1
and SUB3, with its label north of the bus. The bus under each band of
large wells has one more
substrate pad at its east end, and the two band buses join the column
buses along the west edge (:numref:`tab-hvt-pads`). All eight substrate
pads are one net, and each is labelled SUB on the die; the numbers are
those of the table. Positions are in micrometres from the south-west
corner of the die, and the pad positions of each structure are in the
table of its group.

.. figure:: hvt-floorplan.svg
   :name: fig-hvt-floorplan
   :alt: Southern half of the floor plan, north up, with axes in
         micrometres. Six substrate pads, SUB1 to SUB6, lie along the
         south edge at y of 126 µm, the first at x of 460 µm. West of
         them, in the south-west corner, three grey boxes are the
         identification cells: the QR code, the project text east of it
         and the shuttle text north of it. Above them fourteen rows of sites at a
         pitch of 150 µm fill six columns at a pitch of 300 µm, up to y of
         2245 µm. Each site shows a structure with its named pad to the
         east, coloured by group. The lowest row holds the six contacted
         rings of the plain series, and the third row the three gated
         diodes of the first set and two contacted rings under NAT. Their
         second pads, drawn dashed, are in the row above each.

   Floor plan of the southern half of the test die, drawn from the
   positions the layout generator reports.

.. figure:: hvt-floorplan-north.svg
   :name: fig-hvt-floorplan-north
   :alt: Northern half of the floor plan at the same scale. Rows 14 to 27
         of sites, from y of 2395 µm to 4345 µm: row 14 holds three
         contacted rings under NAT and three gated diodes, and row 16 two
         contacted rings at 6.5 µm and the copies of three two-pad
         structures, each with a dashed second pad above it. Above the sites, two bands of large wells: CVN, CVD,
         CVN2, CVNA and CVNA2 at y of 4570 µm, and CVD2, CVN3, CVNA3, CVNb,
         CVNV and CVNAb at y of 4870 µm, with substrate pads SUB7 and SUB8
         at the east end of each band.

   Floor plan of the northern half of the test die.

Seen from above, the die shows its Metal5 pads and names brightest, with
the Metal1 buses and the wells dimmer beneath them
(:numref:`fig-hvt-die-view`). The view is drawn from the layout itself,
before the seal ring and the dummy metal fill are added, and its colours
are chosen for legibility. A second pad carries its structure's name with
the suffix .R for a ring or .G for a gated plate
(:numref:`fig-hvt-die-view-detail`). The large wells stand in their two
bands at the north (:numref:`fig-hvt-die-view-north`).

.. figure:: hvt-die-view.png
   :name: fig-hvt-die-view
   :width: 100%
   :alt: View of the whole die from above, north up. Pale square pads
         stand in six columns and 28 rows, each with its structure's name
         above it and a thin lead running west to a small octagonal
         structure. Grey bus lines frame each column and join six pads
         marked SUB along the south edge. A QR code and two lines of
         text fill the south-west corner. Two bands of large wells with
         their pads lie along the north edge, eleven wells in all, with a
         SUB pad at the east end of each band. Two sites, OPEN and OPENb,
         have a pad and a lead but no structure.

   The die as drawn in the layout, seen from above
   (``silicon/hvtest/probe_view.py``).

.. figure:: hvt-die-view-detail.png
   :name: fig-hvt-die-view-detail
   :width: 100%
   :alt: Close view of the south-west corner of the die. Two octagonal
         structures, NR1S2 and NR1S3, each have a lead east to the pad
         bearing that name. A thin grey line runs from the ring of each
         structure north and then east to a second pad, named NR1S2.R
         and NR1S3.R. Below the bus along the south edge are two pads
         marked SUB, one with its label to its east and one with its
         label above it. In the corner a QR code stands with the text
         0000 to its east and the same text, turned to read downwards,
         to its north. The bus of the first column starts above that
         text and steps east round it down to the south bus.

   The south-west corner of the die: two contacted rings, their second
   pads, two substrate pads and the placeholders of the identification
   cells.

.. figure:: hvt-die-view-north.png
   :name: fig-hvt-die-view-north
   :width: 100%
   :alt: Close view of the north-west corner of the die. In the upper
         band, CVD2, the small CVN3 and CVNA3 each have a lead east to its
         pad and a grey strap south to the band's bus. In the lower band,
         CVN and CVD, each 200 µm across, do the same. The bus of the lower
         band runs along the top of the columns of standard sites, whose
         first pads show at the bottom edge.

   The north-west corner of the die: the two bands of large wells.

.. csv-table:: Substrate pads and second pads
   :name: tab-hvt-pads
   :file: hvt-tab-pads.csv
   :header-rows: 1

.. _hvt-id-cells:

Identification cells
--------------------

Three cells of the wafer.space library in the south-west corner of the
die carry the eight-character ID of the project
(:numref:`fig-hvt-id-cells`). :cell:`gf180mcu_ws_ip__qrcode_id` is a QR code
of the ID. :cell:`gf180mcu_ws_ip__shuttle_id` and
:cell:`gf180mcu_ws_ip__project_id` are its first and last four characters as
text, which name the run and the project. The precheck of wafer.space
clears each cell and writes the ID into it on Metal1 to Metal5
(:ref:`hv-test-submission`). The layout that the generator writes
therefore holds placeholders, copied from the project template
[HV-WS-TEMPLATE]_ into ``silicon/hvtest/ip``; they read 0000.

The committed file ``hvtest.oas`` is the output of the precheck, so its
cells hold the ID that ``flow.py`` passes, G803HVT1. Its QR code decodes
to that ID, the project text reads HVT1, and the shuttle text reads G803
from north to south. The check on the platform writes the cells again,
with the ID of the project.

The ID is the same on every die of the project. It tells which project
and run a die belongs to, and not where on the wafer the die was.

.. figure:: hvt-id-cells.svg
   :name: fig-hvt-id-cells
   :alt: Plan of the south-west 700 µm by 520 µm of the die. The QR code
         cell is a square from 26 µm to 168.8 µm in x and y, against the
         seal ring. The project text cell lies east of it and the shuttle
         text cell north of it, each 195.5 µm long and 59.5 µm wide. A
         dashed outline 5 µm round each cell marks the space kept clear.
         The south bus starts east of the shuttle cell. A narrow strap
         runs north from its end along the east side of the cell, meets
         the west tab of NR1S2 and steps west above the cell to the bus
         of column 1. The fill block of NR1S2 is shaded from 20 µm east
         of the shuttle cell. SUB1 and SUB2 hang below the south bus at x
         of 460 µm and 620 µm.

   The identification cells, the substrate bus round them and the first
   site, drawn from the positions the layout generator reports.

Each cell stands where the project template places it
(:numref:`tab-hvt-id-cells`). That is also where the precheck requires
it for a chip-on-board project, so a check of the positions passes for
these three cells. ``check_id.py`` applies the chip-on-board tests to the
three cells of a layout (:ref:`hv-test-reproduction`).

.. list-table:: Identification cells of the layout
   :name: tab-hvt-id-cells
   :header-rows: 1
   :widths: 22 30 26 22

   * - Cell
     - Placement
     - Corners x, y (µm)
     - Fill it blocks
   * - ``qrcode_id``
     - As drawn
     - 26, 26 and 168.8, 168.8
     - Polysilicon and metal (PMNDMY)
   * - ``shuttle_id``
     - A quarter turn clockwise, so that the text reads from north to
       south
     - 26, 175.6 and 85.5, 371.1
     - Active silicon (NDMY), polysilicon and metal (PMNDMY)
   * - ``project_id``
     - As drawn
     - 175.6, 26 and 371.1, 85.5
     - Active silicon (NDMY), polysilicon and metal (PMNDMY)

The shapes that the precheck writes may reach the edge of a cell's box,
so the generator draws no other shape within 5 µm of a box, on any layer.
The south bus starts at x of 90.5 µm, and the bus of column 1 at y of
376.1 µm, north of the shuttle cell. A Metal1 strap 3.5 µm wide runs up
the east side of that cell from the south bus to the bus of column 1.
The substrate tab of NR1S2 ends on the strap. ``check_nets.py`` stops
the build if a cell is missing or misplaced, or if any other shape is
closer than 5 µm to one.

The fill script runs after that check and follows the fill blocks of the
cells (:numref:`tab-hvt-id-cells`). The QR code blocks polysilicon and
metal fill only, so the committed file has dummy squares of active
silicon inside its box. Such squares also lie 4.1 µm from the boxes of
the two text cells. Dummy polysilicon and metal stay 6 µm or more from
every box, and the nearest drawn shape is the strap, 5.0 µm from the
shuttle cell.

The shuttle cell also decides the shape of one fill block. Rule DE.4
keeps two NDMY shapes 20 µm apart unless they merge, and rule DE.3
limits a merged shape (:numref:`tab-hvt-rules`). The NDMY box of the
shuttle cell is 11632 µm², and the fill block of NR1S2, 6.5 µm east of
it, is 6400 µm². Merged they would be more than 18000 µm², above the
15000 µm² of rule DE.3. The NDMY of NR1S2 therefore starts 20 µm from
the shuttle cell and leaves out the west 13.5 µm of the block. No drawn
layer of the structure changes, and its PMNDMY block is whole.

The strip without NDMY holds the west side of the P+ ring and the outer
8.5 µm of the termination zone inside it. A dummy square of active
silicon is 5 µm across, and the fill script keeps it 3.5 µm from drawn
active silicon and from an NDMY shape. A square inside the ring would
need 5 + 3.5 + 3.5 = 12 µm between the P+ ring and the NDMY edge, and
has 8.5 µm, so none lies there. The two west corners of the block,
outside the cut corners of the P+ ring, have room, and the filled layout
has four squares there. The two nearest are 3.80 µm and 4.23 µm from the
active silicon of the P+ ring. The other two straddle the west edge of
the block, 10 µm or more from the ring.

A dummy square is active silicon with neither a P+ nor an N+ implant and
no contact, connected to nothing. The four lie beyond the grounded ring
that ends the structure, 21.9 µm or more from ring 1, the nearest
N-well. At every other structure with a fill block the nearest square is
6.6 µm or more from the P+ ring. The seven large wells without a fill
block have squares 3.5 µm to 4.6 µm from their P+ rings
(`Large wells and open references`_). NR1_2 is the same structure
without the ring pad and has a whole block, so the pair shows any effect.
``check_fill.py`` tests a filled layout for dummy shapes inside every
fill block. In this strip it accepts squares of active silicon only
outside the P+ ring and 3.5 µm or more from drawn active silicon, and
reports them (:ref:`hv-test-reproduction`).

The library has a fourth cell, :cell:`gf180mcu_ws_ip__marker`: an alignment
mark 245 µm square for chip-on-board assembly, placed 36 µm in from the
north-east corner. On this die its box runs from 1655 µm to 1900 µm in x
and from 4841 µm to 5086 µm in y. The pad of the large well CVNAb covers
1630 µm to 1730 µm in x and 4820 µm to 4920 µm in y, so the two overlap.
The layout therefore holds no marker. The precheck requires the marker
only for a chip-on-board project, which this die is not
(:ref:`hv-test-submission`).

Design rules behind the layout
------------------------------

The foundry's design rules decide several dimensions, and the die breaks
one advisory rule on purpose (:numref:`tab-hvt-rules`). The rules assume
circuits at 6 V or less, so passing them says nothing about holding 57 V.

.. list-table:: Rules that shaped the structures
   :name: tab-hvt-rules
   :header-rows: 1
   :widths: 30 40 30

   * - Rule
     - Content
     - Effect on the die
   * - NW.2b [HV-GF180-DRM]_ (Section 7.4)
     - N-wells at different potentials are at least 1.4 µm apart. The
       rule check treats a floating well as a different net
       [HV-GF180-PV]_
     - No ring gap is below 1.4 µm
   * - NAT.3, NAT.10 and NAT.12 [HV-GF180-DRM]_ (Section 10.5)
     - NAT stays 0.5 µm from an N-well, and contains no N-well and no
       polysilicon on field oxide
     - NAT starts at 0.6 µm or more, and is cut into strips that keep
       0.6 µm from every ring under it. No polysilicon plates under NAT
   * - DN.3 [HV-GF180-DRM]_ (Section 7.2)
     - A P+ ring surrounds each deep N-well directly. The rule check
       rejects an N-well or NAT inside that ring that does not touch the
       deep N-well [HV-GF180-PV]_
     - No floating rings around a deep N-well. NAT round a deep N-well
       overlaps its edge
   * - DF.18 and LPW.11 [HV-GF180-DRM]_ (Sections 7.5 and 7.3)
     - P+ in the substrate stays 2.5 µm, and a drawn P-well 1.5 µm, from
       a deep N-well
     - DT2p6 has the closest P+ ring. Under assumption A a generated
       P-well starts 1.5 µm from every deep N-well
   * - DE.3 [HV-GF180-DRM]_ (Section 10.8)
     - A fill-blocking shape is at most 15000 µm²
     - Each standard structure blocks fill out to 3 µm beyond its P+
       ring. The largest block is 120 µm square. The large wells without
       NAT carry no block. Those under NAT block fill over the
       termination zone only
   * - DE.4 [HV-GF180-DRM]_ (Section 10.8)
     - Two shapes that block the fill of active silicon are 20 µm apart,
       or merged
     - The block of NR1S2 starts 20 µm from the shuttle identification
       cell (`Identification cells`_)
   * - MDN.10f [HV-GF180-DRM]_ (Section 10.12.1)
     - Polysilicon more than 6 V from the substrate is "not allowed".
       No rule check exists for it
     - Broken on purpose: the polysilicon plates exist to find what
       polysilicon on trench oxide holds
   * - Pad guidelines [HV-GF180-DRM]_ (Sections 9.2 and 9.4.5)
     - A probe pad opening is at least 50 µm, at a pitch of at least
       80 µm, 30 µm or more from the seal ring
     - Openings are 90 µm at a pitch of 150 µm or more, 50 µm from the
       seal ring

Dummy fill matters because the foundry needs a minimum density of active
silicon, polysilicon and metal everywhere, and the fill script places
floating squares to reach it. A floating square of active silicon or
polysilicon inside a termination zone would change the field there. The
layers NDMY and PMNDMY block the fill over each standard structure and
over the termination zones of the large wells under NAT. Every large well
receives fill inside the well, which adds no junction there.

The pads are bare squares of Metal5 with an opening in the passivation,
and no protection device. Every pad cell in the gf180mcu libraries has
diodes from the pad to its supply rails, which would conduct a few
hundred millivolts above the 5 V rail [HV-GF180-IO]_. wafer.space accepts
dies with any arrangement of pads, or none of the library's
[HV-WS-SITE]_. The pads are large enough for a probe needle or a wire
bond.

Open questions
--------------

* Where does the foundry's generated P-well land: against every N-well
  edge, 1.5 µm from a deep N-well, and nowhere under NAT? Groups 1 to 6
  measure this (:ref:`hv-test-method`).
* Does the foundry accept NAT over the edge of a deep N-well with no
  transistor in it? The rule check passes it.
* Does the foundry generate P-well in the strips between an N-well, or a
  ring, and the NAT layer? Groups 4 and 10 have strips of 0.6 µm to 4 µm.
* How do the vertices break down against the corner sections of the
  simulation? A 135° vertex is not modelled, so its prediction is
  optimistic, and the section that stands in for a 90° vertex is probably
  pessimistic. The die compares the two angles, and no three-dimensional
  simulation exists.
* How much does the Metal5 lead, which crosses every termination zone at
  the well's voltage, change the breakdown? NT20L, NM1_6L, NR1_2L and
  NA0p6L bound it for a plain well, a plate, a ring and a well under
  NAT.
* Does the fill inside the large wells change their capacitance by an
  amount that matters?

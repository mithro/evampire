.. _hvt-g-six-volt:

6 V area
========

These structures lie under the Dualgate layer, which marks the area of the
thick-oxide 6 V transistors. They repeat the plain well, the drawn P-well, a
plate, NAT and a ring of the 3.3 V area, where every other structure lies.

The group has 6 structures: :ref:`NT20V <hvt-s-nt20v>`, :ref:`NW0V
<hvt-s-nw0v>`, :ref:`NM1_6V <hvt-s-nm1-6v>`, :ref:`NA0p6V <hvt-s-na0p6v>`,
:ref:`NR1_2V <hvt-s-nr1-2v>`, :ref:`NT20Vb <hvt-s-nt20vb>`.

Mechanism
---------

The foundry's two N-well diode models have the same capacitance and
different breakdown voltages, 11 V in the 3.3 V area and 14 V in the 6 V
area. Equal capacitance suggests the same well, so a difference would lie in
what surrounds it: a P-well, or a surface implant, that differs between the
two areas.

Expected results
----------------

Each member is compared with its twin in the 3.3 V area. The mean of
:ref:`NT20V <hvt-s-nt20v>` and :ref:`NT20Vb <hvt-s-nt20vb>` against the
group 1 value says whether the area matters at all. :ref:`NW0V <hvt-s-nw0v>`
against :ref:`NW0 <hvt-s-nw0>` says whether it changes the N-well to P-well
junction that under A sets every N-well. The large well :ref:`CVNV
<hvt-s-cvnv>` checks the equal capacitance. :numref:`fig-hvt-g-six-volt`
shows the trend that the simulation predicts.

.. figure:: hvt-g-dualgate.svg
   :name: fig-hvt-g-six-volt
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against five structures in the 6 V
         area beside their twins in the 3.3 V area, one curve per process,
         with dashed lines at the published 14 V and at 57 V and an open
         triangle where a sweep ended without breakdown. The structures of
         the group are NT20V, NW0V, NM1_6V, NA0p6V, NR1_2V, NT20Vb. The
         plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The layer covers the termination zone as well as the well, so a difference
cannot be assigned to either. The members are simulated with the sections of
their twins.

.. _hvt-s-nt20v:

NT20V
-----

.. figure:: hvt-s-NT20V.svg
   :name: fig-hvt-s-nt20v
   :alt: Plan view and cross-section of NT20V: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; in the 6 V area. A Metal5
         lead joins the well to a pad at 1790, 2095 µm.

   NT20V in plan view and in cross-section.

.. list-table:: NT20V: drawn parameters and position
   :name: tab-hvt-s-nt20v
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 13 from the south
   * - Well pad, centre x, y
     - 1790, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether an N-well in the 6 V area breaks down differently from one
   in the 3.3 V area. :numref:`fig-hvt-s-nt20v` shows the structure and
   :numref:`tab-hvt-s-nt20v` lists what is drawn.

How it works
   The layer that selects the thick gate oxide covers the whole structure.
   The foundry's two N-well diode models have the same capacitance and
   different breakdown voltages, 11 V for the 3.3 V area and 14 V for the 6
   V area. Equal capacitance suggests the same well, so the difference would
   lie in what surrounds it.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20Vb <hvt-s-nt20vb>`: nothing: a second copy.
   * :ref:`NW0V <hvt-s-nw0v>`: no drawn P-well in place of one against the edge.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 2095 µm.
   It is compared as the mean of this structure and :ref:`NT20Vb
   <hvt-s-nt20vb>` against the group 1 value.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20v`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   difference in the direction of the models, of about the 3 V between their
   published values, confirms that the surroundings of the well differ
   between the two areas. :ref:`NW0V <hvt-s-nw0v>`, :ref:`NM1_6V
   <hvt-s-nm1-6v>`, :ref:`NA0p6V <hvt-s-na0p6v>` and :ref:`NR1_2V
   <hvt-s-nr1-2v>` then show which surroundings.

Limits
   The layer covers the termination zone as well as the well, so a
   difference cannot be assigned to one of them. A difference counts only if
   it exceeds the spread of the copies of :ref:`NT20 <hvt-s-nt20>`.

.. list-table:: NT20V: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20v
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 76.0
     - 67.0
     - 67.0 to 70.3
     - 56.9 to 87.9
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.9
     - 70.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw0v:

NW0V
----

.. figure:: hvt-s-NW0V.svg
   :name: fig-hvt-s-nw0v
   :alt: Plan view and cross-section of NW0V: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 0 µm; in
         the 6 V area. A Metal5 lead joins the well to a pad at 1190, 2995
         µm.

   NW0V in plan view and in cross-section.

.. list-table:: NW0V: drawn parameters and position
   :name: tab-hvt-s-nw0v
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Drawn P-well
     - From 0 µm outside the well edge to 1 µm beyond the P+ ring
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 19 from the south
   * - Well pad, centre x, y
     - 1190, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The N-well touching a drawn P-well, in the 6 V area: whether the junction
   that sets every N-well under assumption A changes there.
   :numref:`fig-hvt-s-nw0v` shows the structure and :numref:`tab-hvt-s-nw0v`
   lists what is drawn.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the whole structure. The two N-well diode
   models of the PDK give 11 V in the 3.3 V area and 14 V in the 6 V area
   with the same capacitance. If the difference lies in the P-well against
   the edge, it shows here, at the junction of the two wells.

Compared with
   * :ref:`NW0 <hvt-s-nw0>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20V <hvt-s-nt20v>`: a drawn P-well against the edge in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 2995 µm.

Predicted
   Not yet simulated: the results file has no entry for this structure.
   Above :ref:`NW0 <hvt-s-nw0>` by about the difference of the models: the 6
   V area has a different P-well, or a different N-well edge. Equal to
   :ref:`NW0 <hvt-s-nw0>` while :ref:`NT20V <hvt-s-nt20v>` differs from
   :ref:`NT20 <hvt-s-nt20>`: the difference lies elsewhere.

Limits
   Under assumption B it lies in the other regime from :ref:`NT20V
   <hvt-s-nt20v>`, as :ref:`NW0 <hvt-s-nw0>` does from :ref:`NT20
   <hvt-s-nt20>`.

.. _hvt-s-nm1-6v:

NM1_6V
------

.. figure:: hvt-s-NM1_6V.svg
   :name: fig-hvt-s-nm1-6v
   :alt: Plan view and cross-section of NM1_6V: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm; in
         the 6 V area. A Metal5 lead joins the well to a pad at 1490, 2995
         µm.

   NM1_6V in plan view and in cross-section.

.. list-table:: NM1_6V: drawn parameters and position
   :name: tab-hvt-s-nm1-6v
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Metal1 plate
     - From the contact ring to 6 µm outside the edge; joined to the well
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 19 from the south
   * - Well pad, centre x, y
     - 1490, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The Metal1 plate of 6 µm in the 6 V area. :numref:`fig-hvt-s-nm1-6v`
   shows the structure and :numref:`tab-hvt-s-nm1-6v` lists what is drawn.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the whole structure. Thick gate oxide is
   grown on active silicon, and the plate lies over trench oxide, so the
   plate's oxide should not change. Any change comes from the silicon under
   it.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20V <hvt-s-nt20v>`: a Metal1 plate of 6 µm in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 2995 µm.

Predicted
   Not yet simulated: the results file has no entry for this structure. Its
   ratio to :ref:`NT20V <hvt-s-nt20v>` equal to that of :ref:`NM1_6
   <hvt-s-nm1-6>` to :ref:`NT20 <hvt-s-nt20>`: a plate works the same in
   either area.

Limits
   It has no copy, so a difference counts only if it exceeds the spread of
   :ref:`NM1_6 <hvt-s-nm1-6>` and its copies.

.. _hvt-s-na0p6v:

NA0p6V
------

.. figure:: hvt-s-NA0p6V.svg
   :name: fig-hvt-s-na0p6v
   :alt: Plan view and cross-section of NA0p6V: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm; in the 6
         V area. A Metal5 lead joins the well to a pad at 1790, 2995 µm.

   NA0p6V in plan view and in cross-section.

.. list-table:: NA0p6V: drawn parameters and position
   :name: tab-hvt-s-na0p6v
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 19 from the south
   * - Well pad, centre x, y
     - 1790, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   NAT from 0.6 µm in the 6 V area. :numref:`fig-hvt-s-na0p6v` shows the
   structure and :numref:`tab-hvt-s-na0p6v` lists what is drawn.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the whole structure. NAT blocks the P-well
   implant for native transistors, which the PDK offers in both areas. If
   the P-well of the 6 V area differs, NAT may block it differently.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20V <hvt-s-nt20v>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 2995 µm.

Predicted
   Not yet simulated: the results file has no entry for this structure.
   Equal to :ref:`NA0p6 <hvt-s-na0p6>`: NAT acts the same in both areas.

Limits
   As for :ref:`NA0p6 <hvt-s-na0p6>`: a strip of 0.6 µm always remains
   beside the well.

.. _hvt-s-nr1-2v:

NR1_2V
------

.. figure:: hvt-s-NR1_2V.svg
   :name: fig-hvt-s-nr1-2v
   :alt: Plan view and cross-section of NR1_2V: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm; in the 6 V area. A Metal5 lead joins the well to a
         pad at 290, 3145 µm.

   NR1_2V in plan view and in cross-section.

.. list-table:: NR1_2V: drawn parameters and position
   :name: tab-hvt-s-nr1-2v
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 20 from the south
   * - Well pad, centre x, y
     - 290, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One floating ring at 2 µm in the 6 V area. :numref:`fig-hvt-s-nr1-2v`
   shows the structure and :numref:`tab-hvt-s-nr1-2v` lists what is drawn.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the whole structure. The ring is N-well, so
   if the 6 V area changes the N-well or the substrate beside it, the gap
   between well and ring changes too, and with it the voltage at which the
   ring is reached.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20V <hvt-s-nt20v>`: one floating ring at 2 µm in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3145 µm.

Predicted
   Not yet simulated: the results file has no entry for this structure. Its
   ratio to :ref:`NT20V <hvt-s-nt20v>` equal to that of :ref:`NR1_2
   <hvt-s-nr1-2>` to :ref:`NT20 <hvt-s-nt20>`: a ring works the same in
   either area.

Limits
   As for :ref:`NM1_6V <hvt-s-nm1-6v>`: one copy only.

.. _hvt-s-nt20vb:

NT20Vb
------

.. figure:: hvt-s-NT20Vb.svg
   :name: fig-hvt-s-nt20vb
   :alt: Plan view and cross-section of NT20Vb: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; in the 6 V area. A Metal5
         lead joins the well to a pad at 1190, 3895 µm.

   NT20Vb in plan view and in cross-section.

.. list-table:: NT20Vb: drawn parameters and position
   :name: tab-hvt-s-nt20vb
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Area
     - 6 V: the thick-oxide layer covers the structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 25 from the south
   * - Well pad, centre x, y
     - 1190, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NT20V <hvt-s-nt20v>`, the plain well in the 6 V
   area. :numref:`fig-hvt-s-nt20vb` shows the structure and
   :numref:`tab-hvt-s-nt20vb` lists what is drawn.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the whole structure. The drawing is
   identical to :ref:`NT20V <hvt-s-nt20v>`. A gradient along the die, in
   implant dose or oxide thickness, would move every far copy the same way
   against its original, and the pairs further apart the most. Random spread
   scatters the ratios both ways. The report gives the median over the dies
   of this copy over :ref:`NT20V <hvt-s-nt20v>` on the same die, which
   agrees within 15 %.

Compared with
   * :ref:`NT20V <hvt-s-nt20v>`: nothing but the position on the die.
   * :ref:`NT20d <hvt-s-nt20d>`: the 6 V area in place of the 3.3 V area.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 3895 µm.
   Swept with the same settings as :ref:`NT20V <hvt-s-nt20v>` and in the
   same session.

Predicted
   Not yet simulated: the results file has no entry for this structure. The
   mean of the two is compared with the group 1 value; a difference counts
   only if it exceeds the spread of the copies of :ref:`NT20 <hvt-s-nt20>`.

Limits
   As for :ref:`NT20V <hvt-s-nt20v>`.

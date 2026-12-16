.. _hvt-g-field-plates:

Field plates
============

A field plate is a conductor joined to the well that extends over the oxide
beyond the well's edge. These structures measure what a plate of each layer
and length gains on a plain N-well.

The group has 22 structures: :ref:`NP1 <hvt-s-np1>`, :ref:`NP2 <hvt-s-np2>`,
:ref:`NP4 <hvt-s-np4>`, :ref:`NM1_3 <hvt-s-nm1-3>`, :ref:`NM1_6
<hvt-s-nm1-6>`, :ref:`NM1_10 <hvt-s-nm1-10>`, :ref:`NM2_6 <hvt-s-nm2-6>`,
:ref:`NM2_12 <hvt-s-nm2-12>`, :ref:`NPM12 <hvt-s-npm12>`, :ref:`NM1_6b
<hvt-s-nm1-6b>`, :ref:`NM1_6L <hvt-s-nm1-6l>`, :ref:`NM1_6C0
<hvt-s-nm1-6c0>`, :ref:`NM1_15 <hvt-s-nm1-15>`, :ref:`NM2_3 <hvt-s-nm2-3>`,
:ref:`NP6 <hvt-s-np6>`, :ref:`NM12 <hvt-s-nm12>`, :ref:`NM1_1p5
<hvt-s-nm1-1p5>`, :ref:`NM1_6c <hvt-s-nm1-6c>`, :ref:`NP4b <hvt-s-np4b>`,
:ref:`NM2_12b <hvt-s-nm2-12b>`, :ref:`NM1_6C0b <hvt-s-nm1-6c0b>`,
:ref:`NPM12b <hvt-s-npm12b>`.

Mechanism
---------

The plate is at the well's voltage, so it pushes holes away from the silicon
surface beneath it and widens the depletion region there. The field at the
well's curved edge falls, and a new peak forms under the plate's end. The
oxide under the plate sets the balance: 0.32 µm under polysilicon, 1.18 µm
under Metal1 and 2.33 µm under Metal2. Thin oxide acts strongly and puts a
high field at the plate's end; thick oxide acts weakly over a longer reach.

Expected results
----------------

Under assumption A no plate helps, because the junction to the P-well at the
surface fails first. Under B each plate raises the breakdown voltage above
:ref:`NT20 <hvt-s-nt20>` by an amount that depends on layer and length. With
a deep P layer under the well, every plate stops at the same voltage as the
plain well. The mean of :ref:`NM1_6 <hvt-s-nm1-6>`, :ref:`NM1_6b
<hvt-s-nm1-6b>` and :ref:`NM1_6c <hvt-s-nm1-6c>` over the group 1 value is
the deep-layer ratio under B. :numref:`fig-hvt-g-field-plates` shows the
trend that the simulation predicts.

.. figure:: hvt-g-plates.svg
   :name: fig-hvt-g-field-plates
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against plate length from 1 µm to
         15 µm, with separate curves for polysilicon, Metal1 and Metal2
         plates, one curve per process, with dashed lines at the published
         14 V and at 57 V and an open triangle where a sweep ended without
         breakdown. The structures of the group are NP1, NP2, NP4, NM1_3,
         NM1_6, NM1_10, NM2_6, NM2_12, NPM12, NM1_6b, NM1_6L, NM1_6C0,
         NM1_15, NM2_3, NP6, NM12, NM1_1p5, NM1_6c, NP4b, NM2_12b, NM1_6C0b,
         NPM12b. The plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

A plate tied to the well cannot be biased separately; the gated diodes do
that. Oxide breakdown under a polysilicon plate would look like junction
breakdown on the first sweep and like a short on the second. The plates on a
deep N-well are in the :doc:`deep N-well group <deep-n-well>`.

.. _hvt-s-np1:

NP1
---

.. figure:: hvt-s-NP1.svg
   :name: fig-hvt-s-np1
   :alt: Plan view and cross-section of NP1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 1 µm.
         A Metal5 lead joins the well to a pad at 1790, 1195 µm.

   NP1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NP1.svg
   :name: fig-hvt-l-np1
   :alt: Two views of NP1 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a polysilicon plate over its edge; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NP1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NP1: drawn parameters and position
   :name: tab-hvt-s-np1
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
   * - Polysilicon plate
     - From the contact ring to 1 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The shortest polysilicon plate: 1 µm beyond the well edge.
   :numref:`fig-hvt-s-np1` shows the structure and :numref:`tab-hvt-s-np1`
   lists what is drawn. :numref:`fig-hvt-l-np1` shows it in the submitted
   layout.

How it works
   Polysilicon lies on the trench oxide, 0.32 µm from the silicon, so it
   controls the surface almost as a gate would. One micrometre is much less
   than the depletion width, so the plate relieves only the innermost part
   of the curved edge.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a polysilicon plate of 1 µm in place of none.
   * :ref:`NP2 <hvt-s-np2>`: a plate of 1 µm in place of 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1195 µm.
   On each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-np1`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NT20 <hvt-s-nt20>`: even a short plate over thin oxide helps.

Limits
   The plate carries the well's voltage over oxide thinner than any the
   foundry rates for it; the manual's advisory limit is 6 V.

.. list-table:: NP1: predicted breakdown voltage by process
   :name: tab-hvt-sp-np1
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 86.8
     - 81.8
     - 81.8 to 82.2
     - 69.5 to 102.8
     - 1.22 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 87.3
     - 82.2
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-np2:

NP2
---

.. figure:: hvt-s-NP2.svg
   :name: fig-hvt-s-np2
   :alt: Plan view and cross-section of NP2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 2 µm.
         A Metal5 lead joins the well to a pad at 290, 1345 µm.

   NP2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NP2.svg
   :name: fig-hvt-l-np2
   :alt: Two views of NP2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a polysilicon plate over its edge; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NP2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NP2: drawn parameters and position
   :name: tab-hvt-s-np2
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
   * - Polysilicon plate
     - From the contact ring to 2 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A polysilicon plate of 2 µm, the middle of the polysilicon series.
   :numref:`fig-hvt-s-np2` shows the structure and :numref:`tab-hvt-s-np2`
   lists what is drawn. :numref:`fig-hvt-l-np2` shows it in the submitted
   layout.

How it works
   The plate holds the first 2 µm of surface at nearly the well's potential.
   The voltage then has to fall in the silicon beyond the plate's end, where
   the field peak now sits.

Compared with
   * :ref:`NP1 <hvt-s-np1>`: a plate of 2 µm in place of 1 µm.
   * :ref:`NP4 <hvt-s-np4>`: a plate of 2 µm in place of 4 µm.
   * :ref:`NPM12 <hvt-s-npm12>`: polysilicon alone in place of three stepped layers.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1345 µm. On
   each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-np2`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Between :ref:`NP1 <hvt-s-np1>` and :ref:`NP4 <hvt-s-np4>`: the gain grows
   with length over this range.

Limits
   As for :ref:`NP1 <hvt-s-np1>`.

.. list-table:: NP2: predicted breakdown voltage by process
   :name: tab-hvt-sp-np2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - ALhi
     - 17.4
     - –
     - –
     - –
     - –
   * - BL
     - 90.0
     - 84.9
     - 76.3 to 102.2
     - 64.9 to 127.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 79.3
     - 76.3
     - –
     - –
     - –
   * - BLlo
     - 113.2
     - 102.2
     - –
     - –
     - –
   * - BLq
     - 90.4
     - 85.3
     - –
     - –
     - –
   * - BLq3
     - 91.3
     - 86.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.5 to 62.9
     - 53.1 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BDhi
     - 62.9
     - 62.9
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 62.5
     - –
     - –
     - –

.. _hvt-s-np4:

NP4
---

.. figure:: hvt-s-NP4.svg
   :name: fig-hvt-s-np4
   :alt: Plan view and cross-section of NP4: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 4 µm.
         A Metal5 lead joins the well to a pad at 590, 1345 µm.

   NP4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NP4.svg
   :name: fig-hvt-l-np4
   :alt: Two views of NP4 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a polysilicon plate over its edge; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NP4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NP4: drawn parameters and position
   :name: tab-hvt-s-np4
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
   * - Polysilicon plate
     - From the contact ring to 4 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A polysilicon plate of 4 µm, most of the depletion width.
   :numref:`fig-hvt-s-np4` shows the structure and :numref:`tab-hvt-s-np4`
   lists what is drawn. :numref:`fig-hvt-l-np4` shows it in the submitted
   layout.

How it works
   The plate depletes nearly the whole width that the region would reach
   unaided. At its end, the silicon is near the substrate's potential while
   the plate is at the well's, so almost the full voltage stands across the
   oxide, 0.31 µm thick by its extraction capacitance: about 2.9 MV/cm at 90
   V.

Compared with
   * :ref:`NP2 <hvt-s-np2>`: a plate of 4 µm in place of 2 µm.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: polysilicon over 0.32 µm in place of Metal1 over 1.18 µm.
   * :ref:`NGP4 <hvt-s-ngp4>`: the plate joined to the well in place of on its own pad.
   * :ref:`NP6 <hvt-s-np6>`: a plate of 4 µm in place of 6 µm.
   * :ref:`NP4b <hvt-s-np4b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1345 µm. On
   each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche. A second sweep straight after the first shows whether the
   oxide survived.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-np4`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NP2 <hvt-s-np2>` and equal to :ref:`NP6 <hvt-s-np6>`: the gain of
   polysilicon has stopped near 4 µm, if the oxide holds. The simulation
   puts :ref:`NP6 <hvt-s-np6>` a little higher still.

Limits
   The oxide may fail before the silicon does. A sweep that cannot be
   repeated is an oxide failure, not a junction breakdown.

.. list-table:: NP4: predicted breakdown voltage by process
   :name: tab-hvt-sp-np4
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 94.4
     - 89.4
     - 89.4 to 89.7
     - 76.0 to 112.1
     - 1.33 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.7
     - 89.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-3:

NM1_3
-----

.. figure:: hvt-s-NM1_3.svg
   :name: fig-hvt-s-nm1-3
   :alt: Plan view and cross-section of NM1_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 3 µm. A
         Metal5 lead joins the well to a pad at 890, 1345 µm.

   NM1_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_3.svg
   :name: fig-hvt-l-nm1-3
   :alt: Two views of NM1_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_3: drawn parameters and position
   :name: tab-hvt-s-nm1-3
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
     - From the contact ring to 3 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal1 plate of 3 µm beyond the well edge, the second step of the
   Metal1 series. :numref:`fig-hvt-s-nm1-3` shows the structure and
   :numref:`tab-hvt-s-nm1-3` lists what is drawn. :numref:`fig-hvt-l-nm1-3`
   shows it in the submitted layout.

How it works
   Metal1 lies over 1.18 µm of oxide. Its hold on the surface is about a
   quarter of polysilicon's, so at 3 µm it widens the depletion region only
   a little beyond the curved edge.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a Metal1 plate of 3 µm in place of none.
   * :ref:`NM1_1p5 <hvt-s-nm1-1p5>`: a plate of 3 µm in place of 1.5 µm.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: a plate of 3 µm in place of 6 µm.
   * :ref:`NM2_3 <hvt-s-nm2-3>`: Metal1 in place of Metal2 at the same length.
   * :ref:`NP2 <hvt-s-np2>`: Metal1 in place of polysilicon at a similar length.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1345 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NT20 <hvt-s-nt20>`: Metal1 alone is a usable plate.

Limits
   None beyond those of the group.

.. list-table:: NM1_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-3
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 88.5
     - 83.3
     - 83.3 to 83.8
     - 70.8 to 104.8
     - 1.24 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 89.0
     - 83.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6:

NM1_6
-----

.. figure:: hvt-s-NM1_6.svg
   :name: fig-hvt-s-nm1-6
   :alt: Plan view and cross-section of NM1_6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm. A
         Metal5 lead joins the well to a pad at 1190, 1345 µm.

   NM1_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_6.svg
   :name: fig-hvt-l-nm1-6
   :alt: Two views of NM1_6 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_6: drawn parameters and position
   :name: tab-hvt-s-nm1-6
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The Metal1 plate of middle length, 6 µm: the plate that every other
   Metal1 structure on the die repeats. :numref:`fig-hvt-s-nm1-6` shows the
   structure and :numref:`tab-hvt-s-nm1-6` lists what is drawn.
   :numref:`fig-hvt-l-nm1-6` shows it in the submitted layout.

How it works
   The plate, at the well's voltage over 1.18 µm of oxide, depletes the
   surface out to its end, a little beyond the unaided depletion width. The
   peak field moves from the well's curved edge to under the plate's end.

Compared with
   * :ref:`NM1_3 <hvt-s-nm1-3>`: a plate of 6 µm in place of 3 µm.
   * :ref:`NM1_10 <hvt-s-nm1-10>`: a plate of 6 µm in place of 10 µm.
   * :ref:`NM1_6b <hvt-s-nm1-6b>`: nothing: a second copy.
   * :ref:`NM1_6c <hvt-s-nm1-6c>`: nothing: a third copy, far to the north.
   * :ref:`NGM1 <hvt-s-ngm1>`: the plate joined to the well in place of on its own pad.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: no NAT in place of NAT under the plate.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1345 µm.
   Swept again at 85 °C.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NT20 <hvt-s-nt20>` by more than :ref:`NM1_3 <hvt-s-nm1-3>` is:
   length up to the depletion width is worth having.

Limits
   None beyond those of the group.

.. list-table:: NM1_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.7
     - 12.3 to 20.4
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - ALhi
     - 17.7
     - –
     - –
     - –
     - –
   * - BL
     - 90.2
     - 85.0
     - 75.8 to 105.9
     - 64.4 to 132.4
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 78.8
     - 75.8
     - –
     - –
     - –
   * - BLlo
     - 117.7
     - 105.9
     - –
     - –
     - –
   * - BLq
     - 90.8
     - 85.5
     - –
     - –
     - –
   * - BLq3
     - 92.0
     - 86.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.5 to 62.9
     - 53.1 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BDhi
     - 62.9
     - 62.9
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 62.5
     - –
     - –
     - –

.. _hvt-s-nm1-10:

NM1_10
------

.. figure:: hvt-s-NM1_10.svg
   :name: fig-hvt-s-nm1-10
   :alt: Plan view and cross-section of NM1_10: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 10 µm. A
         Metal5 lead joins the well to a pad at 1490, 1345 µm.

   NM1_10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_10.svg
   :name: fig-hvt-l-nm1-10
   :alt: Two views of NM1_10 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_10: drawn parameters and position
   :name: tab-hvt-s-nm1-10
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
     - From the contact ring to 10 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The longest Metal1 plate, 10 µm: shows whether the gain stops once the
   plate passes the depletion width. :numref:`fig-hvt-s-nm1-10` shows the
   structure and :numref:`tab-hvt-s-nm1-10` lists what is drawn.
   :numref:`fig-hvt-l-nm1-10` shows it in the submitted layout.

How it works
   The surface under the first 5 µm to 6 µm is already depleted by the
   junction. Beyond that the plate adds depleted surface that holds little
   voltage, and brings its end nearer the P+ ring.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: a plate of 10 µm in place of 6 µm.
   * :ref:`NM1_15 <hvt-s-nm1-15>`: a plate of 10 µm in place of 15 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1345 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NM1_6 <hvt-s-nm1-6>`: the gain has stopped, and area spent on a
   longer plate is wasted.

Limits
   The plate's end is 10 µm from the P+ ring, so a loss could come from that
   distance. :ref:`NM1_15 <hvt-s-nm1-15>` keeps its end 15 µm from its ring,
   so the pair does not show how such a loss grows.

.. list-table:: NM1_10: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-10
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.6
     - 85.3
     - 85.3 to 86.0
     - 72.5 to 107.5
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 91.3
     - 86.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm2-6:

NM2_6
-----

.. figure:: hvt-s-NM2_6.svg
   :name: fig-hvt-s-nm2-6
   :alt: Plan view and cross-section of NM2_6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 6 µm. A
         Metal5 lead joins the well to a pad at 1790, 1345 µm.

   NM2_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM2_6.svg
   :name: fig-hvt-l-nm2-6
   :alt: Two views of NM2_6 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal2 plate over
         the well edge, with the Metal1 under the Metal2 as a dashed
         outline; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NM2_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM2_6: drawn parameters and position
   :name: tab-hvt-s-nm2-6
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
   * - Metal2 plate
     - From the contact ring to 6 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 7 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate of 6 µm: the same length as :ref:`NM1_6 <hvt-s-nm1-6>`
   over twice the oxide. :numref:`fig-hvt-s-nm2-6` shows the structure and
   :numref:`tab-hvt-s-nm2-6` lists what is drawn. :numref:`fig-hvt-l-nm2-6`
   shows it in the submitted layout.

How it works
   Over 2.33 µm of oxide the plate couples to the surface half as strongly
   as Metal1. It depletes the surface less, and leaves a lower field at its
   own end and in the oxide.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: Metal2 in place of Metal1 at the same length.
   * :ref:`NM2_3 <hvt-s-nm2-3>`: a plate of 6 µm in place of 3 µm.
   * :ref:`NM2_12 <hvt-s-nm2-12>`: a plate of 6 µm in place of 12 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1345 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm2-6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NM1_6 <hvt-s-nm1-6>`: at this length the thinner oxide wins.

Limits
   The Metal2 plate needs a via from the well's Metal1, and its edge lies
   above Metal1 of the contact ring, which screens the innermost part.

.. list-table:: NM2_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm2-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 87.4
     - 82.2
     - 82.2 to 82.9
     - 69.9 to 103.6
     - 1.23 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 88.1
     - 82.9
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm2-12:

NM2_12
------

.. figure:: hvt-s-NM2_12.svg
   :name: fig-hvt-s-nm2-12
   :alt: Plan view and cross-section of NM2_12: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 12 µm. A
         Metal5 lead joins the well to a pad at 290, 1495 µm.

   NM2_12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM2_12.svg
   :name: fig-hvt-l-nm2-12
   :alt: Two views of NM2_12 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal2 plate over
         the well edge, with the Metal1 under the Metal2 as a dashed
         outline; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NM2_12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM2_12: drawn parameters and position
   :name: tab-hvt-s-nm2-12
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
   * - Metal2 plate
     - From the contact ring to 12 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate of 12 µm: tests whether length makes up for the thicker
   oxide. :numref:`fig-hvt-s-nm2-12` shows the structure and
   :numref:`tab-hvt-s-nm2-12` lists what is drawn.
   :numref:`fig-hvt-l-nm2-12` shows it in the submitted layout.

How it works
   A weakly coupled plate spreads the surface potential over a longer
   distance. With twice the length of :ref:`NM2_6 <hvt-s-nm2-6>`, the
   voltage under the plate has room to fall more gradually before the
   plate's end.

Compared with
   * :ref:`NM2_6 <hvt-s-nm2-6>`: a plate of 12 µm in place of 6 µm.
   * :ref:`NM1_10 <hvt-s-nm1-10>`: Metal2 in place of Metal1 at a similar length.
   * :ref:`NM2_12b <hvt-s-nm2-12b>`: nothing: a second copy far to the north.
   * :ref:`NAM2_12 <hvt-s-nam2-12>`: no NAT under the plate in place of NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1495 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm2-12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NM2_6 <hvt-s-nm2-6>`: Metal2 wants more length than Metal1. Equal
   to it, which the simulation predicts: 6 µm of Metal2 is already enough.

Limits
   The plate's end is 8 µm from the P+ ring, the closest of any plate on a
   plain well.

.. list-table:: NM2_12: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm2-12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 87.6
     - 82.4
     - 82.4 to 83.1
     - 70.0 to 103.9
     - 1.23 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 88.4
     - 83.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-npm12:

NPM12
-----

.. figure:: hvt-s-NPM12.svg
   :name: fig-hvt-s-npm12
   :alt: Plan view and cross-section of NPM12: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 5 µm;
         Metal2 plate to 9 µm; polysilicon plate to 2 µm. A Metal5 lead
         joins the well to a pad at 590, 1495 µm.

   NPM12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NPM12.svg
   :name: fig-hvt-l-npm12
   :alt: Two views of NPM12 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; a polysilicon plate over its edge; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 and Metal2 plate over the well edge,
         with the Metal1 under the Metal2 as a dashed outline; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NPM12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NPM12: drawn parameters and position
   :name: tab-hvt-s-npm12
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
     - From the contact ring to 5 µm outside the edge; joined to the well
   * - Metal2 plate
     - From the contact ring to 9 µm outside the edge; joined to the well
   * - Polysilicon plate
     - From the contact ring to 2 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A stepped plate of three layers: polysilicon to 2 µm, Metal1 to 5 µm and
   Metal2 to 9 µm. :numref:`fig-hvt-s-npm12` shows the structure and
   :numref:`tab-hvt-s-npm12` lists what is drawn. :numref:`fig-hvt-l-npm12`
   shows it in the submitted layout.

How it works
   Each layer ends where the next, over thicker oxide, takes over. The
   surface potential is stepped down in three stages, so no single plate end
   carries the whole field peak, and the oxide under the polysilicon sees
   only the first part of the voltage.

Compared with
   * :ref:`NM12 <hvt-s-nm12>`: a polysilicon step to 2 µm in place of none.
   * :ref:`NP2 <hvt-s-np2>`: three stepped layers in place of polysilicon alone.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: three stepped layers in place of Metal1 alone.
   * :ref:`NAM12 <hvt-s-nam12>`: a polysilicon step and no NAT in place of two metal steps over
     NAT.
   * :ref:`DPM12 <hvt-s-dpm12>`: an N-well in place of a deep N-well.
   * :ref:`NPM12b <hvt-s-npm12b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1495 µm. On
   each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-npm12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   every single-layer plate: stepping is worth its complexity. Equal to the
   best single plate: it is not. The simulation puts it below the
   polysilicon plates :ref:`NP4 <hvt-s-np4>` and :ref:`NP6 <hvt-s-np6>`, and
   above every other plate.

Limits
   The lengths of its steps are not varied: its copy and the stepped plates
   on :ref:`NAM12 <hvt-s-nam12>` and :ref:`DPM12 <hvt-s-dpm12>` keep the
   same metal steps.

.. list-table:: NPM12: predicted breakdown voltage by process
   :name: tab-hvt-sp-npm12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 92.4
     - 87.3
     - 87.3 to 87.8
     - 74.2 to 109.8
     - 1.30 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 92.9
     - 87.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6b:

NM1_6b
------

.. figure:: hvt-s-NM1_6b.svg
   :name: fig-hvt-s-nm1-6b
   :alt: Plan view and cross-section of NM1_6b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm. A
         Metal5 lead joins the well to a pad at 590, 2095 µm.

   NM1_6b in plan view and in cross-section.

.. list-table:: NM1_6b: drawn parameters and position
   :name: tab-hvt-s-nm1-6b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the Metal1 plate of 6 µm, one of the three plated wells
   whose ratio to the plain wells is the first breakdown ratio of the
   deep-layer question. :numref:`fig-hvt-s-nm1-6b` shows the structure and
   :numref:`tab-hvt-s-nm1-6b` lists what is drawn. Its layout is that of
   :ref:`NM1_6 <hvt-s-nm1-6>`, shape for shape, shown in
   :numref:`fig-hvt-l-nm1-6`.

How it works
   The drawing is identical to :ref:`NM1_6 <hvt-s-nm1-6>`. A plate raises
   the breakdown voltage of an edge and does nothing for a bottom. If a deep
   P layer makes the bottom fail first, the plated wells equal the plain
   ones; if not, they exceed them by an amount close to the agreement limit,
   so one well is not enough.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: nothing but the position on the die.
   * :ref:`NM1_6c <hvt-s-nm1-6c>`: nothing but the position on the die.
   * :ref:`NT20c <hvt-s-nt20c>`: the plated half of the ratio, in place of the plain half.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 2095 µm.
   Swept with the same settings as :ref:`NM1_6 <hvt-s-nm1-6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   B the mean of :ref:`NM1_6 <hvt-s-nm1-6>`, this copy and :ref:`NM1_6c
   <hvt-s-nm1-6c>`, divided by the group 1 value, the mean of :ref:`NT20
   <hvt-s-nt20>`, :ref:`NT20b <hvt-s-nt20b>`, :ref:`NT20c <hvt-s-nt20c>` and
   :ref:`NT20d <hvt-s-nt20d>`, is compared with the predicted ratio.

Limits
   Three copies on one die give a spread, not a distribution; the dies
   supply the rest.

.. list-table:: NM1_6b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.2
     - 85.0
     - 85.0 to 85.5
     - 72.2 to 106.9
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6l:

NM1_6L
------

.. figure:: hvt-s-NM1_6L.svg
   :name: fig-hvt-s-nm1-6l
   :alt: Plan view and cross-section of NM1_6L: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm;
         Metal5 lead 30 µm wide. A Metal5 lead joins the well to a pad at
         890, 2095 µm.

   NM1_6L in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_6L.svg
   :name: fig-hvt-l-nm1-6l
   :alt: Two views of NM1_6L from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_6L in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_6L: drawn parameters and position
   :name: tab-hvt-s-nm1-6l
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 30 µm wide
   * - Site
     - Column 3 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether the Metal5 lead changes a well that has a Metal1 plate.
   :numref:`fig-hvt-s-nm1-6l` shows the structure and
   :numref:`tab-hvt-s-nm1-6l` lists what is drawn.
   :numref:`fig-hvt-l-nm1-6l` shows it in the submitted layout.

How it works
   The Metal1 plate lies between the lead and the silicon over the first 6
   µm and screens the surface there from the lead. Beyond the plate's end,
   where the field now peaks, a lead 30 µm wide covers the whole east side
   in place of a strip 6 µm wide.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: a lead 30 µm wide in place of 6 µm.
   * :ref:`NT20L <hvt-s-nt20l>`: a Metal1 plate under the lead in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 2095 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6l`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NM1_6 <hvt-s-nm1-6>`: the lead does not disturb the plate's end.
   Lower: it does, on every plated structure.

Limits
   As for :ref:`NT20L <hvt-s-nt20l>`, a lead that helps is hidden by the
   three sides it does not cover. The simulation has no lead, so its
   prediction is that of :ref:`NM1_6 <hvt-s-nm1-6>`.

.. list-table:: NM1_6L: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6l
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.2
     - 85.0
     - 85.0 to 85.5
     - 72.2 to 106.9
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6c0:

NM1_6C0
-------

.. figure:: hvt-s-NM1_6C0.svg
   :name: fig-hvt-s-nm1-6c0
   :alt: Plan view and cross-section of NM1_6C0: an N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; Metal1 plate to 6 µm. A Metal5 lead
         joins the well to a pad at 1190, 2095 µm.

   NM1_6C0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_6C0.svg
   :name: fig-hvt-l-nm1-6c0
   :alt: Two views of NM1_6C0 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_6C0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_6C0: drawn parameters and position
   :name: tab-hvt-s-nm1-6c0
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Square; four vertices of 90°
   * - Area and perimeter
     - 900 µm² and 120.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Metal1 plate
     - From the contact ring to 6 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether a field plate rescues a square corner. A product's wells
   must have vertices, so this is the practical form of the corner question.
   :numref:`fig-hvt-s-nm1-6c0` shows the structure and
   :numref:`tab-hvt-s-nm1-6c0` lists what is drawn.
   :numref:`fig-hvt-l-nm1-6c0` shows it in the submitted layout.

How it works
   The Metal1 plate follows the square outline and extends 6 µm beyond each
   side and each 90° vertex. Over a vertex the plate spreads the depletion
   region outwards in every direction at once, which relieves exactly the
   crowding that makes a vertex weak.

Compared with
   * :ref:`NC0 <hvt-s-nc0>`: a Metal1 plate of 6 µm in place of none.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: four 90° vertices in place of eight of 135°.
   * :ref:`NAM1_6C0 <hvt-s-nam1-6c0>`: no NAT in place of NAT round the square corner.
   * :ref:`NM1_6C0b <hvt-s-nm1-6c0b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 2095 µm.
   The light of the avalanche, photographed at the current limit, shows
   whether the vertices still fail first.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6c0`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   simulation puts it between the two: the plate lifts the square corner
   above the 57 V working voltage, but not to the value of the plate on a
   cut corner. If the measurement agrees, a product's wells need cut corners
   and plates together.

Limits
   The plate's own outline has 90° corners over the oxide, where the field
   in the oxide is highest. The corner section is a cylinder of 1 µm radius,
   as for :ref:`NC0 <hvt-s-nc0>`, so the corner prediction is probably
   pessimistic: the measured value may be higher.

.. list-table:: NM1_6C0: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6c0
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.2
     - 64.1
     - 64.1 to 66.4
     - 54.5 to 83.0
     - 0.96 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 66.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 63.8
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-15:

NM1_15
------

.. figure:: hvt-s-NM1_15.svg
   :name: fig-hvt-s-nm1-15
   :alt: Plan view and cross-section of NM1_15: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; Metal1 plate to 15 µm. A
         Metal5 lead joins the well to a pad at 890, 3295 µm.

   NM1_15 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_15.svg
   :name: fig-hvt-l-nm1-15
   :alt: Two views of NM1_15 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_15 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_15: drawn parameters and position
   :name: tab-hvt-s-nm1-15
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
     - 2 µm wide, 30 µm from the well edge
   * - Metal1 plate
     - From the contact ring to 15 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The longest Metal1 plate, 15 µm: whether length beyond 10 µm gains
   anything once the plate's end keeps its distance from the P+ ring.
   :numref:`fig-hvt-s-nm1-15` shows the structure and
   :numref:`tab-hvt-s-nm1-15` lists what is drawn.
   :numref:`fig-hvt-l-nm1-15` shows it in the submitted layout.

How it works
   The P+ ring is 30 µm out, so the plate's end stays 15 µm from it, as the
   end of a shorter plate on a standard well does. Beyond the depletion
   width the plate has nothing more to deplete; the extra length only moves
   the field peak further out over silicon that holds little voltage.

Compared with
   * :ref:`NM1_10 <hvt-s-nm1-10>`: a plate of 15 µm in place of 10 µm, and the P+ ring at 30 µm
     in place of 20 µm.
   * :ref:`NAM1_15 <hvt-s-nam1-15>`: no NAT under the plate in place of NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3295 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-15`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NM1_10 <hvt-s-nm1-10>`: the gain has stopped by 10 µm. Higher: a
   Metal1 plate keeps gaining with length when its end stays clear of the P+
   ring.

Limits
   Its P+ ring is further out than that of :ref:`NM1_10 <hvt-s-nm1-10>`, so
   the two differ in two dimensions; the distance from plate end to ring is
   kept, which is the one that matters.

.. list-table:: NM1_15: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-15
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.7
     - 85.4
     - 85.4 to 86.0
     - 72.6 to 107.5
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 91.3
     - 86.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm2-3:

NM2_3
-----

.. figure:: hvt-s-NM2_3.svg
   :name: fig-hvt-s-nm2-3
   :alt: Plan view and cross-section of NM2_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 3 µm. A
         Metal5 lead joins the well to a pad at 1190, 3295 µm.

   NM2_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM2_3.svg
   :name: fig-hvt-l-nm2-3
   :alt: Two views of NM2_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal2 plate over
         the well edge, with the Metal1 under the Metal2 as a dashed
         outline; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NM2_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM2_3: drawn parameters and position
   :name: tab-hvt-s-nm2-3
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
   * - Metal2 plate
     - From the contact ring to 3 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The shortest Metal2 plate, 3 µm: the rising part of the Metal2 length
   series, below the lengths from which the simulation predicts no further
   gain. :numref:`fig-hvt-s-nm2-3` shows the structure and
   :numref:`tab-hvt-s-nm2-3` lists what is drawn. :numref:`fig-hvt-l-nm2-3`
   shows it in the submitted layout.

How it works
   Over 2.33 µm of oxide the plate couples to the surface about half as
   strongly as Metal1. At 3 µm it ends inside the unaided depletion width,
   so it relieves the curved edge only in part, and its end stands over
   silicon that still holds much of the voltage.

Compared with
   * :ref:`NM2_6 <hvt-s-nm2-6>`: a plate of 3 µm in place of 6 µm.
   * :ref:`NM1_3 <hvt-s-nm1-3>`: Metal2 in place of Metal1 at the same length.
   * :ref:`NT20 <hvt-s-nt20>`: a Metal2 plate of 3 µm in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 3295 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm2-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NM2_6 <hvt-s-nm2-6>`, which the simulation predicts by 0.8 V at the
   straight edge and 3.2 V at the corner section under BL: the Metal2 series
   still rises between 3 µm and 6 µm. Equal to it: 3 µm of Metal2 is already
   enough.

Limits
   The plate's end is 17 µm from the P+ ring. Its inner part lies above the
   Metal1 of the contact ring, as for :ref:`NM2_6 <hvt-s-nm2-6>`. No
   structure under NAT repeats this length.

.. list-table:: NM2_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm2-3
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 86.6
     - 79.0
     - 79.0 to 82.0
     - 67.1 to 102.5
     - 1.18 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 87.2
     - 82.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-np6:

NP6
---

.. figure:: hvt-s-NP6.svg
   :name: fig-hvt-s-np6
   :alt: Plan view and cross-section of NP6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 6 µm.
         A Metal5 lead joins the well to a pad at 1490, 3295 µm.

   NP6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NP6.svg
   :name: fig-hvt-l-np6
   :alt: Two views of NP6 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a polysilicon plate over its edge; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NP6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NP6: drawn parameters and position
   :name: tab-hvt-s-np6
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
   * - Polysilicon plate
     - From the contact ring to 6 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The longest polysilicon plate, 6 µm: whether polysilicon gains beyond 4
   µm, and what its oxide holds over a longer edge. :numref:`fig-hvt-s-np6`
   shows the structure and :numref:`tab-hvt-s-np6` lists what is drawn.
   :numref:`fig-hvt-l-np6` shows it in the submitted layout.

How it works
   The plate reaches past the unaided depletion width. At its end the
   silicon is near the substrate's potential while the plate is at the
   well's, so almost the whole voltage stands across 0.32 µm of oxide, as
   under :ref:`NP4 <hvt-s-np4>`, along a longer outline.

Compared with
   * :ref:`NP4 <hvt-s-np4>`: a plate of 6 µm in place of 4 µm.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: polysilicon over 0.32 µm in place of Metal1 over 1.18 µm at
     the same length.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3295 µm.
   On each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche. A second sweep straight after the first shows whether the
   oxide survived.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-np6`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NP4 <hvt-s-np4>`: polysilicon gains nothing beyond 4 µm. Higher,
   which the simulation predicts by a little: it still gains. A short on the
   second sweep: the oxide failed before the junction did.

Limits
   The oxide limit and the junction limit are close, so a failure here
   cannot tell which length would have held more. Polysilicon is not allowed
   under NAT, so no NAT structure repeats it.

.. list-table:: NP6: predicted breakdown voltage by process
   :name: tab-hvt-sp-np6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 96.4
     - 91.4
     - 91.4 to 91.7
     - 77.7 to 114.6
     - 1.36 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 96.7
     - 91.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm12:

NM12
----

.. figure:: hvt-s-NM12.svg
   :name: fig-hvt-s-nm12
   :alt: Plan view and cross-section of NM12: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 5 µm;
         Metal2 plate to 9 µm. A Metal5 lead joins the well to a pad at
         1790, 3295 µm.

   NM12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM12.svg
   :name: fig-hvt-l-nm12
   :alt: Two views of NM12 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; Metal1 and Metal2 plate
         over the well edge, with the Metal1 under the Metal2 as a dashed
         outline; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NM12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM12: drawn parameters and position
   :name: tab-hvt-s-nm12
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
     - From the contact ring to 5 µm outside the edge; joined to the well
   * - Metal2 plate
     - From the contact ring to 9 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A stepped plate of two metals on a plain well: Metal1 to 5 µm and Metal2
   to 9 µm, with no polysilicon and no NAT. :numref:`fig-hvt-s-nm12` shows
   the structure and :numref:`tab-hvt-s-nm12` lists what is drawn.
   :numref:`fig-hvt-l-nm12` shows it in the submitted layout.

How it works
   Each layer ends where the next, over thicker oxide, takes over, so the
   surface potential falls in two stages. It is :ref:`NPM12 <hvt-s-npm12>`
   without its polysilicon step, and :ref:`NAM12 <hvt-s-nam12>` without NAT,
   so it separates the two differences between those structures.

Compared with
   * :ref:`NPM12 <hvt-s-npm12>`: no polysilicon step in place of polysilicon to 2 µm.
   * :ref:`NAM12 <hvt-s-nam12>`: no NAT in place of NAT under the plates.
   * :ref:`NM2_6 <hvt-s-nm2-6>`: Metal1 to 5 µm under a Metal2 plate of 9 µm in place of Metal2
     alone to 6 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3295 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NPM12 <hvt-s-npm12>`: the polysilicon step adds nothing, and the
   plate that NAT allows loses nothing. Below it, which the simulation
   predicts by a little: the polysilicon step is worth its oxide stress.
   Against :ref:`NAM12 <hvt-s-nam12>`, what NAT changes under the same
   plate.

Limits
   Under assumption A the P-well beside the well limits it, as every plate
   on a plain well.

.. list-table:: NM12: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.1
     - 84.9
     - 84.9 to 85.4
     - 72.2 to 106.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.7
     - 85.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-1p5:

NM1_1p5
-------

.. figure:: hvt-s-NM1_1p5.svg
   :name: fig-hvt-s-nm1-1p5
   :alt: Plan view and cross-section of NM1_1p5: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 1.5
         µm. A Metal5 lead joins the well to a pad at 590, 3445 µm.

   NM1_1p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NM1_1p5.svg
   :name: fig-hvt-l-nm1-1p5
   :alt: Two views of NM1_1p5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NM1_1p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NM1_1p5: drawn parameters and position
   :name: tab-hvt-s-nm1-1p5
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
     - From the contact ring to 1.5 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The shortest Metal1 plate, 1.5 µm: the rising part of the Metal1 length
   series, below :ref:`NM1_3 <hvt-s-nm1-3>`. :numref:`fig-hvt-s-nm1-1p5`
   shows the structure and :numref:`tab-hvt-s-nm1-1p5` lists what is drawn.
   :numref:`fig-hvt-l-nm1-1p5` shows it in the submitted layout.

How it works
   Metal1 lies over 1.18 µm of oxide, so a plate of 1.5 µm reaches little
   further out than its own height above the silicon. It holds only the
   innermost part of the surface beside the curved edge near the well's
   potential, well inside the unaided depletion width.

Compared with
   * :ref:`NM1_3 <hvt-s-nm1-3>`: a plate of 1.5 µm in place of 3 µm.
   * :ref:`NT20 <hvt-s-nt20>`: a Metal1 plate of 1.5 µm in place of none.
   * :ref:`NP1 <hvt-s-np1>`: Metal1 over 1.18 µm in place of polysilicon over 0.32 µm at a
     similar length.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-1p5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NM1_3 <hvt-s-nm1-3>` by about 2 V, which the simulation predicts,
   86.6 V against 88.5 V at the edge under BL: a Metal1 plate has nearly its
   full gain within 1.5 µm. Half-way between :ref:`NT20 <hvt-s-nt20>` and
   :ref:`NM1_3 <hvt-s-nm1-3>`: the gain grows with length below 3 µm.

Limits
   From 3 µm to 15 µm the simulated Metal1 series rises by about 2 V more,
   so the whole series is nearly flat, and the 2 V to :ref:`NM1_3
   <hvt-s-nm1-3>` is far inside the 15 % tolerance of a ratio. No structure
   under NAT repeats this length.

.. list-table:: NM1_1p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-1p5
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 86.6
     - 81.6
     - 81.6 to 82.1
     - 69.4 to 102.6
     - 1.22 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 87.2
     - 82.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6c:

NM1_6c
------

.. figure:: hvt-s-NM1_6c.svg
   :name: fig-hvt-s-nm1-6c
   :alt: Plan view and cross-section of NM1_6c: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm. A
         Metal5 lead joins the well to a pad at 590, 3895 µm.

   NM1_6c in plan view and in cross-section.

.. list-table:: NM1_6c: drawn parameters and position
   :name: tab-hvt-s-nm1-6c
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A third copy of the Metal1 plate of 6 µm, 2.6 mm north of :ref:`NM1_6
   <hvt-s-nm1-6>` and 1.8 mm north of :ref:`NM1_6b <hvt-s-nm1-6b>`: the
   plated half of the deep-layer ratio sampled across the die.
   :numref:`fig-hvt-s-nm1-6c` shows the structure and
   :numref:`tab-hvt-s-nm1-6c` lists what is drawn. Its layout is that of
   :ref:`NM1_6 <hvt-s-nm1-6>`, shape for shape, shown in
   :numref:`fig-hvt-l-nm1-6`.

How it works
   The drawing is identical to :ref:`NM1_6 <hvt-s-nm1-6>`. A gradient along
   the die, such as a dose or oxide thickness that changes from south to
   north, shows as a copy that holds more, or less, than its original on
   most dies, in the same direction as the other far pairs. Random spread
   scatters both ways.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: nothing but the position on the die.
   * :ref:`NM1_6b <hvt-s-nm1-6b>`: nothing but the position on the die.
   * :ref:`NT20d <hvt-s-nt20d>`: the plated half of the ratio, in place of the plain half, in
     the same part of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3895 µm.
   Swept with the same settings as :ref:`NM1_6 <hvt-s-nm1-6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   B the mean of :ref:`NM1_6 <hvt-s-nm1-6>`, :ref:`NM1_6b <hvt-s-nm1-6b>`
   and this copy, over the group 1 value, the mean of :ref:`NT20
   <hvt-s-nt20>`, :ref:`NT20b <hvt-s-nt20b>`, :ref:`NT20c <hvt-s-nt20c>` and
   :ref:`NT20d <hvt-s-nt20d>`, is compared with the predicted ratio. A mean
   over both ends of the die cancels a gradient to first order. The analysis
   gives the median over the dies of this copy over its original on the same
   die, which agrees when it lies within 15 % of 1, the tolerance of a
   ratio.

Limits
   Three copies give a spread, not a distribution.

.. list-table:: NM1_6c: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6c
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.2
     - 85.0
     - 85.0 to 85.5
     - 72.2 to 106.9
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-np4b:

NP4b
----

.. figure:: hvt-s-NP4b.svg
   :name: fig-hvt-s-np4b
   :alt: Plan view and cross-section of NP4b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 4 µm.
         A Metal5 lead joins the well to a pad at 890, 4045 µm.

   NP4b in plan view and in cross-section.

.. list-table:: NP4b: drawn parameters and position
   :name: tab-hvt-s-np4b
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
   * - Polysilicon plate
     - From the contact ring to 4 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the polysilicon plate :ref:`NP4 <hvt-s-np4>`, far to the
   north: the spread of a plate over thin oxide. :numref:`fig-hvt-s-np4b`
   shows the structure and :numref:`tab-hvt-s-np4b` lists what is drawn. Its
   layout is that of :ref:`NP4 <hvt-s-np4>`, shape for shape, shown in
   :numref:`fig-hvt-l-np4`.

How it works
   The drawing is identical to :ref:`NP4 <hvt-s-np4>`. A plate over 0.32 µm
   of oxide depends strongly on that thickness, so it is the plate most
   likely to show a gradient. A gradient along the die, such as a dose or
   oxide thickness that changes from south to north, shows as a copy that
   holds more, or less, than its original on most dies, in the same
   direction as the other far pairs. Random spread scatters both ways.

Compared with
   * :ref:`NP4 <hvt-s-np4>`: nothing but the position on the die.
   * :ref:`NM2_12b <hvt-s-nm2-12b>`: the same check on the thickest-oxide plate.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 4045 µm. On
   each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche. Swept with the same settings as :ref:`NP4 <hvt-s-np4>`, after
   every other breakdown sweep of the die.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-np4b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis gives the median over the dies of this copy over its original on
   the same die, which agrees when it lies within 15 % of 1, the tolerance
   of a ratio. A difference larger than that of the Metal2 pair points to
   the thin oxide.

Limits
   An oxide failure on either copy ends the comparison on that die.

.. list-table:: NP4b: predicted breakdown voltage by process
   :name: tab-hvt-sp-np4b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 94.4
     - 89.4
     - 89.4 to 89.7
     - 76.0 to 112.1
     - 1.33 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.7
     - 89.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm2-12b:

NM2_12b
-------

.. figure:: hvt-s-NM2_12b.svg
   :name: fig-hvt-s-nm2-12b
   :alt: Plan view and cross-section of NM2_12b: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal2 plate to 12
         µm. A Metal5 lead joins the well to a pad at 1190, 4045 µm.

   NM2_12b in plan view and in cross-section.

.. list-table:: NM2_12b: drawn parameters and position
   :name: tab-hvt-s-nm2-12b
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
   * - Metal2 plate
     - From the contact ring to 12 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the Metal2 plate :ref:`NM2_12 <hvt-s-nm2-12>`, far to
   the north: the spread of a plate over thick oxide.
   :numref:`fig-hvt-s-nm2-12b` shows the structure and
   :numref:`tab-hvt-s-nm2-12b` lists what is drawn. Its layout is that of
   :ref:`NM2_12 <hvt-s-nm2-12>`, shape for shape, shown in
   :numref:`fig-hvt-l-nm2-12`.

How it works
   The drawing is identical to :ref:`NM2_12 <hvt-s-nm2-12>`. A weakly
   coupled plate depends little on the oxide thickness, so a gradient seen
   here points to the silicon rather than the dielectric. A gradient along
   the die, such as a dose or oxide thickness that changes from south to
   north, shows as a copy that holds more, or less, than its original on
   most dies, in the same direction as the other far pairs. Random spread
   scatters both ways.

Compared with
   * :ref:`NM2_12 <hvt-s-nm2-12>`: nothing but the position on the die.
   * :ref:`NP4b <hvt-s-np4b>`: the same check on the thinnest-oxide plate.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 4045 µm.
   Swept with the same settings as :ref:`NM2_12 <hvt-s-nm2-12>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm2-12b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis gives the median over the dies of this copy over its original on
   the same die, which agrees when it lies within 15 % of 1, the tolerance
   of a ratio.

Limits
   One pair, as for the other copies.

.. list-table:: NM2_12b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm2-12b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 87.7
     - 82.4
     - 82.4 to 83.1
     - 70.0 to 103.9
     - 1.23 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 88.4
     - 83.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nm1-6c0b:

NM1_6C0b
--------

.. figure:: hvt-s-NM1_6C0b.svg
   :name: fig-hvt-s-nm1-6c0b
   :alt: Plan view and cross-section of NM1_6C0b: an N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; Metal1 plate to 6 µm. A Metal5 lead
         joins the well to a pad at 1790, 4195 µm.

   NM1_6C0b in plan view and in cross-section.

.. list-table:: NM1_6C0b: drawn parameters and position
   :name: tab-hvt-s-nm1-6c0b
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Square; four vertices of 90°
   * - Area and perimeter
     - 900 µm² and 120.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Metal1 plate
     - From the contact ring to 6 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NM1_6C0 <hvt-s-nm1-6c0>`, the plate on a
   square-cornered well, far to the north. :numref:`fig-hvt-s-nm1-6c0b`
   shows the structure and :numref:`tab-hvt-s-nm1-6c0b` lists what is drawn.
   Its layout is that of :ref:`NM1_6C0 <hvt-s-nm1-6c0>`, shape for shape,
   shown in :numref:`fig-hvt-l-nm1-6c0`.

How it works
   The drawing is identical to :ref:`NM1_6C0 <hvt-s-nm1-6c0>`. Its breakdown
   is set at four 90° vertices under the plate, small volumes whose rounding
   by the implant may vary more across the die than a straight edge. A
   gradient along the die, such as a dose or oxide thickness that changes
   from south to north, shows as a copy that holds more, or less, than its
   original on most dies, in the same direction as the other far pairs.
   Random spread scatters both ways.

Compared with
   * :ref:`NM1_6C0 <hvt-s-nm1-6c0>`: nothing but the position on the die.
   * :ref:`NC0c <hvt-s-nc0c>`: the same check without the plate.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 4195 µm.
   Swept with the same settings as :ref:`NM1_6C0 <hvt-s-nm1-6c0>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nm1-6c0b`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   The mean of :ref:`NM1_6C0 <hvt-s-nm1-6c0>` and this copy is the value of
   the rescued vertex. The analysis gives the median over the dies of this
   copy over its original on the same die, which agrees when it lies within
   15 % of 1, the tolerance of a ratio.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NM1_6C0b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nm1-6c0b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 90.2
     - 64.1
     - 64.1 to 66.4
     - 54.5 to 83.0
     - 0.96 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 66.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 63.8
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-npm12b:

NPM12b
------

.. figure:: hvt-s-NPM12b.svg
   :name: fig-hvt-s-npm12b
   :alt: Plan view and cross-section of NPM12b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 5 µm;
         Metal2 plate to 9 µm; polysilicon plate to 2 µm. A Metal5 lead
         joins the well to a pad at 290, 4345 µm.

   NPM12b in plan view and in cross-section.

.. list-table:: NPM12b: drawn parameters and position
   :name: tab-hvt-s-npm12b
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
     - From the contact ring to 5 µm outside the edge; joined to the well
   * - Metal2 plate
     - From the contact ring to 9 µm outside the edge; joined to the well
   * - Polysilicon plate
     - From the contact ring to 2 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the stepped plate :ref:`NPM12 <hvt-s-npm12>`, far to the
   north. :numref:`fig-hvt-s-npm12b` shows the structure and
   :numref:`tab-hvt-s-npm12b` lists what is drawn. Its layout is that of
   :ref:`NPM12 <hvt-s-npm12>`, shape for shape, shown in
   :numref:`fig-hvt-l-npm12`.

How it works
   The drawing is identical to :ref:`NPM12 <hvt-s-npm12>`. Three layers end
   at three distances, so a gradient in any one oxide moves this structure.
   A gradient along the die, such as a dose or oxide thickness that changes
   from south to north, shows as a copy that holds more, or less, than its
   original on most dies, in the same direction as the other far pairs.
   Random spread scatters both ways.

Compared with
   * :ref:`NPM12 <hvt-s-npm12>`: nothing but the position on the die.
   * :ref:`NP4b <hvt-s-np4b>`: the same check on polysilicon alone.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 4345 µm. On
   each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche. Swept with the same settings as :ref:`NPM12 <hvt-s-npm12>`,
   after every other breakdown sweep of the die.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-npm12b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis gives the median over the dies of this copy over its original on
   the same die, which agrees when it lies within 15 % of 1, the tolerance
   of a ratio.

Limits
   Its polysilicon step carries the oxide risk of :ref:`NP4 <hvt-s-np4>`, so
   a short on either copy ends the comparison on that die.

.. list-table:: NPM12b: predicted breakdown voltage by process
   :name: tab-hvt-sp-npm12b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.4
     - –
     - 17.4 to 17.4
     - 12.2 to 20.0
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 92.4
     - 87.3
     - 87.3 to 87.8
     - 74.2 to 109.8
     - 1.30 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 92.9
     - 87.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-g-nat-plates:

Plates under NAT
================

These wells have NAT from 0.6 µm and a metal field plate joined to the well
over it. If NAT is what clears an N-well edge, they are the terminations a
circuit would use.

The group has 10 structures: :ref:`NAM1_3 <hvt-s-nam1-3>`, :ref:`NAM1_6
<hvt-s-nam1-6>`, :ref:`NAM1_10 <hvt-s-nam1-10>`, :ref:`NAM2_12
<hvt-s-nam2-12>`, :ref:`NAM1_6C0 <hvt-s-nam1-6c0>`, :ref:`NAM1_15
<hvt-s-nam1-15>`, :ref:`NAM2_6 <hvt-s-nam2-6>`, :ref:`NAM12 <hvt-s-nam12>`,
:ref:`NAM1_6b <hvt-s-nam1-6b>`, :ref:`NAM2_12b <hvt-s-nam2-12b>`.

Mechanism
---------

Over bare substrate a plate at the well's voltage widens the depletion
region under itself and moves the field peak from the well's curved edge to
the plate's end. Rules NAT.9 and NAT.12 forbid polysilicon under NAT, so
every plate here is Metal1, over 1.18 µm of oxide, or Metal2, over 2.33 µm,
and the stepped plate :ref:`NAM12 <hvt-s-nam12>` has no polysilicon step.

Expected results
----------------

Under An each plate raises the breakdown voltage above :ref:`NA0p6
<hvt-s-na0p6>` as the same plate without NAT does under B. Under A the strip
beside the well holds P-well and no plate helps. The mean of :ref:`NAM1_6
<hvt-s-nam1-6>` and :ref:`NAM1_6b <hvt-s-nam1-6b>` over the group 4 value is
the deep-layer ratio under An. :numref:`fig-hvt-g-nat-plates` shows the
trend that the simulation predicts.

.. figure:: hvt-g-natplates.svg
   :name: fig-hvt-g-nat-plates
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against plate length from 3 µm to
         15 µm under NAT, with separate curves for Metal1 and Metal2, one
         curve per process, with dashed lines at the published 14 V and at
         57 V and an open triangle where a sweep ended without breakdown.
         The structures of the group are NAM1_3, NAM1_6, NAM1_10, NAM2_12,
         NAM1_6C0, NAM1_15, NAM2_6, NAM12, NAM1_6b, NAM2_12b. The plotted
         values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The plates cover the 0.6 µm strip, whose doping may differ from that under
NAT. A plate's length and the distance from its end to the P+ ring change
together.

.. _hvt-s-nam1-3:

NAM1_3
------

.. figure:: hvt-s-NAM1_3.svg
   :name: fig-hvt-s-nam1-3
   :alt: Plan view and cross-section of NAM1_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 3 µm; NAT
         from 0.6 µm. A Metal5 lead joins the well to a pad at 590, 1195 µm.

   NAM1_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM1_3.svg
   :name: fig-hvt-l-nam1-3
   :alt: Two views of NAM1_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM1_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM1_3: drawn parameters and position
   :name: tab-hvt-s-nam1-3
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The shortest Metal1 plate over NAT: 3 µm beyond the edge.
   :numref:`fig-hvt-s-nam1-3` shows the structure and
   :numref:`tab-hvt-s-nam1-3` lists what is drawn.
   :numref:`fig-hvt-l-nam1-3` shows it in the submitted layout.

How it works
   The plate crosses the 0.6 µm strip and 2.4 µm of NAT. It widens the
   depletion region under itself, but ends inside the width that the region
   would reach unaided, so it moves the field peak only part of the way.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: a Metal1 plate of 3 µm in place of none.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: a plate of 3 µm in place of 6 µm.
   * :ref:`NAM2_6 <hvt-s-nam2-6>`: Metal1 to 3 µm in place of Metal2 to 6 µm.
   * :ref:`NM1_3 <hvt-s-nm1-3>`: NAT under the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1195 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NA0p6 <hvt-s-na0p6>`: a plate works on the silicon under NAT.

Limits
   If the strip beside the well holds P-well, the plate covers it and cannot
   help, as under assumption A.

.. list-table:: NAM1_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-3
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 88.5
     - 83.3
     - 83.3 to 83.3
     - 70.8 to 104.1
     - 1.24 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam1-6:

NAM1_6
------

.. figure:: hvt-s-NAM1_6.svg
   :name: fig-hvt-s-nam1-6
   :alt: Plan view and cross-section of NAM1_6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm; NAT
         from 0.6 µm. A Metal5 lead joins the well to a pad at 890, 1195 µm.

   NAM1_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM1_6.svg
   :name: fig-hvt-l-nam1-6
   :alt: Two views of NAM1_6 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM1_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM1_6: drawn parameters and position
   :name: tab-hvt-s-nam1-6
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The Metal1 plate of middle length over NAT. If NAT is what clears an
   N-well edge, this is the termination a circuit would use.
   :numref:`fig-hvt-s-nam1-6` shows the structure and
   :numref:`tab-hvt-s-nam1-6` lists what is drawn.
   :numref:`fig-hvt-l-nam1-6` shows it in the submitted layout.

How it works
   The plate ends 6 µm out, a little beyond the unaided depletion width. The
   surface under it is depleted to its end, the field at the well's curved
   edge is relieved, and the peak moves to the plate's end, where 1.18 µm of
   oxide keeps it moderate.

Compared with
   * :ref:`NAM1_3 <hvt-s-nam1-3>`: a plate of 6 µm in place of 3 µm.
   * :ref:`NAM1_10 <hvt-s-nam1-10>`: a plate of 6 µm in place of 10 µm.
   * :ref:`NAM2_6 <hvt-s-nam2-6>`: Metal1 in place of Metal2 at the same length.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: NAT under the plate in place of none.
   * :ref:`NAM1_6b <hvt-s-nam1-6b>`: nothing: a second copy, at the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1195 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NM1_6 <hvt-s-nm1-6>` under assumption B: NAT changes nothing
   that a plate cares about. Under An the mean of this structure and
   :ref:`NAM1_6b <hvt-s-nam1-6b>`, over the mean of :ref:`NA0p6
   <hvt-s-na0p6>` and its copies, is the breakdown ratio that bears on
   whether a deep P layer lies under the N-wells.

Limits
   Polysilicon may not lie under NAT, so the thinner-oxide plate that gains
   most elsewhere cannot be combined with it.

.. list-table:: NAM1_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.6
     - 12.2 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - ALhi
     - 17.6
     - –
     - –
     - –
     - –
   * - AnL
     - 90.2
     - 85.0
     - 85.0 to 85.0
     - 72.2 to 106.2
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam1-10:

NAM1_10
-------

.. figure:: hvt-s-NAM1_10.svg
   :name: fig-hvt-s-nam1-10
   :alt: Plan view and cross-section of NAM1_10: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 10
         µm; NAT from 0.6 µm. A Metal5 lead joins the well to a pad at 1190,
         1195 µm.

   NAM1_10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM1_10.svg
   :name: fig-hvt-l-nam1-10
   :alt: Two views of NAM1_10 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM1_10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM1_10: drawn parameters and position
   :name: tab-hvt-s-nam1-10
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal1 plate of 10 µm over NAT, to see whether length beyond 6 µm adds
   anything. :numref:`fig-hvt-s-nam1-10` shows the structure and
   :numref:`tab-hvt-s-nam1-10` lists what is drawn.
   :numref:`fig-hvt-l-nam1-10` shows it in the submitted layout.

How it works
   Once the plate reaches past the depletion region it has nothing more to
   deplete. The extra length only moves the plate's end towards the P+ ring,
   which shortens the silicon left to hold the voltage.

Compared with
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: a plate of 10 µm in place of 6 µm.
   * :ref:`NAM1_15 <hvt-s-nam1-15>`: a plate of 10 µm in place of 15 µm.
   * :ref:`NM1_10 <hvt-s-nm1-10>`: NAT under the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1195 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NAM1_6 <hvt-s-nam1-6>`: 6 µm is long enough.

Limits
   The plate's end is 10 µm from the P+ ring. A lower value than
   :ref:`NAM1_6 <hvt-s-nam1-6>` could come from that distance and not from
   the plate.

.. list-table:: NAM1_10: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-10
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 90.6
     - 85.3
     - 85.3 to 85.3
     - 72.5 to 106.6
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam2-12:

NAM2_12
-------

.. figure:: hvt-s-NAM2_12.svg
   :name: fig-hvt-s-nam2-12
   :alt: Plan view and cross-section of NAM2_12: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal2 plate to 12
         µm; NAT from 0.6 µm. A Metal5 lead joins the well to a pad at 1490,
         1195 µm.

   NAM2_12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM2_12.svg
   :name: fig-hvt-l-nam2-12
   :alt: Two views of NAM2_12 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal2 plate over the well edge, with the
         Metal1 under the Metal2 as a dashed outline; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NAM2_12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM2_12: drawn parameters and position
   :name: tab-hvt-s-nam2-12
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate over NAT, 12 µm long: the longest of the Metal2 plates
   under NAT. :numref:`fig-hvt-s-nam2-12` shows the structure and
   :numref:`tab-hvt-s-nam2-12` lists what is drawn.
   :numref:`fig-hvt-l-nam2-12` shows it in the submitted layout.

How it works
   Metal2 lies over 2.33 µm of oxide, so it draws the depletion region out
   more weakly than Metal1 and leaves a lower field at its own end. It needs
   more length for the same effect.

Compared with
   * :ref:`NAM2_6 <hvt-s-nam2-6>`: a plate of 12 µm in place of 6 µm.
   * :ref:`NAM1_10 <hvt-s-nam1-10>`: Metal2 to 12 µm in place of Metal1 to 10 µm.
   * :ref:`NM2_12 <hvt-s-nm2-12>`: NAT under the plate in place of none.
   * :ref:`NAM2_12b <hvt-s-nam2-12b>`: nothing: a second copy, at the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1195 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam2-12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NAM2_6 <hvt-s-nam2-6>`: Metal2 under NAT wants more length than 6
   µm. Equal to it, which the simulation predicts: 6 µm of Metal2 is already
   enough. Above :ref:`NAM1_10 <hvt-s-nam1-10>`: thicker oxide is the better
   trade under NAT.

Limits
   The plate's end is 8 µm from the P+ ring, so a loss against :ref:`NAM2_6
   <hvt-s-nam2-6>` could come from that distance and not from the length.

.. list-table:: NAM2_12: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam2-12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 87.6
     - 82.4
     - 82.4 to 82.4
     - 70.0 to 103.0
     - 1.23 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam1-6c0:

NAM1_6C0
--------

.. figure:: hvt-s-NAM1_6C0.svg
   :name: fig-hvt-s-nam1-6c0
   :alt: Plan view and cross-section of NAM1_6C0: an N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; Metal1 plate to 6 µm; NAT from 0.6 µm.
         A Metal5 lead joins the well to a pad at 890, 2995 µm.

   NAM1_6C0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM1_6C0.svg
   :name: fig-hvt-l-nam1-6c0
   :alt: Two views of NAM1_6C0 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM1_6C0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM1_6C0: drawn parameters and position
   :name: tab-hvt-s-nam1-6c0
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether a Metal1 plate rescues a square corner under NAT, the form
   of the corner question for a circuit that relies on NAT.
   :numref:`fig-hvt-s-nam1-6c0` shows the structure and
   :numref:`tab-hvt-s-nam1-6c0` lists what is drawn.
   :numref:`fig-hvt-l-nam1-6c0` shows it in the submitted layout.

How it works
   The Metal1 plate follows the square outline and extends 6 µm beyond each
   side and each 90° vertex, over the strip and NAT. Over a vertex it
   spreads the depletion region outwards in every direction at once, which
   relieves the crowding of the field there.

Compared with
   * :ref:`NA0p6C0 <hvt-s-na0p6c0>`: a Metal1 plate of 6 µm in place of none.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: four 90° vertices in place of eight of 135°.
   * :ref:`NM1_6C0 <hvt-s-nm1-6c0>`: NAT under the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 2995 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-6c0`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   Between :ref:`NA0p6C0 <hvt-s-na0p6c0>` and :ref:`NAM1_6 <hvt-s-nam1-6>`,
   as :ref:`NM1_6C0 <hvt-s-nm1-6c0>` lies between :ref:`NC0 <hvt-s-nc0>` and
   :ref:`NM1_6 <hvt-s-nm1-6>`: the plate rescues part of the corner under
   NAT as it does in bare substrate.

Limits
   The plate's own outline has 90° corners over the oxide. The corner
   section is a cylinder of 1 µm radius, as for :ref:`NC0 <hvt-s-nc0>`, so
   the corner prediction is probably pessimistic.

.. list-table:: NAM1_6C0: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-6c0
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 90.2
     - 64.1
     - 64.1 to 64.1
     - 54.5 to 80.1
     - 0.96 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 63.8
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam1-15:

NAM1_15
-------

.. figure:: hvt-s-NAM1_15.svg
   :name: fig-hvt-s-nam1-15
   :alt: Plan view and cross-section of NAM1_15: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 30 µm outside it; Metal1 plate to 15
         µm; NAT from 0.6 µm. A Metal5 lead joins the well to a pad at 290,
         3445 µm.

   NAM1_15 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM1_15.svg
   :name: fig-hvt-l-nam1-15
   :alt: Two views of NAM1_15 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM1_15 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM1_15: drawn parameters and position
   :name: tab-hvt-s-nam1-15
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The longest Metal1 plate under NAT, 15 µm: the end of the Metal1 length
   series under NAT. :numref:`fig-hvt-s-nam1-15` shows the structure and
   :numref:`tab-hvt-s-nam1-15` lists what is drawn.
   :numref:`fig-hvt-l-nam1-15` shows it in the submitted layout.

How it works
   The plate reaches well past the depletion region of the well, so it has
   nothing more to deplete. The P+ ring is 30 µm out, so the plate's end
   stays 15 µm from it, as the shorter plates' ends stay clear of theirs.

Compared with
   * :ref:`NAM1_10 <hvt-s-nam1-10>`: a plate of 15 µm in place of 10 µm, and the P+ ring at 30 µm
     in place of 20 µm.
   * :ref:`NM1_15 <hvt-s-nm1-15>`: NAT under the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-15`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NAM1_10 <hvt-s-nam1-10>`: the gain stopped before 10 µm. Higher:
   a plate over NAT keeps gaining with length.

Limits
   Its P+ ring is further out than that of :ref:`NAM1_10 <hvt-s-nam1-10>`,
   so the two differ in two dimensions; the distance from plate end to ring
   is the one kept.

.. list-table:: NAM1_15: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-15
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 90.7
     - 85.4
     - 85.4 to 85.4
     - 72.6 to 106.8
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam2-6:

NAM2_6
------

.. figure:: hvt-s-NAM2_6.svg
   :name: fig-hvt-s-nam2-6
   :alt: Plan view and cross-section of NAM2_6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 6 µm; NAT
         from 0.6 µm. A Metal5 lead joins the well to a pad at 890, 3445 µm.

   NAM2_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM2_6.svg
   :name: fig-hvt-l-nam2-6
   :alt: Two views of NAM2_6 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal2 plate over the well edge, with the
         Metal1 under the Metal2 as a dashed outline; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NAM2_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM2_6: drawn parameters and position
   :name: tab-hvt-s-nam2-6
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate of 6 µm under NAT: the same length as :ref:`NAM1_6
   <hvt-s-nam1-6>` over twice the oxide. :numref:`fig-hvt-s-nam2-6` shows
   the structure and :numref:`tab-hvt-s-nam2-6` lists what is drawn.
   :numref:`fig-hvt-l-nam2-6` shows it in the submitted layout.

How it works
   The weaker coupling depletes the surface less than Metal1 does at the
   same length, and leaves a lower field in the oxide and in the silicon
   under the plate's end. The pair :ref:`NAM1_6 <hvt-s-nam1-6>` and this
   structure separates layer from length.

Compared with
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: Metal2 in place of Metal1 at the same length.
   * :ref:`NAM2_12 <hvt-s-nam2-12>`: a plate of 6 µm in place of 12 µm.
   * :ref:`NM2_6 <hvt-s-nm2-6>`: NAT under the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam2-6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NAM1_6 <hvt-s-nam1-6>`: at this length Metal1 is the better plate
   under NAT, as it is on a plain well against :ref:`NM2_6 <hvt-s-nm2-6>`.

Limits
   The Metal2 plate starts over the well's Metal1 contact ring, which
   screens its innermost part from the silicon.

.. list-table:: NAM2_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam2-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 87.5
     - 82.2
     - 82.2 to 82.2
     - 69.9 to 102.8
     - 1.23 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 87.5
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

.. _hvt-s-nam12:

NAM12
-----

.. figure:: hvt-s-NAM12.svg
   :name: fig-hvt-s-nam12
   :alt: Plan view and cross-section of NAM12: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 5 µm;
         Metal2 plate to 9 µm; NAT from 0.6 µm. A Metal5 lead joins the well
         to a pad at 1190, 3445 µm.

   NAM12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAM12.svg
   :name: fig-hvt-l-nam12
   :alt: Two views of NAM12 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 and Metal2 plate over the well edge,
         with the Metal1 under the Metal2 as a dashed outline; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NAM12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAM12: drawn parameters and position
   :name: tab-hvt-s-nam12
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A stepped plate under NAT: Metal1 to 5 µm and Metal2 to 9 µm, with no
   polysilicon step. :numref:`fig-hvt-s-nam12` shows the structure and
   :numref:`tab-hvt-s-nam12` lists what is drawn. :numref:`fig-hvt-l-nam12`
   shows it in the submitted layout.

How it works
   Each layer ends where the next, over thicker oxide, takes over, so the
   surface potential falls in two stages and no single plate end carries the
   whole field peak. Rules NAT.9 and NAT.12 forbid polysilicon under NAT, so
   the first step of :ref:`NPM12 <hvt-s-npm12>` is left out.

Compared with
   * :ref:`NM12 <hvt-s-nm12>`: NAT under the plates in place of none.
   * :ref:`NPM12 <hvt-s-npm12>`: NAT and no polysilicon step in place of no NAT and a
     polysilicon step to 2 µm.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: a stepped plate of two metals in place of Metal1 alone.
   * :ref:`NAM2_6 <hvt-s-nam2-6>`: a stepped plate of two metals in place of Metal2 alone.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   every single-metal plate under NAT: stepping is worth its area there.
   Equal to the best of them: one metal is enough. The simulation predicts
   it equal to :ref:`NAM1_6 <hvt-s-nam1-6>`.

Limits
   Against :ref:`NPM12 <hvt-s-npm12>` the NAT layer and the missing
   polysilicon step change together; :ref:`NM12 <hvt-s-nm12>`, the same
   plate without NAT, separates them.

.. list-table:: NAM12: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 90.1
     - 84.9
     - 84.9 to 84.9
     - 72.2 to 106.1
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam1-6b:

NAM1_6b
-------

.. figure:: hvt-s-NAM1_6b.svg
   :name: fig-hvt-s-nam1-6b
   :alt: Plan view and cross-section of NAM1_6b: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 6
         µm; NAT from 0.6 µm. A Metal5 lead joins the well to a pad at 1790,
         3895 µm.

   NAM1_6b in plan view and in cross-section.

.. list-table:: NAM1_6b: drawn parameters and position
   :name: tab-hvt-s-nam1-6b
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NAM1_6 <hvt-s-nam1-6>`, about 2.7 mm north of it.
   Under An it is half of the breakdown ratio that bears on whether a deep P
   layer lies under N-wells. :numref:`fig-hvt-s-nam1-6b` shows the structure
   and :numref:`tab-hvt-s-nam1-6b` lists what is drawn. Its layout is that
   of :ref:`NAM1_6 <hvt-s-nam1-6>`, shape for shape, shown in
   :numref:`fig-hvt-l-nam1-6`.

How it works
   The drawing is identical to :ref:`NAM1_6 <hvt-s-nam1-6>`. A plate raises
   the breakdown voltage of an edge and does nothing for a bottom, so a
   plated well under NAT that equals the plain one points to a deep P layer.
   Two copies far apart average out a gradient.

Compared with
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: nothing but the position on the die.
   * :ref:`NM1_6c <hvt-s-nm1-6c>`: the same check without NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3895 µm.
   Swept with the same settings as :ref:`NAM1_6 <hvt-s-nam1-6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam1-6b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   An the mean of :ref:`NAM1_6 <hvt-s-nam1-6>` and this copy, over the mean
   of :ref:`NA0p6 <hvt-s-na0p6>`, :ref:`NA0p6b <hvt-s-na0p6b>` and
   :ref:`NA0p6c <hvt-s-na0p6c>`, is compared with the predicted ratio. The
   pair also joins the comparison of originals and far copies described for
   :ref:`NA0p6c <hvt-s-na0p6c>`.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NAM1_6b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam1-6b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.5
     - –
     - 17.5 to 17.5
     - 12.2 to 20.1
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 90.2
     - 85.0
     - 85.0 to 85.0
     - 72.2 to 106.2
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nam2-12b:

NAM2_12b
--------

.. figure:: hvt-s-NAM2_12b.svg
   :name: fig-hvt-s-nam2-12b
   :alt: Plan view and cross-section of NAM2_12b: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal2 plate to 12
         µm; NAT from 0.6 µm. A Metal5 lead joins the well to a pad at 590,
         4345 µm.

   NAM2_12b in plan view and in cross-section.

.. list-table:: NAM2_12b: drawn parameters and position
   :name: tab-hvt-s-nam2-12b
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NAM2_12 <hvt-s-nam2-12>`, about 3.2 mm north of
   it: the spread of the longest Metal2 plate under NAT.
   :numref:`fig-hvt-s-nam2-12b` shows the structure and
   :numref:`tab-hvt-s-nam2-12b` lists what is drawn. Its layout is that of
   :ref:`NAM2_12 <hvt-s-nam2-12>`, shape for shape, shown in
   :numref:`fig-hvt-l-nam2-12`.

How it works
   The drawing is identical to :ref:`NAM2_12 <hvt-s-nam2-12>`. The thick
   oxide under Metal2 and the distance of the plate's end from the P+ ring
   both change little across a die, so the pair tests the spread of a
   termination that does not depend on a thin layer.

Compared with
   * :ref:`NAM2_12 <hvt-s-nam2-12>`: nothing but the position on the die.
   * :ref:`NM2_12b <hvt-s-nm2-12b>`: the same check without NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 4345 µm.
   Swept with the same settings as :ref:`NAM2_12 <hvt-s-nam2-12>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nam2-12b`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   The mean of the two is the value of the plate. Their ratio joins the
   comparison of originals and far copies described for :ref:`NA0p6c
   <hvt-s-na0p6c>`.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NAM2_12b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nam2-12b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 87.7
     - 82.4
     - 82.4 to 82.4
     - 70.0 to 103.0
     - 1.23 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

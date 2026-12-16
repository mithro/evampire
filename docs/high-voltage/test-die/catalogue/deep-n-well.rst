.. _hvt-g-deep-n-well:

Deep N-wells
============

The deep N-well structures are a reference group. They repeat the edge
variations of the other groups on a well that is expected to break down at
its bottom: the ring distance, a drawn P-well, the square corner, plates,
and NAT over the edge.

The group has 16 structures: :ref:`DT20b <hvt-s-dt20b>`, :ref:`DT2p6
<hvt-s-dt2p6>`, :ref:`DT20 <hvt-s-dt20>`, :ref:`DC0 <hvt-s-dc0>`,
:ref:`DM1_6 <hvt-s-dm1-6>`, :ref:`DAo1 <hvt-s-dao1>`, :ref:`DAo1M1_6
<hvt-s-dao1m1-6>`, :ref:`DW1p5 <hvt-s-dw1p5>`, :ref:`DM1_10 <hvt-s-dm1-10>`,
:ref:`DPM12 <hvt-s-dpm12>`, :ref:`DAo1C0 <hvt-s-dao1c0>`, :ref:`DT5
<hvt-s-dt5>`, :ref:`DT10 <hvt-s-dt10>`, :ref:`DT20c <hvt-s-dt20c>`,
:ref:`DM1_6b <hvt-s-dm1-6b>`, :ref:`DAo1b <hvt-s-dao1b>`.

Mechanism
---------

The published capacitance and breakdown of the deep N-well fit only if a
heavily doped P layer lies just under it. The depletion region under the
flat bottom is then held to a fraction of a micrometre, and the bottom
reaches the critical field near 30 V. That is below what any edge of the
well would hold, so nothing drawn at the edge changes the result.

Expected results
----------------

If the picture is right, every member breaks down near 30 V, the published
model value, whatever its ring distance, corner, P-well, NAT or plate. A
member that holds much more than the plain :ref:`DT20 <hvt-s-dt20>` shows
that the edge limits after all, and the deep-layer picture is wrong for it.
The mean of :ref:`DT20 <hvt-s-dt20>`, :ref:`DT20b <hvt-s-dt20b>` and
:ref:`DT20c <hvt-s-dt20c>` is the reference of the group.
:numref:`fig-hvt-g-deep-n-well` shows the trend that the simulation
predicts.

.. figure:: hvt-g-dnw.svg
   :name: fig-hvt-g-deep-n-well
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the distance from the edge
         of the deep N-well to the P+ ring, from 2.6 µm to 20 µm, one curve
         per process, with dashed lines at the published 14 V and at 57 V
         and an open triangle where a sweep ended without breakdown. The
         structures of the group are DT20b, DT2p6, DT20, DC0, DM1_6, DAo1,
         DAo1M1_6, DW1p5, DM1_10, DPM12, DAo1C0, DT5, DT10, DT20c, DM1_6b,
         DAo1b. The plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The group is partly circular. The deep N-well profile was fitted to the
published 30.48 V model parameter with the same ionisation integral, so the
value predicted for :ref:`DT20 <hvt-s-dt20>` is a fit and not a prediction.
The simulated deep N-well is a buried layer with almost no donors at the
surface, so its indifference to the edge is partly built into the model. If
the real well is N-type up to the surface, the members with a close ring, a
P-well or NAT would differ. If the bottom does limit, the deep N-well is not
a way to hold 57 V.

.. _hvt-s-dt20b:

DT20b
-----

.. figure:: hvt-s-DT20b.svg
   :name: fig-hvt-s-dt20b
   :alt: Plan view and cross-section of DT20b: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; nothing drawn in
         the termination zone. A Metal5 lead joins the well to a pad at
         1790, 595 µm.

   DT20b in plan view and in cross-section.

.. list-table:: DT20b: drawn parameters and position
   :name: tab-hvt-s-dt20b
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Gives the spread across the die for a deep N-well: a second copy of
   :ref:`DT20 <hvt-s-dt20>`. :numref:`fig-hvt-s-dt20b` shows the structure
   and :numref:`tab-hvt-s-dt20b` lists what is drawn. Its layout is that of
   :ref:`DT20 <hvt-s-dt20>`, shape for shape, shown in
   :numref:`fig-hvt-l-dt20`.

How it works
   The drawing is identical to :ref:`DT20 <hvt-s-dt20>`. A breakdown at the
   flat bottom depends on implant doses and not on mask edges, so the copies
   should agree more closely than the plain N-well copies.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: nothing but the position on the die.
   * :ref:`DT20c <hvt-s-dt20c>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: the same check on an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 595 µm.
   Swept with the same settings as :ref:`DT20 <hvt-s-dt20>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt20b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   spread smaller than that of the copies of :ref:`NT20 <hvt-s-nt20>`
   supports a breakdown that does not depend on the edge.

Limits
   It stands near the south edge, about 1.7 mm from :ref:`DT20
   <hvt-s-dt20>`; :ref:`DT20c <hvt-s-dt20c>` adds a point in the north half.

.. list-table:: DT20b: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt20b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.0
     - 25.5 to 37.5
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dt2p6:

DT2p6
-----

.. figure:: hvt-s-DT2p6.svg
   :name: fig-hvt-s-dt2p6
   :alt: Plan view and cross-section of DT2p6: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 2.6 µm outside it; nothing drawn in
         the termination zone. A Metal5 lead joins the well to a pad at 290,
         1795 µm.

   DT2p6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DT2p6.svg
   :name: fig-hvt-l-dt2p6
   :alt: Two views of DT2p6 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   DT2p6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DT2p6: drawn parameters and position
   :name: tab-hvt-s-dt2p6
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 2.6 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with its P+ ring as close as the rules allow, 2.6 µm.
   :numref:`fig-hvt-s-dt2p6` shows the structure and
   :numref:`tab-hvt-s-dt2p6` lists what is drawn. :numref:`fig-hvt-l-dt2p6`
   shows it in the submitted layout.

How it works
   At 2.6 µm the ring would cut the edge's depletion region short if the
   edge held the voltage. If the bottom fails first, the ring's distance is
   irrelevant.

Compared with
   * :ref:`DT5 <hvt-s-dt5>`: the ring is at 2.6 µm in place of 5 µm.
   * :ref:`DT20 <hvt-s-dt20>`: the ring is at 2.6 µm in place of 20 µm.
   * :ref:`NT1 <hvt-s-nt1>`: the nearest ring on a deep N-well in place of on an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1795 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt2p6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: the bottom limits. Lower: the edge does, at
   least with the ring this close, and :ref:`DT5 <hvt-s-dt5>` and :ref:`DT10
   <hvt-s-dt10>` show how far out the ring stops mattering.

Limits
   Under assumption A a generated P-well would start 1.5 µm out, inside the
   ring, and would act before the ring.

.. list-table:: DT2p6: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt2p6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.0
     - 25.5 to 37.5
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dt20:

DT20
----

.. figure:: hvt-s-DT20.svg
   :name: fig-hvt-s-dt20
   :alt: Plan view and cross-section of DT20: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; nothing drawn in
         the termination zone. A Metal5 lead joins the well to a pad at 590,
         1795 µm.

   DT20 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DT20.svg
   :name: fig-hvt-l-dt20
   :alt: Two views of DT20 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   DT20 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DT20: drawn parameters and position
   :name: tab-hvt-s-dt20
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The reference deep N-well: default dimensions, nothing drawn round it.
   :numref:`fig-hvt-s-dt20` shows the structure and :numref:`tab-hvt-s-dt20`
   lists what is drawn. :numref:`fig-hvt-l-dt20` shows it in the submitted
   layout.

How it works
   The deep N-well is implanted deep, with its peak about 2.5 µm down, and
   reaches the surface only through the N-well band under its contact. Its
   junction to a P layer just below it is the most heavily doped junction it
   has, and fails first.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a deep N-well in place of an N-well.
   * :ref:`DT20b <hvt-s-dt20b>`: nothing: a second copy.
   * :ref:`DT20c <hvt-s-dt20c>`: nothing: a third copy.
   * :ref:`DT10 <hvt-s-dt10>`: the ring is at 20 µm in place of 10 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1795 µm.
   Swept again at 85 °C. Every deep N-well is divided by the mean of this
   structure, :ref:`DT20b <hvt-s-dt20b>` and :ref:`DT20c <hvt-s-dt20c>` on
   the same die.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt20`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Near
   the published 30 V: the deep-layer picture holds. Far above it: the model
   value does not describe this well. Its prediction is a fit, not a test:
   the deep N-well profile was fitted to the published 30.48 V with the same
   ionisation integral.

Limits
   A breakdown at the bottom cannot be told from one at the edge by this
   structure alone; the rest of the group does that.

.. list-table:: DT20: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt20
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.3
     - 25.5 to 37.9
     - 1 (reference)
   * - ALhi
     - 32.4
     - 30.3
     - –
     - –
     - –
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1 (reference)
   * - BL
     - 32.4
     - 31.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 1 (reference)
   * - BLhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - BLlo
     - 32.2
     - 31.2
     - –
     - –
     - –
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BLq3
     - 32.4
     - 30.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.2 to 31.3
     - 26.5 to 39.1
     - 1 (reference)
   * - BDhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - BDlo
     - 32.2
     - 31.2
     - –
     - –
     - –

.. _hvt-s-dc0:

DC0
---

.. figure:: hvt-s-DC0.svg
   :name: fig-hvt-s-dc0
   :alt: Plan view and cross-section of DC0: a deep N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; nothing drawn in the termination zone.
         A Metal5 lead joins the well to a pad at 890, 1795 µm.

   DC0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DC0.svg
   :name: fig-hvt-l-dc0
   :alt: Two views of DC0 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   DC0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DC0: drawn parameters and position
   :name: tab-hvt-s-dc0
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with square corners. :numref:`fig-hvt-s-dc0` shows the
   structure and :numref:`tab-hvt-s-dc0` lists what is drawn.
   :numref:`fig-hvt-l-dc0` shows it in the submitted layout.

How it works
   A deep implant spreads sideways more than a shallow one, so its corners
   are rounder below the surface than the drawing. A square corner should
   cost a deep N-well less than it costs an N-well, and nothing if the
   bottom fails first.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: four 90° vertices in place of eight of 135°.
   * :ref:`NC0 <hvt-s-nc0>`: a deep N-well in place of an N-well.
   * :ref:`DAo1C0 <hvt-s-dao1c0>`: no NAT in place of NAT over the edge.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1795 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dc0`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: corners do not matter for this well. The
   simulation gives that: its square-corner section holds more than the
   straight edge, which then limits, within a few per cent of :ref:`DT20
   <hvt-s-dt20>`.

Limits
   The N-well band under the contact follows the square outline 2 µm inside
   the edge, and has sharp corners of its own. The corner section is a
   cylinder of 1 µm radius, as for :ref:`NC0 <hvt-s-nc0>`, so an
   edge-limited corner would read pessimistic; a bottom-limited well is
   indifferent to it.

.. list-table:: DC0: predicted breakdown voltage by process
   :name: tab-hvt-sp-dc0
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 35.4
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.08 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 35.0
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 33.8
     - 32.3 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 32.9
     - –
     - –
     - –
   * - BD
     - 32.4
     - 33.6
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dm1-6:

DM1_6
-----

.. figure:: hvt-s-DM1_6.svg
   :name: fig-hvt-s-dm1-6
   :alt: Plan view and cross-section of DM1_6: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 6
         µm. A Metal5 lead joins the well to a pad at 1190, 1795 µm.

   DM1_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DM1_6.svg
   :name: fig-hvt-l-dm1-6
   :alt: Two views of DM1_6 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   DM1_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DM1_6: drawn parameters and position
   :name: tab-hvt-s-dm1-6
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - Column 4 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with a Metal1 plate of 6 µm: the deep-well counterpart of
   the plate that every Metal1 structure on an N-well repeats.
   :numref:`fig-hvt-s-dm1-6` shows the structure and
   :numref:`tab-hvt-s-dm1-6` lists what is drawn. :numref:`fig-hvt-l-dm1-6`
   shows it in the submitted layout.

How it works
   If any plate could raise a deep N-well's breakdown, this one should. The
   comparison with :ref:`NM1_6 <hvt-s-nm1-6>` is the clearest single test of
   whether the edge or the bottom limits.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: a Metal1 plate of 6 µm in place of none.
   * :ref:`NM1_6 <hvt-s-nm1-6>`: a deep N-well in place of an N-well.
   * :ref:`DM1_10 <hvt-s-dm1-10>`: a plate of 6 µm in place of 10 µm.
   * :ref:`DAo1M1_6 <hvt-s-dao1m1-6>`: no NAT in place of NAT over the edge.
   * :ref:`DGM1 <hvt-s-dgm1>`: the plate joined to the well in place of on its own pad.
   * :ref:`DM1_6b <hvt-s-dm1-6b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1795 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dm1-6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>` while :ref:`NM1_6 <hvt-s-nm1-6>` is above
   :ref:`NT20 <hvt-s-nt20>`: plates work on edges, and this well does not
   fail at its edge.

Limits
   None beyond those of the group.

.. list-table:: DM1_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-dm1-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 31.3
     - 30.4 to 31.3
     - 25.8 to 39.1
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - ALhi
     - 32.4
     - 30.4
     - –
     - –
     - –
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 30.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BLhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - BLlo
     - 32.2
     - 31.2
     - –
     - –
     - –
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BLq3
     - 32.3
     - 30.8
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 30.1 to 31.3
     - 25.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BDhi
     - 32.4
     - 30.1
     - –
     - –
     - –
   * - BDlo
     - 32.2
     - 30.2
     - –
     - –
     - –

.. _hvt-s-dao1:

DAo1
----

.. figure:: hvt-s-DAo1.svg
   :name: fig-hvt-s-dao1
   :alt: Plan view and cross-section of DAo1: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; NAT overlapping the
         well edge by 1 µm. A Metal5 lead joins the well to a pad at 1490,
         1795 µm.

   DAo1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DAo1.svg
   :name: fig-hvt-l-dao1
   :alt: Two views of DAo1 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   DAo1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DAo1: drawn parameters and position
   :name: tab-hvt-s-dao1
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - From 1 µm inside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with NAT over its edge, so that no P-well can lie beside
   the junction. :numref:`fig-hvt-s-dao1` shows the structure and
   :numref:`tab-hvt-s-dao1` lists what is drawn. :numref:`fig-hvt-l-dao1`
   shows it in the submitted layout.

How it works
   NAT starts 1 µm inside the well edge and covers the whole termination
   zone, which the rules allow on a deep N-well. If the edge limited a deep
   N-well because of nearby P-well, removing the P-well would raise the
   breakdown voltage.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: NAT over the edge in place of none.
   * :ref:`DAo1M1_6 <hvt-s-dao1m1-6>`: no plate in place of a Metal1 plate of 6 µm.
   * :ref:`DAo1C0 <hvt-s-dao1c0>`: eight 135° vertices in place of four of 90°.
   * :ref:`DAo1b <hvt-s-dao1b>`: nothing: a second copy.
   * :ref:`NA0p6 <hvt-s-na0p6>`: NAT overlapping the edge in place of 0.6 µm away.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1795 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dao1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: the bottom limits, with or without P-well at
   the edge. Much higher: P-well beside the edge was the limit, and NAT
   removes it.

Limits
   Whether the foundry accepts NAT here with no transistor is not known,
   although the rule check passes it.

.. list-table:: DAo1: predicted breakdown voltage by process
   :name: tab-hvt-sp-dao1
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 31.1
     - 31.1 to 31.3
     - 26.4 to 39.1
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - ALhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 31.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - BLlo
     - 32.2
     - 31.2
     - –
     - –
     - –
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BLq3
     - 32.4
     - 30.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.2 to 31.3
     - 26.5 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BDhi
     - 32.4
     - 31.3
     - –
     - –
     - –
   * - BDlo
     - 32.2
     - 31.2
     - –
     - –
     - –

.. _hvt-s-dao1m1-6:

DAo1M1_6
--------

.. figure:: hvt-s-DAo1M1_6.svg
   :name: fig-hvt-s-dao1m1-6
   :alt: Plan view and cross-section of DAo1M1_6: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 6
         µm; NAT overlapping the well edge by 1 µm. A Metal5 lead joins the
         well to a pad at 590, 1945 µm.

   DAo1M1_6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DAo1M1_6.svg
   :name: fig-hvt-l-dao1m1-6
   :alt: Two views of DAo1M1_6 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   DAo1M1_6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DAo1M1_6: drawn parameters and position
   :name: tab-hvt-s-dao1m1-6
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - From 1 µm inside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with NAT over its edge and a Metal1 plate of 6 µm: both
   edge remedies of the group on one well. :numref:`fig-hvt-s-dao1m1-6`
   shows the structure and :numref:`tab-hvt-s-dao1m1-6` lists what is drawn.
   :numref:`fig-hvt-l-dao1m1-6` shows it in the submitted layout.

How it works
   NAT removes any P-well and the plate relieves the curved edge. If the
   edge were what limits a deep N-well, this structure would hold the most
   of the group.

Compared with
   * :ref:`DAo1 <hvt-s-dao1>`: a Metal1 plate of 6 µm in place of none.
   * :ref:`DM1_6 <hvt-s-dm1-6>`: NAT over the edge in place of none.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: a deep N-well in place of an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1945 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dao1m1-6`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   Equal to :ref:`DT20 <hvt-s-dt20>`: nothing at the edge matters, and the
   deep N-well's limit is its bottom. This is the decisive member of the
   group.

Limits
   None beyond those of the group.

.. list-table:: DAo1M1_6: predicted breakdown voltage by process
   :name: tab-hvt-sp-dao1m1-6
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.3
     - 30.3 to 30.3
     - 25.8 to 37.9
     - 1.01 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 30.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dw1p5:

DW1p5
-----

.. figure:: hvt-s-DW1p5.svg
   :name: fig-hvt-s-dw1p5
   :alt: Plan view and cross-section of DW1p5: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; drawn P-well from
         1.5 µm. A Metal5 lead joins the well to a pad at 890, 2245 µm.

   DW1p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DW1p5.svg
   :name: fig-hvt-l-dw1p5
   :alt: Two views of DW1p5 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; a drawn P-well outside it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   DW1p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DW1p5: drawn parameters and position
   :name: tab-hvt-s-dw1p5
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - From 1.5 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with a drawn P-well 1.5 µm from its edge, the closest that
   rule LPW.11 allows: the P-well that assumption A generates round every
   deep N-well, drawn on purpose. :numref:`fig-hvt-s-dw1p5` shows the
   structure and :numref:`tab-hvt-s-dw1p5` lists what is drawn.
   :numref:`fig-hvt-l-dw1p5` shows it in the submitted layout.

How it works
   The depletion region at the edge crosses the 1.5 µm of substrate at a low
   voltage and then meets the P-well, where it stops. From there the field
   at the edge rises faster with every further volt. If the bottom breaks
   down first, the edge never reaches that field.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: a drawn P-well from 1.5 µm in place of none.
   * :ref:`NW1p5 <hvt-s-nw1p5>`: a deep N-well in place of an N-well.
   * :ref:`DT2p6 <hvt-s-dt2p6>`: a P-well at 1.5 µm in place of a P+ ring at 2.6 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 2245 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dw1p5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: a P-well at the rule's distance costs a deep
   N-well nothing, so the generated P-well of assumption A does not limit it
   either. Lower: under A every deep N-well is limited by its generated
   P-well, and :ref:`DT20 <hvt-s-dt20>` then shows that limit itself.

Limits
   Under assumption A the generated P-well already lies at 1.5 µm, and the
   drawn one adds nothing. The gap is set by two masks aligned separately,
   so its width varies from die to die.

.. list-table:: DW1p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-dw1p5
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.0
     - 25.5 to 37.5
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 31.7
     - 30.7
     - 30.7 to 30.7
     - 26.1 to 38.4
     - 0.98 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 31.7
     - 30.7
     - –
     - –
     - –
   * - BD
     - 31.7
     - 30.7
     - 30.7 to 30.7
     - 26.1 to 38.4
     - 0.98 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dm1-10:

DM1_10
------

.. figure:: hvt-s-DM1_10.svg
   :name: fig-hvt-s-dm1-10
   :alt: Plan view and cross-section of DM1_10: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 10
         µm. A Metal5 lead joins the well to a pad at 1190, 2245 µm.

   DM1_10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DM1_10.svg
   :name: fig-hvt-l-dm1-10
   :alt: Two views of DM1_10 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   DM1_10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DM1_10: drawn parameters and position
   :name: tab-hvt-s-dm1-10
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - Column 4 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with a Metal1 plate of 10 µm, beyond the 6 µm of
   :ref:`DM1_6 <hvt-s-dm1-6>`. :numref:`fig-hvt-s-dm1-10` shows the
   structure and :numref:`tab-hvt-s-dm1-10` lists what is drawn.
   :numref:`fig-hvt-l-dm1-10` shows it in the submitted layout.

How it works
   A longer plate depletes more surface at the edge, and moves its own end
   towards the P+ ring. If the bottom fails first, no plate length changes
   the result; if the edge limits, the gain follows the same trend as on an
   N-well.

Compared with
   * :ref:`DM1_6 <hvt-s-dm1-6>`: a plate of 10 µm in place of 6 µm.
   * :ref:`NM1_10 <hvt-s-nm1-10>`: a deep N-well in place of an N-well.
   * :ref:`DT20 <hvt-s-dt20>`: a Metal1 plate of 10 µm in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 2245 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dm1-10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>` and :ref:`DM1_6 <hvt-s-dm1-6>`: the bottom
   limits, and the length of a plate is irrelevant on this well.

Limits
   The plate's end is 10 µm from the P+ ring, so a lower value could come
   from that distance and not from the plate.

.. list-table:: DM1_10: predicted breakdown voltage by process
   :name: tab-hvt-sp-dm1-10
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 30.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.3
     - 29.6
     - 29.6 to 29.6
     - 20.7 to 34.0
     - 0.95, across regimes: not a test of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dpm12:

DPM12
-----

.. figure:: hvt-s-DPM12.svg
   :name: fig-hvt-s-dpm12
   :alt: Plan view and cross-section of DPM12: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 5
         µm; Metal2 plate to 9 µm; polysilicon plate to 2 µm. A Metal5 lead
         joins the well to a pad at 1490, 2245 µm.

   DPM12 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DPM12.svg
   :name: fig-hvt-l-dpm12
   :alt: Two views of DPM12 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; a polysilicon plate over its edge; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 and Metal2 plate over the well edge,
         with the Metal1 under the Metal2 as a dashed outline; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   DPM12 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DPM12: drawn parameters and position
   :name: tab-hvt-s-dpm12
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - Column 5 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with the stepped plate of three layers: polysilicon to 2
   µm, Metal1 to 5 µm and Metal2 to 9 µm. :numref:`fig-hvt-s-dpm12` shows
   the structure and :numref:`tab-hvt-s-dpm12` lists what is drawn.
   :numref:`fig-hvt-l-dpm12` shows it in the submitted layout.

How it works
   It is the strongest plate the die draws, repeated from :ref:`NPM12
   <hvt-s-npm12>`. Each layer ends where the next, over thicker oxide, takes
   over, so the surface potential steps down in three stages. If even this
   plate leaves the deep N-well where :ref:`DT20 <hvt-s-dt20>` is, the edge
   is not what limits it.

Compared with
   * :ref:`DM1_6 <hvt-s-dm1-6>`: three stepped layers in place of Metal1 alone.
   * :ref:`NPM12 <hvt-s-npm12>`: a deep N-well in place of an N-well.
   * :ref:`DT20 <hvt-s-dt20>`: a stepped plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 2245 µm.
   On each die :ref:`P1 <hvt-p1>` on this structure comes after every other
   breakdown sweep, because the oxide under its polysilicon plate may fail
   first. A failure that looks like a hard short is recorded apart from
   avalanche.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dpm12`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: the bottom limits. Above it by the gain that
   :ref:`NPM12 <hvt-s-npm12>` shows over :ref:`NT20 <hvt-s-nt20>`: the edge
   limits after all.

Limits
   The polysilicon lies on trench oxide at the well's voltage, as on
   :ref:`NP2 <hvt-s-np2>`. A failure of that oxide would look like a
   breakdown on the first sweep and like a short on the next.

.. list-table:: DPM12: predicted breakdown voltage by process
   :name: tab-hvt-sp-dpm12
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 31.0
     - 31.0 to 31.0
     - 26.3 to 38.8
     - 1.03 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dao1c0:

DAo1C0
------

.. figure:: hvt-s-DAo1C0.svg
   :name: fig-hvt-s-dao1c0
   :alt: Plan view and cross-section of DAo1C0: a deep N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; NAT overlapping the well edge by 1 µm.
         A Metal5 lead joins the well to a pad at 1790, 2245 µm.

   DAo1C0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DAo1C0.svg
   :name: fig-hvt-l-dao1c0
   :alt: Two views of DAo1C0 from above, drawn from the submission
         file. Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   DAo1C0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DAo1C0: drawn parameters and position
   :name: tab-hvt-s-dao1c0
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
   * - NAT layer
     - From 1 µm inside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with square corners and NAT over its edge: the vertex where
   no P-well can lie beside it. :numref:`fig-hvt-s-dao1c0` shows the
   structure and :numref:`tab-hvt-s-dao1c0` lists what is drawn.
   :numref:`fig-hvt-l-dao1c0` shows it in the submitted layout.

How it works
   NAT starts 1 µm inside the edge and follows the square outline, so the
   four 90° vertices face bare substrate. If the edge limited a deep N-well,
   the vertices would carry the highest field and fail first, as on
   :ref:`NC0 <hvt-s-nc0>`.

Compared with
   * :ref:`DC0 <hvt-s-dc0>`: NAT over the edge in place of none.
   * :ref:`DAo1 <hvt-s-dao1>`: four 90° vertices in place of eight of 135°.
   * :ref:`NA0p6C0 <hvt-s-na0p6c0>`: a deep N-well with NAT over its edge in place of an N-well
     with NAT from 0.6 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 2245 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dao1c0`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>` and :ref:`DC0 <hvt-s-dc0>`: neither the
   vertex nor the P-well beside it matters, and the bottom limits.

Limits
   The corner section is a cylinder of 1 µm radius, as for :ref:`NC0
   <hvt-s-nc0>`, so an edge-limited corner would read pessimistic. Whether
   the foundry accepts NAT here is not known, as for :ref:`DAo1
   <hvt-s-dao1>`.

.. list-table:: DAo1C0: predicted breakdown voltage by process
   :name: tab-hvt-sp-dao1c0
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 33.8
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.08 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 33.6
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 33.8
     - 32.3 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 32.9
     - –
     - –
     - –
   * - BD
     - 32.4
     - 33.6
     - 32.4 to 32.4
     - 27.5 to 40.5
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dt5:

DT5
---

.. figure:: hvt-s-DT5.svg
   :name: fig-hvt-s-dt5
   :alt: Plan view and cross-section of DT5: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 5 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 290,
         3745 µm.

   DT5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DT5.svg
   :name: fig-hvt-l-dt5
   :alt: Two views of DT5 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   DT5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DT5: drawn parameters and position
   :name: tab-hvt-s-dt5
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 5 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with its P+ ring 5 µm away: the second step of the
   ring-distance series 2.6 µm, 5 µm, 10 µm and 20 µm.
   :numref:`fig-hvt-s-dt5` shows the structure and :numref:`tab-hvt-s-dt5`
   lists what is drawn. :numref:`fig-hvt-l-dt5` shows it in the submitted
   layout.

How it works
   If the edge held the voltage, its depletion region would spread several
   micrometres along the surface before breakdown, and a ring at 5 µm would
   stop it. If the bottom fails first, the region at the edge never needs
   that room.

Compared with
   * :ref:`DT2p6 <hvt-s-dt2p6>`: the ring is at 5 µm in place of 2.6 µm.
   * :ref:`DT10 <hvt-s-dt10>`: the ring is at 5 µm in place of 10 µm.
   * :ref:`NT5 <hvt-s-nt5>`: a deep N-well in place of an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3745 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt5`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: the bottom limits at this distance too.
   Between :ref:`DT2p6 <hvt-s-dt2p6>` and :ref:`DT20 <hvt-s-dt20>`: the edge
   limits, and the series shows the distance at which the ring stops
   mattering.

Limits
   Under assumption A a generated P-well starts 1.5 µm from the edge and
   acts before the ring.

.. list-table:: DT5: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt5
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.0
     - 25.5 to 37.5
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dt10:

DT10
----

.. figure:: hvt-s-DT10.svg
   :name: fig-hvt-s-dt10
   :alt: Plan view and cross-section of DT10: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 10 µm outside it; nothing drawn in
         the termination zone. A Metal5 lead joins the well to a pad at 590,
         3745 µm.

   DT10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DT10.svg
   :name: fig-hvt-l-dt10
   :alt: Two views of DT10 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   DT10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DT10: drawn parameters and position
   :name: tab-hvt-s-dt10
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 856 µm² and 109.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 10 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A deep N-well with its P+ ring 10 µm away, between :ref:`DT5 <hvt-s-dt5>`
   and the reference :ref:`DT20 <hvt-s-dt20>`. :numref:`fig-hvt-s-dt10`
   shows the structure and :numref:`tab-hvt-s-dt10` lists what is drawn.
   :numref:`fig-hvt-l-dt10` shows it in the submitted layout.

How it works
   Ten micrometres is wider than the depletion region of an edge that fails
   near 30 V in substrate of the estimated doping. A value equal to
   :ref:`DT20 <hvt-s-dt20>` is expected whether the edge or the bottom
   limits.

Compared with
   * :ref:`DT5 <hvt-s-dt5>`: the ring is at 10 µm in place of 5 µm.
   * :ref:`DT20 <hvt-s-dt20>`: the ring is at 10 µm in place of 20 µm.
   * :ref:`NT10 <hvt-s-nt10>`: a deep N-well in place of an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3745 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`DT20 <hvt-s-dt20>`: the series has reached its end. Lower: the
   depletion region at the edge is wider than a flat junction's, and the
   edge limits.

Limits
   It tells little on its own; with :ref:`DT2p6 <hvt-s-dt2p6>` and :ref:`DT5
   <hvt-s-dt5>` it closes the series. It also stands in for :ref:`DT20
   <hvt-s-dt20>` where the copies are lost and its prediction is the same.

.. list-table:: DT10: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt10
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.4
     - 30.0
     - 30.0 to 30.0
     - 25.5 to 37.5
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.4
     - 31.0
     - 31.0 to 31.0
     - 26.3 to 38.8
     - 0.99 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.4
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dt20c:

DT20c
-----

.. figure:: hvt-s-DT20c.svg
   :name: fig-hvt-s-dt20c
   :alt: Plan view and cross-section of DT20c: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; nothing drawn in
         the termination zone. A Metal5 lead joins the well to a pad at
         1490, 3895 µm.

   DT20c in plan view and in cross-section.

.. list-table:: DT20c: drawn parameters and position
   :name: tab-hvt-s-dt20c
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A third copy of the reference deep N-well, in the north half of the die,
   about 2.3 mm from :ref:`DT20 <hvt-s-dt20>`. :numref:`fig-hvt-s-dt20c`
   shows the structure and :numref:`tab-hvt-s-dt20c` lists what is drawn.
   Its layout is that of :ref:`DT20 <hvt-s-dt20>`, shape for shape, shown in
   :numref:`fig-hvt-l-dt20`.

How it works
   The drawing is identical to :ref:`DT20 <hvt-s-dt20>`. The three copies
   stand near the south edge, in the middle and in the north half, so they
   span most of the die's 5 mm length.

Compared with
   * :ref:`DT20 <hvt-s-dt20>`: nothing but the position on the die.
   * :ref:`DT20b <hvt-s-dt20b>`: nothing but the position on the die.
   * :ref:`NT20d <hvt-s-nt20d>`: the same check on an N-well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3895 µm.
   Swept with the same settings as :ref:`DT20 <hvt-s-dt20>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dt20c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of :ref:`DT20 <hvt-s-dt20>`, :ref:`DT20b <hvt-s-dt20b>` and this
   copy is the reference of every deep N-well. The analysis also reports the
   median over the dies of this copy over :ref:`DT20 <hvt-s-dt20>` on the
   same die. A breakdown at the bottom depends on implant doses, so a ratio
   away from 1 that the other far copies share points to an implant that
   varies along the die.

Limits
   Three points on one die show a trend along it, but cannot tell a smooth
   gradient from a local defect.

.. list-table:: DT20c: predicted breakdown voltage by process
   :name: tab-hvt-sp-dt20c
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.3
     - 30.3
     - 30.3 to 30.3
     - 25.8 to 37.9
     - 1.01 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.3
     - 30.4
     - 30.4 to 30.4
     - 25.8 to 38.0
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dm1-6b:

DM1_6b
------

.. figure:: hvt-s-DM1_6b.svg
   :name: fig-hvt-s-dm1-6b
   :alt: Plan view and cross-section of DM1_6b: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 6
         µm. A Metal5 lead joins the well to a pad at 890, 4345 µm.

   DM1_6b in plan view and in cross-section.

.. list-table:: DM1_6b: drawn parameters and position
   :name: tab-hvt-s-dm1-6b
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - Column 3 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`DM1_6 <hvt-s-dm1-6>`, far from the first: the
   spread of the deep N-well with a plate. :numref:`fig-hvt-s-dm1-6b` shows
   the structure and :numref:`tab-hvt-s-dm1-6b` lists what is drawn. Its
   layout is that of :ref:`DM1_6 <hvt-s-dm1-6>`, shape for shape, shown in
   :numref:`fig-hvt-l-dm1-6`.

How it works
   The drawing is identical to :ref:`DM1_6 <hvt-s-dm1-6>`. If the bottom
   limits, the plated well equals the plain one everywhere on the die, and
   the two copies give that equality at two places.

Compared with
   * :ref:`DM1_6 <hvt-s-dm1-6>`: nothing but the position on the die: about 2.6 mm north of it.
   * :ref:`DT20c <hvt-s-dt20c>`: a Metal1 plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 4345 µm.
   Swept with the same settings as :ref:`DM1_6 <hvt-s-dm1-6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dm1-6b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis reports the median over the dies of this copy over :ref:`DM1_6
   <hvt-s-dm1-6>` on the same die, which agrees within 15 %. A ratio on the
   same side of 1 as that of :ref:`DT20c <hvt-s-dt20c>` over :ref:`DT20
   <hvt-s-dt20>` is a gradient of the deep N-well itself, not of the plate.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: DM1_6b: predicted breakdown voltage by process
   :name: tab-hvt-sp-dm1-6b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 30.3
     - 30.3 to 31.3
     - 25.8 to 39.1
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`

.. _hvt-s-dao1b:

DAo1b
-----

.. figure:: hvt-s-DAo1b.svg
   :name: fig-hvt-s-dao1b
   :alt: Plan view and cross-section of DAo1b: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; NAT overlapping the
         well edge by 1 µm. A Metal5 lead joins the well to a pad at 1190,
         4345 µm.

   DAo1b in plan view and in cross-section.

.. list-table:: DAo1b: drawn parameters and position
   :name: tab-hvt-s-dao1b
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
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
     - From 1 µm inside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`DAo1 <hvt-s-dao1>`, far from the first: the spread
   of the deep N-well whose edge NAT clears. :numref:`fig-hvt-s-dao1b` shows
   the structure and :numref:`tab-hvt-s-dao1b` lists what is drawn. Its
   layout is that of :ref:`DAo1 <hvt-s-dao1>`, shape for shape, shown in
   :numref:`fig-hvt-l-dao1`.

How it works
   The drawing is identical to :ref:`DAo1 <hvt-s-dao1>`. NAT over the edge
   removes any dependence on a generated P-well, so the remaining spread is
   that of the deep implant alone.

Compared with
   * :ref:`DAo1 <hvt-s-dao1>`: nothing but the position on the die: about 2.6 mm north of it.
   * :ref:`DT20c <hvt-s-dt20c>`: NAT over the edge in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 4345 µm.
   Swept with the same settings as :ref:`DAo1 <hvt-s-dao1>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dao1b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis reports the median over the dies of this copy over :ref:`DAo1
   <hvt-s-dao1>` on the same die. A spread smaller than that of :ref:`DT20
   <hvt-s-dt20>` and its copies would point to the generated P-well as a
   source of spread on the plain deep N-well.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: DAo1b: predicted breakdown voltage by process
   :name: tab-hvt-sp-dao1b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AnL
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.04 of :ref:`DT20 <hvt-s-dt20>`
   * - AD, AnD
     - 32.3
     - 30.4
     - 30.4 to 30.4
     - 25.8 to 38.0
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BL
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - BD
     - 32.3
     - 30.4
     - 30.4 to 30.4
     - 25.8 to 38.0
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`

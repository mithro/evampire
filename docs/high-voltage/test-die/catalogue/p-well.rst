.. _hvt-g-p-well:

Drawn P-well
============

A drawn P-well stands in for the P-well that the foundry may generate, at a
distance that the layout sets.

The group has 11 structures: :ref:`NW0b <hvt-s-nw0b>`, :ref:`NW0
<hvt-s-nw0>`, :ref:`NW1p5 <hvt-s-nw1p5>`, :ref:`NW3 <hvt-s-nw3>`, :ref:`NW6
<hvt-s-nw6>`, :ref:`NW2 <hvt-s-nw2>`, :ref:`NW10 <hvt-s-nw10>`, :ref:`NW0c
<hvt-s-nw0c>`, :ref:`NW1p5b <hvt-s-nw1p5b>`, :ref:`NW3b <hvt-s-nw3b>`,
:ref:`NW6b <hvt-s-nw6b>`.

Mechanism
---------

A P-well is assumed to be about a hundred times more heavily doped than the
substrate, so the depletion region enters it by only a fraction of a
micrometre. A P-well at a distance from the well edge therefore holds the
depletion region to about that distance, and the field at the edge rises to
its limit at a lower voltage.

Expected results
----------------

If the foundry already generates P-well against every N-well, the drawn one
changes nothing and every member equals :ref:`NT20 <hvt-s-nt20>`. If it does
not, the breakdown voltage rises with the distance, 0 µm to 10 µm, and
reaches the :ref:`NT20 <hvt-s-nt20>` value where the P-well stops mattering.
:numref:`fig-hvt-g-p-well` shows the trend that the simulation predicts.

.. figure:: hvt-g-pwell.svg
   :name: fig-hvt-g-p-well
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the distance at which the
         drawn P-well starts, from 0 µm to 10 µm, one curve per process,
         with dashed lines at the published 14 V and at 57 V and an open
         triangle where a sweep ended without breakdown. The structures of
         the group are NW0b, NW0, NW1p5, NW3, NW6, NW2, NW10, NW0c, NW1p5b,
         NW3b, NW6b. The plotted values are those of the tables in the
         entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

Under assumption A the group shows nothing beyond :ref:`NT20 <hvt-s-nt20>`,
and :ref:`NW0 <hvt-s-nw0>` with its copies :ref:`NW0b <hvt-s-nw0b>` and
:ref:`NW0c <hvt-s-nw0c>` becomes the reference that every N-well is divided
by. The doping of the drawn P-well is not published, so the distance at
which it stops mattering is known only from the simulation's assumed
profile.

.. _hvt-s-nw0b:

NW0b
----

.. figure:: hvt-s-NW0b.svg
   :name: fig-hvt-s-nw0b
   :alt: Plan view and cross-section of NW0b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 0 µm. A
         Metal5 lead joins the well to a pad at 890, 895 µm.

   NW0b in plan view and in cross-section.

.. list-table:: NW0b: drawn parameters and position
   :name: tab-hvt-s-nw0b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NW0 <hvt-s-nw0>`, the reference of the ratios when
   P-well lies against every N-well. :numref:`fig-hvt-s-nw0b` shows the
   structure and :numref:`tab-hvt-s-nw0b` lists what is drawn. Its layout is
   that of :ref:`NW0 <hvt-s-nw0>`, shape for shape, shown in
   :numref:`fig-hvt-l-nw0`.

How it works
   The drawing is identical to :ref:`NW0 <hvt-s-nw0>`. Under assumption A
   every N-well structure is divided by the mean of :ref:`NW0 <hvt-s-nw0>`,
   this copy and :ref:`NW0c <hvt-s-nw0c>`, so the reference carries the
   spread of three sites, not one.

Compared with
   * :ref:`NW0 <hvt-s-nw0>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: the same check on a plain well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 895 µm.
   Swept with the same settings as :ref:`NW0 <hvt-s-nw0>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw0b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of the three copies is the reference under A. Under B it is not a
   reference: :ref:`NW0 <hvt-s-nw0>` then lies in the other regime from the
   wells it would divide.

Limits
   It stands in the same row as :ref:`NW0 <hvt-s-nw0>`, so the two show the
   spread between neighbours; :ref:`NW0c <hvt-s-nw0c>` shows it across the
   die.

.. list-table:: NW0b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw0b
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
     - 17.8
     - 18.0
     - 17.7 to 17.8
     - 12.4 to 20.5
     - 0.27, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 17.7
     - 17.9
     - –
     - –
     - –
   * - BD
     - 17.8
     - 18.0
     - 17.8 to 17.8
     - 12.5 to 20.5
     - 0.28, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw0:

NW0
---

.. figure:: hvt-s-NW0.svg
   :name: fig-hvt-s-nw0
   :alt: Plan view and cross-section of NW0: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 0 µm. A
         Metal5 lead joins the well to a pad at 1790, 895 µm.

   NW0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW0.svg
   :name: fig-hvt-l-nw0
   :alt: Two views of NW0 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NW0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW0: drawn parameters and position
   :name: tab-hvt-s-nw0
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Reproduces on purpose the junction suspected of setting the published 14
   V: an N-well touching a P-well. :numref:`fig-hvt-s-nw0` shows the
   structure and :numref:`tab-hvt-s-nw0` lists what is drawn.
   :numref:`fig-hvt-l-nw0` shows it in the submitted layout.

How it works
   Both sides of the junction are heavily doped at the surface, so the
   depletion region is a fraction of a micrometre wide on each side. The
   field reaches its limit after a few volts, at the surface, along the
   whole edge.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a drawn P-well against the edge in place of none.
   * :ref:`NW1p5 <hvt-s-nw1p5>`: the P-well starts at 0 µm in place of 1.5 µm.
   * :ref:`NW0V <hvt-s-nw0v>`: the 3.3 V area in place of the 6 V area.
   * :ref:`NW0b <hvt-s-nw0b>`: nothing: a second copy.
   * :ref:`NW0c <hvt-s-nw0c>`: nothing: a third copy, near the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 895 µm.
   Swept again at 85 °C. The knee is expected early and sharp.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw0`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: the foundry already puts P-well against a
   plain well. Far below :ref:`NT20 <hvt-s-nt20>`: it does not, and this
   junction is what the published value describes.

Limits
   If the drawn and a generated P-well overlap, the layout cannot tell
   whether the implant is applied once or the doping is the same.

.. list-table:: NW0: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw0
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
     - 1 (reference)
   * - BL
     - 17.8
     - 18.0
     - 17.7 to 17.8
     - 12.4 to 20.5
     - 0.27, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 17.7
     - 17.9
     - –
     - –
     - –
   * - BD
     - 17.8
     - 18.0
     - 17.8 to 17.8
     - 12.5 to 20.5
     - 0.28, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw1p5:

NW1p5
-----

.. figure:: hvt-s-NW1p5.svg
   :name: fig-hvt-s-nw1p5
   :alt: Plan view and cross-section of NW1p5: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 1.5 µm.
         A Metal5 lead joins the well to a pad at 290, 1045 µm.

   NW1p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW1p5.svg
   :name: fig-hvt-l-nw1p5
   :alt: Two views of NW1p5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; a drawn P-well outside it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NW1p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW1p5: drawn parameters and position
   :name: tab-hvt-s-nw1p5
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
     - From 1.5 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Tests whether 1.5 µm of clearance from a P-well is enough for an N-well.
   It is the clearance the rules give a deep N-well.
   :numref:`fig-hvt-s-nw1p5` shows the structure and
   :numref:`tab-hvt-s-nw1p5` lists what is drawn. :numref:`fig-hvt-l-nw1p5`
   shows it in the submitted layout.

How it works
   The depletion region crosses the 1.5 µm of substrate at a moderate
   voltage and then meets the P-well, where it stops. From there the field
   at the well edge rises with every further volt as it would against a
   wall.

Compared with
   * :ref:`NW0 <hvt-s-nw0>`: the P-well starts at 1.5 µm in place of 0 µm.
   * :ref:`NW2 <hvt-s-nw2>`: the P-well starts at 1.5 µm in place of 2 µm.
   * :ref:`NT1 <hvt-s-nt1>`: a P-well in place of a P+ ring at a similar distance.
   * :ref:`NW1p5b <hvt-s-nw1p5b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1045 µm.
   Its point in the P-well series is the mean of this structure and
   :ref:`NW1p5b <hvt-s-nw1p5b>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw1p5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Well
   above :ref:`NW0 <hvt-s-nw0>` and below :ref:`NT20 <hvt-s-nt20>`: a P-well
   this close costs part of the voltage, and a generated P-well kept 1.5 µm
   away would too.

Limits
   The gap is set by two mask edges that are aligned separately, so its true
   width varies from die to die by the alignment error. The copy, 3 mm away,
   shows whether that error changes across the die.

.. list-table:: NW1p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw1p5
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
     - 52.4
     - 51.3
     - 51.3 to 51.9
     - 43.6 to 64.9
     - 0.76 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 52.6
     - 51.9
     - –
     - –
     - –
   * - BD
     - 52.3
     - 51.0
     - 51.0 to 51.0
     - 43.4 to 63.8
     - 0.81 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw3:

NW3
---

.. figure:: hvt-s-NW3.svg
   :name: fig-hvt-s-nw3
   :alt: Plan view and cross-section of NW3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 3 µm. A
         Metal5 lead joins the well to a pad at 590, 1045 µm.

   NW3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW3.svg
   :name: fig-hvt-l-nw3
   :alt: Two views of NW3 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NW3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW3: drawn parameters and position
   :name: tab-hvt-s-nw3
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
     - From 3 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Locates the distance at which a P-well stops lowering the breakdown
   voltage. :numref:`fig-hvt-s-nw3` shows the structure and
   :numref:`tab-hvt-s-nw3` lists what is drawn. :numref:`fig-hvt-l-nw3`
   shows it in the submitted layout.

How it works
   Three micrometres is a little less than the width the depletion region
   needs at the plain well's breakdown voltage. The P-well stops the region
   only near the end of the sweep, so little of the voltage is lost.

Compared with
   * :ref:`NW2 <hvt-s-nw2>`: the P-well starts at 3 µm in place of 2 µm.
   * :ref:`NW6 <hvt-s-nw6>`: the P-well starts at 3 µm in place of 6 µm.
   * :ref:`NW3b <hvt-s-nw3b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1045 µm.
   Its point in the P-well series is the mean of this structure and
   :ref:`NW3b <hvt-s-nw3b>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw3`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Close
   to :ref:`NT20 <hvt-s-nt20>`: a clearance of 3 µm recovers most of the
   plain well's voltage.

Limits
   Its difference from :ref:`NW6 <hvt-s-nw6>` is expected to be small, of
   the order of the spread between dies.

.. list-table:: NW3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw3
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
     - 17.7 to 17.9
     - 12.4 to 20.6
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - ALhi
     - 17.9
     - –
     - –
     - –
     - –
   * - BL
     - 72.1
     - 65.3
     - 59.8 to 72.9
     - 50.8 to 91.1
     - 0.97 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 65.5
     - 59.8
     - –
     - –
     - –
   * - BLlo
     - 81.2
     - 72.9
     - –
     - –
     - –
   * - BLq
     - 74.5
     - 67.5
     - –
     - –
     - –
   * - BLq3
     - 78.7
     - 71.6
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 58.8 to 62.9
     - 50.0 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BDhi
     - 62.9
     - 58.8
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 62.5
     - –
     - –
     - –

.. _hvt-s-nw6:

NW6
---

.. figure:: hvt-s-NW6.svg
   :name: fig-hvt-s-nw6
   :alt: Plan view and cross-section of NW6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 6 µm. A
         Metal5 lead joins the well to a pad at 890, 1045 µm.

   NW6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW6.svg
   :name: fig-hvt-l-nw6
   :alt: Two views of NW6 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NW6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW6: drawn parameters and position
   :name: tab-hvt-s-nw6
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
     - From 6 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Confirms that a P-well 6 µm away no longer matters.
   :numref:`fig-hvt-s-nw6` shows the structure and :numref:`tab-hvt-s-nw6`
   lists what is drawn. :numref:`fig-hvt-l-nw6` shows it in the submitted
   layout.

How it works
   Six micrometres is wider than the depletion region at the plain well's
   breakdown voltage. The region never reaches the P-well, and the well
   breaks down as if the P-well were absent.

Compared with
   * :ref:`NW3 <hvt-s-nw3>`: the P-well starts at 6 µm in place of 3 µm.
   * :ref:`NW10 <hvt-s-nw10>`: the P-well starts at 6 µm in place of 10 µm.
   * :ref:`NT20 <hvt-s-nt20>`: a P-well from 6 µm in place of none.
   * :ref:`NW6b <hvt-s-nw6b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1045 µm.
   Its point in the P-well series is the mean of this structure and
   :ref:`NW6b <hvt-s-nw6b>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw6`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: 6 µm is a safe clearance. Higher than
   :ref:`NT20 <hvt-s-nt20>` while :ref:`NT20 <hvt-s-nt20>` is near 14 V:
   drawing a P-well keeps the generated one away, and a distant drawn P-well
   is itself a remedy.

Limits
   Only :ref:`NW10 <hvt-s-nw10>` has a P-well further away, so a value still
   below :ref:`NT20 <hvt-s-nt20>` there has no end point.

.. list-table:: NW6: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw6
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
     - 67.1
     - 67.1 to 70.3
     - 57.0 to 87.9
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw2:

NW2
---

.. figure:: hvt-s-NW2.svg
   :name: fig-hvt-s-nw2
   :alt: Plan view and cross-section of NW2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 2 µm. A
         Metal5 lead joins the well to a pad at 590, 3145 µm.

   NW2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW2.svg
   :name: fig-hvt-l-nw2
   :alt: Two views of NW2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NW2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW2: drawn parameters and position
   :name: tab-hvt-s-nw2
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
     - From 2 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A drawn P-well from 2 µm, between :ref:`NW1p5 <hvt-s-nw1p5>` and
   :ref:`NW3 <hvt-s-nw3>`. :numref:`fig-hvt-s-nw2` shows the structure and
   :numref:`tab-hvt-s-nw2` lists what is drawn. :numref:`fig-hvt-l-nw2`
   shows it in the submitted layout.

How it works
   The depletion region crosses the 2 µm of substrate and then stops against
   the P-well. Each step of the series moves the point in the sweep at which
   it stops, and so the voltage lost.

Compared with
   * :ref:`NW1p5 <hvt-s-nw1p5>`: the P-well starts at 2 µm in place of 1.5 µm.
   * :ref:`NW3 <hvt-s-nw3>`: the P-well starts at 2 µm in place of 3 µm.
   * :ref:`NT2 <hvt-s-nt2>`: a P-well in place of a P+ ring at the same distance.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw2`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. With
   :ref:`NW0 <hvt-s-nw0>`, :ref:`NW1p5 <hvt-s-nw1p5>`, :ref:`NW3
   <hvt-s-nw3>`, :ref:`NW6 <hvt-s-nw6>` and :ref:`NW10 <hvt-s-nw10>`, the
   breakdown voltage against the clearance a high-voltage well needs from
   P-well.

Limits
   As for :ref:`NW1p5 <hvt-s-nw1p5>`: the gap is set by two masks aligned
   separately.

.. list-table:: NW2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw2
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
     - 62.5
     - 58.9
     - 58.9 to 60.2
     - 50.1 to 75.2
     - 0.88 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 63.6
     - 60.2
     - –
     - –
     - –
   * - BD
     - 61.3
     - 58.1
     - 58.1 to 58.1
     - 49.4 to 72.6
     - 0.92 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw10:

NW10
----

.. figure:: hvt-s-NW10.svg
   :name: fig-hvt-s-nw10
   :alt: Plan view and cross-section of NW10: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 10 µm. A
         Metal5 lead joins the well to a pad at 890, 3145 µm.

   NW10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NW10.svg
   :name: fig-hvt-l-nw10
   :alt: Two views of NW10 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NW10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NW10: drawn parameters and position
   :name: tab-hvt-s-nw10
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
     - From 10 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A drawn P-well from 10 µm: the far end of the P-well series.
   :numref:`fig-hvt-s-nw10` shows the structure and :numref:`tab-hvt-s-nw10`
   lists what is drawn. :numref:`fig-hvt-l-nw10` shows it in the submitted
   layout.

How it works
   Ten micrometres is about twice the flat depletion width at the plain
   well's breakdown voltage. The region should never reach the P-well, and
   the well should break down as :ref:`NT20 <hvt-s-nt20>` does.

Compared with
   * :ref:`NW6 <hvt-s-nw6>`: the P-well starts at 10 µm in place of 6 µm.
   * :ref:`NT20 <hvt-s-nt20>`: a P-well from 10 µm in place of none.
   * :ref:`NT10 <hvt-s-nt10>`: a P-well in place of a P+ ring at the same distance.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: the series has an end point. Still below
   :ref:`NT20 <hvt-s-nt20>`: either a P-well acts from further than the
   depletion region reaches, which no picture predicts, or the drawn P-well
   brings generated P-well with it.

Limits
   Under assumption A it equals :ref:`NT20 <hvt-s-nt20>` like every member.

.. list-table:: NW10: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw10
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
     - 67.1
     - 67.1 to 70.3
     - 57.0 to 87.9
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw0c:

NW0c
----

.. figure:: hvt-s-NW0c.svg
   :name: fig-hvt-s-nw0c
   :alt: Plan view and cross-section of NW0c: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 0 µm. A
         Metal5 lead joins the well to a pad at 1790, 3745 µm.

   NW0c in plan view and in cross-section.

.. list-table:: NW0c: drawn parameters and position
   :name: tab-hvt-s-nw0c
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The third copy of :ref:`NW0 <hvt-s-nw0>`, near the north of the die.
   :numref:`fig-hvt-s-nw0c` shows the structure and :numref:`tab-hvt-s-nw0c`
   lists what is drawn. Its layout is that of :ref:`NW0 <hvt-s-nw0>`, shape
   for shape, shown in :numref:`fig-hvt-l-nw0`.

How it works
   The drawing is identical to :ref:`NW0 <hvt-s-nw0>`. Under assumption A
   the mean of :ref:`NW0 <hvt-s-nw0>`, :ref:`NW0b <hvt-s-nw0b>` and this
   copy is the reference of every N-well, so the reference spans the die. A
   gradient along the die, in implant dose or oxide thickness, would move
   every far copy the same way against its original, and the pairs further
   apart the most. Random spread scatters the ratios both ways. The report
   gives the median over the dies of this copy over :ref:`NW0 <hvt-s-nw0>`
   on the same die, which agrees within 15 %.

Compared with
   * :ref:`NW0 <hvt-s-nw0>`: nothing but the position on the die.
   * :ref:`NW0b <hvt-s-nw0b>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3745 µm.
   Swept with the same settings as :ref:`NW0 <hvt-s-nw0>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw0c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   junction of two heavily doped wells depends on implant doses, not on
   substrate doping, so a gradient seen here and not in the plain wells
   points to the P-well implant.

Limits
   As for :ref:`NW0 <hvt-s-nw0>`.

.. list-table:: NW0c: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw0c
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
     - 17.8
     - 18.0
     - 17.7 to 17.8
     - 12.4 to 20.5
     - 0.27, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 17.7
     - 17.9
     - –
     - –
     - –
   * - BD
     - 17.8
     - 18.0
     - 17.8 to 17.8
     - 12.5 to 20.5
     - 0.28, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw1p5b:

NW1p5b
------

.. figure:: hvt-s-NW1p5b.svg
   :name: fig-hvt-s-nw1p5b
   :alt: Plan view and cross-section of NW1p5b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 1.5 µm.
         A Metal5 lead joins the well to a pad at 590, 4195 µm.

   NW1p5b in plan view and in cross-section.

.. list-table:: NW1p5b: drawn parameters and position
   :name: tab-hvt-s-nw1p5b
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
     - From 1.5 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NW1p5 <hvt-s-nw1p5>`, near the north of the die.
   :numref:`fig-hvt-s-nw1p5b` shows the structure and
   :numref:`tab-hvt-s-nw1p5b` lists what is drawn. Its layout is that of
   :ref:`NW1p5 <hvt-s-nw1p5>`, shape for shape, shown in
   :numref:`fig-hvt-l-nw1p5`.

How it works
   The drawing is identical to :ref:`NW1p5 <hvt-s-nw1p5>`. The 1.5 µm gap is
   set by two masks aligned separately, so a change of alignment across the
   die moves it. A gradient along the die, in implant dose or oxide
   thickness, would move every far copy the same way against its original,
   and the pairs further apart the most. Random spread scatters the ratios
   both ways. The report gives the median over the dies of this copy over
   :ref:`NW1p5 <hvt-s-nw1p5>` on the same die, which agrees within 15 %.

Compared with
   * :ref:`NW1p5 <hvt-s-nw1p5>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 4195 µm.
   Swept with the same settings as :ref:`NW1p5 <hvt-s-nw1p5>` and in the
   same session. Its point in the P-well series is the mean of the two.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw1p5b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   ratio to :ref:`NW1p5 <hvt-s-nw1p5>` that differs from the far pairs of
   :ref:`NW3 <hvt-s-nw3>` and :ref:`NW6 <hvt-s-nw6>` points to alignment,
   which matters most at the narrowest gap.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NW1p5b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw1p5b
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
     - 52.4
     - 51.3
     - 51.3 to 51.9
     - 43.6 to 64.9
     - 0.76 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 52.6
     - 51.9
     - –
     - –
     - –
   * - BD
     - 52.3
     - 51.0
     - 51.0 to 51.0
     - 43.4 to 63.8
     - 0.81 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw3b:

NW3b
----

.. figure:: hvt-s-NW3b.svg
   :name: fig-hvt-s-nw3b
   :alt: Plan view and cross-section of NW3b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 3 µm. A
         Metal5 lead joins the well to a pad at 890, 4195 µm.

   NW3b in plan view and in cross-section.

.. list-table:: NW3b: drawn parameters and position
   :name: tab-hvt-s-nw3b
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
     - From 3 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NW3 <hvt-s-nw3>`, near the north of the die.
   :numref:`fig-hvt-s-nw3b` shows the structure and :numref:`tab-hvt-s-nw3b`
   lists what is drawn. Its layout is that of :ref:`NW3 <hvt-s-nw3>`, shape
   for shape, shown in :numref:`fig-hvt-l-nw3`.

How it works
   The drawing is identical to :ref:`NW3 <hvt-s-nw3>`. A gradient along the
   die, in implant dose or oxide thickness, would move every far copy the
   same way against its original, and the pairs further apart the most.
   Random spread scatters the ratios both ways. The report gives the median
   over the dies of this copy over :ref:`NW3 <hvt-s-nw3>` on the same die,
   which agrees within 15 %.

Compared with
   * :ref:`NW3 <hvt-s-nw3>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 4195 µm.
   Swept with the same settings as :ref:`NW3 <hvt-s-nw3>` and in the same
   session. Its point in the P-well series is the mean of the two.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw3b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. With
   :ref:`NW1p5b <hvt-s-nw1p5b>` and :ref:`NW6b <hvt-s-nw6b>` it repeats the
   P-well series in the north at three distances.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NW3b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw3b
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
     - 72.2
     - 65.3
     - 65.3 to 67.5
     - 55.5 to 84.4
     - 0.97 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 74.5
     - 67.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nw6b:

NW6b
----

.. figure:: hvt-s-NW6b.svg
   :name: fig-hvt-s-nw6b
   :alt: Plan view and cross-section of NW6b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; drawn P-well from 6 µm. A
         Metal5 lead joins the well to a pad at 1190, 4195 µm.

   NW6b in plan view and in cross-section.

.. list-table:: NW6b: drawn parameters and position
   :name: tab-hvt-s-nw6b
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
     - From 6 µm outside the well edge to 1 µm beyond the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NW6 <hvt-s-nw6>`, near the north of the die.
   :numref:`fig-hvt-s-nw6b` shows the structure and :numref:`tab-hvt-s-nw6b`
   lists what is drawn. Its layout is that of :ref:`NW6 <hvt-s-nw6>`, shape
   for shape, shown in :numref:`fig-hvt-l-nw6`.

How it works
   The drawing is identical to :ref:`NW6 <hvt-s-nw6>`. A gradient along the
   die, in implant dose or oxide thickness, would move every far copy the
   same way against its original, and the pairs further apart the most.
   Random spread scatters the ratios both ways. The report gives the median
   over the dies of this copy over :ref:`NW6 <hvt-s-nw6>` on the same die,
   which agrees within 15 %.

Compared with
   * :ref:`NW6 <hvt-s-nw6>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 4195 µm.
   Swept with the same settings as :ref:`NW6 <hvt-s-nw6>` and in the same
   session. Its point in the P-well series is the mean of the two.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw6b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. As
   for :ref:`NW3b <hvt-s-nw3b>`.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NW6b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw6b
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
     - 67.1
     - 67.1 to 70.3
     - 57.0 to 87.9
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

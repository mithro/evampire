.. _hvt-g-plain:

Plain N-wells
=============

The plain wells have nothing drawn between the well and the P+ ring. They
show what the process itself puts beside an N-well, and every other group is
read against them.

The group has 12 structures: :ref:`NT1 <hvt-s-nt1>`, :ref:`NT5 <hvt-s-nt5>`,
:ref:`NT20 <hvt-s-nt20>`, :ref:`NT20b <hvt-s-nt20b>`, :ref:`NT20L
<hvt-s-nt20l>`, :ref:`NT20c <hvt-s-nt20c>`, :ref:`NT10 <hvt-s-nt10>`,
:ref:`NT2 <hvt-s-nt2>`, :ref:`NT3 <hvt-s-nt3>`, :ref:`NT20d <hvt-s-nt20d>`,
:ref:`NT1b <hvt-s-nt1b>`, :ref:`NT5b <hvt-s-nt5b>`.

Mechanism
---------

A reverse-biased well empties the more lightly doped silicon beside it of
carriers. That depletion region widens with voltage, and the field at the
well's edge rises with it until avalanche starts. Anything that stops the
depletion region early forces the same voltage across less silicon, so the
field reaches its limit sooner. The P+ ring at 1 µm, 2 µm, 3 µm, 5 µm, 10 µm
and 20 µm is such a stop.

Expected results
----------------

If the foundry generates P-well against the well, every member breaks down
near the published 14 V, whatever its ring distance. If only substrate lies
beside the well, the values are much higher and fall only when the P+ ring
comes within reach, which the series locates between two of its steps. If a
deep P layer lies under the well, the values with a distant ring all stop at
the breakdown of the well's flat bottom. :ref:`NT20 <hvt-s-nt20>` and its
three copies, one of them in the northern half of the die, give the group 1
value as their mean. :numref:`fig-hvt-g-plain` shows the trend that the
simulation predicts.

.. figure:: hvt-g-surround.svg
   :name: fig-hvt-g-plain
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the distance from the well
         edge to the P+ ring, from 1 µm to 20 µm, one curve per process,
         with dashed lines at the published 14 V and at 57 V and an open
         triangle where a sweep ended without breakdown. The structures of
         the group are NT1, NT5, NT20, NT20b, NT20L, NT20c, NT10, NT2, NT3,
         NT20d, NT1b, NT5b. The plotted values are those of the tables in
         the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The Metal5 lead crosses the termination zone of every member, and only the
members with a wide lead vary it. The copies and the lead control have the
simulated section of :ref:`NT20 <hvt-s-nt20>`, because a two-dimensional
section cannot contain the lead or the position on the die.

.. _hvt-s-nt1:

NT1
---

.. figure:: hvt-s-NT1.svg
   :name: fig-hvt-s-nt1
   :alt: Plan view and cross-section of NT1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 1 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1790,
         745 µm.

   NT1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT1.svg
   :name: fig-hvt-l-nt1
   :alt: Two views of NT1 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT1: drawn parameters and position
   :name: tab-hvt-s-nt1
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
     - 2 µm wide, 1 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 3 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Tests whether a P+ region 1 µm from an N-well, with no P-well, is enough
   to explain the published 14 V. :numref:`fig-hvt-s-nt1` shows the
   structure and :numref:`tab-hvt-s-nt1` lists what is drawn.
   :numref:`fig-hvt-l-nt1` shows it in the submitted layout.

How it works
   The P+ ring is so heavily doped that the depletion region cannot enter
   it. With the ring 1 µm from the edge, the whole voltage falls across 1 µm
   of substrate, and the field reaches its limit at a far lower voltage than
   with a distant ring.

Compared with
   * :ref:`NT2 <hvt-s-nt2>`: the P+ ring is at 1 µm in place of 2 µm.
   * :ref:`NT5 <hvt-s-nt5>`: the P+ ring is at 1 µm in place of 5 µm.
   * :ref:`NW1p5 <hvt-s-nw1p5>`: a P+ ring in place of a P-well at a similar distance.
   * :ref:`NT1b <hvt-s-nt1b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 745 µm.
   The knee is expected well below that of the other plain wells, so a sweep
   that ends early is not a fault. Its value in the decision is the mean of
   this structure and :ref:`NT1b <hvt-s-nt1b>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt1`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   simulation gives two readings. Under A it equals the other plain wells,
   because P-well hides the ring. Under B it lies far below :ref:`NT20
   <hvt-s-nt20>` and well above the published 14 V
   (:numref:`tab-hvt-sp-nt1`). A value near 14 V here while the other plain
   wells are much higher would therefore disagree with the model, and would
   mean that a P+ region this close can produce the published value without
   any P-well. A value near the B prediction means it cannot. If every plain
   well is near 14 V, this structure adds nothing.

Limits
   Under assumption A the P-well reaches the well edge before the P+ ring
   does and hides the ring's effect.

.. list-table:: NT1: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt1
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
     - 40.5
     - 41.8
     - 39.8 to 40.5
     - 33.8 to 50.6
     - 0.60 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 39.8
     - 41.1
     - –
     - –
     - –
   * - BD
     - 40.7
     - 41.9
     - 40.7 to 40.7
     - 34.6 to 50.9
     - 0.65 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nt5:

NT5
---

.. figure:: hvt-s-NT5.svg
   :name: fig-hvt-s-nt5
   :alt: Plan view and cross-section of NT5: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 5 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 290, 895
         µm.

   NT5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT5.svg
   :name: fig-hvt-l-nt5
   :alt: Two views of NT5 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT5: drawn parameters and position
   :name: tab-hvt-s-nt5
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
     - 2 µm wide, 5 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Finds whether a P+ ring 5 µm away already limits the well.
   :numref:`fig-hvt-s-nt5` shows the structure and :numref:`tab-hvt-s-nt5`
   lists what is drawn. :numref:`fig-hvt-l-nt5` shows it in the submitted
   layout.

How it works
   In substrate doped at 3.5 × 10\ :sup:`15` cm\ :sup:`-3` a flat depletion
   region is about 5 µm wide at 70 V. If the region reaches the ring before
   avalanche, it can spread no further and the field rises faster from then
   on.

Compared with
   * :ref:`NT3 <hvt-s-nt3>`: the ring is at 5 µm in place of 3 µm.
   * :ref:`NT10 <hvt-s-nt10>`: the ring is at 5 µm in place of 10 µm.
   * :ref:`NT20 <hvt-s-nt20>`: the ring is at 5 µm in place of 20 µm.
   * :ref:`NT5b <hvt-s-nt5b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 895 µm. Its
   value in the decision is the mean of this structure and :ref:`NT5b
   <hvt-s-nt5b>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt5`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   value below :ref:`NT20 <hvt-s-nt20>` means the depletion region reaches 5
   µm before breakdown. An equal value means the region at the surface is
   shorter than under a flat junction. The simulation gives the equal value
   under B.

Limits
   Between 5 µm and 20 µm the series has only :ref:`NT10 <hvt-s-nt10>`, so
   the distance at which the ring stops mattering is located to within a
   step of 5 µm or 10 µm.

.. list-table:: NT5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt5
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
     - 79.9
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

.. _hvt-s-nt20:

NT20
----

.. figure:: hvt-s-NT20.svg
   :name: fig-hvt-s-nt20
   :alt: Plan view and cross-section of NT20: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 590, 895
         µm.

   NT20 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT20.svg
   :name: fig-hvt-l-nt20
   :alt: Two views of NT20 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT20 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT20: drawn parameters and position
   :name: tab-hvt-s-nt20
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The reference structure of the die: a plain N-well with the default
   dimensions, against which every termination is read.
   :numref:`fig-hvt-s-nt20` shows the structure and :numref:`tab-hvt-s-nt20`
   lists what is drawn. :numref:`fig-hvt-l-nt20` shows it in the submitted
   layout.

How it works
   Nothing is drawn in its 20 µm of termination zone, so what the process
   puts there decides the result: P-well against the edge, or bare
   substrate. In bare substrate the curved edge and the vertices concentrate
   the field and break down before the flat bottom, unless a deep P layer
   makes the bottom fail first.

Compared with
   * :ref:`NT20b <hvt-s-nt20b>`: nothing: a second copy elsewhere on the die.
   * :ref:`NT20c <hvt-s-nt20c>`: nothing: a third copy.
   * :ref:`NT20d <hvt-s-nt20d>`: nothing: a fourth copy, near the north of the die.
   * :ref:`NT20L <hvt-s-nt20l>`: the Metal5 lead is 6 µm wide in place of 30 µm.
   * :ref:`NT20V <hvt-s-nt20v>`: the 3.3 V area in place of the 6 V area.
   * :ref:`NT10 <hvt-s-nt10>`: the ring is at 20 µm in place of 10 µm.
   * :ref:`NH10 <hvt-s-nh10>`: a well 30 µm across in place of 20 µm.
   * :ref:`NC4 <hvt-s-nc4>`: a corner radius of 8 µm in place of 4 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 895 µm. It
   is swept in the first pass on each die, and again at 85 °C. The light of
   its avalanche is photographed on a copy, :ref:`NT20c <hvt-s-nt20c>` or
   :ref:`NT20d <hvt-s-nt20d>`, so that this well is not held in avalanche.
   The group 1 value that other groups are compared with is the mean of this
   structure and its three copies.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Near
   14 V: P-well lies against the well. Much higher: it does not, and the
   other groups then show what each termination gains.

Limits
   A single plain well cannot tell an edge that fails from a bottom that
   fails; the plates and rings do that, and the capacitance of :ref:`CVNA
   <hvt-s-cvna>` shows the deep layer directly.

.. list-table:: NT20: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20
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
     - 76.0
     - 67.1
     - 60.2 to 79.5
     - 51.2 to 99.4
     - 1 (reference)
   * - BLhi
     - 66.7
     - 60.2
     - –
     - –
     - –
   * - BLlo
     - 94.4
     - 79.5
     - –
     - –
     - –
   * - BLq
     - 79.9
     - 70.3
     - –
     - –
     - –
   * - BLq3
     - 86.2
     - 77.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 59.2 to 62.9
     - 50.3 to 78.6
     - 1 (reference)
   * - BDhi
     - 62.9
     - 59.2
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 62.5
     - –
     - –
     - –

.. _hvt-s-nt20b:

NT20b
-----

.. figure:: hvt-s-NT20b.svg
   :name: fig-hvt-s-nt20b
   :alt: Plan view and cross-section of NT20b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1190,
         1945 µm.

   NT20b in plan view and in cross-section.

.. list-table:: NT20b: drawn parameters and position
   :name: tab-hvt-s-nt20b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Gives the spread across one die: a second copy of the reference well,
   about 1.2 mm from the first. :numref:`fig-hvt-s-nt20b` shows the
   structure and :numref:`tab-hvt-s-nt20b` lists what is drawn. Its layout
   is that of :ref:`NT20 <hvt-s-nt20>`, shape for shape, shown in
   :numref:`fig-hvt-l-nt20`.

How it works
   The drawing is identical to :ref:`NT20 <hvt-s-nt20>`. Any difference
   between the two comes from the process varying across the die, or from
   the measurement not repeating.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: nothing but the position on the die.
   * :ref:`NT20d <hvt-s-nt20d>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1945 µm.
   Swept with the same settings as :ref:`NT20 <hvt-s-nt20>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   spread of the four copies is the smallest difference between any two
   structures that can be called real.

Limits
   It stands in the southern half of the die with :ref:`NT20 <hvt-s-nt20>`
   and :ref:`NT20c <hvt-s-nt20c>`; only :ref:`NT20d <hvt-s-nt20d>` lies in
   the northern half.

.. list-table:: NT20b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20b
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
     - 79.9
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

.. _hvt-s-nt20l:

NT20L
-----

.. figure:: hvt-s-NT20L.svg
   :name: fig-hvt-s-nt20l
   :alt: Plan view and cross-section of NT20L: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal5 lead 30 µm wide. A
         Metal5 lead joins the well to a pad at 1790, 1945 µm.

   NT20L in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT20L.svg
   :name: fig-hvt-l-nt20l
   :alt: Two views of NT20L from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NT20L in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT20L: drawn parameters and position
   :name: tab-hvt-s-nt20l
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 30 µm wide
   * - Site
     - Column 6 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether the Metal5 lead changes the junction it crosses.
   :numref:`fig-hvt-s-nt20l` shows the structure and
   :numref:`tab-hvt-s-nt20l` lists what is drawn. :numref:`fig-hvt-l-nt20l`
   shows it in the submitted layout.

How it works
   The lead is at the well's voltage, 5.76 µm above the silicon, and acts as
   a weak field plate over the strip it crosses. Here it is 30 µm wide in
   place of 6 µm, so it covers the whole east side of the well and both of
   that side's vertices.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a lead 30 µm wide in place of 6 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1945 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20l`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: leaving the lead out of the simulation costs
   nothing. Lower: the lead harms the junction, and every structure carries
   that harm over 6 µm.

Limits
   A lead that helps cannot show here, because the three sides it does not
   cover still break down at the unchanged voltage. The structure bounds the
   effect on a plain well only.

.. list-table:: NT20L: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20l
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
     - 79.9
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

.. _hvt-s-nt20c:

NT20c
-----

.. figure:: hvt-s-NT20c.svg
   :name: fig-hvt-s-nt20c
   :alt: Plan view and cross-section of NT20c: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 290,
         2095 µm.

   NT20c in plan view and in cross-section.

.. list-table:: NT20c: drawn parameters and position
   :name: tab-hvt-s-nt20c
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A third copy of the reference well. The plain well is one half of the
   breakdown ratio that bears on whether a deep P layer lies under N-wells.
   :numref:`fig-hvt-s-nt20c` shows the structure and
   :numref:`tab-hvt-s-nt20c` lists what is drawn. Its layout is that of
   :ref:`NT20 <hvt-s-nt20>`, shape for shape, shown in
   :numref:`fig-hvt-l-nt20`.

How it works
   The drawing is identical to :ref:`NT20 <hvt-s-nt20>`. Whether a plate
   raises the breakdown voltage is read from the plated wells divided by the
   plain ones. Four plain wells give a mean, and a spread to set against a
   predicted difference that is not much larger than the agreement limit.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: nothing but the position on the die.
   * :ref:`NM1_6b <hvt-s-nm1-6b>`: the plain half of the ratio, in place of the plated half.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 2095 µm.
   Swept with the same settings as :ref:`NT20 <hvt-s-nt20>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of the four plain wells is the denominator of the plate ratio.

Limits
   It stands in the southern half of the die, as :ref:`NT20 <hvt-s-nt20>`
   does, so only :ref:`NT20d <hvt-s-nt20d>` separates a gradient along the
   die from random variation.

.. list-table:: NT20c: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20c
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

.. _hvt-s-nt10:

NT10
----

.. figure:: hvt-s-NT10.svg
   :name: fig-hvt-s-nt10
   :alt: Plan view and cross-section of NT10: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 10 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 290,
         2245 µm.

   NT10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT10.svg
   :name: fig-hvt-l-nt10
   :alt: Two views of NT10 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT10: drawn parameters and position
   :name: tab-hvt-s-nt10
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
     - 2 µm wide, 10 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Puts the P+ ring 10 µm from the well, so that the distance at which the
   ring stops mattering is found between :ref:`NT5 <hvt-s-nt5>` and
   :ref:`NT20 <hvt-s-nt20>`. :numref:`fig-hvt-s-nt10` shows the structure
   and :numref:`tab-hvt-s-nt10` lists what is drawn.
   :numref:`fig-hvt-l-nt10` shows it in the submitted layout.

How it works
   In substrate doped at 3.5 × 10\ :sup:`15` cm\ :sup:`-3` a flat depletion
   region is about 5 µm wide at 70 V. Along the surface beside a curved edge
   it reaches further. If it reaches 10 µm before avalanche, the ring limits
   it; if not, the well holds what :ref:`NT20 <hvt-s-nt20>` holds.

Compared with
   * :ref:`NT5 <hvt-s-nt5>`: the P+ ring is at 10 µm in place of 5 µm.
   * :ref:`NT20 <hvt-s-nt20>`: the P+ ring is at 10 µm in place of 20 µm.
   * :ref:`NA0p6T10 <hvt-s-na0p6t10>`: no NAT in place of NAT, with the ring at 10 µm in both.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 2245 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: 10 µm of termination is enough and the ring
   check of :numref:`tab-hvt-inconclusive` passes for plain wells. The
   simulation gives that. Below :ref:`NT20 <hvt-s-nt20>`: the depletion
   region still reaches 10 µm, and the value at 20 µm may itself be a lower
   bound.

Limits
   As for :ref:`NT2 <hvt-s-nt2>`. No plain well has a ring beyond 20 µm.

.. list-table:: NT10: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt10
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
     - 79.9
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

.. _hvt-s-nt2:

NT2
---

.. figure:: hvt-s-NT2.svg
   :name: fig-hvt-s-nt2
   :alt: Plan view and cross-section of NT2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 2 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1190,
         3145 µm.

   NT2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT2.svg
   :name: fig-hvt-l-nt2
   :alt: Two views of NT2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT2: drawn parameters and position
   :name: tab-hvt-s-nt2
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
     - 2 µm wide, 2 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Puts the P+ ring 2 µm from the well, the second step of the ring-distance
   series. :numref:`fig-hvt-s-nt2` shows the structure and
   :numref:`tab-hvt-s-nt2` lists what is drawn. :numref:`fig-hvt-l-nt2`
   shows it in the submitted layout.

How it works
   The depletion region in the substrate meets the P+ ring after widening by
   2 µm. From then on the voltage falls across a fixed width of lightly
   doped silicon, as in a punch-through diode, and the field at the well
   edge rises faster with every further volt.

Compared with
   * :ref:`NT1 <hvt-s-nt1>`: the P+ ring is at 2 µm in place of 1 µm.
   * :ref:`NT3 <hvt-s-nt3>`: the P+ ring is at 2 µm in place of 3 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt2`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   B the steps :ref:`NT1 <hvt-s-nt1>`, this structure, :ref:`NT3
   <hvt-s-nt3>` and :ref:`NT5 <hvt-s-nt5>` trace the breakdown voltage
   against the width the depletion region may use. Under A all equal
   :ref:`NT20 <hvt-s-nt20>`, because P-well hides the ring.

Limits
   Under assumption A the P-well reaches the well edge before the P+ ring
   does and hides the ring's effect.

.. list-table:: NT2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt2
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
     - 65.3
     - 61.5
     - 61.5 to 63.1
     - 52.3 to 78.9
     - 0.92 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 67.4
     - 63.1
     - –
     - –
     - –
   * - BD
     - 62.5
     - 60.2
     - 60.2 to 60.2
     - 51.2 to 75.2
     - 0.96 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nt3:

NT3
---

.. figure:: hvt-s-NT3.svg
   :name: fig-hvt-s-nt3
   :alt: Plan view and cross-section of NT3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 3 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1490,
         3145 µm.

   NT3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT3.svg
   :name: fig-hvt-l-nt3
   :alt: Two views of NT3 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NT3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT3: drawn parameters and position
   :name: tab-hvt-s-nt3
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
     - 2 µm wide, 3 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Puts the P+ ring 3 µm from the well, between :ref:`NT2 <hvt-s-nt2>` and
   :ref:`NT5 <hvt-s-nt5>`. :numref:`fig-hvt-s-nt3` shows the structure and
   :numref:`tab-hvt-s-nt3` lists what is drawn. :numref:`fig-hvt-l-nt3`
   shows it in the submitted layout.

How it works
   Three micrometres is about the flat depletion width in the substrate at a
   few tens of volts. The ring therefore stops the region part-way through
   the sweep, and the breakdown voltage lies between those of the closer and
   the further rings.

Compared with
   * :ref:`NT2 <hvt-s-nt2>`: the P+ ring is at 3 µm in place of 2 µm.
   * :ref:`NT5 <hvt-s-nt5>`: the P+ ring is at 3 µm in place of 5 µm.
   * :ref:`NW3 <hvt-s-nw3>`: a P+ ring in place of a P-well at the same distance.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt3`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Against :ref:`NW3 <hvt-s-nw3>`: a P+ ring and a P-well at the same
   distance that give the same value show that the depletion region stops at
   either. A lower value here shows that the more heavily doped P+ costs
   more. The simulation gives a value a few per cent higher here, so that
   the P-well costs slightly more.

Limits
   As for :ref:`NT2 <hvt-s-nt2>`.

.. list-table:: NT3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt3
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
     - 74.3
     - 66.6
     - 66.6 to 69.1
     - 56.6 to 86.4
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 76.9
     - 69.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nt20d:

NT20d
-----

.. figure:: hvt-s-NT20d.svg
   :name: fig-hvt-s-nt20d
   :alt: Plan view and cross-section of NT20d: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1490,
         3745 µm.

   NT20d in plan view and in cross-section.

.. list-table:: NT20d: drawn parameters and position
   :name: tab-hvt-s-nt20d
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The fourth copy of the reference well, in the northern half of the die,
   about 3 mm from :ref:`NT20 <hvt-s-nt20>`. :numref:`fig-hvt-s-nt20d` shows
   the structure and :numref:`tab-hvt-s-nt20d` lists what is drawn. Its
   layout is that of :ref:`NT20 <hvt-s-nt20>`, shape for shape, shown in
   :numref:`fig-hvt-l-nt20`.

How it works
   The drawing is identical to :ref:`NT20 <hvt-s-nt20>`. The other three
   copies stand in the southern half. A gradient along the die, in implant
   dose or oxide thickness, would move every far copy the same way against
   its original, and the pairs further apart the most. Random spread
   scatters the ratios both ways. The report gives the median over the dies
   of this copy over :ref:`NT20 <hvt-s-nt20>` on the same die, which agrees
   within 15 %.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3745 µm.
   Swept with the same settings as :ref:`NT20 <hvt-s-nt20>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20d`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   group 1 value, against which every other group is read, is the mean of
   the four copies, so a gradient is averaged over the die and not taken at
   one end of it.

Limits
   One copy in the north gives the gradient at one point; the other far
   pairs show whether it is shared.

.. list-table:: NT20d: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20d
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

.. _hvt-s-nt1b:

NT1b
----

.. figure:: hvt-s-NT1b.svg
   :name: fig-hvt-s-nt1b
   :alt: Plan view and cross-section of NT1b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 1 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1790,
         4045 µm.

   NT1b in plan view and in cross-section.

.. list-table:: NT1b: drawn parameters and position
   :name: tab-hvt-s-nt1b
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
     - 2 µm wide, 1 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NT1 <hvt-s-nt1>`, near the north of the die, for
   the spread of a well limited by a close P+ ring. :numref:`fig-hvt-s-nt1b`
   shows the structure and :numref:`tab-hvt-s-nt1b` lists what is drawn. Its
   layout is that of :ref:`NT1 <hvt-s-nt1>`, shape for shape, shown in
   :numref:`fig-hvt-l-nt1`.

How it works
   The drawing is identical to :ref:`NT1 <hvt-s-nt1>`. The 1 µm between the
   well and the P+ ring is set by two mask edges, so the breakdown voltage
   depends on their alignment, which may vary across the die. A gradient
   along the die, in implant dose or oxide thickness, would move every far
   copy the same way against its original, and the pairs further apart the
   most. Random spread scatters the ratios both ways. The report gives the
   median over the dies of this copy over :ref:`NT1 <hvt-s-nt1>` on the same
   die, which agrees within 15 %.

Compared with
   * :ref:`NT1 <hvt-s-nt1>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 4045 µm.
   Swept with the same settings as :ref:`NT1 <hvt-s-nt1>` and in the same
   session. The value of NT1 in the decision is the mean of the two.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt1b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   ratio to :ref:`NT1 <hvt-s-nt1>` far from 1 that the other far pairs do
   not share points to the alignment of this gap.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NT1b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt1b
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
     - 40.5
     - 41.8
     - 39.8 to 40.5
     - 33.8 to 50.6
     - 0.60 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 39.8
     - 41.1
     - –
     - –
     - –
   * - BD
     - 40.7
     - 41.9
     - 40.7 to 40.7
     - 34.6 to 50.9
     - 0.65 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nt5b:

NT5b
----

.. figure:: hvt-s-NT5b.svg
   :name: fig-hvt-s-nt5b
   :alt: Plan view and cross-section of NT5b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 5 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 290,
         4195 µm.

   NT5b in plan view and in cross-section.

.. list-table:: NT5b: drawn parameters and position
   :name: tab-hvt-s-nt5b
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
     - 2 µm wide, 5 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NT5 <hvt-s-nt5>`, near the north of the die.
   :numref:`fig-hvt-s-nt5b` shows the structure and :numref:`tab-hvt-s-nt5b`
   lists what is drawn. Its layout is that of :ref:`NT5 <hvt-s-nt5>`, shape
   for shape, shown in :numref:`fig-hvt-l-nt5`.

How it works
   The drawing is identical to :ref:`NT5 <hvt-s-nt5>`. Whether the ring at 5
   µm limits the well depends on the substrate doping, which sets how far
   the depletion region reaches. A gradient along the die, in implant dose
   or oxide thickness, would move every far copy the same way against its
   original, and the pairs further apart the most. Random spread scatters
   the ratios both ways. The report gives the median over the dies of this
   copy over :ref:`NT5 <hvt-s-nt5>` on the same die, which agrees within 15
   %.

Compared with
   * :ref:`NT5 <hvt-s-nt5>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 4195 µm.
   Swept with the same settings as :ref:`NT5 <hvt-s-nt5>` and in the same
   session. The value of NT5 in the decision is the mean of the two.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt5b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   copy lower than :ref:`NT5 <hvt-s-nt5>` while the far copy of :ref:`NT20
   <hvt-s-nt20>` is not points to more heavily doped substrate in the north.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NT5b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt5b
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

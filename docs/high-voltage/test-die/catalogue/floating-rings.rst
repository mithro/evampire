.. _hvt-g-floating-rings:

Floating rings
==============

Floating rings are N-well rings round the well that connect to nothing.
These structures find the gap at which a ring starts to take voltage, and
what more rings add.

The group has 15 structures: :ref:`NR1_1p4 <hvt-s-nr1-1p4>`, :ref:`NR1_2
<hvt-s-nr1-2>`, :ref:`NR1_3 <hvt-s-nr1-3>`, :ref:`NR3_1p5 <hvt-s-nr3-1p5>`,
:ref:`NR3_2 <hvt-s-nr3-2>`, :ref:`NR3W1 <hvt-s-nr3w1>`, :ref:`NR3W3
<hvt-s-nr3w3>`, :ref:`NR5_1p4 <hvt-s-nr5-1p4>`, :ref:`NR5_2 <hvt-s-nr5-2>`,
:ref:`NR3M1 <hvt-s-nr3m1>`, :ref:`NR1_2L <hvt-s-nr1-2l>`, :ref:`NR2_2
<hvt-s-nr2-2>`, :ref:`NR3_3 <hvt-s-nr3-3>`, :ref:`NR1_2b <hvt-s-nr1-2b>`,
:ref:`NR3_2b <hvt-s-nr3-2b>`.

Mechanism
---------

The well's depletion region spreads outwards until it reaches ring 1. From
then on the ring's potential rises with the well's, a fixed step below it.
The well's own edge sees only that step. The rest of the voltage falls
between the ring's outer edge and the substrate, where the next ring repeats
the process.

Expected results
----------------

Under assumption A the P-well between well and ring fails before the ring
acts, and the members equal :ref:`NT20 <hvt-s-nt20>`. The simulation gives
one exception, :ref:`NR1_1p4 <hvt-s-nr1-1p4>`, a few volts higher. Under An
the same holds, since no member has NAT. Under B a ring raises the breakdown
voltage by an amount set by the gap, and a second ring raises it further. At
a first gap of 2 µm the simulation gives a third to a fifth ring nothing
more. With a deep P layer under the well, all stop at the plain well's
value. :numref:`fig-hvt-g-floating-rings` shows the trend that the
simulation predicts.

.. figure:: hvt-g-rings.svg
   :name: fig-hvt-g-floating-rings
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the gap from the well to
         ring 1, from 1.4 µm to 3 µm, with separate curves for one, three
         and five rings, one curve per process, with dashed lines at the
         published 14 V and at 57 V and an open triangle where a sweep ended
         without breakdown. The structures of the group are NR1_1p4, NR1_2,
         NR1_3, NR3_1p5, NR3_2, NR3W1, NR3W3, NR5_1p4, NR5_2, NR3M1, NR1_2L,
         NR2_2, NR3_3, NR1_2b, NR3_2b. The plotted values are those of the
         tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

Rule NW.2b forbids a gap below 1.4 µm. The simulation ends its ionisation
path at a ring, so the ring predictions are the weakest on the die. Under A,
:ref:`NR3_1p5 <hvt-s-nr3-1p5>` and :ref:`NR5_1p4 <hvt-s-nr5-1p4>` are not
resolved, and three five-ring cases with oxide charge gave no result; the
tables of the entries mark them. Rings under NAT are in the :doc:`group of
their own <nat-rings>`, and rings with a pad in the :doc:`contacted rings
<contacted-rings>`.

.. _hvt-s-nr1-1p4:

NR1_1p4
-------

.. figure:: hvt-s-NR1_1p4.svg
   :name: fig-hvt-s-nr1-1p4
   :alt: Plan view and cross-section of NR1_1p4: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; one floating ring 2
         µm wide, gap 1.4 µm. A Metal5 lead joins the well to a pad at 890,
         1495 µm.

   NR1_1p4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1_1p4.svg
   :name: fig-hvt-l-nr1-1p4
   :alt: Two views of NR1_1p4 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NR1_1p4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1_1p4: drawn parameters and position
   :name: tab-hvt-s-nr1-1p4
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
     - 2 µm wide, after a gap of 1.4 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One ring at the smallest gap the rules allow, 1.4 µm.
   :numref:`fig-hvt-s-nr1-1p4` shows the structure and
   :numref:`tab-hvt-s-nr1-1p4` lists what is drawn.
   :numref:`fig-hvt-l-nr1-1p4` shows it in the submitted layout.

How it works
   The depletion region crosses 1.4 µm within the first volts. The ring then
   follows the well so closely that the step between them is small. Its
   outer edge carries nearly the full voltage and is little better off than
   the well's own edge was.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: one ring at 1.4 µm in place of none.
   * :ref:`NR1_2 <hvt-s-nr1-2>`: a gap of 1.4 µm in place of 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1495 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1-1p4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Only
   a little above :ref:`NT20 <hvt-s-nt20>`: a ring this close moves the weak
   point outwards without relieving it.

Limits
   The gap is at the rule's minimum, so its width is the most sensitive of
   the series to how the two well edges print. Under assumption A it is the
   one ring structure that the simulation puts above :ref:`NT20
   <hvt-s-nt20>`, by a few volts.

.. list-table:: NR1_1p4: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1-1p4
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 21.8
     - –
     - 21.8 to 21.8
     - 15.3 to 25.1
     - 1.23 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 80.8
     - 74.7
     - 74.7 to 76.1
     - 63.5 to 95.1
     - 1.11 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 82.8
     - 76.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr1-2:

NR1_2
-----

.. figure:: hvt-s-NR1_2.svg
   :name: fig-hvt-s-nr1-2
   :alt: Plan view and cross-section of NR1_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm. A Metal5 lead joins the well to a pad at 1190, 1495
         µm.

   NR1_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1_2.svg
   :name: fig-hvt-l-nr1-2
   :alt: Two views of NR1_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NR1_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1_2: drawn parameters and position
   :name: tab-hvt-s-nr1-2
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One ring at a gap of 2 µm: the reference for the ring series.
   :numref:`fig-hvt-s-nr1-2` shows the structure and
   :numref:`tab-hvt-s-nr1-2` lists what is drawn. :numref:`fig-hvt-l-nr1-2`
   shows it in the submitted layout.

How it works
   The well's depletion region reaches the ring after a few volts. From then
   on the ring rises by most of every further volt on the well. The well's
   edge sees only the difference, and the ring's outer edge becomes the
   place that breaks down.

Compared with
   * :ref:`NR1_1p4 <hvt-s-nr1-1p4>`: a gap of 2 µm in place of 1.4 µm.
   * :ref:`NR1_3 <hvt-s-nr1-3>`: a gap of 2 µm in place of 3 µm.
   * :ref:`NR1S2 <hvt-s-nr1s2>`: no contact on the ring in place of one.
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: no NAT round the ring in place of NAT.
   * :ref:`NR2_2 <hvt-s-nr2-2>`: one ring in place of two.
   * :ref:`NR1_2b <hvt-s-nr1-2b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1495 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Well
   above :ref:`NT20 <hvt-s-nt20>`: one ring is a real termination.

Limits
   The ring's potential is not measured here; :ref:`NR1S2 <hvt-s-nr1s2>`
   does that.

.. list-table:: NR1_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1-2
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
     - 94.0
     - 89.8
     - 89.6 to 89.8
     - 76.2 to 112.2
     - 1.34 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.8
     - 89.6
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr1-3:

NR1_3
-----

.. figure:: hvt-s-NR1_3.svg
   :name: fig-hvt-s-nr1-3
   :alt: Plan view and cross-section of NR1_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 3 µm. A Metal5 lead joins the well to a pad at 1490, 1495
         µm.

   NR1_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1_3.svg
   :name: fig-hvt-l-nr1-3
   :alt: Two views of NR1_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NR1_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1_3: drawn parameters and position
   :name: tab-hvt-s-nr1-3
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
     - 2 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One ring at a gap of 3 µm. :numref:`fig-hvt-s-nr1-3` shows the structure
   and :numref:`tab-hvt-s-nr1-3` lists what is drawn.
   :numref:`fig-hvt-l-nr1-3` shows it in the submitted layout.

How it works
   The ring picks up later, so the step between well and ring is larger. The
   well's edge holds more of the voltage and the ring's outer edge less. The
   best gap is the one that makes both edges fail at the same voltage.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: a gap of 3 µm in place of 2 µm.
   * :ref:`NR1S3 <hvt-s-nr1s3>`: no contact on the ring in place of one.
   * :ref:`NR1S5 <hvt-s-nr1s5>`: a floating ring at 3 µm in place of a contacted one at 5 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1495 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NR1_2 <hvt-s-nr1-2>`: the best gap is 3 µm or more, and the
   floating potential of :ref:`NR1S5 <hvt-s-nr1s5>` under :ref:`P3 <hvt-p3>`
   shows whether it lies beyond. Below: it lies between 2 µm and 3 µm. The
   simulation puts the two within a few per cent of each other.

Limits
   No floating ring without a pad lies further out; the ring of :ref:`NR1S5
   <hvt-s-nr1s5>` is loaded by its pad and meter.

.. list-table:: NR1_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1-3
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
     - 96.4
     - 90.5
     - 90.5 to 92.0
     - 76.9 to 115.0
     - 1.35 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 97.7
     - 92.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3-1p5:

NR3_1p5
-------

.. figure:: hvt-s-NR3_1p5.svg
   :name: fig-hvt-s-nr3-1p5
   :alt: Plan view and cross-section of NR3_1p5: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 30 µm outside it; three floating
         rings 2 µm wide, gaps 1.5, 2, 2.5 µm. A Metal5 lead joins the well
         to a pad at 1790, 1495 µm.

   NR3_1p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3_1p5.svg
   :name: fig-hvt-l-nr3-1p5
   :alt: Two views of NR3_1p5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR3_1p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3_1p5: drawn parameters and position
   :name: tab-hvt-s-nr3-1p5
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
   * - Floating ring 1
     - 2 µm wide, after a gap of 1.5 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 2.5 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 8 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1495 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings with gaps of 1.5 µm, 2 µm and 2.5 µm.
   :numref:`fig-hvt-s-nr3-1p5` shows the structure and
   :numref:`tab-hvt-s-nr3-1p5` lists what is drawn.
   :numref:`fig-hvt-l-nr3-1p5` shows it in the submitted layout.

How it works
   Each ring picks up from the one inside it and passes the rest of the
   voltage outwards. The gaps widen outwards because each successive ring
   sits at a lower potential and its depletion region needs more room to
   reach the next.

Compared with
   * :ref:`NR1_1p4 <hvt-s-nr1-1p4>`: three rings in place of one, from a similar first gap.
   * :ref:`NR3_2 <hvt-s-nr3-2>`: gaps from 1.5 µm in place of from 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1495 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3-1p5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   the single rings: more rings share the voltage further.

Limits
   Its P+ ring is 30 µm from the well, further than that of :ref:`NT20
   <hvt-s-nt20>`.

.. list-table:: NR3_1p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3-1p5
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - > 16.7
     - –
     - –
     - –
     - –
   * - BL
     - 110.4
     - 107.3
     - 107.3 to 108.4
     - 91.2 to 135.5
     - 1.60 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 111.2
     - 108.4
     - –
     - –
     - –
   * - BD
     - 62.8
     - 62.8
     - 62.8 to 62.8
     - 53.4 to 78.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3-2:

NR3_2
-----

.. figure:: hvt-s-NR3_2.svg
   :name: fig-hvt-s-nr3-2
   :alt: Plan view and cross-section of NR3_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 2 µm
         wide, gaps 2, 2.5, 3 µm. A Metal5 lead joins the well to a pad at
         290, 1645 µm.

   NR3_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3_2.svg
   :name: fig-hvt-l-nr3-2
   :alt: Two views of NR3_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR3_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3_2: drawn parameters and position
   :name: tab-hvt-s-nr3-2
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
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings with gaps of 2 µm, 2.5 µm and 3 µm: the reference for the
   multi-ring structures. :numref:`fig-hvt-s-nr3-2` shows the structure and
   :numref:`tab-hvt-s-nr3-2` lists what is drawn. :numref:`fig-hvt-l-nr3-2`
   shows it in the submitted layout.

How it works
   The first gap is that of :ref:`NR1_2 <hvt-s-nr1-2>`, so ring 1 behaves as
   there. Rings 2 and 3 repeat its action at lower potentials, and the
   voltage falls in four steps between the well and the substrate.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: three rings in place of one.
   * :ref:`NR3_1p5 <hvt-s-nr3-1p5>`: gaps from 2 µm in place of from 1.5 µm.
   * :ref:`NR3W1 <hvt-s-nr3w1>`: rings 2 µm wide in place of 1 µm.
   * :ref:`NR3W3 <hvt-s-nr3w3>`: rings 2 µm wide in place of 3 µm.
   * :ref:`NR3M1 <hvt-s-nr3m1>`: no plate in place of a Metal1 plate.
   * :ref:`NR3_3 <hvt-s-nr3-3>`: gaps from 2 µm in place of from 3 µm.
   * :ref:`NAR3_2 <hvt-s-nar3-2>`: no NAT round the rings in place of NAT.
   * :ref:`NR3_2b <hvt-s-nr3-2b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1645 µm.
   Swept again at 85 °C.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NR1_2 <hvt-s-nr1-2>`: the outer rings take a share. The simulation
   gives the whole gain to ring 2: it predicts :ref:`NR2_2 <hvt-s-nr2-2>`
   equal to this structure.

Limits
   As for :ref:`NR3_1p5 <hvt-s-nr3-1p5>`.

.. list-table:: NR3_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3-2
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
     - 105.7
     - 101.4
     - 84.2 to 143.1
     - 71.6 to 178.9
     - 1.51 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 87.0
     - 84.2
     - –
     - –
     - –
   * - BLlo
     - > 150.0
     - 143.1
     - –
     - –
     - –
   * - BLq
     - 106.7
     - 102.8
     - –
     - –
     - –
   * - BLq3
     - 108.6
     - 105.3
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

.. _hvt-s-nr3w1:

NR3W1
-----

.. figure:: hvt-s-NR3W1.svg
   :name: fig-hvt-s-nr3w1
   :alt: Plan view and cross-section of NR3W1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 1 µm
         wide, gaps 2, 2.5, 3 µm. A Metal5 lead joins the well to a pad at
         590, 1645 µm.

   NR3W1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3W1.svg
   :name: fig-hvt-l-nr3w1
   :alt: Two views of NR3W1 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR3W1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3W1: drawn parameters and position
   :name: tab-hvt-s-nr3w1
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
   * - Floating ring 1
     - 1 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 1 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 1 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings only 1 µm wide: tests whether a ring needs width.
   :numref:`fig-hvt-s-nr3w1` shows the structure and
   :numref:`tab-hvt-s-nr3w1` lists what is drawn. :numref:`fig-hvt-l-nr3w1`
   shows it in the submitted layout.

How it works
   A ring is depleted from both its edges. At 1 µm wide, close to the
   narrowest well the process prints, the two depletion regions may meet.
   The ring then no longer has a neutral core to hold one potential, and
   acts as lightly doped silicon instead.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: rings 1 µm wide in place of 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 1645 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3w1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NR3_2 <hvt-s-nr3-2>`: narrow rings work and save area. Lower,
   which the simulation predicts by a few per cent: a ring needs a neutral
   core.

Limits
   A ring this narrow may print narrower still, or not join up round the
   corners.

.. list-table:: NR3W1: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3w1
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
     - 100.6
     - 95.4
     - 95.4 to 96.5
     - 81.1 to 120.6
     - 1.42 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 101.6
     - 96.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3w3:

NR3W3
-----

.. figure:: hvt-s-NR3W3.svg
   :name: fig-hvt-s-nr3w3
   :alt: Plan view and cross-section of NR3W3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 35 µm outside it; three floating rings 3 µm
         wide, gaps 2, 2.5, 3 µm. A Metal5 lead joins the well to a pad at
         890, 1645 µm.

   NR3W3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3W3.svg
   :name: fig-hvt-l-nr3w3
   :alt: Two views of NR3W3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR3W3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3W3: drawn parameters and position
   :name: tab-hvt-s-nr3w3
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
     - 2 µm wide, 35 µm from the well edge
   * - Floating ring 1
     - 3 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 3 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 3 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings 3 µm wide: the wide end of the ring-width check.
   :numref:`fig-hvt-s-nr3w3` shows the structure and
   :numref:`tab-hvt-s-nr3w3` lists what is drawn. :numref:`fig-hvt-l-nr3w3`
   shows it in the submitted layout.

How it works
   A wide ring keeps a neutral core at any voltage, and is one potential all
   round. The price is length: each ring adds 3 µm over which no voltage
   falls.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: rings 3 µm wide in place of 2 µm.
   * :ref:`NR3W1 <hvt-s-nr3w1>`: rings 3 µm wide in place of 1 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 1645 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3w3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NR3_2 <hvt-s-nr3-2>`: 2 µm is wide enough.

Limits
   Its P+ ring is 35 µm from the well, further than that of :ref:`NR3_2
   <hvt-s-nr3-2>`.

.. list-table:: NR3W3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3w3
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
     - 107.5
     - 103.6
     - 103.6 to 105.0
     - 88.1 to 131.2
     - 1.54 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 108.4
     - 105.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr5-1p4:

NR5_1p4
-------

.. figure:: hvt-s-NR5_1p4.svg
   :name: fig-hvt-s-nr5-1p4
   :alt: Plan view and cross-section of NR5_1p4: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 36 µm outside it; five floating rings
         2 µm wide, gaps 1.4, 1.7, 2, 2.4, 2.8 µm. A Metal5 lead joins the
         well to a pad at 1190, 1645 µm.

   NR5_1p4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR5_1p4.svg
   :name: fig-hvt-l-nr5-1p4
   :alt: Two views of NR5_1p4 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 5 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR5_1p4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR5_1p4: drawn parameters and position
   :name: tab-hvt-s-nr5-1p4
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
     - 2 µm wide, 36 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 1.4 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 1.7 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 4
     - 2 µm wide, after a gap of 2.4 µm
   * - Floating ring 5
     - 2 µm wide, after a gap of 2.8 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Five rings from the smallest gap: 1.4 µm, 1.7 µm, 2 µm, 2.4 µm and 2.8
   µm. :numref:`fig-hvt-s-nr5-1p4` shows the structure and
   :numref:`tab-hvt-s-nr5-1p4` lists what is drawn.
   :numref:`fig-hvt-l-nr5-1p4` shows it in the submitted layout.

How it works
   Five small steps in place of three larger ones. Each edge holds less, so
   the structure tolerates gaps that are not ideal, at the cost of 20 µm of
   termination.

Compared with
   * :ref:`NR3_1p5 <hvt-s-nr3-1p5>`: five rings in place of three, from a similar first gap.
   * :ref:`NR5_2 <hvt-s-nr5-2>`: gaps from 1.4 µm in place of from 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1645 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr5-1p4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   the three-ring structures: the fourth and fifth rings still take voltage.
   Equal to :ref:`NR3_1p5 <hvt-s-nr3-1p5>`, which the simulation predicts
   within its resolution: they do not.

Limits
   Its length makes it the structure most exposed to charge on the oxide
   between rings. Its P+ ring is 36 µm from the well, 15 µm beyond the last
   ring.

.. list-table:: NR5_1p4: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr5-1p4
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - > 12.2
     - –
     - –
     - –
     - –
   * - BL
     - 111.9
     - 109.4
     - 109.4 to 109.4
     - 93.0 to 136.8
     - 1.63 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - failed
     - failed
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr5-2:

NR5_2
-----

.. figure:: hvt-s-NR5_2.svg
   :name: fig-hvt-s-nr5-2
   :alt: Plan view and cross-section of NR5_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 40 µm outside it; five floating rings 2 µm
         wide, gaps 2, 2.5, 3, 3.5, 4 µm. A Metal5 lead joins the well to a
         pad at 1490, 1645 µm.

   NR5_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR5_2.svg
   :name: fig-hvt-l-nr5-2
   :alt: Two views of NR5_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 5 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR5_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR5_2: drawn parameters and position
   :name: tab-hvt-s-nr5-2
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
     - 2 µm wide, 40 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 3 µm
   * - Floating ring 4
     - 2 µm wide, after a gap of 3.5 µm
   * - Floating ring 5
     - 2 µm wide, after a gap of 4 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Five rings from a gap of 2 µm: with :ref:`NAR5_2 <hvt-s-nar5-2>`, the
   longest termination on the die, 25 µm of rings and gaps.
   :numref:`fig-hvt-s-nr5-2` shows the structure and
   :numref:`tab-hvt-s-nr5-2` lists what is drawn. :numref:`fig-hvt-l-nr5-2`
   shows it in the submitted layout.

How it works
   The gaps widen from 2 µm to 4 µm. The outer rings sit at low potentials,
   where a gap of 4 µm may be too wide for the depletion region to cross. A
   ring that is never reached takes no part.

Compared with
   * :ref:`NR5_1p4 <hvt-s-nr5-1p4>`: gaps from 2 µm in place of from 1.4 µm.
   * :ref:`NR3_2 <hvt-s-nr3-2>`: five rings in place of three.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1645 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr5-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NR3_2 <hvt-s-nr3-2>`, which the simulation predicts: the outer
   rings are never reached.

Limits
   Its P+ ring is 40 µm from the well, as far as on :ref:`NAR5_2
   <hvt-s-nar5-2>` and further than on any other structure.

.. list-table:: NR5_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr5-2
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
     - 105.7
     - 101.4
     - 101.4 to 101.4
     - 86.2 to 126.8
     - 1.51 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - failed
     - 102.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3m1:

NR3M1
-----

.. figure:: hvt-s-NR3M1.svg
   :name: fig-hvt-s-nr3m1
   :alt: Plan view and cross-section of NR3M1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 2 µm
         wide, gaps 2, 2.5, 3 µm; Metal1 plate to 3 µm. A Metal5 lead joins
         the well to a pad at 1790, 1645 µm.

   NR3M1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3M1.svg
   :name: fig-hvt-l-nr3m1
   :alt: Two views of NR3M1 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; Metal1 plate over the well edge; the Metal5 lead to
         the east. A red line from the centre to the east marks the
         cross-section.

   NR3M1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3M1: drawn parameters and position
   :name: tab-hvt-s-nr3m1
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
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 3 µm
   * - Metal1 plate
     - From the contact ring to 3 µm outside the edge; joined to the well
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 9 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1645 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings with a Metal1 plate over the first gap: rings and a plate
   combined. :numref:`fig-hvt-s-nr3m1` shows the structure and
   :numref:`tab-hvt-s-nr3m1` lists what is drawn. :numref:`fig-hvt-l-nr3m1`
   shows it in the submitted layout.

How it works
   The plate, joined to the well, extends 3 µm and covers the 2 µm gap and
   half of ring 1. It holds the surface of the first gap at a known
   potential, so charge on the oxide there cannot change when ring 1 picks
   up.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: a Metal1 plate of 3 µm in place of none.
   * :ref:`NM1_3 <hvt-s-nm1-3>`: three rings under and beyond the plate in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1645 µm.
   Three sweeps matter here: less walk-out than :ref:`NR3_2 <hvt-s-nr3-2>`
   is the plate's benefit.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3m1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NR3_2 <hvt-s-nr3-2>` with less walk-out: the plate stabilises
   the first gap without changing the breakdown.

Limits
   Only the first gap is covered, so charge over the outer gaps still acts.

.. list-table:: NR3M1: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3m1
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
     - 107.2
     - 103.6
     - 103.6 to 104.5
     - 88.1 to 130.6
     - 1.54 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 108.0
     - 104.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr1-2l:

NR1_2L
------

.. figure:: hvt-s-NR1_2L.svg
   :name: fig-hvt-s-nr1-2l
   :alt: Plan view and cross-section of NR1_2L: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm; Metal5 lead 30 µm wide. A Metal5 lead joins the
         well to a pad at 1490, 2095 µm.

   NR1_2L in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1_2L.svg
   :name: fig-hvt-l-nr1-2l
   :alt: Two views of NR1_2L from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; the Metal5 lead to the east. A red line from the centre to
         the east marks the cross-section.

   NR1_2L in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1_2L: drawn parameters and position
   :name: tab-hvt-s-nr1-2l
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 30 µm wide
   * - Site
     - Column 5 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether the Metal5 lead changes a well that has a floating ring.
   :numref:`fig-hvt-s-nr1-2l` shows the structure and
   :numref:`tab-hvt-s-nr1-2l` lists what is drawn.
   :numref:`fig-hvt-l-nr1-2l` shows it in the submitted layout.

How it works
   The lead crosses the gap and the ring at the well's voltage. A ring takes
   its potential from the silicon all round it, so a conductor above one
   part of the gap could shift when that part of the ring is reached. Here
   the lead covers the whole east side in place of 6 µm of it.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: a lead 30 µm wide in place of 6 µm.
   * :ref:`NT20L <hvt-s-nt20l>`: one floating ring under the lead in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 2095 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1-2l`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NR1_2 <hvt-s-nr1-2>`: the lead does not disturb a ring.
   Different: every ring structure carries that effect over 6 µm.

Limits
   The ring is one conductor, so an effect on its east side shows all round
   and cannot be located. The simulation has no lead, so its prediction is
   that of :ref:`NR1_2 <hvt-s-nr1-2>`.

.. list-table:: NR1_2L: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1-2l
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
     - 94.0
     - 89.8
     - 89.6 to 89.8
     - 76.2 to 112.2
     - 1.34 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.8
     - 89.6
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr2-2:

NR2_2
-----

.. figure:: hvt-s-NR2_2.svg
   :name: fig-hvt-s-nr2-2
   :alt: Plan view and cross-section of NR2_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 25 µm outside it; two floating rings 2 µm
         wide, gaps 2, 2.5 µm. A Metal5 lead joins the well to a pad at
         1490, 3445 µm.

   NR2_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR2_2.svg
   :name: fig-hvt-l-nr2-2
   :alt: Two views of NR2_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 2 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR2_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR2_2: drawn parameters and position
   :name: tab-hvt-s-nr2-2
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
     - 2 µm wide, 25 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2.5 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Two rings at gaps of 2 µm and 2.5 µm: what the second ring adds to
   :ref:`NR1_2 <hvt-s-nr1-2>`, between one ring and three.
   :numref:`fig-hvt-s-nr2-2` shows the structure and
   :numref:`tab-hvt-s-nr2-2` lists what is drawn. :numref:`fig-hvt-l-nr2-2`
   shows it in the submitted layout.

How it works
   Ring 1 picks up as in :ref:`NR1_2 <hvt-s-nr1-2>`. Once its own depletion
   region reaches ring 2, the voltage that ring 1 held at its outer edge is
   shared with a second step. The P+ ring is 25 µm out, 16.5 µm beyond ring
   2.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: two rings in place of one.
   * :ref:`NR3_2 <hvt-s-nr3-2>`: two rings in place of three, with the same first gaps.
   * :ref:`NAR2_2 <hvt-s-nar2-2>`: no NAT round the rings in place of NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr2-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Between :ref:`NR1_2 <hvt-s-nr1-2>` and :ref:`NR3_2 <hvt-s-nr3-2>`: each
   ring takes a share. Equal to :ref:`NR3_2 <hvt-s-nr3-2>`, which the
   simulation predicts: the third ring is never reached, and two rings
   suffice.

Limits
   With only the count changing between :ref:`NR1_2 <hvt-s-nr1-2>`, this
   structure and :ref:`NR3_2 <hvt-s-nr3-2>`, a gain from a ring cannot be
   told from one of the longer termination that it brings.

.. list-table:: NR2_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr2-2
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
     - 105.6
     - 101.3
     - 101.3 to 102.6
     - 86.1 to 128.2
     - 1.51 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 106.6
     - 102.6
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3-3:

NR3_3
-----

.. figure:: hvt-s-NR3_3.svg
   :name: fig-hvt-s-nr3-3
   :alt: Plan view and cross-section of NR3_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 32 µm outside it; three floating rings 2 µm
         wide, gaps 3, 3.5, 4 µm. A Metal5 lead joins the well to a pad at
         1790, 3445 µm.

   NR3_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR3_3.svg
   :name: fig-hvt-l-nr3-3
   :alt: Two views of NR3_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NR3_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR3_3: drawn parameters and position
   :name: tab-hvt-s-nr3-3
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
     - 2 µm wide, 32 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 3 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 3.5 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 4 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 21 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three rings at gaps of 3 µm, 3.5 µm and 4 µm: the multi-ring series at
   wider gaps. :numref:`fig-hvt-s-nr3-3` shows the structure and
   :numref:`tab-hvt-s-nr3-3` lists what is drawn. :numref:`fig-hvt-l-nr3-3`
   shows it in the submitted layout.

How it works
   Each ring picks up later than in :ref:`NR3_2 <hvt-s-nr3-2>`, so each step
   between neighbours is larger. The inner edges then hold more of the
   voltage and the outer edges less. Whether that balance is better depends
   on the doping, which sets how far a depletion region reaches at each
   voltage.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: gaps from 3 µm in place of from 2 µm.
   * :ref:`NR1_3 <hvt-s-nr1-3>`: three rings in place of one, from the same first gap.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3445 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NR3_2 <hvt-s-nr3-2>`: wider gaps share the voltage better. Below:
   the outer rings are reached too late. The simulation puts it below, equal
   to the single ring :ref:`NR1_3 <hvt-s-nr1-3>`.

Limits
   Its P+ ring is 32 µm from the well. Under assumption A the P-well in the
   wider gaps limits it as it limits the other rings.

.. list-table:: NR3_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3-3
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
     - 96.7
     - 90.6
     - 90.6 to 92.3
     - 77.0 to 115.4
     - 1.35 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 98.0
     - 92.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.8
     - 62.8 to 62.8
     - 53.4 to 78.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr1-2b:

NR1_2b
------

.. figure:: hvt-s-NR1_2b.svg
   :name: fig-hvt-s-nr1-2b
   :alt: Plan view and cross-section of NR1_2b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm. A Metal5 lead joins the well to a pad at 290, 4045
         µm.

   NR1_2b in plan view and in cross-section.

.. list-table:: NR1_2b: drawn parameters and position
   :name: tab-hvt-s-nr1-2b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the reference ring :ref:`NR1_2 <hvt-s-nr1-2>`, far to
   its north, for the spread across the die. :numref:`fig-hvt-s-nr1-2b`
   shows the structure and :numref:`tab-hvt-s-nr1-2b` lists what is drawn.
   Its layout is that of :ref:`NR1_2 <hvt-s-nr1-2>`, shape for shape, shown
   in :numref:`fig-hvt-l-nr1-2`.

How it works
   The drawing is identical to :ref:`NR1_2 <hvt-s-nr1-2>`. A floating ring
   depends on the printed gap as well as on the doping, so it may vary
   across the die differently from a plain well. A gradient along the die,
   in implant dose, oxide thickness or the printed width of a gap, would
   move every far copy the same way, and further for pairs that stand
   further apart. Random spread moves the copies either way.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: nothing but the position on the die: 2.7 mm apart.
   * :ref:`NT20d <hvt-s-nt20d>`: the same check on a plain well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 4045 µm.
   Swept with the same settings as :ref:`NR1_2 <hvt-s-nr1-2>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1-2b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis reports the median over the dies of this copy over :ref:`NR1_2
   <hvt-s-nr1-2>` on the same die, which agrees when it lies within 15 % of
   1.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NR1_2b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1-2b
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
     - 94.0
     - 89.8
     - 89.6 to 89.8
     - 76.2 to 112.2
     - 1.34 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.8
     - 89.6
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr3-2b:

NR3_2b
------

.. figure:: hvt-s-NR3_2b.svg
   :name: fig-hvt-s-nr3-2b
   :alt: Plan view and cross-section of NR3_2b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 2 µm
         wide, gaps 2, 2.5, 3 µm. A Metal5 lead joins the well to a pad at
         1490, 4345 µm.

   NR3_2b in plan view and in cross-section.

.. list-table:: NR3_2b: drawn parameters and position
   :name: tab-hvt-s-nr3-2b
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
   * - Floating ring 1
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2.5 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NR3_2 <hvt-s-nr3-2>`, the reference of the
   multi-ring structures, far to its north. :numref:`fig-hvt-s-nr3-2b` shows
   the structure and :numref:`tab-hvt-s-nr3-2b` lists what is drawn. Its
   layout is that of :ref:`NR3_2 <hvt-s-nr3-2>`, shape for shape, shown in
   :numref:`fig-hvt-l-nr3-2`.

How it works
   The drawing is identical to :ref:`NR3_2 <hvt-s-nr3-2>`. Three gaps each
   print with their own error, so a multi-ring termination may spread more
   across the die than a single ring. A gradient along the die, in implant
   dose, oxide thickness or the printed width of a gap, would move every far
   copy the same way, and further for pairs that stand further apart. Random
   spread moves the copies either way.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: nothing but the position on the die: 3 mm apart.
   * :ref:`NR1_2b <hvt-s-nr1-2b>`: the same check on one ring.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 4345 µm.
   Swept with the same settings as :ref:`NR3_2 <hvt-s-nr3-2>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr3-2b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis reports the median over the dies of this copy over :ref:`NR3_2
   <hvt-s-nr3-2>` on the same die, which agrees when it lies within 15 % of
   1.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NR3_2b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr3-2b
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
     - 105.7
     - 101.4
     - 101.4 to 102.8
     - 86.2 to 128.5
     - 1.51 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 106.7
     - 102.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

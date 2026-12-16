.. _hvt-g-nat-rings:

Floating rings under NAT
========================

These structures repeat the floating rings with NAT over the gaps and the
zone beyond the last ring. If NAT is what clears an N-well edge, the
ordinary rings are still limited by P-well, and these are the rings that
matter.

The group has 8 structures: :ref:`NAR1_2 <hvt-s-nar1-2>`, :ref:`NAR3_2
<hvt-s-nar3-2>`, :ref:`NAR1_3 <hvt-s-nar1-3>`, :ref:`NAR2_2 <hvt-s-nar2-2>`,
:ref:`NAR5_2 <hvt-s-nar5-2>`, :ref:`NAR3M1 <hvt-s-nar3m1>`, :ref:`NAR1_2b
<hvt-s-nar1-2b>`, :ref:`NAR3_2b <hvt-s-nar3-2b>`.

Mechanism
---------

Rings are N-well too, so rules NAT.3 and NAT.10 cut the NAT layer into
strips that keep 0.6 µm from the well and from each side of every ring. If
NAT clears the P-well and the strips stay empty, each ring picks up from the
one inside it in bare substrate, as under assumption B.

Expected results
----------------

Under An the members equal the rings without NAT under B. Under A, P-well in
the strips limits them as it limits the plain well, and every member equals
:ref:`NT20 <hvt-s-nt20>`. :numref:`fig-hvt-g-nat-rings` shows the trend that
the simulation predicts.

.. figure:: hvt-g-natrings.svg
   :name: fig-hvt-g-nat-rings
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the number of floating
         rings under NAT, one to five, one curve per process, with dashed
         lines at the published 14 V and at 57 V and an open triangle where
         a sweep ended without breakdown. The structures of the group are
         NAR1_2, NAR3_2, NAR1_3, NAR2_2, NAR5_2, NAR3M1, NAR1_2b, NAR3_2b.
         The plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

Every uncovered strip is 0.6 µm wide, and a structure with more rings has
more of them; the structures cannot tell which strip failed. One corner
section of :ref:`NAR5_2 <hvt-s-nar5-2>` is not resolved, and the table of
its entry marks it.

.. _hvt-s-nar1-2:

NAR1_2
------

.. figure:: hvt-s-NAR1_2.svg
   :name: fig-hvt-s-nar1-2
   :alt: Plan view and cross-section of NAR1_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 1790, 1795 µm.

   NAR1_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1_2.svg
   :name: fig-hvt-l-nar1-2
   :alt: Two views of NAR1_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NAR1_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1_2: drawn parameters and position
   :name: tab-hvt-s-nar1-2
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 10 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1795 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One floating ring under NAT: what a ring gains where no P-well lies
   between it and the well. :numref:`fig-hvt-s-nar1-2` shows the structure
   and :numref:`tab-hvt-s-nar1-2` lists what is drawn.
   :numref:`fig-hvt-l-nar1-2` shows it in the submitted layout.

How it works
   The ring is 2 µm wide at a gap of 2 µm. NAT is cut into strips that keep
   0.6 µm from the well and from each side of the ring, as rules NAT.3 and
   NAT.10 require. If NAT clears the P-well and the strips stay empty, the
   ring sits in bare substrate and acts as in :ref:`NR1_2 <hvt-s-nr1-2>`
   under assumption B.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: NAT round the ring in place of none.
   * :ref:`NA0p6 <hvt-s-na0p6>`: one floating ring in place of none.
   * :ref:`NAR1_3 <hvt-s-nar1-3>`: a gap of 2 µm in place of 3 µm.
   * :ref:`NAR2_2 <hvt-s-nar2-2>`: one ring in place of two.
   * :ref:`NAR1_2b <hvt-s-nar1-2b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1795 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NA0p6 <hvt-s-na0p6>` by the predicted ratio: a ring works under
   NAT, and the die's route to the working voltage can use rings. Equal to
   :ref:`NA0p6 <hvt-s-na0p6>` and :ref:`NT20 <hvt-s-nt20>` at a low value:
   P-well fills the strips.

Limits
   Three uncovered strips lie beside the ring and the well, each 0.6 µm
   wide. A narrow strip may hold P-well even where NAT clears the wide
   parts, and the structure cannot tell which strip failed.

.. list-table:: NAR1_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1-2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 94.0
     - 89.8
     - 89.8 to 89.8
     - 76.3 to 112.2
     - 1.34 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar3-2:

NAR3_2
------

.. figure:: hvt-s-NAR3_2.svg
   :name: fig-hvt-s-nar3-2
   :alt: Plan view and cross-section of NAR3_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 2 µm
         wide, gaps 2, 2.5, 3 µm; NAT from 0.6 µm. A Metal5 lead joins the
         well to a pad at 290, 1945 µm.

   NAR3_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR3_2.svg
   :name: fig-hvt-l-nar3-2
   :alt: Two views of NAR3_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NAR3_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR3_2: drawn parameters and position
   :name: tab-hvt-s-nar3-2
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three floating rings under NAT, at gaps of 2 µm, 2.5 µm and 3 µm: the
   multi-ring termination where no P-well lies between the rings.
   :numref:`fig-hvt-s-nar3-2` shows the structure and
   :numref:`tab-hvt-s-nar3-2` lists what is drawn.
   :numref:`fig-hvt-l-nar3-2` shows it in the submitted layout.

How it works
   The rings repeat those of :ref:`NR3_2 <hvt-s-nr3-2>`, with the P+ ring 30
   µm out. NAT covers the gaps and the zone beyond the last ring, in strips
   that keep 0.6 µm from every ring. With the strips empty, each ring picks
   up from the one inside it in bare substrate.

Compared with
   * :ref:`NR3_2 <hvt-s-nr3-2>`: NAT round the rings in place of none.
   * :ref:`NAR2_2 <hvt-s-nar2-2>`: three rings in place of two.
   * :ref:`NAR5_2 <hvt-s-nar5-2>`: three rings in place of five.
   * :ref:`NAR3M1 <hvt-s-nar3m1>`: no plate in place of a Metal1 plate over the first gap.
   * :ref:`NAR3_2b <hvt-s-nar3-2b>`: nothing: a second copy far to the north.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1945 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar3-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NAR2_2 <hvt-s-nar2-2>`: ring 3 takes a share under NAT. Equal to
   it, which the simulation predicts, as for :ref:`NR3_2 <hvt-s-nr3-2>` in
   bare substrate: two rings already hold what three do at these gaps.

Limits
   Seven uncovered strips lie beside the rings and the well.

.. list-table:: NAR3_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar3-2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 105.7
     - 101.4
     - 101.4 to 101.4
     - 86.2 to 126.8
     - 1.51 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar1-3:

NAR1_3
------

.. figure:: hvt-s-NAR1_3.svg
   :name: fig-hvt-s-nar1-3
   :alt: Plan view and cross-section of NAR1_3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 3 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 290, 3595 µm.

   NAR1_3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1_3.svg
   :name: fig-hvt-l-nar1-3
   :alt: Two views of NAR1_3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NAR1_3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1_3: drawn parameters and position
   :name: tab-hvt-s-nar1-3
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   One floating ring under NAT at a gap of 3 µm: with :ref:`NAR1_2
   <hvt-s-nar1-2>`, the gap series of a single ring where no P-well lies
   between ring and well. :numref:`fig-hvt-s-nar1-3` shows the structure and
   :numref:`tab-hvt-s-nar1-3` lists what is drawn.
   :numref:`fig-hvt-l-nar1-3` shows it in the submitted layout.

How it works
   NAT covers the gap from 0.6 µm to 0.6 µm short of the ring, a strip 1.8
   µm wide. The ring picks up later than at 2 µm, so the well's edge holds a
   larger step and the ring's outer edge less.

Compared with
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: a gap of 3 µm in place of 2 µm.
   * :ref:`NR1_3 <hvt-s-nr1-3>`: NAT round the ring in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3595 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1-3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   order of :ref:`NAR1_2 <hvt-s-nar1-2>` and this structure gives the side
   of the best gap under NAT. Equal to :ref:`NA0p6 <hvt-s-na0p6>` at a low
   value: P-well fills the strips.

Limits
   Three uncovered strips 0.6 µm wide lie beside the ring and the well, as
   for :ref:`NAR1_2 <hvt-s-nar1-2>`.

.. list-table:: NAR1_3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1-3
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 96.4
     - 90.5
     - 90.5 to 90.5
     - 76.9 to 113.1
     - 1.35 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 96.4
     - 90.5
     - 90.5 to 92.0
     - 76.9 to 115.0
     - 1.35 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 97.6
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

.. _hvt-s-nar2-2:

NAR2_2
------

.. figure:: hvt-s-NAR2_2.svg
   :name: fig-hvt-s-nar2-2
   :alt: Plan view and cross-section of NAR2_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 25 µm outside it; two floating rings 2 µm
         wide, gaps 2, 2.5 µm; NAT from 0.6 µm. A Metal5 lead joins the well
         to a pad at 590, 3595 µm.

   NAR2_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR2_2.svg
   :name: fig-hvt-l-nar2-2
   :alt: Two views of NAR2_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 2 floating rings round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NAR2_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR2_2: drawn parameters and position
   :name: tab-hvt-s-nar2-2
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Two floating rings under NAT, at gaps of 2 µm and 2.5 µm: the middle of
   the count series :ref:`NAR1_2 <hvt-s-nar1-2>`, this structure,
   :ref:`NAR3_2 <hvt-s-nar3-2>` and :ref:`NAR5_2 <hvt-s-nar5-2>`.
   :numref:`fig-hvt-s-nar2-2` shows the structure and
   :numref:`tab-hvt-s-nar2-2` lists what is drawn.
   :numref:`fig-hvt-l-nar2-2` shows it in the submitted layout.

How it works
   The rings repeat those of :ref:`NR2_2 <hvt-s-nr2-2>`, with the P+ ring 25
   µm out. NAT lies in three strips round the two rings. Ring 2 picks up
   from ring 1 once the depletion region crosses the second gap.

Compared with
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: two rings in place of one.
   * :ref:`NAR3_2 <hvt-s-nar3-2>`: two rings in place of three.
   * :ref:`NR2_2 <hvt-s-nr2-2>`: NAT round the rings in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3595 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar2-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Between :ref:`NAR1_2 <hvt-s-nar1-2>` and :ref:`NAR3_2 <hvt-s-nar3-2>`:
   each ring under NAT takes a share. Equal to :ref:`NAR1_2 <hvt-s-nar1-2>`:
   ring 2 is not reached. Equal to :ref:`NAR3_2 <hvt-s-nar3-2>`, which the
   simulation predicts: ring 3 adds nothing to two rings.

Limits
   Five uncovered strips lie beside the rings and the well.

.. list-table:: NAR2_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar2-2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 105.6
     - 101.3
     - 101.3 to 101.3
     - 86.1 to 126.6
     - 1.51 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar5-2:

NAR5_2
------

.. figure:: hvt-s-NAR5_2.svg
   :name: fig-hvt-s-nar5-2
   :alt: Plan view and cross-section of NAR5_2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 40 µm outside it; five floating rings 2 µm
         wide, gaps 2, 2.5, 3, 3.5, 4 µm; NAT from 0.6 µm. A Metal5 lead
         joins the well to a pad at 890, 3595 µm.

   NAR5_2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR5_2.svg
   :name: fig-hvt-l-nar5-2
   :alt: Two views of NAR5_2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 5 floating rings round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   NAR5_2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR5_2: drawn parameters and position
   :name: tab-hvt-s-nar5-2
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Five floating rings under NAT, from a gap of 2 µm: the longest
   termination under NAT, matching :ref:`NR5_2 <hvt-s-nr5-2>`.
   :numref:`fig-hvt-s-nar5-2` shows the structure and
   :numref:`tab-hvt-s-nar5-2` lists what is drawn.
   :numref:`fig-hvt-l-nar5-2` shows it in the submitted layout.

How it works
   The gaps widen from 2 µm to 4 µm and the P+ ring is 40 µm out. NAT is cut
   into six strips. The outer rings sit at low potentials, where a wide gap
   may be more than the depletion region crosses before breakdown.

Compared with
   * :ref:`NAR3_2 <hvt-s-nar3-2>`: five rings in place of three.
   * :ref:`NR5_2 <hvt-s-nr5-2>`: NAT round the rings in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3595 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar5-2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NAR3_2 <hvt-s-nar3-2>`, which the simulation predicts: the outer
   rings are never reached, as :ref:`NR5_2 <hvt-s-nr5-2>` would show in bare
   substrate.

Limits
   Eleven uncovered strips lie beside the rings and the well, so it is the
   structure most exposed to P-well in a narrow strip. Its corner section
   under BL is not resolved, and its edge section with oxide charge gave no
   result; the table marks both.

.. list-table:: NAR5_2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar5-2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 105.7
     - 101.4
     - 101.4 to 101.4
     - 86.2 to 126.8
     - 1.51 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar3m1:

NAR3M1
------

.. figure:: hvt-s-NAR3M1.svg
   :name: fig-hvt-s-nar3m1
   :alt: Plan view and cross-section of NAR3M1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 30 µm outside it; three floating rings 2 µm
         wide, gaps 2, 2.5, 3 µm; Metal1 plate to 3 µm; NAT from 0.6 µm. A
         Metal5 lead joins the well to a pad at 1190, 3595 µm.

   NAR3M1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR3M1.svg
   :name: fig-hvt-l-nar3m1
   :alt: Two views of NAR3M1 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 3 floating rings round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NAR3M1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR3M1: drawn parameters and position
   :name: tab-hvt-s-nar3m1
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Three floating rings under NAT with a Metal1 plate over the first gap:
   :ref:`NR3M1 <hvt-s-nr3m1>` where no P-well lies between the rings.
   :numref:`fig-hvt-s-nar3m1` shows the structure and
   :numref:`tab-hvt-s-nar3m1` lists what is drawn.
   :numref:`fig-hvt-l-nar3m1` shows it in the submitted layout.

How it works
   The plate, joined to the well, extends 3 µm and covers the first gap and
   half of ring 1. Metal1 may lie over NAT; polysilicon may not (rules NAT.9
   and NAT.12). The plate holds the surface of the first gap at a known
   potential against charge on the oxide.

Compared with
   * :ref:`NAR3_2 <hvt-s-nar3-2>`: a Metal1 plate of 3 µm in place of none.
   * :ref:`NR3M1 <hvt-s-nr3m1>`: NAT round the rings in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 3595 µm.
   Three sweeps matter here: less walk-out than :ref:`NAR3_2 <hvt-s-nar3-2>`
   is the plate's benefit.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar3m1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NAR3_2 <hvt-s-nar3-2>` with less walk-out: the plate stabilises
   the first gap under NAT without changing the breakdown.

Limits
   Under the plate NAT covers only the strip from 0.6 µm to 1.4 µm, so the
   plate acts mostly on uncovered silicon.

.. list-table:: NAR3M1: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar3m1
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
     - 107.2
     - 103.6
     - 103.6 to 103.6
     - 88.1 to 129.5
     - 1.54 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar1-2b:

NAR1_2b
-------

.. figure:: hvt-s-NAR1_2b.svg
   :name: fig-hvt-s-nar1-2b
   :alt: Plan view and cross-section of NAR1_2b: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; one floating ring 2
         µm wide, gap 2 µm; NAT from 0.6 µm. A Metal5 lead joins the well to
         a pad at 590, 4045 µm.

   NAR1_2b in plan view and in cross-section.

.. list-table:: NAR1_2b: drawn parameters and position
   :name: tab-hvt-s-nar1-2b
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NAR1_2 <hvt-s-nar1-2>`, far to the north: the
   spread of a ring under NAT. :numref:`fig-hvt-s-nar1-2b` shows the
   structure and :numref:`tab-hvt-s-nar1-2b` lists what is drawn. Its layout
   is that of :ref:`NAR1_2 <hvt-s-nar1-2>`, shape for shape, shown in
   :numref:`fig-hvt-l-nar1-2`.

How it works
   The drawing is identical to :ref:`NAR1_2 <hvt-s-nar1-2>`. Its strips are
   set by the NAT mask aligned to the well, so alignment that varies across
   the die moves it where a plain ring would not move. A gradient along the
   die, such as a dose or oxide thickness that changes from south to north,
   shows as a copy that holds more, or less, than its original on most dies,
   in the same direction as the other far pairs. Random spread scatters both
   ways.

Compared with
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: nothing but the position on the die.
   * :ref:`NR1_2b <hvt-s-nr1-2b>`: the same check on a ring without NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 4045 µm.
   Swept with the same settings as :ref:`NAR1_2 <hvt-s-nar1-2>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1-2b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis gives the median over the dies of this copy over its original on
   the same die, which agrees when it lies within 15 % of 1, the tolerance
   of a ratio. A difference larger than that of the plain ring pair points
   to the strips.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NAR1_2b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1-2b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 94.0
     - 89.8
     - 89.8 to 89.8
     - 76.3 to 112.2
     - 1.34 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nar3-2b:

NAR3_2b
-------

.. figure:: hvt-s-NAR3_2b.svg
   :name: fig-hvt-s-nar3-2b
   :alt: Plan view and cross-section of NAR3_2b: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 30 µm outside it; three floating
         rings 2 µm wide, gaps 2, 2.5, 3 µm; NAT from 0.6 µm. A Metal5 lead
         joins the well to a pad at 1790, 4345 µm.

   NAR3_2b in plan view and in cross-section.

.. list-table:: NAR3_2b: drawn parameters and position
   :name: tab-hvt-s-nar3-2b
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 27 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 4345 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NAR3_2 <hvt-s-nar3-2>`, far to the north: the
   spread of the multi-ring termination under NAT.
   :numref:`fig-hvt-s-nar3-2b` shows the structure and
   :numref:`tab-hvt-s-nar3-2b` lists what is drawn. Its layout is that of
   :ref:`NAR3_2 <hvt-s-nar3-2>`, shape for shape, shown in
   :numref:`fig-hvt-l-nar3-2`.

How it works
   The drawing is identical to :ref:`NAR3_2 <hvt-s-nar3-2>`. Seven uncovered
   strips set by the NAT mask make it the most alignment-sensitive pair on
   the die. A gradient along the die, such as a dose or oxide thickness that
   changes from south to north, shows as a copy that holds more, or less,
   than its original on most dies, in the same direction as the other far
   pairs. Random spread scatters both ways.

Compared with
   * :ref:`NAR3_2 <hvt-s-nar3-2>`: nothing but the position on the die.
   * :ref:`NR3_2b <hvt-s-nr3-2b>`: the same check on rings without NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 4345 µm.
   Swept with the same settings as :ref:`NAR3_2 <hvt-s-nar3-2>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar3-2b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   analysis gives the median over the dies of this copy over its original on
   the same die, which agrees when it lies within 15 % of 1, the tolerance
   of a ratio.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NAR3_2b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar3-2b
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD
     - 17.7
     - –
     - 17.7 to 17.7
     - 12.4 to 20.4
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - AnL
     - 105.7
     - 101.4
     - 101.4 to 101.4
     - 86.2 to 126.8
     - 1.51 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

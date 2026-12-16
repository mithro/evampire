.. _hvt-g-nat:

NAT layer
=========

The NAT layer marks where a native transistor keeps the bare substrate as
its channel. These structures test whether it also keeps a generated P-well
away from an N-well edge.

The group has 13 structures: :ref:`NA0p6 <hvt-s-na0p6>`, :ref:`NA0p6T10
<hvt-s-na0p6t10>`, :ref:`NA0p6C0 <hvt-s-na0p6c0>`, :ref:`NA0p6b
<hvt-s-na0p6b>`, :ref:`NA2 <hvt-s-na2>`, :ref:`NA0p6C2 <hvt-s-na0p6c2>`,
:ref:`NA0p6C4 <hvt-s-na0p6c4>`, :ref:`NA0p6T5 <hvt-s-na0p6t5>`, :ref:`NA1
<hvt-s-na1>`, :ref:`NA4 <hvt-s-na4>`, :ref:`NA0p6L <hvt-s-na0p6l>`,
:ref:`NA0p6c <hvt-s-na0p6c>`, :ref:`NA0p6C0b <hvt-s-na0p6c0b>`.

Mechanism
---------

The design manual says the P-well implant is blocked under NAT. If that
holds with no transistor present, the silicon under NAT is bare substrate,
and the well's depletion region can spread through it as under assumption B.
Rule NAT.3 keeps NAT at least 0.5 µm from an N-well, so a strip of
unprotected silicon always remains beside the edge. :ref:`NA1 <hvt-s-na1>`,
:ref:`NA2 <hvt-s-na2>` and :ref:`NA4 <hvt-s-na4>` widen that strip.

Expected results
----------------

If NAT blocks the P-well and the strip stays empty, the members equal their
counterparts without NAT under assumption B. If P-well fills the strip, or
NAT blocks nothing, they equal :ref:`NT20 <hvt-s-nt20>` under assumption A.
A member that falls as its strip widens shows the width at which the
generated P-well appears. The mean of :ref:`NA0p6 <hvt-s-na0p6>`,
:ref:`NA0p6b <hvt-s-na0p6b>` and :ref:`NA0p6c <hvt-s-na0p6c>` is the group 4
value of the decision. :numref:`fig-hvt-g-nat` shows the trend that the
simulation predicts.

.. figure:: hvt-g-nat.svg
   :name: fig-hvt-g-nat
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the distance at which the
         NAT layer starts, 0.6 µm, 1 µm, 2 µm and 4 µm, one curve per
         process, with dashed lines at the published 14 V and at 57 V and an
         open triangle where a sweep ended without breakdown. The structures
         of the group are NA0p6, NA0p6T10, NA0p6C0, NA0p6b, NA2, NA0p6C2,
         NA0p6C4, NA0p6T5, NA1, NA4, NA0p6L, NA0p6c, NA0p6C0b. The plotted
         values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

No member has NAT touching the N-well, because the rules forbid it. Under A
no simulated process tells a filled strip from a NAT layer that blocks
nothing, and the group cannot either. No simulated process fills a wide
strip and leaves a narrow one empty, so :ref:`NA1 <hvt-s-na1>`, :ref:`NA2
<hvt-s-na2>` and :ref:`NA4 <hvt-s-na4>` have the prediction of :ref:`NA0p6
<hvt-s-na0p6>` under every process. No polysilicon may lie under NAT.

.. _hvt-s-na0p6:

NA0p6
-----

.. figure:: hvt-s-NA0p6.svg
   :name: fig-hvt-s-na0p6
   :alt: Plan view and cross-section of NA0p6: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 1190, 1045 µm.

   NA0p6 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6.svg
   :name: fig-hvt-l-na0p6
   :alt: Two views of NA0p6 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6: drawn parameters and position
   :name: tab-hvt-s-na0p6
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The main test of the NAT layer: NAT as close to an N-well as the rules
   allow. :numref:`fig-hvt-s-na0p6` shows the structure and
   :numref:`tab-hvt-s-na0p6` lists what is drawn. :numref:`fig-hvt-l-na0p6`
   shows it in the submitted layout.

How it works
   NAT covers the termination zone from 0.6 µm outwards. If it blocks the
   P-well, bare substrate lies beside the well except in a strip 0.6 µm
   wide. That strip is at the foundry's minimum P-well width, so the
   generated mask may leave it out.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: NAT over the termination zone in place of none.
   * :ref:`NA1 <hvt-s-na1>`: an uncovered strip of 0.6 µm in place of 1 µm.
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: no ring in place of one floating ring under NAT.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: no plate in place of a Metal1 plate over NAT.
   * :ref:`NA0p6b <hvt-s-na0p6b>`: nothing: a second copy.
   * :ref:`NA0p6c <hvt-s-na0p6c>`: nothing: a third copy, at the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 1045 µm.
   Swept again at 85 °C.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Much
   higher than :ref:`NT20 <hvt-s-nt20>` while :ref:`NT20 <hvt-s-nt20>` is
   near 14 V: NAT clears the edge (assumption An), and the plates and rings
   under NAT show what can be built on it. Equal to :ref:`NT20 <hvt-s-nt20>`
   at a low value: either the strip is filled or NAT blocks nothing (A).
   Equal to :ref:`NT20 <hvt-s-nt20>` at a high value: no P-well is generated
   anywhere (B), so NAT has nothing to block, which the simulation gives as
   well. The mean of this structure and its two copies is the group 4 value
   of the decision and, under An, the reference of every structure under
   NAT.

Limits
   A strip always remains, so the structure never has NAT against the
   junction. Its strip is the narrowest on the die; :ref:`NA1 <hvt-s-na1>`,
   :ref:`NA2 <hvt-s-na2>` and :ref:`NA4 <hvt-s-na4>` widen it.

.. list-table:: NA0p6: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6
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
     - 17.7 to 17.8
     - 12.4 to 20.5
     - 1.00 of :ref:`NW0 <hvt-s-nw0>`
   * - ALhi
     - 17.8
     - –
     - –
     - –
     - –
   * - AnL
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 3.79, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - AnD
     - 62.9
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 3.49, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - BL
     - 76.0
     - 67.0
     - 60.2 to 79.4
     - 51.2 to 99.2
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 66.7
     - 60.2
     - –
     - –
     - –
   * - BLlo
     - 94.4
     - 79.4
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
     - 61.2
     - 59.2 to 61.2
     - 50.3 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BDhi
     - 62.9
     - 59.2
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 61.0
     - –
     - –
     - –

.. _hvt-s-na0p6t10:

NA0p6T10
--------

.. figure:: hvt-s-NA0p6T10.svg
   :name: fig-hvt-s-na0p6t10
   :alt: Plan view and cross-section of NA0p6T10: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 10 µm outside it; NAT from 0.6 µm. A
         Metal5 lead joins the well to a pad at 1790, 1045 µm.

   NA0p6T10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6T10.svg
   :name: fig-hvt-l-na0p6t10
   :alt: Two views of NA0p6T10 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6T10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6T10: drawn parameters and position
   :name: tab-hvt-s-na0p6t10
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Repeats the ring-distance check under NAT with the P+ ring at 10 µm.
   :numref:`fig-hvt-s-na0p6t10` shows the structure and
   :numref:`tab-hvt-s-na0p6t10` lists what is drawn.
   :numref:`fig-hvt-l-na0p6t10` shows it in the submitted layout.

How it works
   NAT ends 0.5 µm short of the P+ ring, so here it is 8.9 µm wide. If NAT
   clears the P-well, the depletion region spreads through that width and
   the P+ ring is the first heavily doped region it can meet.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: the ring is at 10 µm in place of 20 µm.
   * :ref:`NA0p6T5 <hvt-s-na0p6t5>`: the ring is at 10 µm in place of 5 µm.
   * :ref:`NT10 <hvt-s-nt10>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 1045 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6t10`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   Equal to :ref:`NA0p6 <hvt-s-na0p6>`: a NAT region 9 µm wide is enough.
   Below it: the depletion region reaches the P+ ring before breakdown, and
   the value at 20 µm is a lower bound for the structures that share that
   distance.

Limits
   It tests the ring distance only if NAT clears the edge. Otherwise P-well
   limits it as it limits :ref:`NT20 <hvt-s-nt20>`.

.. list-table:: NA0p6T10: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6t10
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-na0p6c0:

NA0p6C0
-------

.. figure:: hvt-s-NA0p6C0.svg
   :name: fig-hvt-s-na0p6c0
   :alt: Plan view and cross-section of NA0p6C0: an N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5 lead joins
         the well to a pad at 290, 1195 µm.

   NA0p6C0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6C0.svg
   :name: fig-hvt-l-na0p6c0
   :alt: Two views of NA0p6C0 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6C0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6C0: drawn parameters and position
   :name: tab-hvt-s-na0p6c0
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 6 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 1195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Measures the cost of a square corner when NAT, not P-well, lies beside
   the well. :numref:`fig-hvt-s-na0p6c0` shows the structure and
   :numref:`tab-hvt-s-na0p6c0` lists what is drawn.
   :numref:`fig-hvt-l-na0p6c0` shows it in the submitted layout.

How it works
   The well has four 90° vertices and the NAT outline follows them at 0.6
   µm. If NAT clears the edge, the vertices carry the highest field, as in
   :ref:`NC0 <hvt-s-nc0>`.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: four 90° vertices in place of eight of 135°.
   * :ref:`NA0p6C4 <hvt-s-na0p6c4>`: no cut in place of the cut of a 4 µm radius.
   * :ref:`NC0 <hvt-s-nc0>`: NAT over the termination zone in place of none.
   * :ref:`NAM1_6C0 <hvt-s-nam1-6c0>`: no plate in place of a Metal1 plate.
   * :ref:`NA0p6C0b <hvt-s-na0p6c0b>`: nothing: a second copy.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 1195 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6c0`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NA0p6 <hvt-s-na0p6>` by the same amount as :ref:`NC0 <hvt-s-nc0>`
   is below :ref:`NT20 <hvt-s-nt20>`: the silicon under NAT behaves as bare
   substrate does.

Limits
   The corner section is a cylinder of 1 µm radius, as for :ref:`NC0
   <hvt-s-nc0>`, so the corner prediction is probably pessimistic: the
   measured value may be higher. The NAT outline is square too, so its own
   corners leave the uncovered strip no wider at the vertices.

.. list-table:: NA0p6C0: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6c0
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
     - 76.0
     - 46.1
     - 46.1 to 46.1
     - 39.2 to 57.6
     - 0.69 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 46.0
     - 46.0 to 46.0
     - 39.1 to 57.5
     - 0.75 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 46.1
     - 46.1 to 48.0
     - 39.2 to 60.0
     - 0.69 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.9
     - 48.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 46.0
     - 46.0 to 46.0
     - 39.1 to 57.5
     - 0.75 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na0p6b:

NA0p6b
------

.. figure:: hvt-s-NA0p6b.svg
   :name: fig-hvt-s-na0p6b
   :alt: Plan view and cross-section of NA0p6b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 1490, 1945 µm.

   NA0p6b in plan view and in cross-section.

.. list-table:: NA0p6b: drawn parameters and position
   :name: tab-hvt-s-na0p6b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Gives the spread across the die for a well under NAT: a second copy of
   :ref:`NA0p6 <hvt-s-na0p6>`. :numref:`fig-hvt-s-na0p6b` shows the
   structure and :numref:`tab-hvt-s-na0p6b` lists what is drawn. Its layout
   is that of :ref:`NA0p6 <hvt-s-na0p6>`, shape for shape, shown in
   :numref:`fig-hvt-l-na0p6`.

How it works
   The drawing is identical to :ref:`NA0p6 <hvt-s-na0p6>`. A well whose edge
   is cleared by NAT depends on the alignment of the NAT mask to the well,
   which a plain well does not, so its spread may be larger.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: nothing but the position on the die.
   * :ref:`NA0p6c <hvt-s-na0p6c>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: the same check on a plain well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1945 µm.
   Swept with the same settings as :ref:`NA0p6 <hvt-s-na0p6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   spread larger than that of the plain copies points to the 0.6 µm strip,
   whose width is set by two masks. It is one of the three members of the
   NA0p6 mean.

Limits
   Three copies give a spread, not a distribution.

.. list-table:: NA0p6b: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6b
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 3.79, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - AnD
     - 62.9
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 3.49, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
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

.. _hvt-s-na2:

NA2
---

.. figure:: hvt-s-NA2.svg
   :name: fig-hvt-s-na2
   :alt: Plan view and cross-section of NA2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 2 µm. A Metal5
         lead joins the well to a pad at 590, 2245 µm.

   NA2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA2.svg
   :name: fig-hvt-l-na2
   :alt: Two views of NA2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; the dashed outline of the NAT layer; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NA2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA2: drawn parameters and position
   :name: tab-hvt-s-na2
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
     - From 2 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 13 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 2245 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   An uncovered strip of 2 µm between the well and NAT: the middle of the
   strip-width series. :numref:`fig-hvt-s-na2` shows the structure and
   :numref:`tab-hvt-s-na2` lists what is drawn. :numref:`fig-hvt-l-na2`
   shows it in the submitted layout.

How it works
   NAT covers the termination zone from 2 µm outwards. A strip this wide is
   far above any minimum P-well width, so a generation rule that fills open
   gaps would fill it. Bare substrate in the strip instead behaves as under
   NAT.

Compared with
   * :ref:`NA1 <hvt-s-na1>`: a strip of 2 µm in place of 1 µm.
   * :ref:`NA4 <hvt-s-na4>`: a strip of 2 µm in place of 4 µm.
   * :ref:`NW1p5 <hvt-s-nw1p5>`: NAT from 2 µm with nothing drawn in the strip, in place of a
     drawn P-well from 1.5 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 2245 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na2`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NA0p6 <hvt-s-na0p6>`: NAT clears the edge whatever the strip
   width, and the P-well is generated only outside NAT and away from the
   N-well. Low while :ref:`NA0p6 <hvt-s-na0p6>` is high: the strip width at
   which P-well appears lies between those of the two structures.

Limits
   As for :ref:`NA1 <hvt-s-na1>`.

.. list-table:: NA2: predicted breakdown voltage by process
   :name: tab-hvt-sp-na2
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-na0p6c2:

NA0p6C2
-------

.. figure:: hvt-s-NA0p6C2.svg
   :name: fig-hvt-s-na0p6c2
   :alt: Plan view and cross-section of NA0p6C2: an N-well 30 µm
         across with corners cut 1.2 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A
         Metal5 lead joins the well to a pad at 290, 2995 µm.

   NA0p6C2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6C2.svg
   :name: fig-hvt-l-na0p6c2
   :alt: Two views of NA0p6C2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6C2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6C2: drawn parameters and position
   :name: tab-hvt-s-na0p6c2
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 1.2 µm along each side, for a nominal radius of 2 µm; eight vertices of 135°
   * - Area and perimeter
     - 897 µm² and 117.3 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A corner cut for a 2 µm radius under NAT: the step after the square
   corner of :ref:`NA0p6C0 <hvt-s-na0p6c0>` in the corner series under NAT.
   :numref:`fig-hvt-s-na0p6c2` shows the structure and
   :numref:`tab-hvt-s-na0p6c2` lists what is drawn.
   :numref:`fig-hvt-l-na0p6c2` shows it in the submitted layout.

How it works
   The cut takes 1.2 µm off each side, so the eight 135° vertices stand
   close together, near the point where the square corner had its single 90°
   vertex. If NAT clears the edge, the field at each vertex is set by bare
   substrate, as for :ref:`NC2 <hvt-s-nc2>`.

Compared with
   * :ref:`NA0p6C0 <hvt-s-na0p6c0>`: eight 135° vertices in place of four of 90°.
   * :ref:`NA0p6C4 <hvt-s-na0p6c4>`: a cut of 1.2 µm in place of 2.3 µm.
   * :ref:`NC2 <hvt-s-nc2>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 2995 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6c2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NA0p6C0 <hvt-s-na0p6c0>` by as much as :ref:`NC2 <hvt-s-nc2>` is
   above :ref:`NC0 <hvt-s-nc0>`: the silicon under NAT behaves as bare
   substrate at the corners too.

Limits
   As for :ref:`NA0p6C4 <hvt-s-na0p6c4>`.

.. list-table:: NA0p6C2: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6c2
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
     - 76.0
     - 53.7
     - 53.7 to 53.7
     - 45.6 to 67.1
     - 0.80 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 53.3
     - 53.3 to 53.3
     - 45.3 to 66.6
     - 0.86 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 53.7
     - 53.7 to 56.0
     - 45.6 to 70.0
     - 0.80 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 56.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 53.3
     - 53.3 to 53.3
     - 45.3 to 66.6
     - 0.87 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na0p6c4:

NA0p6C4
-------

.. figure:: hvt-s-NA0p6C4.svg
   :name: fig-hvt-s-na0p6c4
   :alt: Plan view and cross-section of NA0p6C4: an N-well 30 µm
         across with corners cut 2.3 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A
         Metal5 lead joins the well to a pad at 590, 2995 µm.

   NA0p6C4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6C4.svg
   :name: fig-hvt-l-na0p6c4
   :alt: Two views of NA0p6C4 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6C4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6C4: drawn parameters and position
   :name: tab-hvt-s-na0p6c4
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 2.3 µm along each side, for a nominal radius of 4 µm; eight vertices of 135°
   * - Area and perimeter
     - 889 µm² and 114.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A corner cut for a 4 µm radius under NAT: between the square corner of
   :ref:`NA0p6C0 <hvt-s-na0p6c0>` and the standard corner of :ref:`NA0p6
   <hvt-s-na0p6>`. :numref:`fig-hvt-s-na0p6c4` shows the structure and
   :numref:`tab-hvt-s-na0p6c4` lists what is drawn.
   :numref:`fig-hvt-l-na0p6c4` shows it in the submitted layout.

How it works
   The cut takes 2.3 µm off each side, so the eight 135° vertices stand
   closer together than on :ref:`NA0p6 <hvt-s-na0p6>`. If NAT clears the
   edge, the field at each vertex is set by bare substrate, as for :ref:`NC4
   <hvt-s-nc4>`.

Compared with
   * :ref:`NA0p6C2 <hvt-s-na0p6c2>`: a cut of 2.3 µm in place of 1.2 µm.
   * :ref:`NA0p6 <hvt-s-na0p6>`: a cut of 2.3 µm in place of 4.7 µm.
   * :ref:`NC4 <hvt-s-nc4>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 2995 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6c4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   corner series under NAT, :ref:`NA0p6C0 <hvt-s-na0p6c0>`, :ref:`NA0p6C2
   <hvt-s-na0p6c2>`, this structure and :ref:`NA0p6 <hvt-s-na0p6>`, follows
   the plain series :ref:`NC0 <hvt-s-nc0>`, :ref:`NC2 <hvt-s-nc2>`,
   :ref:`NC4 <hvt-s-nc4>` and :ref:`NT20 <hvt-s-nt20>` if silicon under NAT
   behaves as bare substrate.

Limits
   Its corner section is an arc of the nominal radius and its vertices are
   not simulated, so the prediction is optimistic at the vertices. Under A
   the strip's P-well hides the corner.

.. list-table:: NA0p6C4: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6c4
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
     - 76.0
     - 61.1
     - 61.1 to 61.1
     - 51.9 to 76.4
     - 0.91 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 59.8
     - 59.8 to 59.8
     - 50.8 to 74.8
     - 0.97 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 61.1
     - 61.1 to 64.0
     - 51.9 to 80.0
     - 0.91 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 64.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 59.8
     - 59.8 to 59.8
     - 50.8 to 74.8
     - 0.98 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na0p6t5:

NA0p6T5
-------

.. figure:: hvt-s-NA0p6T5.svg
   :name: fig-hvt-s-na0p6t5
   :alt: Plan view and cross-section of NA0p6T5: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 5 µm outside it; NAT from 0.6 µm. A
         Metal5 lead joins the well to a pad at 1790, 3145 µm.

   NA0p6T5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6T5.svg
   :name: fig-hvt-l-na0p6t5
   :alt: Two views of NA0p6T5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6T5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6T5: drawn parameters and position
   :name: tab-hvt-s-na0p6t5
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The P+ ring 5 µm from a well under NAT: the shortest step of the
   ring-distance series under NAT, with :ref:`NA0p6T10 <hvt-s-na0p6t10>` and
   :ref:`NA0p6 <hvt-s-na0p6>`. :numref:`fig-hvt-s-na0p6t5` shows the
   structure and :numref:`tab-hvt-s-na0p6t5` lists what is drawn.
   :numref:`fig-hvt-l-na0p6t5` shows it in the submitted layout.

How it works
   NAT runs from 0.6 µm to 0.5 µm short of the ring, 3.9 µm of silicon. If
   NAT clears the P-well and the depletion region of the well reaches the
   heavily doped P+ ring before the well breaks down, the field then rises
   faster with every further volt.

Compared with
   * :ref:`NA0p6T10 <hvt-s-na0p6t10>`: the ring is at 5 µm in place of 10 µm.
   * :ref:`NT5 <hvt-s-nt5>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6t5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NA0p6T10 <hvt-s-na0p6t10>`: the depletion region of a well under
   NAT reaches 5 µm before breakdown. Equal to it, which the simulation
   predicts: it does not, and 5 µm is enough. The three distances give the
   spacing a P+ guard ring needs from a well under NAT.

Limits
   It tests the ring distance only if NAT clears the edge. Under A P-well
   limits it before the ring is reached.

.. list-table:: NA0p6T5: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6t5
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
     - 75.8
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.01 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 67.0
     - 67.0 to 70.3
     - 56.9 to 87.9
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.3
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.02 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na1:

NA1
---

.. figure:: hvt-s-NA1.svg
   :name: fig-hvt-s-na1
   :alt: Plan view and cross-section of NA1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 1 µm. A Metal5
         lead joins the well to a pad at 290, 3295 µm.

   NA1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA1.svg
   :name: fig-hvt-l-na1
   :alt: Two views of NA1 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; the dashed outline of the NAT layer; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NA1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA1: drawn parameters and position
   :name: tab-hvt-s-na1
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
     - From 1 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Widens the uncovered strip between the well and NAT to 1 µm: the first
   step of the strip-width series. :numref:`fig-hvt-s-na1` shows the
   structure and :numref:`tab-hvt-s-na1` lists what is drawn.
   :numref:`fig-hvt-l-na1` shows it in the submitted layout.

How it works
   NAT covers the termination zone from 1 µm outwards. If the foundry
   generates P-well wherever its mask leaves room for a printable shape, a
   strip only just above the minimum width may receive it while the 0.6 µm
   strip of :ref:`NA0p6 <hvt-s-na0p6>` does not. P-well in the strip touches
   the well, as in :ref:`NW0 <hvt-s-nw0>`.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: a strip of 1 µm in place of 0.6 µm.
   * :ref:`NA2 <hvt-s-na2>`: a strip of 1 µm in place of 2 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3295 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na1`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NA0p6 <hvt-s-na0p6>`: the strip stays empty at 1 µm as well.
   Equal to :ref:`NW0 <hvt-s-nw0>` while :ref:`NA0p6 <hvt-s-na0p6>` is much
   higher: P-well fills a strip of 1 µm, and NAT must start closer than
   that.

Limits
   The strip width is set by two masks aligned separately, so its true width
   varies from die to die by the alignment error. Under assumption A every
   width is filled, and the series shows nothing beyond :ref:`NA0p6
   <hvt-s-na0p6>`. No simulated process fills a wide strip and leaves a
   narrow one empty, so the prediction is that of :ref:`NA0p6 <hvt-s-na0p6>`
   under every process.

.. list-table:: NA1: predicted breakdown voltage by process
   :name: tab-hvt-sp-na1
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.01 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 67.0
     - 67.0 to 70.2
     - 56.9 to 87.8
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.2
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.02 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na4:

NA4
---

.. figure:: hvt-s-NA4.svg
   :name: fig-hvt-s-na4
   :alt: Plan view and cross-section of NA4: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 4 µm. A Metal5
         lead joins the well to a pad at 590, 3295 µm.

   NA4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA4.svg
   :name: fig-hvt-l-na4
   :alt: Two views of NA4 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; the dashed outline of the NAT layer; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   NA4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA4: drawn parameters and position
   :name: tab-hvt-s-na4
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
     - From 4 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 20 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 3295 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The widest uncovered strip, 4 µm: the end of the strip-width series.
   :numref:`fig-hvt-s-na4` shows the structure and :numref:`tab-hvt-s-na4`
   lists what is drawn. :numref:`fig-hvt-l-na4` shows it in the submitted
   layout.

How it works
   NAT covers the termination zone from 4 µm outwards. Under assumption B
   the strip is bare substrate and the depletion region crosses it into the
   silicon under NAT, so the well behaves as :ref:`NA0p6 <hvt-s-na0p6>`. A
   generated P-well in the strip would touch the well and limit it as in
   :ref:`NW0 <hvt-s-nw0>`.

Compared with
   * :ref:`NA2 <hvt-s-na2>`: a strip of 4 µm in place of 2 µm.
   * :ref:`NA0p6 <hvt-s-na0p6>`: a strip of 4 µm in place of 0.6 µm.
   * :ref:`NW3 <hvt-s-nw3>`: NAT from 4 µm with nothing drawn in the strip, in place of a
     drawn P-well from 3 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 590, 3295 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na4`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. With
   :ref:`NA0p6 <hvt-s-na0p6>` high and this structure low, the generated
   P-well appears in wide strips and not in narrow ones, and :ref:`NA1
   <hvt-s-na1>` and :ref:`NA2 <hvt-s-na2>` locate the width. Equal to
   :ref:`NA0p6 <hvt-s-na0p6>` at a high value: the strip stays empty at
   every width the die has.

Limits
   As for :ref:`NA1 <hvt-s-na1>`. If P-well fills only part of the strip,
   away from the edge, the result reads as the drawn P-well series does, and
   the structure alone cannot tell where in the strip it lies.

.. list-table:: NA4: predicted breakdown voltage by process
   :name: tab-hvt-sp-na4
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-na0p6l:

NA0p6L
------

.. figure:: hvt-s-NA0p6L.svg
   :name: fig-hvt-s-na0p6l
   :alt: Plan view and cross-section of NA0p6L: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm; Metal5
         lead 30 µm wide. A Metal5 lead joins the well to a pad at 890, 3745
         µm.

   NA0p6L in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NA0p6L.svg
   :name: fig-hvt-l-na0p6l
   :alt: Two views of NA0p6L from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NA0p6L in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NA0p6L: drawn parameters and position
   :name: tab-hvt-s-na0p6l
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 30 µm wide
   * - Site
     - Column 3 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether the Metal5 lead changes a well under NAT, where no P-well
   shields the surface from it. :numref:`fig-hvt-s-na0p6l` shows the
   structure and :numref:`tab-hvt-s-na0p6l` lists what is drawn.
   :numref:`fig-hvt-l-na0p6l` shows it in the submitted layout.

How it works
   The lead is at the well's voltage, 5.76 µm above the silicon. Over bare
   substrate it acts as a weak field plate and depletes the surface it
   crosses, which a heavily doped P-well would resist. Here it is 30 µm wide
   and covers the whole east side and both its vertices.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: a lead 30 µm wide in place of 6 µm.
   * :ref:`NT20L <hvt-s-nt20l>`: NAT over the termination zone in place of none.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3745 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6l`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NA0p6 <hvt-s-na0p6>`: leaving the lead out of the simulation
   costs nothing under NAT either. Lower: the lead harms the junction where
   NAT clears the edge, and every structure under NAT carries that over 6
   µm.

Limits
   A lead that helps is hidden by the three sides it does not cover. The
   simulation has no lead, so its prediction is that of :ref:`NA0p6
   <hvt-s-na0p6>`.

.. list-table:: NA0p6L: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6l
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.01 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 67.0
     - 67.0 to 70.2
     - 56.9 to 87.8
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.2
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.02 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na0p6c:

NA0p6c
------

.. figure:: hvt-s-NA0p6c.svg
   :name: fig-hvt-s-na0p6c
   :alt: Plan view and cross-section of NA0p6c: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 290, 3895 µm.

   NA0p6c in plan view and in cross-section.

.. list-table:: NA0p6c: drawn parameters and position
   :name: tab-hvt-s-na0p6c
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A third copy of :ref:`NA0p6 <hvt-s-na0p6>`, about 2.9 mm north of it, for
   the spread and any gradient along the die of a well under NAT.
   :numref:`fig-hvt-s-na0p6c` shows the structure and
   :numref:`tab-hvt-s-na0p6c` lists what is drawn. Its layout is that of
   :ref:`NA0p6 <hvt-s-na0p6>`, shape for shape, shown in
   :numref:`fig-hvt-l-na0p6`.

How it works
   The drawing is identical to :ref:`NA0p6 <hvt-s-na0p6>`. Implant doses,
   oxide thickness and mask alignment can change smoothly across a die 5 mm
   tall. A copy far from its original sees that change, while copies close
   together see only random spread.

Compared with
   * :ref:`NA0p6 <hvt-s-na0p6>`: nothing but the position on the die.
   * :ref:`NA0p6b <hvt-s-na0p6b>`: nothing but the position on the die.
   * :ref:`NT20d <hvt-s-nt20d>`: the same check on a plain well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3895 µm.
   Swept with the same settings as :ref:`NA0p6 <hvt-s-na0p6>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of :ref:`NA0p6 <hvt-s-na0p6>`, :ref:`NA0p6b <hvt-s-na0p6b>` and this
   copy is the group 4 value of the decision and, under An, the reference of
   every structure under NAT. The analysis also gives, for the original and
   this copy, the median over the dies of copy over original on the same
   die, which agrees within 15 %. A gradient shows as such ratios on the
   same side of 1 across most pairs on the die, larger for pairs further
   apart. Random spread scatters them both ways.

Limits
   One pair of positions samples a gradient at two points, so its direction
   across the die is read from all the pairs together, not from this one.

.. list-table:: NA0p6c: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6c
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
     - 76.0
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 3.79, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - AnD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 3.51, across regimes: not a test of :ref:`NT20 <hvt-s-nt20>`
   * - BL
     - 76.0
     - 67.0
     - 67.0 to 70.2
     - 56.9 to 87.8
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 70.2
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.02 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-na0p6c0b:

NA0p6C0b
--------

.. figure:: hvt-s-NA0p6C0b.svg
   :name: fig-hvt-s-na0p6c0b
   :alt: Plan view and cross-section of NA0p6C0b: an N-well 30 µm
         across with square corners, an N+ contact ring inside its edge and
         a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5 lead joins
         the well to a pad at 1490, 4195 µm.

   NA0p6C0b in plan view and in cross-section.

.. list-table:: NA0p6C0b: drawn parameters and position
   :name: tab-hvt-s-na0p6c0b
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
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 26 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 4195 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NA0p6C0 <hvt-s-na0p6c0>`, about 3 mm north of it:
   the spread of a square corner under NAT. :numref:`fig-hvt-s-na0p6c0b`
   shows the structure and :numref:`tab-hvt-s-na0p6c0b` lists what is drawn.
   Its layout is that of :ref:`NA0p6C0 <hvt-s-na0p6c0>`, shape for shape,
   shown in :numref:`fig-hvt-l-na0p6c0`.

How it works
   The drawing is identical to :ref:`NA0p6C0 <hvt-s-na0p6c0>`. A vertex
   concentrates the field on a small volume, so its breakdown depends on how
   the implant rounds that one point and on where the NAT outline lands
   beside it, and may vary more than an edge does.

Compared with
   * :ref:`NA0p6C0 <hvt-s-na0p6c0>`: nothing but the position on the die.
   * :ref:`NC0c <hvt-s-nc0c>`: the same check without NAT.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 4195 µm.
   Swept with the same settings as :ref:`NA0p6C0 <hvt-s-na0p6c0>` and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6c0b`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   The mean of the two is the square-corner value under NAT. Their ratio
   joins the comparison of originals and far copies described for
   :ref:`NA0p6c <hvt-s-na0p6c>`.

Limits
   As for :ref:`NA0p6C0 <hvt-s-na0p6c0>`: the corner prediction is probably
   pessimistic.

.. list-table:: NA0p6C0b: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6c0b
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
     - 76.0
     - 46.1
     - 46.1 to 46.1
     - 39.2 to 57.6
     - 0.69 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 46.0
     - 46.0 to 46.0
     - 39.1 to 57.5
     - 0.75 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 76.0
     - 46.1
     - 46.1 to 48.0
     - 39.2 to 60.0
     - 0.69 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 48.0
     - –
     - –
     - –
   * - BD
     - 62.9
     - 46.0
     - 46.0 to 46.0
     - 39.1 to 57.5
     - 0.75 of :ref:`NT20 <hvt-s-nt20>`

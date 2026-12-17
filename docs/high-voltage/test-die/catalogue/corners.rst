.. _hvt-g-corners:

Corners and well size
=====================

The corner series cuts the corners of the plain well by different lengths,
and the size series changes the length of its straight edges. Together they
show where along the outline a well breaks down.

The group has 9 structures: :ref:`NC0 <hvt-s-nc0>`, :ref:`NC15
<hvt-s-nc15>`, :ref:`NC0b <hvt-s-nc0b>`, :ref:`NC2 <hvt-s-nc2>`, :ref:`NC4
<hvt-s-nc4>`, :ref:`NH10 <hvt-s-nh10>`, :ref:`NH35 <hvt-s-nh35>`, :ref:`NC0c
<hvt-s-nc0c>`, :ref:`NC15b <hvt-s-nc15b>`.

Mechanism
---------

At a vertex the depletion region wraps round a point, so the field is higher
there than along a straight edge at the same voltage. The design rules allow
only 45° edges on a well, so a corner is a 45° cut whose length the nominal
radius sets, or no cut at all. A larger well keeps the same eight vertices
and lengthens only its straight edges.

Expected results
----------------

The radii 0 µm, 2 µm, 4 µm, 8 µm (:ref:`NT20 <hvt-s-nt20>`) and 15 µm are
read against the simulated corner sections of :numref:`tab-hvt-mc-radius`. A
breakdown that rises with the cut and then stops shows where the vertices
stop limiting. In the size series :ref:`NH10 <hvt-s-nh10>`, :ref:`NT20
<hvt-s-nt20>` and :ref:`NH35 <hvt-s-nh35>`, a breakdown voltage that does
not move with size is set by the edge section, or by the vertices equally in
all three; leakage should scale with perimeter and area.
:numref:`fig-hvt-g-corners` shows the trend that the simulation predicts.

.. figure:: hvt-g-corners.svg
   :name: fig-hvt-g-corners
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the nominal corner radius,
         0, 2, 4, 8 and 15 µm, for plain wells and for wells under NAT, one
         curve per process, with dashed lines at the published 14 V and at
         57 V and an open triangle where a sweep ended without breakdown.
         The structures of the group are NC0, NC15, NC0b, NC2, NC4, NH10,
         NH35, NC0c, NC15b. The plotted values are those of the tables in
         the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

Every corner on the die is a 45° cut. A cut corner is simulated as an arc of
the nominal radius, and its 135° vertices are not modelled, so its
prediction is optimistic. A square corner is simulated as a cylinder of 1 µm
radius, a thin post far smaller than the depletion region, so its prediction
is probably pessimistic. The sections of :numref:`tab-hvt-mc-radius` are the
corner predictions of :ref:`NC0 <hvt-s-nc0>`, :ref:`NC2 <hvt-s-nc2>`,
:ref:`NC4 <hvt-s-nc4>`, :ref:`NT20 <hvt-s-nt20>` and :ref:`NC15
<hvt-s-nc15>` themselves. The simulation has one section for every size of
well, so :ref:`NH10 <hvt-s-nh10>` and :ref:`NH35 <hvt-s-nh35>` share the
prediction of :ref:`NT20 <hvt-s-nt20>`.

.. _hvt-s-nc0:

NC0
---

.. figure:: hvt-s-NC0.svg
   :name: fig-hvt-s-nc0
   :alt: Plan view and cross-section of NC0: an N-well 30 µm across
         with square corners, an N+ contact ring inside its edge and a P+
         ring 20 µm outside it; nothing drawn in the termination zone. A
         Metal5 lead joins the well to a pad at 1190, 895 µm.

   NC0 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NC0.svg
   :name: fig-hvt-l-nc0
   :alt: Two views of NC0 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NC0 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NC0: drawn parameters and position
   :name: tab-hvt-s-nc0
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Measures what a square corner costs against a corner cut at 45°.
   :numref:`fig-hvt-s-nc0` shows the structure and :numref:`tab-hvt-s-nc0`
   lists what is drawn. :numref:`fig-hvt-l-nc0` shows it in the submitted
   layout.

How it works
   At a vertex the depletion region wraps round a point, so field lines
   converge from more directions than along a straight side and the field is
   higher at the same voltage. A 90° vertex is the sharpest the layout can
   draw. Diffusion of the implant rounds it to a radius of about the well's
   lateral spread.

Compared with
   * :ref:`NC2 <hvt-s-nc2>`: no cut in place of the cut of a 2 µm radius.
   * :ref:`NT20 <hvt-s-nt20>`: four 90° vertices in place of eight of 135°.
   * :ref:`NC15 <hvt-s-nc15>`: no cut in place of the longest cut.
   * :ref:`NM1_6C0 <hvt-s-nm1-6c0>`: no plate in place of a Metal1 plate.
   * :ref:`NC0b <hvt-s-nc0b>`: nothing: a second copy.
   * :ref:`NC0c <hvt-s-nc0c>`: nothing: a third copy, near the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1190, 895 µm.
   Swept again at 85 °C. The light of the avalanche is photographed at the
   current limit on a copy, :ref:`NC0b <hvt-s-nc0b>` or :ref:`NC0c
   <hvt-s-nc0c>`; the four vertices should light first.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc0`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Below
   :ref:`NT20 <hvt-s-nt20>`: the vertices set the breakdown, and a cut is
   worth having. Equal: something other than the corner limits both. The
   series :ref:`NC2 <hvt-s-nc2>`, :ref:`NC4 <hvt-s-nc4>` and :ref:`NT20
   <hvt-s-nt20>` shows how short a cut already recovers the loss, and is
   read against the sections of several radii in
   :numref:`tab-hvt-mc-radius`.

Limits
   The corner section is a cylinder of 1 µm radius, and the depletion region
   at breakdown is 4 µm to 6 µm wide. The section therefore models a thin
   post whose field converges from all round, while a 90° vertex is a wedge
   with less convergence. The corner prediction is probably pessimistic: the
   measured value may be higher. Under assumption A the surface junction
   fails first and hides the corner.

.. list-table:: NC0: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc0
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
     - 46.5
     - 44.6 to 52.4
     - 37.9 to 65.5
     - 0.69 of :ref:`NT20 <hvt-s-nt20>`
   * - BLhi
     - 66.7
     - 44.6
     - –
     - –
     - –
   * - BLlo
     - 94.4
     - 49.8
     - –
     - –
     - –
   * - BLq
     - 79.9
     - 48.4
     - –
     - –
     - –
   * - BLq3
     - 86.2
     - 52.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 46.5
     - 44.6 to 49.7
     - 37.9 to 62.1
     - 0.74 of :ref:`NT20 <hvt-s-nt20>`
   * - BDhi
     - 62.9
     - 44.6
     - –
     - –
     - –
   * - BDlo
     - 62.5
     - 49.7
     - –
     - –
     - –

.. _hvt-s-nc15:

NC15
----

.. figure:: hvt-s-NC15.svg
   :name: fig-hvt-s-nc15
   :alt: Plan view and cross-section of NC15: an N-well 30 µm across
         with corners cut 8.8 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1490,
         895 µm.

   NC15 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NC15.svg
   :name: fig-hvt-l-nc15
   :alt: Two views of NC15 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NC15 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NC15: drawn parameters and position
   :name: tab-hvt-s-nc15
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 8.8 µm along each side, for a nominal radius of 15 µm; eight vertices of 135°
   * - Area and perimeter
     - 745 µm² and 99.4 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 4 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Tells whether the length of the corner cut matters once the vertex is
   135°. :numref:`fig-hvt-s-nc15` shows the structure and
   :numref:`tab-hvt-s-nc15` lists what is drawn. :numref:`fig-hvt-l-nc15`
   shows it in the submitted layout.

How it works
   The cut for a 15 µm radius takes 8.8 µm off each side and leaves an
   almost regular octagon. Its vertices have the same angle as those of
   :ref:`NT20 <hvt-s-nt20>` and stand further apart. If the corners behaved
   like arcs of the nominal radius, a larger radius would hold more.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a cut of 8.8 µm in place of 4.7 µm.
   * :ref:`NC4 <hvt-s-nc4>`: a cut of 8.8 µm in place of 2.3 µm.
   * :ref:`NC0 <hvt-s-nc0>`: the longest cut in place of none.
   * :ref:`NC15b <hvt-s-nc15b>`: nothing: a second copy, near the north of the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 895 µm.
   The light of the avalanche is photographed at the current limit on the
   copy :ref:`NC15b <hvt-s-nc15b>`, to see whether it sits at the eight
   vertices.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc15`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: the vertex angle decides and the nominal
   radius means little. Higher: the cut length matters as a radius would.

Limits
   The well cannot be rounder than this at 30 µm across, so a trend that
   continues has no further point. Its corner section is an arc of the
   nominal radius and its 135° vertices are not simulated, so the prediction
   is optimistic at the vertices: the measured value may be lower.

.. list-table:: NC15: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc15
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
     - 70.6
     - 70.6 to 74.1
     - 60.0 to 92.6
     - 1.05 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.9
     - 74.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nc0b:

NC0b
----

.. figure:: hvt-s-NC0b.svg
   :name: fig-hvt-s-nc0b
   :alt: Plan view and cross-section of NC0b: an N-well 30 µm across
         with square corners, an N+ contact ring inside its edge and a P+
         ring 20 µm outside it; nothing drawn in the termination zone. A
         Metal5 lead joins the well to a pad at 1490, 1045 µm.

   NC0b in plan view and in cross-section.

.. list-table:: NC0b: drawn parameters and position
   :name: tab-hvt-s-nc0b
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 5 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 1045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of the square-cornered well :ref:`NC0 <hvt-s-nc0>`, for the
   spread of a breakdown set at a vertex. :numref:`fig-hvt-s-nc0b` shows the
   structure and :numref:`tab-hvt-s-nc0b` lists what is drawn. Its layout is
   that of :ref:`NC0 <hvt-s-nc0>`, shape for shape, shown in
   :numref:`fig-hvt-l-nc0`.

How it works
   The drawing is identical to :ref:`NC0 <hvt-s-nc0>`. A vertex concentrates
   the field on a small volume, so its breakdown depends on how the implant
   rounds that one point, and may vary more across the die than an edge
   does.

Compared with
   * :ref:`NC0 <hvt-s-nc0>`: nothing but the position on the die.
   * :ref:`NT20b <hvt-s-nt20b>`: the same check on a well with cut corners.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 1045 µm.
   Swept with the same settings as :ref:`NC0 <hvt-s-nc0>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc0b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of :ref:`NC0 <hvt-s-nc0>`, this copy and :ref:`NC0c <hvt-s-nc0c>` is
   the square-corner value. A spread larger than that of the copies of
   :ref:`NT20 <hvt-s-nt20>` points to the vertices.

Limits
   As for :ref:`NC0 <hvt-s-nc0>`: the corner prediction is probably
   pessimistic. It stands close to :ref:`NC0 <hvt-s-nc0>`, so it shows the
   spread between neighbours and not across the die; :ref:`NC0c
   <hvt-s-nc0c>` does that.

.. list-table:: NC0b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc0b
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
     - 46.5
     - 46.5 to 48.4
     - 39.5 to 60.5
     - 0.69 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 48.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 46.5
     - 46.5 to 46.5
     - 39.5 to 58.1
     - 0.74 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nc2:

NC2
---

.. figure:: hvt-s-NC2.svg
   :name: fig-hvt-s-nc2
   :alt: Plan view and cross-section of NC2: an N-well 30 µm across
         with corners cut 1.2 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1790,
         2695 µm.

   NC2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NC2.svg
   :name: fig-hvt-l-nc2
   :alt: Two views of NC2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NC2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NC2: drawn parameters and position
   :name: tab-hvt-s-nc2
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2695 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The shortest corner cut: that of a 2 µm radius, 1.2 µm along each side.
   :numref:`fig-hvt-s-nc2` shows the structure and :numref:`tab-hvt-s-nc2`
   lists what is drawn. :numref:`fig-hvt-l-nc2` shows it in the submitted
   layout.

How it works
   Each 90° corner becomes two vertices of 135° only 1.2 µm apart. The
   depletion region at breakdown is several micrometres wide, so it may
   still see the pair as one sharp corner, or already as two blunt ones.

Compared with
   * :ref:`NC0 <hvt-s-nc0>`: a cut of 1.2 µm in place of none.
   * :ref:`NC4 <hvt-s-nc4>`: a cut of 1.2 µm in place of 2.3 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 2695 µm.
   The light of the avalanche, photographed at the current limit, shows
   whether the vertices still light first.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc2`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   series :ref:`NC0 <hvt-s-nc0>`, this structure, :ref:`NC4 <hvt-s-nc4>`,
   :ref:`NT20 <hvt-s-nt20>` and :ref:`NC15 <hvt-s-nc15>` is read against the
   sections of several radii in :numref:`tab-hvt-mc-radius`. A value near
   :ref:`NC0 <hvt-s-nc0>`: a cut this short gains nothing. A value near
   :ref:`NT20 <hvt-s-nt20>`: any cut recovers the loss.

Limits
   Its corner section is an arc of 2 µm radius, and its 135° vertices are
   not simulated, so the prediction is optimistic at the vertices: the
   measured value may be lower.

.. list-table:: NC2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc2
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
     - 53.8
     - 53.8 to 56.1
     - 45.7 to 70.1
     - 0.80 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 56.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 53.5
     - 53.5 to 53.5
     - 45.5 to 66.9
     - 0.85 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nc4:

NC4
---

.. figure:: hvt-s-NC4.svg
   :name: fig-hvt-s-nc4
   :alt: Plan view and cross-section of NC4: an N-well 30 µm across
         with corners cut 2.3 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1790,
         2845 µm.

   NC4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NC4.svg
   :name: fig-hvt-l-nc4
   :alt: Two views of NC4 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NC4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NC4: drawn parameters and position
   :name: tab-hvt-s-nc4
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 17 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A corner cut of a 4 µm radius, 2.3 µm along each side: half the standard
   cut. :numref:`fig-hvt-s-nc4` shows the structure and
   :numref:`tab-hvt-s-nc4` lists what is drawn. :numref:`fig-hvt-l-nc4`
   shows it in the submitted layout.

How it works
   The vertices stand 2.3 µm apart, about half the width of the depletion
   region at breakdown. The field at each vertex is lower than at a square
   corner, because each turns the edge by 45° and not 90°.

Compared with
   * :ref:`NC2 <hvt-s-nc2>`: a cut of 2.3 µm in place of 1.2 µm.
   * :ref:`NT20 <hvt-s-nt20>`: a cut of 2.3 µm in place of 4.7 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 2845 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc4`. The row
   of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: half the standard cut is enough, and a
   product can save the area. Below: the cut length still matters at this
   size. The arc sections of the simulation put it below.

Limits
   As for :ref:`NC2 <hvt-s-nc2>`: the prediction is optimistic at the
   vertices.

.. list-table:: NC4: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc4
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
     - 61.2
     - 61.2 to 64.1
     - 52.0 to 80.1
     - 0.91 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 64.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 59.8
     - 59.8 to 59.8
     - 50.8 to 74.8
     - 0.95 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nh10:

NH10
----

.. figure:: hvt-s-NH10.svg
   :name: fig-hvt-s-nh10
   :alt: Plan view and cross-section of NH10: an N-well 20 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1490,
         3595 µm.

   NH10 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NH10.svg
   :name: fig-hvt-l-nh10
   :alt: Two views of NH10 from above, drawn from the submission file.
         Silicon: a square N-well 20 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NH10 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NH10: drawn parameters and position
   :name: tab-hvt-s-nh10
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 20 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 356 µm² and 69.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A well 20 µm across in place of 30 µm, with the same corners: the small
   end of the size series. :numref:`fig-hvt-s-nh10` shows the structure and
   :numref:`tab-hvt-s-nh10` lists what is drawn. :numref:`fig-hvt-l-nh10`
   shows it in the submitted layout.

How it works
   The corner cut stays that of an 8 µm radius, so the eight vertices keep
   their shape while each straight edge shrinks from 20.6 µm to 10.6 µm. A
   breakdown set at the vertices or along the edge section is the same at
   every size; leakage scales with perimeter and area.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a well 20 µm across in place of 30 µm.
   * :ref:`NH35 <hvt-s-nh35>`: a well 20 µm across in place of 70 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 3595 µm.
   The leakage below breakdown is compared too: in proportion to the
   perimeter it comes from the edge, in proportion to the area from the
   bottom.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nh10`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   breakdown voltage equal to :ref:`NT20 <hvt-s-nt20>` and :ref:`NH35
   <hvt-s-nh35>`: size does not matter, and the result applies to wells of
   any size. One that rises with size: a small well carries more of a
   three-dimensional field concentration than its sections show.

Limits
   The two-dimensional simulation has the same section for every size, so
   its prediction is that of :ref:`NT20 <hvt-s-nt20>`. The series cannot
   tell the vertices from the edge, since both stay the same; the corner
   series does that.

.. list-table:: NH10: predicted breakdown voltage by process
   :name: tab-hvt-sp-nh10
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

.. _hvt-s-nh35:

NH35
----

.. figure:: hvt-s-NH35.svg
   :name: fig-hvt-s-nh35
   :alt: Plan view and cross-section of NH35: an N-well 70 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1790,
         3595 µm.

   NH35 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NH35.svg
   :name: fig-hvt-l-nh35
   :alt: Two views of NH35 from above, drawn from the submission file.
         Silicon: a square N-well 70 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NH35 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NH35: drawn parameters and position
   :name: tab-hvt-s-nh35
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 70 µm
   * - Corners
     - Cut of 4.7 µm along each side, for a nominal radius of 8 µm; eight vertices of 135°
   * - Area and perimeter
     - 4856 µm² and 269.0 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 22 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 3595 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A well 70 µm across in place of 30 µm: the large end of the size series.
   :numref:`fig-hvt-s-nh35` shows the structure and :numref:`tab-hvt-s-nh35`
   lists what is drawn. :numref:`fig-hvt-l-nh35` shows it in the submitted
   layout.

How it works
   The straight edges grow to 60.6 µm while the eight vertices stay those of
   :ref:`NT20 <hvt-s-nt20>`. A longer edge has more places where a defect or
   a local doping peak can start avalanche, so a weak spot shows as a lower
   value or a softer knee.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: a well 70 µm across in place of 30 µm.
   * :ref:`NH10 <hvt-s-nh10>`: a well 70 µm across in place of 20 µm.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1790, 3595 µm.
   As for :ref:`NH10 <hvt-s-nh10>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nh35`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20 <hvt-s-nt20>`: the edge is uniform and the vertices limit
   as before. Lower: the longer edge holds a weaker spot, and a product's
   larger wells would hold less than the standard well.

Limits
   As for :ref:`NH10 <hvt-s-nh10>`: the prediction is that of :ref:`NT20
   <hvt-s-nt20>`.

.. list-table:: NH35: predicted breakdown voltage by process
   :name: tab-hvt-sp-nh35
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

.. _hvt-s-nc0c:

NC0c
----

.. figure:: hvt-s-NC0c.svg
   :name: fig-hvt-s-nc0c
   :alt: Plan view and cross-section of NC0c: an N-well 30 µm across
         with square corners, an N+ contact ring inside its edge and a P+
         ring 20 µm outside it; nothing drawn in the termination zone. A
         Metal5 lead joins the well to a pad at 890, 3895 µm.

   NC0c in plan view and in cross-section.

.. list-table:: NC0c: drawn parameters and position
   :name: tab-hvt-s-nc0c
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
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The third copy of the square-cornered well :ref:`NC0 <hvt-s-nc0>`, near
   the north of the die. :numref:`fig-hvt-s-nc0c` shows the structure and
   :numref:`tab-hvt-s-nc0c` lists what is drawn. Its layout is that of
   :ref:`NC0 <hvt-s-nc0>`, shape for shape, shown in
   :numref:`fig-hvt-l-nc0`.

How it works
   The drawing is identical to :ref:`NC0 <hvt-s-nc0>`. A vertex concentrates
   the field on a small volume, so its breakdown depends on how the implant
   rounds one point. A gradient along the die, in implant dose or oxide
   thickness, would move every far copy the same way against its original,
   and the pairs further apart the most. Random spread scatters the ratios
   both ways. The report gives the median over the dies of this copy over
   :ref:`NC0 <hvt-s-nc0>` on the same die, which agrees within 15 %.

Compared with
   * :ref:`NC0 <hvt-s-nc0>`: nothing but the position on the die.
   * :ref:`NC0b <hvt-s-nc0b>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 890, 3895 µm.
   Swept with the same settings as :ref:`NC0 <hvt-s-nc0>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc0c`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   square-corner value is the mean of the three copies.

Limits
   As for :ref:`NC0 <hvt-s-nc0>`: the corner prediction is probably
   pessimistic.

.. list-table:: NC0c: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc0c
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
     - 46.5
     - 46.5 to 48.4
     - 39.5 to 60.5
     - 0.69 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 48.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 46.5
     - 46.5 to 46.5
     - 39.5 to 58.1
     - 0.74 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nc15b:

NC15b
-----

.. figure:: hvt-s-NC15b.svg
   :name: fig-hvt-s-nc15b
   :alt: Plan view and cross-section of NC15b: an N-well 30 µm across
         with corners cut 8.8 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1490,
         4045 µm.

   NC15b in plan view and in cross-section.

.. list-table:: NC15b: drawn parameters and position
   :name: tab-hvt-s-nc15b
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 30 µm
   * - Corners
     - Cut of 8.8 µm along each side, for a nominal radius of 15 µm; eight vertices of 135°
   * - Area and perimeter
     - 745 µm² and 99.4 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 25 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 4045 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NC15 <hvt-s-nc15>`, the longest corner cut, near
   the north of the die. :numref:`fig-hvt-s-nc15b` shows the structure and
   :numref:`tab-hvt-s-nc15b` lists what is drawn. Its layout is that of
   :ref:`NC15 <hvt-s-nc15>`, shape for shape, shown in
   :numref:`fig-hvt-l-nc15`.

How it works
   The drawing is identical to :ref:`NC15 <hvt-s-nc15>`. With the corners
   set by vertices of 135°, its pair with :ref:`NC15 <hvt-s-nc15>` and that
   of :ref:`NC0 <hvt-s-nc0>` with :ref:`NC0c <hvt-s-nc0c>` show whether a
   gradient acts on corners and straight edges alike. A gradient along the
   die, in implant dose or oxide thickness, would move every far copy the
   same way against its original, and the pairs further apart the most.
   Random spread scatters the ratios both ways. The report gives the median
   over the dies of this copy over :ref:`NC15 <hvt-s-nc15>` on the same die,
   which agrees within 15 %.

Compared with
   * :ref:`NC15 <hvt-s-nc15>`: nothing but the position on the die.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 4045 µm.
   Swept with the same settings as :ref:`NC15 <hvt-s-nc15>` and in the same
   session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nc15b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   value of the longest cut is the mean of the two copies.

Limits
   As for :ref:`NC15 <hvt-s-nc15>`: the prediction is optimistic at the
   vertices.

.. list-table:: NC15b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nc15b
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
     - 70.6
     - 70.6 to 74.1
     - 60.0 to 92.6
     - 1.05 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 79.8
     - 74.1
     - –
     - –
     - –
   * - BD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

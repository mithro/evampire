.. _hvt-g-six-volt:

6 V area
========

These structures lie under the Dualgate layer, which marks the area of the
thick-oxide 6 V transistors, wholly or in part. They repeat the plain well,
the drawn P-well and NAT of the 3.3 V area, where every other structure
lies.

The group has 6 structures: :ref:`NT20V <hvt-s-nt20v>`, :ref:`NW0V
<hvt-s-nw0v>`, :ref:`NT20Vw <hvt-s-nt20vw>`, :ref:`NA0p6V <hvt-s-na0p6v>`,
:ref:`NT20Vt <hvt-s-nt20vt>`, :ref:`NT20Vb <hvt-s-nt20vb>`.

Mechanism
---------

The foundry's two N-well diode models have the same capacitance and
different breakdown voltages, 11 V in the 3.3 V area and 14 V in the 6 V
area. Equal capacitance suggests the same well, so a difference would lie in
what surrounds it: a P-well, or a surface implant, that differs between the
two areas.

Expected results
----------------

The mean of :ref:`NT20V <hvt-s-nt20v>` and :ref:`NT20Vb <hvt-s-nt20vb>`
against the group 1 value says whether the area matters at all. :ref:`NT20Vw
<hvt-s-nt20vw>`, with the layer over the well and its edge only, and
:ref:`NT20Vt <hvt-s-nt20vt>`, with it over the termination only, say which
of the two carries a difference. :ref:`NW0V <hvt-s-nw0v>` against :ref:`NW0
<hvt-s-nw0>` says whether the area changes the N-well to P-well junction
that under A sets every N-well, and :ref:`NA0p6V <hvt-s-na0p6v>` against
:ref:`NA0p6 <hvt-s-na0p6>` whether NAT acts alike. The large well :ref:`CVNV
<hvt-s-cvnv>` checks the equal capacitance. :numref:`fig-hvt-g-six-volt`
shows the trend that the simulation predicts.

.. figure:: hvt-g-dualgate.svg
   :name: fig-hvt-g-six-volt
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the plain well with the 6
         V area over the whole structure, the well only and the termination
         only, the well against a drawn P-well and the well under NAT, each
         beside its twin in the 3.3 V area, one curve per process, with
         dashed lines at the published 14 V and at 57 V and an open triangle
         where a sweep ended without breakdown. The structures of the group
         are NT20V, NW0V, NT20Vw, NA0p6V, NT20Vt, NT20Vb. The plotted values
         are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The layer's edge on :ref:`NT20Vw <hvt-s-nt20vw>` and :ref:`NT20Vt
<hvt-s-nt20vt>` lies 0.5 µm beyond the well's edge, inside the depletion
region, so a change confined to that strip shows in both. No member has a
copy but :ref:`NT20V <hvt-s-nt20v>`, and the members are simulated with the
sections of their twins.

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

.. figure:: ../layout/hvt-l-NT20V.svg
   :name: fig-hvt-l-nt20v
   :alt: Two views of NT20V from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dotted outline of the 6 V area; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NT20V in the submitted layout, with the line A to A′ of the cross-section.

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
     - 6 V: the thick-oxide layer covers the whole structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 12 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2095 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Shows whether an N-well in the 6 V area breaks down differently from one
   in the 3.3 V area. :numref:`fig-hvt-s-nt20v` shows the structure and
   :numref:`tab-hvt-s-nt20v` lists what is drawn. :numref:`fig-hvt-l-nt20v`
   shows it in the submitted layout.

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
   * :ref:`NT20Vw <hvt-s-nt20vw>`: the layer over the whole structure in place of over the well
     and its edge only.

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
   between the two areas. :ref:`NT20Vw <hvt-s-nt20vw>` and :ref:`NT20Vt
   <hvt-s-nt20vt>` then show whether the well or its termination carries the
   difference, and :ref:`NW0V <hvt-s-nw0v>` and :ref:`NA0p6V <hvt-s-na0p6v>`
   which surrounding.

Limits
   The layer covers the termination zone as well as the well, so this
   structure alone cannot assign a difference to either; the split pair
   does. A difference counts only if it exceeds the spread of the copies of
   :ref:`NT20 <hvt-s-nt20>`. The simulation has no 6 V section, so its
   prediction is that of :ref:`NT20 <hvt-s-nt20>`.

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

.. figure:: ../layout/hvt-l-NW0V.svg
   :name: fig-hvt-l-nw0v
   :alt: Two views of NW0V from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a drawn P-well outside it; the dotted outline of
         the 6 V area; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   NW0V in the submitted layout, with the line A to A′ of the cross-section.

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
     - 6 V: the thick-oxide layer covers the whole structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The N-well touching a drawn P-well, in the 6 V area: whether the junction
   that sets every N-well under assumption A changes there.
   :numref:`fig-hvt-s-nw0v` shows the structure and :numref:`tab-hvt-s-nw0v`
   lists what is drawn. :numref:`fig-hvt-l-nw0v` shows it in the submitted
   layout.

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
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nw0v`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Above
   :ref:`NW0 <hvt-s-nw0>` by about the difference of the models: the 6 V
   area has a different P-well, or a different N-well edge. Equal to
   :ref:`NW0 <hvt-s-nw0>` while :ref:`NT20V <hvt-s-nt20v>` differs from
   :ref:`NT20 <hvt-s-nt20>`: the difference lies elsewhere.

Limits
   Under assumption B it lies in the other regime from :ref:`NT20V
   <hvt-s-nt20v>`, as :ref:`NW0 <hvt-s-nw0>` does from :ref:`NT20
   <hvt-s-nt20>`. The simulation has no 6 V section, so its prediction is
   that of :ref:`NW0 <hvt-s-nw0>`.

.. list-table:: NW0V: predicted breakdown voltage by process
   :name: tab-hvt-sp-nw0v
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

.. _hvt-s-nt20vw:

NT20Vw
------

.. figure:: hvt-s-NT20Vw.svg
   :name: fig-hvt-s-nt20vw
   :alt: Plan view and cross-section of NT20Vw: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; 6 V area over the well
         only. A Metal5 lead joins the well to a pad at 1490, 2995 µm.

   NT20Vw in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT20Vw.svg
   :name: fig-hvt-l-nt20vw
   :alt: Two views of NT20Vw from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dotted outline of the 6 V area; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NT20Vw in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT20Vw: drawn parameters and position
   :name: tab-hvt-s-nt20vw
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
     - 6 V: the thick-oxide layer covers the well and its edge, to 0.5 µm beyond the edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The plain well with only the well and its edge in the 6 V area: half of
   the pair that locates where the 6 V area changes the junction.
   :numref:`fig-hvt-s-nt20vw` shows the structure and
   :numref:`tab-hvt-s-nt20vw` lists what is drawn.
   :numref:`fig-hvt-l-nt20vw` shows it in the submitted layout.

How it works
   The Dualgate layer, which marks where the thick gate oxide of the 6 V
   transistors is grown, covers the well and ends 0.5 µm beyond its edge;
   the termination zone lies in the 3.3 V area. If the 6 V area changes the
   N-well itself or its edge, this structure carries the change; if it
   changes what lies beside the well, :ref:`NT20Vt <hvt-s-nt20vt>` does.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: the well and its edge in the 6 V area in place of nothing.
   * :ref:`NT20V <hvt-s-nt20v>`: the layer over the well and its edge only in place of over the
     whole structure.
   * :ref:`NT20Vt <hvt-s-nt20vt>`: the layer over the well in place of over the termination.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 1490, 2995 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20vw`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20V <hvt-s-nt20v>` and different from :ref:`NT20
   <hvt-s-nt20>`: the well or its edge carries the difference. Equal to
   :ref:`NT20 <hvt-s-nt20>`: the termination does, and :ref:`NT20Vt
   <hvt-s-nt20vt>` should equal :ref:`NT20V <hvt-s-nt20v>`.

Limits
   The layer's edge 0.5 µm beyond the well's edge lies inside the depletion
   region, so a change confined to that strip shows in either structure. It
   has no copy, and the simulation has no 6 V section, so its prediction is
   that of :ref:`NT20 <hvt-s-nt20>`.

.. list-table:: NT20Vw: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20vw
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

.. figure:: ../layout/hvt-l-NA0p6V.svg
   :name: fig-hvt-l-na0p6v
   :alt: Two views of NA0p6V from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; the
         dotted outline of the 6 V area; and the P+ ring round all. Metal:
         Metal1 over the contacts of the well and of the P+ ring; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NA0p6V in the submitted layout, with the line A to A′ of the cross-section.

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
     - 6 V: the thick-oxide layer covers the whole structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 18 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2995 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   NAT from 0.6 µm in the 6 V area. :numref:`fig-hvt-s-na0p6v` shows the
   structure and :numref:`tab-hvt-s-na0p6v` lists what is drawn.
   :numref:`fig-hvt-l-na0p6v` shows it in the submitted layout.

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
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-na0p6v`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NA0p6 <hvt-s-na0p6>`: NAT acts the same in both areas.

Limits
   As for :ref:`NA0p6 <hvt-s-na0p6>`: a strip of 0.6 µm always remains
   beside the well. The simulation has no 6 V section, so its prediction is
   that of :ref:`NA0p6 <hvt-s-na0p6>`.

.. list-table:: NA0p6V: predicted breakdown voltage by process
   :name: tab-hvt-sp-na0p6v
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
     - 67.1
     - 67.1 to 67.1
     - 57.0 to 83.9
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.9
     - 62.9 to 62.9
     - 53.5 to 78.6
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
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

.. _hvt-s-nt20vt:

NT20Vt
------

.. figure:: hvt-s-NT20Vt.svg
   :name: fig-hvt-s-nt20vt
   :alt: Plan view and cross-section of NT20Vt: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; 6 V area over the
         termination only. A Metal5 lead joins the well to a pad at 290,
         3145 µm.

   NT20Vt in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NT20Vt.svg
   :name: fig-hvt-l-nt20vt
   :alt: Two views of NT20Vt from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dotted outline of the 6 V area; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   NT20Vt in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NT20Vt: drawn parameters and position
   :name: tab-hvt-s-nt20vt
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
     - 6 V: the thick-oxide layer covers the termination only, outside 0.5 µm beyond the edge
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 19 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 3145 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The plain well with only its termination in the 6 V area: the other half
   of the pair with :ref:`NT20Vw <hvt-s-nt20vw>`. :numref:`fig-hvt-s-nt20vt`
   shows the structure and :numref:`tab-hvt-s-nt20vt` lists what is drawn.
   :numref:`fig-hvt-l-nt20vt` shows it in the submitted layout.

How it works
   The Dualgate layer covers everything outside a line 0.5 µm beyond the
   well's edge, out to the edge of the fill block; the well and its edge lie
   in the 3.3 V area. A P-well or a surface implant that the 6 V area places
   beside a well acts here and not in :ref:`NT20Vw <hvt-s-nt20vw>`.

Compared with
   * :ref:`NT20 <hvt-s-nt20>`: the termination in the 6 V area in place of nothing.
   * :ref:`NT20V <hvt-s-nt20v>`: the layer over the termination only in place of over the whole
     structure.
   * :ref:`NT20Vw <hvt-s-nt20vw>`: the layer over the termination in place of over the well.

Measurement
   Procedure :ref:`P1 <hvt-p1>` applies. The well pad is at 290, 3145 µm.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20vt`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Equal
   to :ref:`NT20V <hvt-s-nt20v>` and different from :ref:`NT20
   <hvt-s-nt20>`: what surrounds the well in the 6 V area carries the
   difference, and :ref:`NW0V <hvt-s-nw0v>` and :ref:`NA0p6V <hvt-s-na0p6v>`
   show which surrounding.

Limits
   As for :ref:`NT20Vw <hvt-s-nt20vw>`. A difference that neither structure
   carries alone needs the layer over both the well and its surroundings, as
   in :ref:`NT20V <hvt-s-nt20v>`.

.. list-table:: NT20Vt: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20vt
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
     - 6 V: the thick-oxide layer covers the whole structure
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 24 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 3895 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NT20V <hvt-s-nt20v>`, the plain well in the 6 V
   area. :numref:`fig-hvt-s-nt20vb` shows the structure and
   :numref:`tab-hvt-s-nt20vb` lists what is drawn. Its layout is that of
   :ref:`NT20V <hvt-s-nt20v>`, shape for shape, shown in
   :numref:`fig-hvt-l-nt20v`.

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
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nt20vb`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   mean of the two is compared with the group 1 value; a difference counts
   only if it exceeds the spread of the copies of :ref:`NT20 <hvt-s-nt20>`.

Limits
   As for :ref:`NT20V <hvt-s-nt20v>`.

.. list-table:: NT20Vb: predicted breakdown voltage by process
   :name: tab-hvt-sp-nt20vb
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

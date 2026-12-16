.. _hvt-g-capacitance-wells:

Capacitance wells and open references
=====================================

Eleven wells are large enough for their capacitance to be measured: N-wells
at three sizes, N-wells under NAT at three sizes, deep N-wells at two, an
N-well in the 6 V area, and copies of two of them. Two more structures have
a pad and a lead with no well. Together they give the doping under the wells
and the part of every reading that the pad contributes.

The group has 13 structures: :ref:`OPEN <hvt-s-open>`, :ref:`OPENb
<hvt-s-openb>`, :ref:`CVN <hvt-s-cvn>`, :ref:`CVD <hvt-s-cvd>`, :ref:`CVN2
<hvt-s-cvn2>`, :ref:`CVNA <hvt-s-cvna>`, :ref:`CVNA2 <hvt-s-cvna2>`,
:ref:`CVD2 <hvt-s-cvd2>`, :ref:`CVN3 <hvt-s-cvn3>`, :ref:`CVNA3
<hvt-s-cvna3>`, :ref:`CVNb <hvt-s-cvnb>`, :ref:`CVNV <hvt-s-cvnv>`,
:ref:`CVNAb <hvt-s-cvnab>`.

Mechanism
---------

The capacitance of a reverse-biased junction is that of a slab of silicon as
thick as the depletion region. As the voltage rises the region widens and
the capacitance falls. How fast it falls at each voltage gives the doping at
the edge of the region, so a sweep reads the doping profile downwards from
the junction. Wells of three sizes separate the flat bottom from the edge by
a fit that also has a residual.

Expected results
----------------

A capacitance that keeps falling means lightly doped silicon continues below
the well. A capacitance that stops falling means the depletion region has
met a heavily doped layer. For an N-well that would be the deep P layer of
assumption D. :numref:`fig-hvt-g-capacitance-wells` shows the trend that the
simulation predicts.

.. figure:: hvt-g-large.svg
   :name: fig-hvt-g-capacitance-wells
   :alt: Graph of the capacitance of the N-wells 200 µm and 100 µm
         across against reverse voltage from 0 V to 10 V, computed from the
         published junction model. The structures of the group are OPEN,
         OPENb, CVN, CVD, CVN2, CVNA, CVNA2, CVD2, CVN3, CVNA3, CVNb, CVNV,
         CVNAb. The plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The sweep cannot go beyond the breakdown voltage of the well's own edge.
Every large well receives dummy fill inside the well. Series resistance in
the well and the substrate distorts the reading at high frequency. The
smallest wells, 76 µm across, have the least capacitance, so the meter's
resolution weighs most on them.

.. _hvt-s-open:

OPEN
----

.. figure:: hvt-s-OPEN.svg
   :name: fig-hvt-s-open
   :alt: Plan view and cross-section of OPEN: a Metal5 lead and a pad
         100 µm square over bare substrate, with no well.

   OPEN in plan view and in cross-section.

.. figure:: ../layout/hvt-l-OPEN.svg
   :name: fig-hvt-l-open
   :alt: Two views of OPEN from above, drawn from the submission file.
         The silicon is empty. In the metal a Metal5 lead enters from the
         east and ends over bare silicon.

   OPEN in the submitted layout.

.. list-table:: OPEN: drawn parameters and position
   :name: tab-hvt-s-open
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 11 of the floor plan, counted from 0 at the south
   * - Pad, centre x, y
     - 890, 1945 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The part of every reading that is not the junction: a pad and a lead with
   no well. :numref:`fig-hvt-s-open` shows the structure and
   :numref:`tab-hvt-s-open` lists what is drawn. :numref:`fig-hvt-l-open`
   shows it in the submitted layout.

How it works
   A Metal5 lead and a pad stand over bare substrate on a standard site.
   Whatever capacitance and leakage they show, every other structure shows
   too, and it is subtracted.

Compared with
   * :ref:`OPENb <hvt-s-openb>`: nothing: a second copy.
   * :ref:`NT20 <hvt-s-nt20>`: no well under the lead in place of one.
   * :ref:`CVN2 <hvt-s-cvn2>`: no well in place of a large one.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The pad is at
   890, 1945 µm. Swept to the full 150 V on every die, which no junction
   structure may reach. Its capacitance, averaged with that of :ref:`OPENb
   <hvt-s-openb>` on the same die, is subtracted from every large well.

Predicted
   No breakdown voltage is simulated for this structure. Its current at each
   voltage, or that of :ref:`OPENb <hvt-s-openb>` where it is larger, is the
   floor below which no structure's current means anything.

Limits
   Its lead has the standard length, and those of the large wells differ by
   tens of micrometres. Dummy Metal4 lies under its pad as under every pad.

.. _hvt-s-openb:

OPENb
-----

.. figure:: hvt-s-OPENb.svg
   :name: fig-hvt-s-openb
   :alt: Plan view and cross-section of OPENb: a Metal5 lead and a pad
         100 µm square over bare substrate, with no well.

   OPENb in plan view and in cross-section.

.. list-table:: OPENb: drawn parameters and position
   :name: tab-hvt-s-openb
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 23 of the floor plan, counted from 0 at the south
   * - Pad, centre x, y
     - 1190, 3745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`OPEN <hvt-s-open>`, in the north half of the die,
   about 1.8 mm from the first and nearer the large wells.
   :numref:`fig-hvt-s-openb` shows the structure and
   :numref:`tab-hvt-s-openb` lists what is drawn. Its layout is that of
   :ref:`OPEN <hvt-s-open>`, shape for shape, shown in
   :numref:`fig-hvt-l-open`.

How it works
   The drawing is identical to :ref:`OPEN <hvt-s-open>`. The capacitance of
   a pad depends on the dielectric under it and the fill below, which may
   vary along the die, and its leakage on the passivation round it.

Compared with
   * :ref:`OPEN <hvt-s-open>`: nothing but the position on the die.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The pad is at
   1190, 3745 µm. Swept to the full 150 V on every die, as :ref:`OPEN
   <hvt-s-open>` is.

Predicted
   No breakdown voltage is simulated for this structure. The mean of the two
   copies, on the same die, is subtracted from every large well, and their
   difference is reported as the uncertainty of that subtraction. At each
   voltage the larger of the two currents is the floor of the current check.

Limits
   Two pads give a difference, not a gradient. A difference far above the
   meter's 10 fF would point to a probe fault rather than the die.

.. _hvt-s-cvn:

CVN
---

.. figure:: hvt-s-CVN.svg
   :name: fig-hvt-s-cvn
   :alt: Plan view and cross-section of CVN: an N-well 200 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 362,
         4570 µm.

   CVN in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVN.svg
   :name: fig-hvt-l-cvn
   :alt: Two views of CVN from above, drawn from the submission file.
         Silicon: a square N-well 200 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   CVN in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVN: drawn parameters and position
   :name: tab-hvt-s-cvn
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 200 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 39725 µm² and 772.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 1 of 2 (numbered from the south), position 1 from the west
   * - Well pad, centre x, y
     - 362, 4570 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The largest N-well: 200 µm across, for the doping profile under an
   N-well. :numref:`fig-hvt-s-cvn` shows the structure and
   :numref:`tab-hvt-s-cvn` lists what is drawn. :numref:`fig-hvt-l-cvn`
   shows it in the submitted layout.

How it works
   Its flat bottom supplies more than nine tenths of its capacitance, so the
   reading is mostly that of a flat junction. Sweeping the reverse voltage
   moves the edge of the depletion region downwards and reads the doping
   there.

Compared with
   * :ref:`CVN2 <hvt-s-cvn2>`: 200 µm across in place of 100 µm.
   * :ref:`CVNb <hvt-s-cvnb>`: nothing: a second copy.
   * :ref:`CVD <hvt-s-cvd>`: an N-well in place of a deep N-well.
   * :ref:`OPEN <hvt-s-open>`: a well under the lead in place of none.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 362, 4570 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. The bias stays within 80 % of the lowest breakdown voltage that
   :ref:`P1 <hvt-p1>` gives for :ref:`NW0 <hvt-s-nw0>`, :ref:`NT5
   <hvt-s-nt5>` and :ref:`NT20 <hvt-s-nt20>` on the same die.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvn`). On each die the mean of this well and
   :ref:`CVNb <hvt-s-cvnb>`, with :ref:`CVN2 <hvt-s-cvn2>` and :ref:`CVN3
   <hvt-s-cvn3>`, gives the capacitance per area and per length of edge by a
   fit over three sizes, and from the first the doping against depth.

Limits
   It has no fill block, so dummy fill lies inside the well. Its P+ ring is
   6 µm away, and if P-well surrounds it the sweep ends near 10 V. Even
   then, the capacitance below 10 V differs between a well with a deep P
   layer under it and one without.

.. list-table:: CVN: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvn
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 5.925
   * - Edge
     - 0.454
   * - Total
     - 6.378

.. _hvt-s-cvd:

CVD
---

.. figure:: hvt-s-CVD.svg
   :name: fig-hvt-s-cvd
   :alt: Plan view and cross-section of CVD: a deep N-well 200 µm
         across with corners cut 11.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 724,
         4570 µm.

   CVD in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVD.svg
   :name: fig-hvt-l-cvd
   :alt: Two views of CVD from above, drawn from the submission file.
         Silicon: a square deep N-well 200 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   CVD in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVD: drawn parameters and position
   :name: tab-hvt-s-cvd
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
   * - Side of the well
     - 200 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 39725 µm² and 772.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 1 of 2 (numbered from the south), position 2 from the west
   * - Well pad, centre x, y
     - 724, 4570 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The large deep N-well: 200 µm across, for the doping under a deep N-well.
   :numref:`fig-hvt-s-cvd` shows the structure and :numref:`tab-hvt-s-cvd`
   lists what is drawn. :numref:`fig-hvt-l-cvd` shows it in the submitted
   layout.

How it works
   The published deep N-well capacitance falls unusually slowly with
   voltage. That is what a heavily doped layer close under the well would
   cause, because the depletion region has little room to widen. This well
   measures that curve on silicon.

Compared with
   * :ref:`CVD2 <hvt-s-cvd2>`: 200 µm across in place of 100 µm.
   * :ref:`CVN <hvt-s-cvn>`: a deep N-well in place of an N-well.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 724, 4570 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. Its limit comes from the small deep N-wells :ref:`DT20
   <hvt-s-dt20>` and :ref:`DT5 <hvt-s-dt5>`, which are expected to break
   down near 30 V.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvd`). With :ref:`CVD2 <hvt-s-cvd2>`, the
   capacitance per area and per length of edge of the deep N-well, each
   against the published model. An area part that falls as slowly as the
   model's confirms a heavily doped layer under the deep N-well.

Limits
   Two sizes give an exact split with no residual, so nothing checks that
   area and edge alone describe it. The N-well band under its contact adds
   capacitance at the perimeter, which the split counts as edge. It has no
   fill block.

.. list-table:: CVD: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvd
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 9.136
   * - Edge
     - 0.559
   * - Total
     - 9.695

.. _hvt-s-cvn2:

CVN2
----

.. figure:: hvt-s-CVN2.svg
   :name: fig-hvt-s-cvn2
   :alt: Plan view and cross-section of CVN2: an N-well 100 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 986,
         4570 µm.

   CVN2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVN2.svg
   :name: fig-hvt-l-cvn2
   :alt: Two views of CVN2 from above, drawn from the submission file.
         Silicon: a square N-well 100 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   CVN2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVN2: drawn parameters and position
   :name: tab-hvt-s-cvn2
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 100 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 9725 µm² and 372.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 1 of 2 (numbered from the south), position 3 from the west
   * - Well pad, centre x, y
     - 986, 4570 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The middle N-well: 100 µm across, the second of three sizes that separate
   the capacitance of the edge from that of the bottom.
   :numref:`fig-hvt-s-cvn2` shows the structure and :numref:`tab-hvt-s-cvn2`
   lists what is drawn. :numref:`fig-hvt-l-cvn2` shows it in the submitted
   layout.

How it works
   Its area is a quarter of that of :ref:`CVN <hvt-s-cvn>` and its perimeter
   about half, so the edge supplies a larger share of its capacitance: about
   13 % at 0 V by the published model, against 7 % for :ref:`CVN
   <hvt-s-cvn>` and 17 % for :ref:`CVN3 <hvt-s-cvn3>`. Two unknowns and
   three sizes leave one degree of freedom, which shows whether area and
   edge alone describe the wells.

Compared with
   * :ref:`CVN <hvt-s-cvn>`: 100 µm across in place of 200 µm.
   * :ref:`CVN3 <hvt-s-cvn3>`: 100 µm across in place of 76 µm.
   * :ref:`CVNA <hvt-s-cvna>`: no NAT and a ring at 6 µm in place of NAT and a ring at 20 µm.
   * :ref:`CVNV <hvt-s-cvnv>`: the 3.3 V area in place of the 6 V area.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 986, 4570 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. As for :ref:`CVN <hvt-s-cvn>`.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvn2`). With :ref:`CVN <hvt-s-cvn>`, :ref:`CVNb
   <hvt-s-cvnb>` and :ref:`CVN3 <hvt-s-cvn3>`, the capacitance per area and
   per length of edge, and the residual of the fit. It is also the partner
   of :ref:`CVNV <hvt-s-cvnv>` and of :ref:`CVNA <hvt-s-cvna>`, which have
   the same outline.

Limits
   No N-well of this group has a fill block, so the sizes differ in size
   alone. All receive dummy fill inside the well.

.. list-table:: CVN2: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvn2
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 1.450
   * - Edge
     - 0.219
   * - Total
     - 1.669

.. _hvt-s-cvna:

CVNA
----

.. figure:: hvt-s-CVNA.svg
   :name: fig-hvt-s-cvna
   :alt: Plan view and cross-section of CVNA: an N-well 100 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 1276, 4570 µm.

   CVNA in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVNA.svg
   :name: fig-hvt-l-cvna
   :alt: Two views of CVNA from above, drawn from the submission file.
         Silicon: a square N-well 100 µm across with a ring of N+ contacts
         inside its edge; the dashed outline of the NAT layer; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   CVNA in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVNA: drawn parameters and position
   :name: tab-hvt-s-cvna
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 100 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 9725 µm² and 372.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Termination zone only
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 1 of 2 (numbered from the south), position 4 from the west
   * - Well pad, centre x, y
     - 1276, 4570 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   An N-well whose capacitance can be followed beyond the plain well's
   breakdown. That sweep shows whether a deep P layer lies under N-wells.
   :numref:`fig-hvt-s-cvna` shows the structure and :numref:`tab-hvt-s-cvna`
   lists what is drawn. :numref:`fig-hvt-l-cvna` shows it in the submitted
   layout.

How it works
   NAT from 0.6 µm and a P+ ring 20 µm away let the well hold more voltage
   if NAT clears its edge. The depletion region under the bottom then
   reaches several micrometres down. If it meets a heavily doped P layer
   there, it stops widening and the capacitance stops falling.

Compared with
   * :ref:`CVNA2 <hvt-s-cvna2>`: 100 µm across in place of 200 µm.
   * :ref:`CVNA3 <hvt-s-cvna3>`: 100 µm across in place of 76 µm.
   * :ref:`CVNAb <hvt-s-cvnab>`: nothing: a second copy.
   * :ref:`CVN2 <hvt-s-cvn2>`: NAT and a ring at 20 µm in place of neither.
   * :ref:`NA0p6 <hvt-s-na0p6>`: a well 100 µm across in place of 30 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 1276, 4570 µm. The small wells of the same die set the bias limit
   of :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on
   one die only. Its limit comes from the small wells under NAT, :ref:`NA0p6
   <hvt-s-na0p6>` and :ref:`NA0p6T10 <hvt-s-na0p6t10>`, and the bias may
   need the external source of up to 60 V.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvna`). Capacitance that flattens beyond about 15 V:
   a deep P layer under N-wells, assumption D. Capacitance that keeps
   falling: none within the depth reached. On each die its mean with
   :ref:`CVNAb <hvt-s-cvnab>` is the middle point of the fit with
   :ref:`CVNA2 <hvt-s-cvna2>` and :ref:`CVNA3 <hvt-s-cvna3>`.

Limits
   It works only if NAT clears the edge. Its ring distance differs from that
   of :ref:`CVN2 <hvt-s-cvn2>`, so the two do not differ in NAT alone.

.. list-table:: CVNA: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvna
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 1.450
   * - Edge
     - 0.219
   * - Total
     - 1.669

.. _hvt-s-cvna2:

CVNA2
-----

.. figure:: hvt-s-CVNA2.svg
   :name: fig-hvt-s-cvna2
   :alt: Plan view and cross-section of CVNA2: an N-well 200 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 11 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 1648, 4570 µm.

   CVNA2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVNA2.svg
   :name: fig-hvt-l-cvna2
   :alt: Two views of CVNA2 from above, drawn from the submission
         file. Silicon: a square N-well 200 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   CVNA2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVNA2: drawn parameters and position
   :name: tab-hvt-s-cvna2
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 200 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 39725 µm² and 772.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 11 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Termination zone only
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 1 of 2 (numbered from the south), position 5 from the west
   * - Well pad, centre x, y
     - 1648, 4570 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The large N-well with NAT: 200 µm across, to separate the bottom of
   :ref:`CVNA <hvt-s-cvna>` from its edge at voltages the plain wells cannot
   reach. :numref:`fig-hvt-s-cvna2` shows the structure and
   :numref:`tab-hvt-s-cvna2` lists what is drawn. :numref:`fig-hvt-l-cvna2`
   shows it in the submitted layout.

How it works
   A deep P layer under the well shows in the capacitance of the flat
   bottom. The edge of a well under NAT faces different silicon from its
   bottom and its capacitance falls at a different rate. Three sizes solve
   for the edge's share and remove it, as the plain wells do for an N-well.

Compared with
   * :ref:`CVNA <hvt-s-cvna>`: 200 µm across in place of 100 µm, and a ring at 11 µm in place
     of 20 µm.
   * :ref:`CVN <hvt-s-cvn>`: NAT round the well in place of none.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 1648, 4570 µm. The small wells of the same die set the bias limit
   of :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on
   one die only. As for :ref:`CVNA <hvt-s-cvna>`.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvna2`). With :ref:`CVNA <hvt-s-cvna>`, :ref:`CVNAb
   <hvt-s-cvnab>` and :ref:`CVNA3 <hvt-s-cvna3>`, the capacitance per area
   of an N-well's bottom up to the breakdown voltage of a well under NAT.

Limits
   Its P+ ring is 11 µm away against 20 µm for the two smaller sizes, so the
   edges are not identical, and the residual of the fit carries that
   difference. If the ring limits it first, its sweep ends below that of
   :ref:`CVNA <hvt-s-cvna>`.

.. list-table:: CVNA2: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvna2
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 5.925
   * - Edge
     - 0.454
   * - Total
     - 6.378

.. _hvt-s-cvd2:

CVD2
----

.. figure:: hvt-s-CVD2.svg
   :name: fig-hvt-s-cvd2
   :alt: Plan view and cross-section of CVD2: a deep N-well 100 µm
         across with corners cut 11.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 262,
         4870 µm.

   CVD2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVD2.svg
   :name: fig-hvt-l-cvd2
   :alt: Two views of CVD2 from above, drawn from the submission file.
         Silicon: a square deep N-well 100 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; the Metal5 lead
         to the east. A red line from the centre to the east marks the
         cross-section.

   CVD2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVD2: drawn parameters and position
   :name: tab-hvt-s-cvd2
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - Deep N-well, with an N-well band under its contact ring
   * - Side of the well
     - 100 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 9725 µm² and 372.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 1 from the west
   * - Well pad, centre x, y
     - 262, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The smaller deep N-well: 100 µm across, to separate the capacitance of
   the deep N-well's edge from that of its bottom. :numref:`fig-hvt-s-cvd2`
   shows the structure and :numref:`tab-hvt-s-cvd2` lists what is drawn.
   :numref:`fig-hvt-l-cvd2` shows it in the submitted layout.

How it works
   Its area is a quarter of that of :ref:`CVD <hvt-s-cvd>` and its perimeter
   about half. By the published model the edge is about 11 % of its
   capacitance at 0 V, against 6 % for :ref:`CVD <hvt-s-cvd>`. Two sizes
   give two equations, which solve exactly for the area and edge parts.

Compared with
   * :ref:`CVD <hvt-s-cvd>`: 100 µm across in place of 200 µm.
   * :ref:`CVN2 <hvt-s-cvn2>`: a deep N-well in place of an N-well.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 262, 4870 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. As for :ref:`CVD <hvt-s-cvd>`.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvd2`). With :ref:`CVD <hvt-s-cvd>`, the capacitance
   per area and per length of edge of the deep N-well at each bias, each set
   beside the published model. The area part against voltage gives the
   doping under the deep N-well without the edge mixed in.

Limits
   Two sizes leave no residual, so a third part, such as the N-well band
   under the contact, is counted as edge. It has no fill block.

.. list-table:: CVD2: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvd2
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 2.237
   * - Edge
     - 0.270
   * - Total
     - 2.506

.. _hvt-s-cvn3:

CVN3
----

.. figure:: hvt-s-CVN3.svg
   :name: fig-hvt-s-cvn3
   :alt: Plan view and cross-section of CVN3: an N-well 76 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 500,
         4870 µm.

   CVN3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVN3.svg
   :name: fig-hvt-l-cvn3
   :alt: Two views of CVN3 from above, drawn from the submission file.
         Silicon: a square N-well 76 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; the Metal5 lead to the
         east. A red line from the centre to the east marks the
         cross-section.

   CVN3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVN3: drawn parameters and position
   :name: tab-hvt-s-cvn3
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 76 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 5501 µm² and 276.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 2 from the west
   * - Well pad, centre x, y
     - 500, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The smallest N-well: 76 µm across, the third size of the plain N-wells.
   :numref:`fig-hvt-s-cvn3` shows the structure and :numref:`tab-hvt-s-cvn3`
   lists what is drawn. :numref:`fig-hvt-l-cvn3` shows it in the submitted
   layout.

How it works
   By the published model its edge supplies about 17 % of its capacitance at
   0 V, the largest share of the three sizes. A third size turns the two
   equations of a pair into a fit of two unknowns to three values, and the
   residual shows whether the capacitance is area and edge alone.

Compared with
   * :ref:`CVN2 <hvt-s-cvn2>`: 76 µm across in place of 100 µm.
   * :ref:`CVNA3 <hvt-s-cvna3>`: no NAT and a ring at 6 µm in place of NAT and a ring at 20 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 500, 4870 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. As for :ref:`CVN <hvt-s-cvn>`. Its capacitance at 10 V is about
   0.4 pF by the published model, so each reading is averaged until its
   scatter is below 2 fF.

Predicted
   The simulated breakdown voltages of this well are in
   :numref:`tab-hvt-pred-a` and :numref:`tab-hvt-pred-b`. They bound the
   bias of :ref:`P2 <hvt-p2>`. The published junction model gives its
   capacitance at zero bias (:numref:`tab-hvt-sp-cvn3`). A residual above
   2.5 % of a well's capacitance withholds the layer call of the plain
   wells: the area cannot then be separated within the error that the call
   allows.

Limits
   The OPEN subtraction weighs more here than on any larger well. Its
   corners cut 11.7 µm off each 76 µm side, a larger share of the outline
   than on the larger wells, so a part that grows at the vertices would show
   in the residual.

.. list-table:: CVN3: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvn3
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 0.820
   * - Edge
     - 0.162
   * - Total
     - 0.983

.. _hvt-s-cvna3:

CVNA3
-----

.. figure:: hvt-s-CVNA3.svg
   :name: fig-hvt-s-cvna3
   :alt: Plan view and cross-section of CVNA3: an N-well 76 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 766, 4870 µm.

   CVNA3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVNA3.svg
   :name: fig-hvt-l-cvna3
   :alt: Two views of CVNA3 from above, drawn from the submission
         file. Silicon: a square N-well 76 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; the Metal5 lead to the east. A red line from
         the centre to the east marks the cross-section.

   CVNA3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVNA3: drawn parameters and position
   :name: tab-hvt-s-cvna3
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 76 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 5501 µm² and 276.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Termination zone only
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 3 from the west
   * - Well pad, centre x, y
     - 766, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The smallest N-well with NAT: 76 µm across, the third size of the wells
   under NAT. :numref:`fig-hvt-s-cvna3` shows the structure and
   :numref:`tab-hvt-s-cvna3` lists what is drawn. :numref:`fig-hvt-l-cvna3`
   shows it in the submitted layout.

How it works
   It repeats :ref:`CVNA <hvt-s-cvna>` at about 57 % of the area, with the
   same NAT from 0.6 µm and the same P+ ring 20 µm out. Its edge supplies
   the largest share of the three sizes, so it weighs most in the edge part
   of the fit.

Compared with
   * :ref:`CVNA <hvt-s-cvna>`: 76 µm across in place of 100 µm.
   * :ref:`CVN3 <hvt-s-cvn3>`: NAT and a ring at 20 µm in place of neither.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 766, 4870 µm. The small wells of the same die set the bias limit of
   :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on one
   die only. As for :ref:`CVNA <hvt-s-cvna>`, with readings averaged as for
   :ref:`CVN3 <hvt-s-cvn3>`.

Predicted
   The simulated breakdown voltages of this well are in
   :numref:`tab-hvt-pred-a` and :numref:`tab-hvt-pred-b`. They bound the
   bias of :ref:`P2 <hvt-p2>`. The published junction model gives its
   capacitance at zero bias (:numref:`tab-hvt-sp-cvna3`). With :ref:`CVNA
   <hvt-s-cvna>`, :ref:`CVNAb <hvt-s-cvnab>` and :ref:`CVNA2 <hvt-s-cvna2>`,
   the area and edge parts under NAT and the residual of that fit, read as
   for :ref:`CVN3 <hvt-s-cvn3>`.

Limits
   As for :ref:`CVN3 <hvt-s-cvn3>`, the OPEN subtraction weighs most here.
   Like :ref:`CVNA <hvt-s-cvna>`, it blocks fill over its termination zone
   only. Its P+ ring is 20 µm out, as on :ref:`CVNA <hvt-s-cvna>`, while
   :ref:`CVNA2 <hvt-s-cvna2>` has its ring at 11 µm, the most the fill-block
   limit allows on the largest well, so the fit under NAT mixes two edges.

.. list-table:: CVNA3: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvna3
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 0.820
   * - Edge
     - 0.162
   * - Total
     - 0.983

.. _hvt-s-cvnb:

CVNb
----

.. figure:: hvt-s-CVNb.svg
   :name: fig-hvt-s-cvnb
   :alt: Plan view and cross-section of CVNb: an N-well 200 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 6 µm outside it; nothing drawn in the
         termination zone. A Metal5 lead joins the well to a pad at 1128,
         4870 µm.

   CVNb in plan view and in cross-section.

.. list-table:: CVNb: drawn parameters and position
   :name: tab-hvt-s-cvnb
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 200 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 39725 µm² and 772.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 4 from the west
   * - Well pad, centre x, y
     - 1128, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`CVN <hvt-s-cvn>`, in the second band, about 0.8 mm
   from the first. :numref:`fig-hvt-s-cvnb` shows the structure and
   :numref:`tab-hvt-s-cvnb` lists what is drawn. Its layout is that of
   :ref:`CVN <hvt-s-cvn>`, shape for shape, shown in
   :numref:`fig-hvt-l-cvn`.

How it works
   The drawing is identical to :ref:`CVN <hvt-s-cvn>`. The largest well
   carries most of the weight in the area part of the fit, so a second copy
   halves the effect of a misplaced probe or a stray reading on it.

Compared with
   * :ref:`CVN <hvt-s-cvn>`: nothing but the position on the die.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 1128, 4870 µm. The small wells of the same die set the bias limit
   of :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on
   one die only. As for :ref:`CVN <hvt-s-cvn>`, in the same session.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvnb`). On each die the mean of :ref:`CVN
   <hvt-s-cvn>` and this copy is the point of the largest size in the fit.
   The report uses that mean and lists neither of the two readings, so they
   are compared in the records. A difference beyond 2.5 % at 0 V means one
   of them is not to be trusted, and both wells are measured again.

Limits
   The two copies are less than 1 mm apart, so they sample the reading
   rather than a gradient along the die.

.. list-table:: CVNb: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvnb
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 5.925
   * - Edge
     - 0.454
   * - Total
     - 6.378

.. _hvt-s-cvnv:

CVNV
----

.. figure:: hvt-s-CVNV.svg
   :name: fig-hvt-s-cvnv
   :alt: Plan view and cross-section of CVNV: an N-well 100 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 6 µm outside it; in the 6 V area. A Metal5
         lead joins the well to a pad at 1390, 4870 µm.

   CVNV in plan view and in cross-section.

.. figure:: ../layout/hvt-l-CVNV.svg
   :name: fig-hvt-l-cvnv
   :alt: Two views of CVNV from above, drawn from the submission file.
         Silicon: a square N-well 100 µm across with a ring of N+ contacts
         inside its edge; the dotted outline of the 6 V area; and the P+
         ring round all. Metal: Metal1 over the contacts of the well and of
         the P+ ring; the Metal5 lead to the east. A red line from the
         centre to the east marks the cross-section.

   CVNV in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: CVNV: drawn parameters and position
   :name: tab-hvt-s-cvnv
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 100 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 9725 µm² and 372.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 6 µm from the well edge
   * - Area
     - 6 V: the thick-oxide layer covers the whole structure
   * - Fill block
     - None
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 5 from the west
   * - Well pad, centre x, y
     - 1390, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   An N-well of 100 µm in the 6 V area: whether the thick-oxide area changes
   the well itself, as well as its surroundings. :numref:`fig-hvt-s-cvnv`
   shows the structure and :numref:`tab-hvt-s-cvnv` lists what is drawn.
   :numref:`fig-hvt-l-cvnv` shows it in the submitted layout.

How it works
   The foundry's two N-well diode models have the same capacitance per area
   and per edge and different breakdown voltages, 11 V in the 3.3 V area and
   14 V in the 6 V area. Equal capacitance means the same well doping, so
   any difference in breakdown would lie beside the well.

Compared with
   * :ref:`CVN2 <hvt-s-cvn2>`: the 6 V area in place of the 3.3 V area.
   * :ref:`NT20V <hvt-s-nt20v>`: a well 100 µm across in place of 30 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 1390, 4870 µm. The small wells of the same die set the bias limit
   of :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on
   one die only. As for :ref:`CVN <hvt-s-cvn>`, and directly after
   :ref:`CVN2 <hvt-s-cvn2>` on the same die.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvnv`). Its capacitance over that of :ref:`CVN2
   <hvt-s-cvn2>`, bias by bias, after OPEN is subtracted from both. A ratio
   of 1 within 2.5 % agrees with the models. A larger difference means the 6
   V area changes the doping of the well or under it.

Limits
   The thick-oxide layer covers the termination zone too, so a difference
   cannot be placed in the well or beside it. It has no partner of another
   size, so its edge is not separated.

.. list-table:: CVNV: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvnv
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 1.450
   * - Edge
     - 0.219
   * - Total
     - 1.669

.. _hvt-s-cvnab:

CVNAb
-----

.. figure:: hvt-s-CVNAb.svg
   :name: fig-hvt-s-cvnab
   :alt: Plan view and cross-section of CVNAb: an N-well 100 µm across
         with corners cut 11.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; NAT from 0.6 µm. A Metal5
         lead joins the well to a pad at 1680, 4870 µm.

   CVNAb in plan view and in cross-section.

.. list-table:: CVNAb: drawn parameters and position
   :name: tab-hvt-s-cvnab
   :header-rows: 1
   :widths: 35 65

   * - Parameter
     - Value
   * - Well
     - N-well
   * - Side of the well
     - 100 µm
   * - Corners
     - Cut of 11.7 µm along each side, for a nominal radius of 20 µm; eight vertices of 135°
   * - Area and perimeter
     - 9725 µm² and 372.5 µm
   * - N+ contact ring
     - 2 µm wide, 2 µm inside the well edge
   * - P+ ring
     - 2 µm wide, 20 µm from the well edge
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Termination zone only
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Large-well band 2 of 2 (numbered from the south), position 6 from the west
   * - Well pad, centre x, y
     - 1680, 4870 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`CVNA <hvt-s-cvna>`, in the second band.
   :numref:`fig-hvt-s-cvnab` shows the structure and
   :numref:`tab-hvt-s-cvnab` lists what is drawn. Its layout is that of
   :ref:`CVNA <hvt-s-cvna>`, shape for shape, shown in
   :numref:`fig-hvt-l-cvna`.

How it works
   The drawing is identical to :ref:`CVNA <hvt-s-cvna>`. The NAT wells are
   the ones whose sweep can reach the deep P layer, and the copy keeps that
   sweep if the first is lost or limited by an early breakdown.

Compared with
   * :ref:`CVNA <hvt-s-cvna>`: nothing but the position on the die.

Measurement
   Procedures :ref:`P1 <hvt-p1>` and :ref:`P2 <hvt-p2>` apply. The well pad
   is at 1680, 4870 µm. The small wells of the same die set the bias limit
   of :ref:`P2 <hvt-p2>`. :ref:`P1 <hvt-p1>` follows :ref:`P2 <hvt-p2>`, on
   one die only. As for :ref:`CVNA <hvt-s-cvna>`, in the same session.

Predicted
   No breakdown voltage is simulated for this structure. The published
   junction model gives its capacitance at zero bias
   (:numref:`tab-hvt-sp-cvnab`). On each die the mean of :ref:`CVNA
   <hvt-s-cvna>` and this copy is the middle point of the fit under NAT. A
   copy whose breakdown, from :ref:`P1 <hvt-p1>` on the one die that sweeps
   the large wells, lies far from that of :ref:`CVNA <hvt-s-cvna>` shows the
   NAT edge varying along the die.

Limits
   The two copies are about 0.5 mm apart, so, as for :ref:`CVNb
   <hvt-s-cvnb>`, they sample the reading rather than a gradient.

.. list-table:: CVNAb: capacitance expected at zero bias from the published model
   :name: tab-hvt-sp-cvnab
   :header-rows: 1
   :widths: 50 50

   * - Part
     - Capacitance (pF)
   * - Flat bottom
     - 1.450
   * - Edge
     - 0.219
   * - Total
     - 1.669

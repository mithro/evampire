.. _hvt-g-gated-diodes:

Gated diodes
============

A gated diode has a plate over the well edge that is not joined to the well
and has its own pad. The plate's voltage sets the state of the silicon
surface while the junction is measured.

The group has 8 structures: :ref:`NGP4 <hvt-s-ngp4>`, :ref:`NGM1
<hvt-s-ngm1>`, :ref:`NAGM1 <hvt-s-nagm1>`, :ref:`NGM2 <hvt-s-ngm2>`,
:ref:`NAGM2 <hvt-s-nagm2>`, :ref:`DGM1 <hvt-s-dgm1>`, :ref:`NGM1b
<hvt-s-ngm1b>`, :ref:`NAGM1b <hvt-s-nagm1b>`.

Mechanism
---------

A negative plate attracts holes to the surface beside the well and
strengthens the field at the edge. A positive plate first depletes that
surface, then inverts it. The plate voltages at which the well current steps
up and falls back give the flat-band voltage and the field threshold, and
from them the oxide charge and the surface doping. Plates of polysilicon,
Metal1 and Metal2 put three oxide thicknesses over the same surface.

Expected results
----------------

A surface of bare substrate inverts at a few tens of volts under Metal1. A
surface of P-well does not invert within the plate's range, because its
threshold is several times higher. The threshold therefore shows what
silicon lies beside the well, without breaking the junction down. :ref:`DGM1
<hvt-s-dgm1>` shows whether the breakdown of a deep N-well moves with the
plate at all. :numref:`fig-hvt-g-gated-diodes` shows the trend that the
simulation predicts.

.. figure:: hvt-g-gated.svg
   :name: fig-hvt-g-gated-diodes
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against six of the eight gated
         diodes, the two copies left out, with the plate joined to the well
         and with the plate at 0 V, one curve per process, with dashed lines
         at the published 14 V and at 57 V and an open triangle where a
         sweep ended without breakdown. The structures of the group are
         NGP4, NGM1, NAGM1, NGM2, NAGM2, DGM1, NGM1b, NAGM1b. The plotted
         values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The plate starts 0.5 µm inside the well edge. Its metal is 1.2 µm from the
well's own metal in the same layer, so the voltage between plate and well
stays within 80 V, which is 0.67 MV/cm across that gap. On the polysilicon
plate it stays within 60 V, 1.92 MV/cm across the 0.312 µm of oxide that the
extraction capacitance gives. The current step of the first part may be only
tens of femtoamperes. Over P-well the first part gives the flat-band voltage
only.

.. _hvt-s-ngp4:

NGP4
----

.. figure:: hvt-s-NGP4.svg
   :name: fig-hvt-s-ngp4
   :alt: Plan view and cross-section of NGP4: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; polysilicon plate to 4 µm
         on its own pad. A Metal5 lead joins the well to a pad at 290, 595
         µm. A Metal2 lead joins the plate to a second pad at 290, 745 µm.

   NGP4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NGP4.svg
   :name: fig-hvt-l-ngp4
   :alt: Two views of NGP4 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; a polysilicon plate over its edge; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NGP4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NGP4: drawn parameters and position
   :name: tab-hvt-s-ngp4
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
   * - Polysilicon plate
     - From 0.5 µm inside the well edge to 4 µm outside the edge; on its own pad
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 595 µm
   * - Plate pad, centre x, y
     - 290, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A polysilicon plate on its own pad: the most sensitive probe of the
   surface beside a plain N-well. :numref:`fig-hvt-s-ngp4` shows the
   structure and :numref:`tab-hvt-s-ngp4` lists what is drawn.
   :numref:`fig-hvt-l-ngp4` shows it in the submitted layout.

How it works
   The plate lies on 0.32 µm of trench oxide, from 0.5 µm inside the well
   edge to 4 µm outside it. Over oxide that thin, bare substrate inverts at
   a few volts. P-well at 4 × 10\ :sup:`17` cm\ :sup:`-3` inverts at about
   31 V with the well at 0 V and about 58 V with it at 2 V, by the threshold
   equation of the method.

Compared with
   * :ref:`NP4 <hvt-s-np4>`: the plate on its own pad in place of joined to the well.
   * :ref:`NGM1 <hvt-s-ngm1>`: polysilicon over 0.32 µm in place of Metal1 over 1.18 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 290, 595 µm and the plate pad at 290, 745 µm.
   For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 60 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. On each die :ref:`P1 <hvt-p1>` on this structure comes after every
   other breakdown sweep, because the oxide under its polysilicon plate may
   fail first. A failure that looks like a hard short is recorded apart from
   avalanche. The plate is swept to +60 V with the well at 0 V and at 2 V,
   so that a threshold over P-well falls inside the sweep. The oxide under
   the plate sees the whole voltage between plate and well, which stays
   within 60 V: 1.92 MV/cm across the 0.312 µm that the oxide's extraction
   capacitance gives.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-ngp4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   threshold of a few volts: bare substrate beside the well. A threshold
   near 30 V with the well at 0 V: P-well.

Limits
   The threshold over P-well lies close to the 60 V limit once the well is
   at 2 V, so the second point may be out of reach. The structure has no
   copy, and its first procedure already puts up to 60 V across the 0.31 µm
   of oxide, the limit chosen for that oxide. An oxide that conducts there
   loses the structure on that die before its breakdown sweeps.

.. list-table:: NGP4: predicted breakdown voltage by process
   :name: tab-hvt-sp-ngp4
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.3
     - –
     - 17.3 to 17.3
     - 12.1 to 19.9
     - 0.98 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 94.4
     - 89.2
     - 89.2 to 89.5
     - 75.8 to 111.9
     - 1.33 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 94.7
     - 89.5
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.3
     - 60.3 to 60.3
     - 51.3 to 75.4
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 19.2
     - –
     - –
     - –
     - –
   * - GBL
     - 51.8
     - 50.3
     - –
     - –
     - –
   * - GBLq
     - 52.9
     - 51.4
     - –
     - –
     - –
   * - GBD
     - 51.3
     - 50.0
     - –
     - –
     - –

.. _hvt-s-ngm1:

NGM1
----

.. figure:: hvt-s-NGM1.svg
   :name: fig-hvt-s-ngm1
   :alt: Plan view and cross-section of NGM1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm on
         its own pad. A Metal5 lead joins the well to a pad at 590, 595 µm.
         A Metal2 lead joins the plate to a second pad at 590, 745 µm.

   NGM1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NGM1.svg
   :name: fig-hvt-l-ngm1
   :alt: Two views of NGM1 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; Metal1 plate over the well
         edge; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NGM1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NGM1: drawn parameters and position
   :name: tab-hvt-s-ngm1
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 595 µm
   * - Plate pad, centre x, y
     - 590, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal1 plate on its own pad beside a plain N-well: :ref:`NM1_6
   <hvt-s-nm1-6>` with the plate under separate control.
   :numref:`fig-hvt-s-ngm1` shows the structure and :numref:`tab-hvt-s-ngm1`
   lists what is drawn. :numref:`fig-hvt-l-ngm1` shows it in the submitted
   layout.

How it works
   The plate lies over 1.18 µm of oxide. With the plate at the well's
   voltage it is :ref:`NM1_6 <hvt-s-nm1-6>`. With it at 0 V it holds the
   surface at the substrate's potential, the depletion region cannot spread
   along the surface, and the edge breaks down earlier.

Compared with
   * :ref:`NM1_6 <hvt-s-nm1-6>`: the plate on its own pad in place of joined to the well.
   * :ref:`NAGM1 <hvt-s-nagm1>`: no NAT in place of NAT under the plate.
   * :ref:`NGP4 <hvt-s-ngp4>`: Metal1 over 1.18 µm in place of polysilicon over 0.32 µm.
   * :ref:`NGM2 <hvt-s-ngm2>`: Metal1 over 1.18 µm in place of Metal2 over 2.33 µm.
   * :ref:`DGM1 <hvt-s-dgm1>`: an N-well in place of a deep N-well.
   * :ref:`NGM1b <hvt-s-ngm1b>`: nothing: a second copy far to the north.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 590, 595 µm and the plate pad at 590, 745 µm.
   For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. A plate at 0 V lets the well reach 80 V, which covers the breakdown
   voltage predicted for that case.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-ngm1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   threshold near the published Metal1 field threshold: bare substrate. No
   threshold within the range: a surface as heavily doped as P-well.

Limits
   Over P-well the threshold is above 100 V, outside the plate's range. The
   first part then gives the flat-band voltage only, and the doping is
   bounded from below but not measured.

.. list-table:: NGM1: predicted breakdown voltage by process
   :name: tab-hvt-sp-ngm1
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
     - 90.2
     - 84.8
     - 84.8 to 85.4
     - 72.1 to 106.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.98 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 18.0
     - –
     - –
     - –
     - –
   * - GBL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GBLq
     - 64.0
     - 59.1
     - –
     - –
     - –
   * - GBD
     - 59.7
     - 56.0
     - –
     - –
     - –

.. _hvt-s-nagm1:

NAGM1
-----

.. figure:: hvt-s-NAGM1.svg
   :name: fig-hvt-s-nagm1
   :alt: Plan view and cross-section of NAGM1: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm on
         its own pad; NAT from 0.6 µm. A Metal5 lead joins the well to a pad
         at 890, 595 µm. A Metal2 lead joins the plate to a second pad at
         890, 745 µm.

   NAGM1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAGM1.svg
   :name: fig-hvt-l-nagm1
   :alt: Two views of NAGM1 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal1 plate over the well edge; a Metal2 lead
         to the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAGM1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAGM1: drawn parameters and position
   :name: tab-hvt-s-nagm1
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 595 µm
   * - Plate pad, centre x, y
     - 890, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal1 plate on its own pad over NAT: reads directly whether P-well
   lies under the NAT layer. :numref:`fig-hvt-s-nagm1` shows the structure
   and :numref:`tab-hvt-s-nagm1` lists what is drawn.
   :numref:`fig-hvt-l-nagm1` shows it in the submitted layout.

How it works
   The plate covers the 0.6 µm strip and 5.4 µm of NAT. The plate voltage at
   which the surface under it inverts depends on the doping there. Bare
   substrate under NAT inverts at a far lower voltage than P-well would.

Compared with
   * :ref:`NGM1 <hvt-s-ngm1>`: NAT under the plate in place of none.
   * :ref:`NAM1_6 <hvt-s-nam1-6>`: the plate on its own pad in place of joined to the well.
   * :ref:`NAGM2 <hvt-s-nagm2>`: Metal1 in place of Metal2, both over NAT.
   * :ref:`NAGM1b <hvt-s-nagm1b>`: nothing: a second copy far to the north.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 890, 595 µm and the plate pad at 890, 745 µm.
   For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. As for :ref:`NGM1 <hvt-s-ngm1>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nagm1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   lower threshold than :ref:`NGM1 <hvt-s-ngm1>`: NAT removes P-well that is
   present beside a plain well. Equal thresholds: the two surfaces are the
   same silicon.

Limits
   The plate also covers the strip beside the well, whose doping may differ
   from that under NAT; the reading mixes the two.

.. list-table:: NAGM1: predicted breakdown voltage by process
   :name: tab-hvt-sp-nagm1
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
     - 84.8
     - 84.8 to 84.8
     - 72.1 to 106.0
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.97 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 90.2
     - 84.8
     - 84.8 to 85.4
     - 72.1 to 106.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.98 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 17.9
     - –
     - –
     - –
     - –
   * - GAnL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GAnD
     - 59.7
     - 56.0
     - –
     - –
     - –
   * - GBL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GBLq
     - 64.0
     - 59.1
     - –
     - –
     - –
   * - GBD
     - 59.7
     - 56.0
     - –
     - –
     - –

.. _hvt-s-ngm2:

NGM2
----

.. figure:: hvt-s-NGM2.svg
   :name: fig-hvt-s-ngm2
   :alt: Plan view and cross-section of NGM2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 6 µm on
         its own pad. A Metal5 lead joins the well to a pad at 1190, 2395
         µm. A Metal2 lead joins the plate to a second pad at 1190, 2545 µm.

   NGM2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NGM2.svg
   :name: fig-hvt-l-ngm2
   :alt: Two views of NGM2 from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; and the P+ ring round all. Metal: Metal1 over the
         contacts of the well and of the P+ ring; Metal2 plate over the well
         edge; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NGM2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NGM2: drawn parameters and position
   :name: tab-hvt-s-ngm2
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 2395 µm
   * - Plate pad, centre x, y
     - 1190, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate on its own pad beside a plain N-well: a second oxide
   thickness for the gated diode, to separate the charge in the oxide from
   the doping. :numref:`fig-hvt-s-ngm2` shows the structure and
   :numref:`tab-hvt-s-ngm2` lists what is drawn. :numref:`fig-hvt-l-ngm2`
   shows it in the submitted layout.

How it works
   The plate lies over 2.33 µm of oxide, from 0.5 µm inside the well edge to
   6 µm outside it. Its capacitance per area is about half that of Metal1,
   so the same surface needs about twice the plate voltage to deplete and
   invert. Charge in the oxide moves the flat-band voltage in inverse
   proportion to that capacitance.

Compared with
   * :ref:`NGM1 <hvt-s-ngm1>`: Metal2 over 2.33 µm in place of Metal1 over 1.18 µm.
   * :ref:`NM2_6 <hvt-s-nm2-6>`: the plate on its own pad in place of joined to the well.
   * :ref:`NAGM2 <hvt-s-nagm2>`: no NAT in place of NAT under the plate.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 1190, 2395 µm and the plate pad at 1190, 2545
   µm. For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. As for :ref:`NGM1 <hvt-s-ngm1>`. Its Metal2 plate starts 1.2 µm from
   the Metal2 of the well's via stack, the same gap as the Metal1 plate of
   :ref:`NGM1 <hvt-s-ngm1>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-ngm2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   work function of the plate is the same on both, so the difference between
   the flat-band voltages of :ref:`NGM1 <hvt-s-ngm1>` and this structure
   gives the oxide charge alone. A threshold out of range here while
   :ref:`NGM1 <hvt-s-ngm1>` has one points to a surface doped near the limit
   of the range.

Limits
   Charge in the dielectric between Metal1 and Metal2 acts on this plate and
   not on :ref:`NGM1 <hvt-s-ngm1>`, so the two flat-band voltages see
   slightly different charge. The threshold over P-well is out of reach, as
   for :ref:`NGM1 <hvt-s-ngm1>`.

.. list-table:: NGM2: predicted breakdown voltage by process
   :name: tab-hvt-sp-ngm2
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 17.6
     - –
     - 17.6 to 17.6
     - 12.3 to 20.2
     - 0.99 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 87.5
     - 82.1
     - 82.1 to 82.8
     - 69.8 to 103.5
     - 1.23 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 88.1
     - 82.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 17.8
     - –
     - –
     - –
     - –
   * - GBL
     - 67.2
     - 61.0
     - –
     - –
     - –
   * - GBLq
     - 70.1
     - 63.7
     - –
     - –
     - –
   * - GBD
     - 62.9
     - 59.4
     - –
     - –
     - –

.. _hvt-s-nagm2:

NAGM2
-----

.. figure:: hvt-s-NAGM2.svg
   :name: fig-hvt-s-nagm2
   :alt: Plan view and cross-section of NAGM2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal2 plate to 6 µm on
         its own pad; NAT from 0.6 µm. A Metal5 lead joins the well to a pad
         at 1490, 2395 µm. A Metal2 lead joins the plate to a second pad at
         1490, 2545 µm.

   NAGM2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAGM2.svg
   :name: fig-hvt-l-nagm2
   :alt: Two views of NAGM2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; the dashed outline of the NAT layer; and
         the P+ ring round all. Metal: Metal1 over the contacts of the well
         and of the P+ ring; Metal2 plate over the well edge; a Metal2 lead
         to the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAGM2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAGM2: drawn parameters and position
   :name: tab-hvt-s-nagm2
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 2395 µm
   * - Plate pad, centre x, y
     - 1490, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal2 plate on its own pad over NAT: the second oxide thickness over
   the surface that NAT may clear. :numref:`fig-hvt-s-nagm2` shows the
   structure and :numref:`tab-hvt-s-nagm2` lists what is drawn.
   :numref:`fig-hvt-l-nagm2` shows it in the submitted layout.

How it works
   It is :ref:`NGM2 <hvt-s-ngm2>` with NAT from 0.6 µm. Polysilicon may not
   lie under NAT (rules NAT.9 and NAT.12), so the gated plates under NAT are
   Metal1 and Metal2. The pair gives the oxide charge over NAT separately
   from the doping there, as :ref:`NGM1 <hvt-s-ngm1>` and :ref:`NGM2
   <hvt-s-ngm2>` do beside a plain well.

Compared with
   * :ref:`NAGM1 <hvt-s-nagm1>`: Metal2 in place of Metal1, both over NAT.
   * :ref:`NGM2 <hvt-s-ngm2>`: NAT under the plate in place of none.
   * :ref:`NAM2_6 <hvt-s-nam2-6>`: the plate on its own pad in place of joined to the well.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 1490, 2395 µm and the plate pad at 1490, 2545
   µm. For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. As for :ref:`NGM2 <hvt-s-ngm2>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nagm2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   difference between the flat-band voltages of :ref:`NAGM1 <hvt-s-nagm1>`
   and this structure is the oxide charge over NAT. Equal to that of
   :ref:`NGM1 <hvt-s-ngm1>` and :ref:`NGM2 <hvt-s-ngm2>`: NAT does not
   change the oxide.

Limits
   As for :ref:`NAGM1 <hvt-s-nagm1>`: the plate also covers the strip beside
   the well, and the reading mixes it with the silicon under NAT.

.. list-table:: NAGM2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nagm2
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
     - 82.1
     - 82.1 to 82.1
     - 69.8 to 102.6
     - 1.23 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 0.99 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 87.5
     - 82.1
     - 82.1 to 82.8
     - 69.8 to 103.5
     - 1.23 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 88.1
     - 82.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 17.8
     - –
     - –
     - –
     - –
   * - GAnL
     - 67.2
     - 61.0
     - –
     - –
     - –
   * - GAnD
     - 62.9
     - 59.4
     - –
     - –
     - –
   * - GBL
     - 67.2
     - 61.0
     - –
     - –
     - –
   * - GBLq
     - 70.1
     - 63.7
     - –
     - –
     - –
   * - GBD
     - 62.9
     - 59.4
     - –
     - –
     - –

.. _hvt-s-dgm1:

DGM1
----

.. figure:: hvt-s-DGM1.svg
   :name: fig-hvt-s-dgm1
   :alt: Plan view and cross-section of DGM1: a deep N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 20 µm outside it; Metal1 plate to 6
         µm on its own pad. A Metal5 lead joins the well to a pad at 1790,
         2395 µm. A Metal2 lead joins the plate to a second pad at 1790,
         2545 µm.

   DGM1 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-DGM1.svg
   :name: fig-hvt-l-dgm1
   :alt: Two views of DGM1 from above, drawn from the submission file.
         Silicon: a square deep N-well 30 µm across with a ring of N+
         contacts inside its edge; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; Metal1 plate over
         the well edge; a Metal2 lead to the north for the second pad; the
         Metal5 lead to the east. A red line from the centre to the east
         marks the cross-section.

   DGM1 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: DGM1: drawn parameters and position
   :name: tab-hvt-s-dgm1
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 2395 µm
   * - Plate pad, centre x, y
     - 1790, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A Metal1 plate on its own pad over the edge of a deep N-well: reads the
   surface beside a deep N-well, and whether its breakdown moves with the
   plate. :numref:`fig-hvt-s-dgm1` shows the structure and
   :numref:`tab-hvt-s-dgm1` lists what is drawn. :numref:`fig-hvt-l-dgm1`
   shows it in the submitted layout.

How it works
   The plate covers the edge of the deep N-well and 6 µm of termination
   zone. Under assumption A a generated P-well starts 1.5 µm from the edge,
   so the plate covers bare substrate and then P-well. If the bottom of the
   well limits, no plate voltage changes the breakdown.

Compared with
   * :ref:`DM1_6 <hvt-s-dm1-6>`: the plate on its own pad in place of joined to the well.
   * :ref:`NGM1 <hvt-s-ngm1>`: a deep N-well in place of an N-well.
   * :ref:`DT20 <hvt-s-dt20>`: a Metal1 plate on its own pad in place of none.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 1790, 2395 µm and the plate pad at 1790, 2545
   µm. For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. In the second part of :ref:`P4 <hvt-p4>` a plate at −10 V
   strengthens the field at the edge and one at +20 V relieves it, so the
   spread of the breakdown over the plate voltages is the result.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-dgm1`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   breakdown that stays near that of :ref:`DT20 <hvt-s-dt20>` at every plate
   voltage: the bottom limits, the strongest test of the deep-layer picture
   on the die. One that falls with a negative plate: the edge limits, as on
   an N-well.

Limits
   The threshold reading mixes the bare strip with the P-well beyond it
   under A. The simulated deep N-well has almost no donors at the surface,
   so the gated predictions there rest on that model.

.. list-table:: DGM1: predicted breakdown voltage by process
   :name: tab-hvt-sp-dgm1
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
     - 30.3 to 31.0
     - 25.8 to 38.8
     - 0.97 of :ref:`DT20 <hvt-s-dt20>`
   * - BLq
     - 32.3
     - 31.0
     - –
     - –
     - –
   * - BD
     - 32.3
     - 31.3
     - 31.3 to 31.3
     - 26.6 to 39.1
     - 1.00 of :ref:`DT20 <hvt-s-dt20>`
   * - GAL
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - GAD
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - GBL
     - 32.3
     - 30.4
     - –
     - –
     - –
   * - GBLq
     - 32.3
     - 31.3
     - –
     - –
     - –
   * - GBD
     - 32.3
     - 31.3
     - –
     - –
     - –

.. _hvt-s-ngm1b:

NGM1b
-----

.. figure:: hvt-s-NGM1b.svg
   :name: fig-hvt-s-ngm1b
   :alt: Plan view and cross-section of NGM1b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm on
         its own pad. A Metal5 lead joins the well to a pad at 1190, 2695
         µm. A Metal2 lead joins the plate to a second pad at 1190, 2845 µm.

   NGM1b in plan view and in cross-section.

.. list-table:: NGM1b: drawn parameters and position
   :name: tab-hvt-s-ngm1b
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 2695 µm
   * - Plate pad, centre x, y
     - 1190, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NGM1 <hvt-s-ngm1>`, far to its north: the spread
   of the flat-band voltage and the threshold across the die.
   :numref:`fig-hvt-s-ngm1b` shows the structure and
   :numref:`tab-hvt-s-ngm1b` lists what is drawn. Its layout is that of
   :ref:`NGM1 <hvt-s-ngm1>`, shape for shape, shown in
   :numref:`fig-hvt-l-ngm1`.

How it works
   The drawing is identical to :ref:`NGM1 <hvt-s-ngm1>`. Oxide charge and
   surface doping both vary across a wafer, and the plate voltages read them
   directly. A gradient along the die, in implant dose, oxide thickness or
   the printed width of a gap, would move every far copy the same way, and
   further for pairs that stand further apart. Random spread moves the
   copies either way.

Compared with
   * :ref:`NGM1 <hvt-s-ngm1>`: nothing but the position on the die: 2.2 mm apart.
   * :ref:`NAGM1b <hvt-s-nagm1b>`: the same check over NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 1190, 2695 µm and the plate pad at 1190, 2845
   µm. For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. As for :ref:`NGM1 <hvt-s-ngm1>`, with the same settings and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-ngm1b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   flat-band voltage that differs from :ref:`NGM1 <hvt-s-ngm1>` by more than
   the spread between dies points to oxide charge that varies across the
   die. The analysis reports the median over the dies of this copy over
   :ref:`NGM1 <hvt-s-ngm1>` on the same die, which agrees when it lies
   within 15 % of 1.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NGM1b: predicted breakdown voltage by process
   :name: tab-hvt-sp-ngm1b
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
     - 90.2
     - 84.8
     - 84.8 to 85.4
     - 72.1 to 106.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.98 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 18.0
     - –
     - –
     - –
     - –
   * - GBL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GBLq
     - 64.0
     - 59.1
     - –
     - –
     - –
   * - GBD
     - 59.7
     - 56.0
     - –
     - –
     - –

.. _hvt-s-nagm1b:

NAGM1b
------

.. figure:: hvt-s-NAGM1b.svg
   :name: fig-hvt-s-nagm1b
   :alt: Plan view and cross-section of NAGM1b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; Metal1 plate to 6 µm on
         its own pad; NAT from 0.6 µm. A Metal5 lead joins the well to a pad
         at 1490, 2695 µm. A Metal2 lead joins the plate to a second pad at
         1490, 2845 µm.

   NAGM1b in plan view and in cross-section.

.. list-table:: NAGM1b: drawn parameters and position
   :name: tab-hvt-s-nagm1b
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
     - From 0.5 µm inside the well edge to 6 µm outside the edge; on its own pad
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 2695 µm
   * - Plate pad, centre x, y
     - 1490, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NAGM1 <hvt-s-nagm1>`, far to its north: the spread
   of the surface under NAT across the die. :numref:`fig-hvt-s-nagm1b` shows
   the structure and :numref:`tab-hvt-s-nagm1b` lists what is drawn. Its
   layout is that of :ref:`NAGM1 <hvt-s-nagm1>`, shape for shape, shown in
   :numref:`fig-hvt-l-nagm1`.

How it works
   The drawing is identical to :ref:`NAGM1 <hvt-s-nagm1>`. The reading under
   NAT also depends on the alignment of the NAT mask to the well, which can
   drift across the die. A gradient along the die, in implant dose, oxide
   thickness or the printed width of a gap, would move every far copy the
   same way, and further for pairs that stand further apart. Random spread
   moves the copies either way.

Compared with
   * :ref:`NAGM1 <hvt-s-nagm1>`: nothing but the position on the die: 2.2 mm apart.
   * :ref:`NGM1b <hvt-s-ngm1b>`: the same check without NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P4 <hvt-p4>` and :ref:`P6 <hvt-p6>`
   apply. The well pad is at 1490, 2695 µm and the plate pad at 1490, 2845
   µm. For :ref:`P1 <hvt-p1>` the two pads are shorted at the probes. In
   :ref:`P4 <hvt-p4>` the voltage between well and plate stays within 80 V.
   :ref:`P6 <hvt-p6>` may destroy the structure and is the last step on a
   die. As for :ref:`NAGM1 <hvt-s-nagm1>`, with the same settings and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nagm1b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   threshold that differs from :ref:`NAGM1 <hvt-s-nagm1>` while :ref:`NGM1b
   <hvt-s-ngm1b>` agrees with :ref:`NGM1 <hvt-s-ngm1>`: the surface under
   NAT varies across the die. The analysis reports the median over the dies
   of this copy over :ref:`NAGM1 <hvt-s-nagm1>` on the same die, which
   agrees when it lies within 15 % of 1.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NAGM1b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nagm1b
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
     - 84.8
     - 84.8 to 84.8
     - 72.1 to 106.0
     - 1.27 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.97 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 90.2
     - 84.8
     - 84.8 to 85.4
     - 72.1 to 106.8
     - 1.27 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 90.8
     - 85.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.1
     - 60.1 to 60.1
     - 51.1 to 75.1
     - 0.98 of :ref:`NT20 <hvt-s-nt20>`
   * - GAL
     - 17.9
     - –
     - –
     - –
     - –
   * - GAnL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GAnD
     - 59.7
     - 56.0
     - –
     - –
     - –
   * - GBL
     - 61.7
     - 57.2
     - –
     - –
     - –
   * - GBLq
     - 64.0
     - 59.1
     - –
     - –
     - –
   * - GBD
     - 59.7
     - 56.0
     - –
     - –
     - –

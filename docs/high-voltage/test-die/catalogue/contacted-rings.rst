.. _hvt-g-contacted-rings:

Contacted rings
===============

A contacted ring has an N+ contact on ring 1 and a second pad. Floating, it
gives the ring's potential directly; held at 0 V, it is a neighbouring well,
and the gap is the spacing two wells at different voltages need.

The group has 14 structures: :ref:`NR1S2 <hvt-s-nr1s2>`, :ref:`NR1S3
<hvt-s-nr1s3>`, :ref:`NR4S <hvt-s-nr4s>`, :ref:`NR1S5 <hvt-s-nr1s5>`,
:ref:`NR1S8 <hvt-s-nr1s8>`, :ref:`NR1S4 <hvt-s-nr1s4>`, :ref:`NAR1S3
<hvt-s-nar1s3>`, :ref:`NAR1S8 <hvt-s-nar1s8>`, :ref:`NAR1S2 <hvt-s-nar1s2>`,
:ref:`NAR1S5 <hvt-s-nar1s5>`, :ref:`NAR1S4 <hvt-s-nar1s4>`, :ref:`NR1S6p5
<hvt-s-nr1s6p5>`, :ref:`NR1S5b <hvt-s-nr1s5b>`, :ref:`NAR1S6p5
<hvt-s-nar1s6p5>`.

Mechanism
---------

A meter that draws no current reads the ring's potential while the well is
swept (:ref:`P3 <hvt-p3>`). Held at 0 V instead, the ring takes current once
the well's depletion region reaches it, and that punch-through voltage rises
roughly with the square of the gap (:ref:`P5 <hvt-p5>`). The plain series
has gaps of 2 µm, 3 µm, 4 µm, 5 µm, 6.5 µm and 8 µm, and the series under
NAT repeats them.

Expected results
----------------

Under B the plain series and under An the series under NAT give the spacing
rule. Under A the P-well in the gap fails before the ring is reached, and
every member shows only that. The simulation gives punch-through before
breakdown at gaps up to 5 µm, and none at 6.5 µm or beyond. The copy
:ref:`NR1S5b <hvt-s-nr1s5b>` shows whether the gap prints alike across the
die. :numref:`fig-hvt-g-contacted-rings` shows the trend that the simulation
predicts.

.. figure:: hvt-g-contact.svg
   :name: fig-hvt-g-contacted-rings
   :alt: Graph of predicted breakdown voltage, the lower of the
         straight-edge and corner values, against the gap from the well to
         the contacted ring 1, from 2 µm to 8 µm with a step at 6.5 µm,
         plain and under NAT, with ring 1 floating, one curve per process,
         with dashed lines at the published 14 V and at 57 V and an open
         triangle where a sweep ended without breakdown. The structures of
         the group are NR1S2, NR1S3, NR4S, NR1S5, NR1S8, NR1S4, NAR1S3,
         NAR1S8, NAR1S2, NAR1S5, NAR1S4, NR1S6p5, NR1S5b, NAR1S6p5. The
         plotted values are those of the tables in the entries.

   Trend that the simulation predicts across the group.

Limits of the group
-------------------

The pad, its lead and the meter's cable load the ring with capacitance and
leakage that a floating ring does not have. The predictions with ring 1 at 0
V are in :numref:`tab-hvt-p5`.

.. _hvt-s-nr1s2:

NR1S2
-----

.. figure:: hvt-s-NR1S2.svg
   :name: fig-hvt-s-nr1s2
   :alt: Plan view and cross-section of NR1S2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm. A Metal5 lead joins the well to a pad at 290, 295
         µm. A Metal2 lead joins ring 1 to a second pad at 290, 445 µm.

   NR1S2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S2.svg
   :name: fig-hvt-l-nr1s2
   :alt: Two views of NR1S2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S2: drawn parameters and position
   :name: tab-hvt-s-nr1s2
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
     - Whole structure. The block of the active-silicon fill (NDMY) leaves out the 13.5 µm at the west of the structure, to stay 20 µm from the shuttle identification cell; the block of the polysilicon and metal fill (PMNDMY) is whole (:ref:`hvt-id-cells`)
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 295 µm
   * - Ring 1 pad, centre x, y
     - 290, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Measures the potential of a floating ring directly: :ref:`NR1_2
   <hvt-s-nr1-2>` with a contact on the ring and a second pad.
   :numref:`fig-hvt-s-nr1s2` shows the structure and
   :numref:`tab-hvt-s-nr1s2` lists what is drawn. :numref:`fig-hvt-l-nr1s2`
   shows it in the submitted layout.

How it works
   A small N+ contact on ring 1 leads on Metal2 to its own pad. A meter that
   draws no current reads the ring's potential while the well is swept. Held
   at 0 V instead, the ring is a second well 2 µm from the first, and the
   current between them is punch-through.

Compared with
   * :ref:`NR1_2 <hvt-s-nr1-2>`: a contact and lead on the ring in place of none.
   * :ref:`NR1S3 <hvt-s-nr1s3>`: a gap of 2 µm in place of 3 µm.
   * :ref:`NAR1S2 <hvt-s-nar1s2>`: no NAT over the gap in place of NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 290, 295 µm and the ring 1 pad at 290, 445 µm.
   The ring pad needs a meter whose input current is below 100 fA, and
   seconds of settling at each step. The ring is grounded through its pad
   before each sweep, and only the sweep upwards is read.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   well voltage at which the ring starts to follow, and the step it then
   keeps, are compared with the predicted curve. The prediction with ring 1
   held at 0 V, as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.
   :numref:`fig-hvt-sr-nr1s2` plots the predicted rise of ring 1.

Limits
   The pad, its lead and the meter's cable load the ring with capacitance
   and leakage that a floating ring does not have.

.. list-table:: NR1S2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s2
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
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR1S2-ring.svg
   :name: fig-hvt-sr-nr1s2
   :alt: Graph of the predicted rise of ring 1 of NR1S2 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR1S2.

.. _hvt-s-nr1s3:

NR1S3
-----

.. figure:: hvt-s-NR1S3.svg
   :name: fig-hvt-s-nr1s3
   :alt: Plan view and cross-section of NR1S3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 3 µm. A Metal5 lead joins the well to a pad at 590, 295
         µm. A Metal2 lead joins ring 1 to a second pad at 590, 445 µm.

   NR1S3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S3.svg
   :name: fig-hvt-l-nr1s3
   :alt: Two views of NR1S3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S3: drawn parameters and position
   :name: tab-hvt-s-nr1s3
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
     - Column 2 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 295 µm
   * - Ring 1 pad, centre x, y
     - 590, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Measures the potential of a ring at a gap of 3 µm.
   :numref:`fig-hvt-s-nr1s3` shows the structure and
   :numref:`tab-hvt-s-nr1s3` lists what is drawn. :numref:`fig-hvt-l-nr1s3`
   shows it in the submitted layout.

How it works
   As in :ref:`NR1S2 <hvt-s-nr1s2>`, with the ring further out. The ring
   should start to follow at a higher well voltage and keep a larger step.
   With the ring at 0 V, it gives the punch-through voltage of two wells 3
   µm apart.

Compared with
   * :ref:`NR1S2 <hvt-s-nr1s2>`: a gap of 3 µm in place of 2 µm.
   * :ref:`NR1S4 <hvt-s-nr1s4>`: a gap of 3 µm in place of 4 µm.
   * :ref:`NR1_3 <hvt-s-nr1-3>`: a contact and lead on the ring in place of none.
   * :ref:`NAR1S3 <hvt-s-nar1s3>`: no NAT over the gap in place of NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 590, 295 µm and the ring 1 pad at 590, 445 µm.
   As for :ref:`NR1S2 <hvt-s-nr1s2>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   later onset and a larger step than :ref:`NR1S2 <hvt-s-nr1s2>`, in the
   ratio the simulation gives. The prediction with ring 1 held at 0 V, as in
   :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.
   :numref:`fig-hvt-sr-nr1s3` plots the predicted rise of ring 1.

Limits
   As for :ref:`NR1S2 <hvt-s-nr1s2>`.

.. list-table:: NR1S3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s3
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
     - 90.3
     - 90.3 to 91.9
     - 76.8 to 114.9
     - 1.35 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 97.7
     - 91.9
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.1
     - 61.1 to 61.1
     - 51.9 to 76.4
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR1S3-ring.svg
   :name: fig-hvt-sr-nr1s3
   :alt: Graph of the predicted rise of ring 1 of NR1S3 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR1S3.

.. _hvt-s-nr4s:

NR4S
----

.. figure:: hvt-s-NR4S.svg
   :name: fig-hvt-s-nr4s
   :alt: Plan view and cross-section of NR4S: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 35 µm outside it; four floating rings 2 µm
         wide, gaps 1.6, 2, 2.5, 3 µm. A Metal5 lead joins the well to a pad
         at 890, 295 µm. A Metal2 lead joins ring 1 to a second pad at 890,
         445 µm.

   NR4S in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR4S.svg
   :name: fig-hvt-l-nr4s
   :alt: Two views of NR4S from above, drawn from the submission file.
         Silicon: a square N-well 30 µm across with a ring of N+ contacts
         inside its edge; 4 floating rings round it; and the P+ ring round
         all. Metal: Metal1 over the contacts of the well and of the P+
         ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR4S in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR4S: drawn parameters and position
   :name: tab-hvt-s-nr4s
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
     - 2 µm wide, after a gap of 1.6 µm
   * - Floating ring 2
     - 2 µm wide, after a gap of 2 µm
   * - Floating ring 3
     - 2 µm wide, after a gap of 2.5 µm
   * - Floating ring 4
     - 2 µm wide, after a gap of 3 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 295 µm
   * - Ring 1 pad, centre x, y
     - 890, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Measures the potential of ring 1 when three more rings stand outside it.
   :numref:`fig-hvt-s-nr4s` shows the structure and :numref:`tab-hvt-s-nr4s`
   lists what is drawn. :numref:`fig-hvt-l-nr4s` shows it in the submitted
   layout.

How it works
   Four rings at gaps of 1.6 µm, 2 µm, 2.5 µm and 3 µm, with the contact on
   the innermost. The outer rings take up voltage that ring 1 would
   otherwise hold at its outer edge, so ring 1 can follow the well to a
   higher voltage before anything breaks down.

Compared with
   * :ref:`NR1S2 <hvt-s-nr1s2>`: four rings in place of one.
   * :ref:`NR3_2 <hvt-s-nr3-2>`: four rings with a contact in place of three without.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 890, 295 µm and the ring 1 pad at 890, 445 µm.
   As for :ref:`NR1S2 <hvt-s-nr1s2>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr4s`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   ring curve runs to a higher well voltage than in :ref:`NR1S2
   <hvt-s-nr1s2>`. The prediction with ring 1 held at 0 V, as in :ref:`P5
   <hvt-p5>`, is in :numref:`tab-hvt-p5`. :numref:`fig-hvt-sr-nr4s` plots
   the predicted rise of ring 1.

Limits
   Only ring 1 has a pad, so how the voltage divides among the outer rings
   is not seen.

.. list-table:: NR4S: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr4s
   :header-rows: 1
   :widths: 18 16 16 17 17 16

   * - Process
     - Straight edge (V)
     - Corner section (V)
     - Family band (V)
     - Agreement range (V)
     - Predicted ratio
   * - AL, AD, AnL, AnD
     - 18.1
     - –
     - 18.1 to 18.1
     - 12.7 to 20.8
     - 1.02 of :ref:`NW0 <hvt-s-nw0>`
   * - BL
     - 109.7
     - 106.3
     - 106.3 to 107.4
     - 90.4 to 134.2
     - 1.59 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 110.5
     - 107.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.1
     - 61.1 to 61.1
     - 51.9 to 76.4
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR4S-ring.svg
   :name: fig-hvt-sr-nr4s
   :alt: Graph of the predicted rise of ring 1 of NR4S against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR4S.

.. _hvt-s-nr1s5:

NR1S5
-----

.. figure:: hvt-s-NR1S5.svg
   :name: fig-hvt-s-nr1s5
   :alt: Plan view and cross-section of NR1S5: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 25 µm outside it; one floating ring 2 µm
         wide, gap 5 µm. A Metal5 lead joins the well to a pad at 1190, 295
         µm. A Metal2 lead joins ring 1 to a second pad at 1190, 445 µm.

   NR1S5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S5.svg
   :name: fig-hvt-l-nr1s5
   :alt: Two views of NR1S5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S5: drawn parameters and position
   :name: tab-hvt-s-nr1s5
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
     - 2 µm wide, after a gap of 5 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 4 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 295 µm
   * - Ring 1 pad, centre x, y
     - 1190, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   Gives the spacing between two wells at different voltages: a contacted
   ring 5 µm from the well. :numref:`fig-hvt-s-nr1s5` shows the structure
   and :numref:`tab-hvt-s-nr1s5` lists what is drawn.
   :numref:`fig-hvt-l-nr1s5` shows it in the submitted layout.

How it works
   With its pad at 0 V the ring is a neighbouring well at the substrate's
   potential. The well's depletion region crosses the 5 µm of substrate at a
   voltage that rises roughly with the square of the gap, and current then
   flows from well to ring.

Compared with
   * :ref:`NR1S4 <hvt-s-nr1s4>`: a gap of 5 µm in place of 4 µm.
   * :ref:`NR1S6p5 <hvt-s-nr1s6p5>`: a gap of 5 µm in place of 6.5 µm.
   * :ref:`NT5 <hvt-s-nt5>`: an N-well ring at 5 µm in place of a P+ ring.
   * :ref:`NAR1S5 <hvt-s-nar1s5>`: no NAT over the gap in place of NAT.
   * :ref:`NR1S5b <hvt-s-nr1s5b>`: nothing: a second copy far to the north.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 1190, 295 µm and the ring 1 pad at 1190, 445
   µm. :ref:`P5 <hvt-p5>` is the main procedure here: the ring pad is held
   at 0 V and its current recorded. :ref:`P3 <hvt-p3>` is run as well,
   because the floating potential costs nothing to record and is simulated.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   well voltage at which ring current starts is what two wells 5 µm apart
   can differ by. The prediction with ring 1 held at 0 V, as in :ref:`P5
   <hvt-p5>`, is in :numref:`tab-hvt-p5`. :numref:`fig-hvt-sr-nr1s5` plots
   the predicted rise of ring 1.

Limits
   Under assumption A the P-well between well and ring fails first, and the
   structure shows only that. Under An it does too, because the gap has no
   NAT. :ref:`NAR1S2 <hvt-s-nar1s2>` to :ref:`NAR1S8 <hvt-s-nar1s8>` repeat
   the six gaps of :ref:`NR1S2 <hvt-s-nr1s2>` to :ref:`NR1S8 <hvt-s-nr1s8>`
   under NAT.

.. list-table:: NR1S5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s5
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
     - 77.9
     - 67.1
     - 67.1 to 71.7
     - 57.0 to 89.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 85.1
     - 71.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.7
     - 60.7 to 60.7
     - 51.6 to 75.9
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR1S5-ring.svg
   :name: fig-hvt-sr-nr1s5
   :alt: Graph of the predicted rise of ring 1 of NR1S5 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR1S5.

.. _hvt-s-nr1s8:

NR1S8
-----

.. figure:: hvt-s-NR1S8.svg
   :name: fig-hvt-s-nr1s8
   :alt: Plan view and cross-section of NR1S8: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 28 µm outside it; one floating ring 2 µm
         wide, gap 8 µm. A Metal5 lead joins the well to a pad at 1490, 295
         µm. A Metal2 lead joins ring 1 to a second pad at 1490, 445 µm.

   NR1S8 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S8.svg
   :name: fig-hvt-l-nr1s8
   :alt: Two views of NR1S8 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S8 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S8: drawn parameters and position
   :name: tab-hvt-s-nr1s8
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
     - 2 µm wide, 28 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 8 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 295 µm
   * - Ring 1 pad, centre x, y
     - 1490, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   The same measurement at a gap of 8 µm, wider than the depletion region of
   a plain well at its breakdown voltage. :numref:`fig-hvt-s-nr1s8` shows
   the structure and :numref:`tab-hvt-s-nr1s8` lists what is drawn.
   :numref:`fig-hvt-l-nr1s8` shows it in the submitted layout.

How it works
   If the well breaks down before its depletion region has crossed 8 µm, no
   current reaches the ring, and the substrate current rises instead. The
   gap is then wide enough for any voltage the well itself can hold.

Compared with
   * :ref:`NR1S6p5 <hvt-s-nr1s6p5>`: a gap of 8 µm in place of 6.5 µm.
   * :ref:`NT20 <hvt-s-nt20>`: an N-well ring at 8 µm in place of nothing.
   * :ref:`NAR1S8 <hvt-s-nar1s8>`: no NAT over the gap in place of NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 1490, 295 µm and the ring 1 pad at 1490, 445
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`. Which pad the current leaves by,
   ring or substrate, is the result.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s8`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Substrate current first: 8 µm isolates two wells up to the breakdown
   voltage. Ring current first: it does not. The prediction with ring 1 held
   at 0 V, as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.

Limits
   As for :ref:`NR1S5 <hvt-s-nr1s5>`. It is the widest gap of the series, so
   if ring current still flows here, the die has no wider gap to show where
   it stops.

.. list-table:: NR1S8: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s8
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

.. _hvt-s-nr1s4:

NR1S4
-----

.. figure:: hvt-s-NR1S4.svg
   :name: fig-hvt-s-nr1s4
   :alt: Plan view and cross-section of NR1S4: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 24 µm outside it; one floating ring 2 µm
         wide, gap 4 µm. A Metal5 lead joins the well to a pad at 1790, 295
         µm. A Metal2 lead joins ring 1 to a second pad at 1790, 445 µm.

   NR1S4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S4.svg
   :name: fig-hvt-l-nr1s4
   :alt: Two views of NR1S4 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S4: drawn parameters and position
   :name: tab-hvt-s-nr1s4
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
     - 2 µm wide, 24 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 4 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 6 from the west, row 0 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1790, 295 µm
   * - Ring 1 pad, centre x, y
     - 1790, 445 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring 4 µm from the well: the gap between 3 µm and 5 µm, where
   the punch-through voltage rises through most of the range below the 57 V
   working voltage. :numref:`fig-hvt-s-nr1s4` shows the structure and
   :numref:`tab-hvt-s-nr1s4` lists what is drawn. :numref:`fig-hvt-l-nr1s4`
   shows it in the submitted layout.

How it works
   With its pad at 0 V the ring is a neighbouring well, as in :ref:`NR1S5
   <hvt-s-nr1s5>`. Between gaps of 3 µm and 5 µm the simulated punch-through
   voltage rises about fourfold, so a spacing rule for a voltage in that
   range rests on the shape of the curve between the two. This gap is a
   measured point on it. The P+ ring is 24 µm out, 18 µm beyond the ring.

Compared with
   * :ref:`NR1S3 <hvt-s-nr1s3>`: a gap of 4 µm in place of 3 µm.
   * :ref:`NR1S5 <hvt-s-nr1s5>`: a gap of 4 µm in place of 5 µm.
   * :ref:`NR1_3 <hvt-s-nr1-3>`: a gap of 4 µm in place of 3 µm, and a contact and lead on the
     ring.
   * :ref:`NAR1S4 <hvt-s-nar1s4>`: no NAT over the gap in place of NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 1790, 295 µm and the ring 1 pad at 1790, 445
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`: :ref:`P5 <hvt-p5>` is the main
   procedure, and :ref:`P3 <hvt-p3>` records the floating potential.
   :ref:`P1 <hvt-p1>` is here the sweep of a well with a single floating
   ring at 4 µm, a gap that no floating-ring structure has.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   simulation predicts ring current from 29.5 V under BL, between the 13.2 V
   of :ref:`NR1S3 <hvt-s-nr1s3>` and the 55.1 V of :ref:`NR1S5
   <hvt-s-nr1s5>`: a neighbour 4 µm away is safe to about half the working
   voltage. With the ring floating it predicts 89.6 V at the edge and 74.7 V
   at the corner section, below :ref:`NR1S3 <hvt-s-nr1s3>`, so the best gap
   of a single ring lies under 4 µm. The prediction with ring 1 held at 0 V,
   as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.
   :numref:`fig-hvt-sr-nr1s4` plots the predicted rise of ring 1.

Limits
   As for :ref:`NR1S5 <hvt-s-nr1s5>`. As a floating ring it carries the
   capacitance and leakage of the ring's pad and lead, which :ref:`NR1_3
   <hvt-s-nr1-3>` does not have.

.. list-table:: NR1S4: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s4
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
     - 89.6
     - 74.7
     - 74.7 to 83.4
     - 63.5 to 104.2
     - 1.11 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 91.2
     - 83.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.0
     - 61.0 to 61.0
     - 51.9 to 76.2
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR1S4-ring.svg
   :name: fig-hvt-sr-nr1s4
   :alt: Graph of the predicted rise of ring 1 of NR1S4 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR1S4.

.. _hvt-s-nar1s3:

NAR1S3
------

.. figure:: hvt-s-NAR1S3.svg
   :name: fig-hvt-s-nar1s3
   :alt: Plan view and cross-section of NAR1S3: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 3 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 1190, 595 µm. A Metal2 lead joins ring 1 to a second pad at
         1190, 745 µm.

   NAR1S3 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S3.svg
   :name: fig-hvt-l-nar1s3
   :alt: Two views of NAR1S3 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S3 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S3: drawn parameters and position
   :name: tab-hvt-s-nar1s3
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
     - Column 4 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1190, 595 µm
   * - Ring 1 pad, centre x, y
     - 1190, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 3 µm from the well: the spacing between two
   wells where no P-well lies between them. :numref:`fig-hvt-s-nar1s3` shows
   the structure and :numref:`tab-hvt-s-nar1s3` lists what is drawn.
   :numref:`fig-hvt-l-nar1s3` shows it in the submitted layout.

How it works
   It is :ref:`NR1S3 <hvt-s-nr1s3>` with NAT over the gap and the
   termination zone, cut 0.6 µm clear of the ring and the well. If NAT
   clears the P-well, the depletion region crosses the gap in bare
   substrate, and with the ring pad at 0 V the ring is a neighbouring well.

Compared with
   * :ref:`NR1S3 <hvt-s-nr1s3>`: NAT over the gap in place of none.
   * :ref:`NAR1S2 <hvt-s-nar1s2>`: a gap of 3 µm in place of 2 µm.
   * :ref:`NAR1S4 <hvt-s-nar1s4>`: a gap of 3 µm in place of 4 µm.
   * :ref:`NAR1_3 <hvt-s-nar1-3>`: a contact and lead on the ring in place of none.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 1190, 595 µm and the ring 1 pad at 1190, 745
   µm. As for :ref:`NR1S3 <hvt-s-nr1s3>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s3`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   An the punch-through and the ring's rise follow :ref:`NR1S3
   <hvt-s-nr1s3>` under B. Under A both are limited by P-well in the strips,
   as for :ref:`NR1S3 <hvt-s-nr1s3>`. The prediction with ring 1 held at 0
   V, as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.
   :numref:`fig-hvt-sr-nar1s3` plots the predicted rise of ring 1.

Limits
   As for :ref:`NR1S2 <hvt-s-nr1s2>`. The strips beside the ring are only
   0.6 µm wide, so a P-well that fills them would cut the gap short.

.. list-table:: NAR1S3: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s3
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
     - 90.4
     - 90.4 to 90.4
     - 76.8 to 113.0
     - 1.35 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.1
     - 61.1 to 61.1
     - 51.9 to 76.4
     - 0.99 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 96.4
     - 90.3
     - 90.3 to 91.8
     - 76.8 to 114.8
     - 1.35 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 97.6
     - 91.8
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.7
     - 60.7 to 60.7
     - 51.6 to 75.9
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NAR1S3-ring.svg
   :name: fig-hvt-sr-nar1s3
   :alt: Graph of the predicted rise of ring 1 of NAR1S3 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NAR1S3.

.. _hvt-s-nar1s8:

NAR1S8
------

.. figure:: hvt-s-NAR1S8.svg
   :name: fig-hvt-s-nar1s8
   :alt: Plan view and cross-section of NAR1S8: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 28 µm outside it; one floating ring 2 µm
         wide, gap 8 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 1490, 595 µm. A Metal2 lead joins ring 1 to a second pad at
         1490, 745 µm.

   NAR1S8 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S8.svg
   :name: fig-hvt-l-nar1s8
   :alt: Two views of NAR1S8 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S8 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S8: drawn parameters and position
   :name: tab-hvt-s-nar1s8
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
     - 2 µm wide, 28 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 8 µm
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 5 from the west, row 2 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 1490, 595 µm
   * - Ring 1 pad, centre x, y
     - 1490, 745 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 8 µm from the well: whether that spacing
   isolates two wells where NAT clears the P-well.
   :numref:`fig-hvt-s-nar1s8` shows the structure and
   :numref:`tab-hvt-s-nar1s8` lists what is drawn.
   :numref:`fig-hvt-l-nar1s8` shows it in the submitted layout.

How it works
   It is :ref:`NR1S8 <hvt-s-nr1s8>` with NAT over the gap. If the well
   breaks down before its depletion region has crossed 8 µm of bare
   substrate, no current reaches the ring, and the substrate current rises
   instead.

Compared with
   * :ref:`NR1S8 <hvt-s-nr1s8>`: NAT over the gap in place of none.
   * :ref:`NAR1S6p5 <hvt-s-nar1s6p5>`: a gap of 8 µm in place of 6.5 µm.
   * :ref:`NA0p6 <hvt-s-na0p6>`: an N-well ring at 8 µm in place of nothing.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 1490, 595 µm and the ring 1 pad at 1490, 745
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`. Which pad the current leaves by,
   ring or substrate, is the result.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s8`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure.
   Substrate current first: 8 µm isolates two wells under NAT up to the
   breakdown voltage. Ring current first: it does not. The prediction with
   ring 1 held at 0 V, as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.

Limits
   As for :ref:`NAR1S3 <hvt-s-nar1s3>`. With :ref:`NAR1S6p5
   <hvt-s-nar1s6p5>` between, a spacing that fails at 5 µm and holds at 8 µm
   is placed to within 1.5 µm. It is the widest gap under NAT, so ring
   current that still flows here cannot be placed.

.. list-table:: NAR1S8: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s8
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

.. _hvt-s-nar1s2:

NAR1S2
------

.. figure:: hvt-s-NAR1S2.svg
   :name: fig-hvt-s-nar1s2
   :alt: Plan view and cross-section of NAR1S2: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 20 µm outside it; one floating ring 2 µm
         wide, gap 2 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 290, 2395 µm. A Metal2 lead joins ring 1 to a second pad at
         290, 2545 µm.

   NAR1S2 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S2.svg
   :name: fig-hvt-l-nar1s2
   :alt: Two views of NAR1S2 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S2 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S2: drawn parameters and position
   :name: tab-hvt-s-nar1s2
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
     - Column 1 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 2395 µm
   * - Ring 1 pad, centre x, y
     - 290, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 2 µm from the well: the narrowest gap of the
   spacing series where no P-well lies between two wells.
   :numref:`fig-hvt-s-nar1s2` shows the structure and
   :numref:`tab-hvt-s-nar1s2` lists what is drawn.
   :numref:`fig-hvt-l-nar1s2` shows it in the submitted layout.

How it works
   It is :ref:`NR1S2 <hvt-s-nr1s2>` with NAT over the gap and the
   termination zone, cut 0.6 µm clear of the well and of each side of the
   ring. With the ring pad at 0 V the ring is a neighbouring well, and the
   current between the two is punch-through through bare substrate.

Compared with
   * :ref:`NR1S2 <hvt-s-nr1s2>`: NAT over the gap in place of none.
   * :ref:`NAR1S3 <hvt-s-nar1s3>`: a gap of 2 µm in place of 3 µm.
   * :ref:`NAR1_2 <hvt-s-nar1-2>`: a contact and lead on the ring in place of none.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 290, 2395 µm and the ring 1 pad at 290, 2545
   µm. As for :ref:`NR1S2 <hvt-s-nr1s2>`.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s2`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   An the onset and the punch-through follow :ref:`NR1S2 <hvt-s-nr1s2>`
   under B. Under A, P-well in the strips limits both, as for :ref:`NR1S2
   <hvt-s-nr1s2>`. The prediction with ring 1 held at 0 V, as in :ref:`P5
   <hvt-p5>`, is in :numref:`tab-hvt-p5`. :numref:`fig-hvt-sr-nar1s2` plots
   the predicted rise of ring 1.

Limits
   Of its 2 µm gap, 1.2 µm is the two uncovered strips, so NAT covers only
   0.8 µm. A P-well in the strips would leave almost no bare substrate
   between the two wells.

.. list-table:: NAR1S2: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s2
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
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 0.99 of :ref:`NA0p6 <hvt-s-na0p6>`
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
     - 61.2
     - 61.2 to 61.2
     - 52.0 to 76.5
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NAR1S2-ring.svg
   :name: fig-hvt-sr-nar1s2
   :alt: Graph of the predicted rise of ring 1 of NAR1S2 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NAR1S2.

.. _hvt-s-nar1s5:

NAR1S5
------

.. figure:: hvt-s-NAR1S5.svg
   :name: fig-hvt-s-nar1s5
   :alt: Plan view and cross-section of NAR1S5: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 25 µm outside it; one floating ring 2 µm
         wide, gap 5 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 590, 2395 µm. A Metal2 lead joins ring 1 to a second pad at
         590, 2545 µm.

   NAR1S5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S5.svg
   :name: fig-hvt-l-nar1s5
   :alt: Two views of NAR1S5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S5: drawn parameters and position
   :name: tab-hvt-s-nar1s5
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
     - 2 µm wide, after a gap of 5 µm
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 2395 µm
   * - Ring 1 pad, centre x, y
     - 590, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 5 µm from the well: the spacing two wells at
   different voltages need where NAT clears the P-well.
   :numref:`fig-hvt-s-nar1s5` shows the structure and
   :numref:`tab-hvt-s-nar1s5` lists what is drawn.
   :numref:`fig-hvt-l-nar1s5` shows it in the submitted layout.

How it works
   It is :ref:`NR1S5 <hvt-s-nr1s5>` with NAT over the gap. The depletion
   region crosses 5 µm of bare substrate at a voltage that rises roughly
   with the square of the gap, and ring current then flows. The P+ ring is
   25 µm out.

Compared with
   * :ref:`NR1S5 <hvt-s-nr1s5>`: NAT over the gap in place of none.
   * :ref:`NAR1S4 <hvt-s-nar1s4>`: a gap of 5 µm in place of 4 µm.
   * :ref:`NAR1S6p5 <hvt-s-nar1s6p5>`: a gap of 5 µm in place of 6.5 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 590, 2395 µm and the ring 1 pad at 590, 2545
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`: :ref:`P5 <hvt-p5>` is the main
   procedure.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. The
   well voltage at which ring current starts is what two wells 5 µm apart
   under NAT can differ by. The prediction with ring 1 held at 0 V, as in
   :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.
   :numref:`fig-hvt-sr-nar1s5` plots the predicted rise of ring 1.

Limits
   As for :ref:`NAR1S3 <hvt-s-nar1s3>`. If NAT does not clear the strips,
   the structure repeats :ref:`NR1S5 <hvt-s-nr1s5>` under assumption A.

.. list-table:: NAR1S5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s5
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
     - 77.9
     - 67.1
     - 67.1 to 67.1
     - 57.0 to 83.9
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 62.2
     - 62.2 to 62.2
     - 52.9 to 77.8
     - 1.01 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 77.9
     - 67.1
     - 67.1 to 71.7
     - 57.0 to 89.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 85.1
     - 71.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.7
     - 60.7 to 60.7
     - 51.6 to 75.9
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NAR1S5-ring.svg
   :name: fig-hvt-sr-nar1s5
   :alt: Graph of the predicted rise of ring 1 of NAR1S5 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NAR1S5.

.. _hvt-s-nar1s4:

NAR1S4
------

.. figure:: hvt-s-NAR1S4.svg
   :name: fig-hvt-s-nar1s4
   :alt: Plan view and cross-section of NAR1S4: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 24 µm outside it; one floating ring 2 µm
         wide, gap 4 µm; NAT from 0.6 µm. A Metal5 lead joins the well to a
         pad at 890, 2395 µm. A Metal2 lead joins ring 1 to a second pad at
         890, 2545 µm.

   NAR1S4 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S4.svg
   :name: fig-hvt-l-nar1s4
   :alt: Two views of NAR1S4 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S4 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S4: drawn parameters and position
   :name: tab-hvt-s-nar1s4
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
     - 2 µm wide, 24 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 4 µm
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 14 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 2395 µm
   * - Ring 1 pad, centre x, y
     - 890, 2545 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 4 µm from the well: the gap between 3 µm and 5
   µm of the spacing series where no P-well lies between two wells.
   :numref:`fig-hvt-s-nar1s4` shows the structure and
   :numref:`tab-hvt-s-nar1s4` lists what is drawn.
   :numref:`fig-hvt-l-nar1s4` shows it in the submitted layout.

How it works
   It is :ref:`NR1S4 <hvt-s-nr1s4>` with NAT over the gap, cut 0.6 µm clear
   of the well and of the ring, so NAT covers 2.8 µm of the 4 µm. If NAT
   clears the P-well, the depletion region crosses the gap in bare
   substrate, and the punch-through voltage lies on the steep part of its
   curve against the gap.

Compared with
   * :ref:`NR1S4 <hvt-s-nr1s4>`: NAT over the gap in place of none.
   * :ref:`NAR1S3 <hvt-s-nar1s3>`: a gap of 4 µm in place of 3 µm.
   * :ref:`NAR1S5 <hvt-s-nar1s5>`: a gap of 4 µm in place of 5 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 890, 2395 µm and the ring 1 pad at 890, 2545
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`: :ref:`P5 <hvt-p5>` is the main
   procedure. :ref:`P1 <hvt-p1>` is here the sweep of a single floating ring
   at 4 µm under NAT.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s4`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Under
   An the simulation predicts the values of :ref:`NR1S4 <hvt-s-nr1s4>` under
   B: ring current from 29.5 V, and 89.6 V at the edge with the ring
   floating. With :ref:`NAR1S3 <hvt-s-nar1s3>` and :ref:`NAR1S5
   <hvt-s-nar1s5>` it gives the shape of the curve under NAT. Under A,
   P-well in the strips limits it, as for :ref:`NR1S3 <hvt-s-nr1s3>`. The
   prediction with ring 1 held at 0 V, as in :ref:`P5 <hvt-p5>`, is in
   :numref:`tab-hvt-p5`. :numref:`fig-hvt-sr-nar1s4` plots the predicted
   rise of ring 1.

Limits
   As for :ref:`NAR1S3 <hvt-s-nar1s3>`. If NAT does not clear the strips,
   the structure repeats :ref:`NR1S4 <hvt-s-nr1s4>` under assumption A.

.. list-table:: NAR1S4: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s4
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
     - 89.6
     - 74.7
     - 74.7 to 74.7
     - 63.5 to 93.4
     - 1.11 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 61.9
     - 61.9 to 61.9
     - 52.6 to 77.4
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - BL
     - 89.6
     - 74.7
     - 74.7 to 83.4
     - 63.5 to 104.2
     - 1.11 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 91.2
     - 83.4
     - –
     - –
     - –
   * - BD
     - 62.9
     - 61.0
     - 61.0 to 61.0
     - 51.9 to 76.2
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NAR1S4-ring.svg
   :name: fig-hvt-sr-nar1s4
   :alt: Graph of the predicted rise of ring 1 of NAR1S4 against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NAR1S4.

.. _hvt-s-nr1s6p5:

NR1S6p5
-------

.. figure:: hvt-s-NR1S6p5.svg
   :name: fig-hvt-s-nr1s6p5
   :alt: Plan view and cross-section of NR1S6p5: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 27 µm outside it; one floating ring 2
         µm wide, gap 6.5 µm. A Metal5 lead joins the well to a pad at 290,
         2695 µm. A Metal2 lead joins ring 1 to a second pad at 290, 2845
         µm.

   NR1S6p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NR1S6p5.svg
   :name: fig-hvt-l-nr1s6p5
   :alt: Two views of NR1S6p5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; and the P+ ring
         round all. Metal: Metal1 over the contacts of the well and of the
         P+ ring; a Metal2 lead to the north for the second pad; the Metal5
         lead to the east. A red line from the centre to the east marks the
         cross-section.

   NR1S6p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NR1S6p5: drawn parameters and position
   :name: tab-hvt-s-nr1s6p5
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
     - 2 µm wide, 27 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 6.5 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 1 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 290, 2695 µm
   * - Ring 1 pad, centre x, y
     - 290, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring 6.5 µm from the well: the gap between 5 µm and 8 µm,
   where the spacing to a neighbour at the working voltage is expected to
   fall. :numref:`fig-hvt-s-nr1s6p5` shows the structure and
   :numref:`tab-hvt-s-nr1s6p5` lists what is drawn.
   :numref:`fig-hvt-l-nr1s6p5` shows it in the submitted layout.

How it works
   With its pad at 0 V the ring is a neighbouring well. The well's depletion
   region must cross 6.5 µm of substrate before current flows to it, at a
   voltage that rises roughly with the square of the gap. The P+ ring is 27
   µm out, 18.5 µm beyond the ring.

Compared with
   * :ref:`NR1S5 <hvt-s-nr1s5>`: a gap of 6.5 µm in place of 5 µm.
   * :ref:`NR1S8 <hvt-s-nr1s8>`: a gap of 6.5 µm in place of 8 µm.
   * :ref:`NAR1S6p5 <hvt-s-nar1s6p5>`: no NAT over the gap in place of NAT.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 290, 2695 µm and the ring 1 pad at 290, 2845
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`: :ref:`P5 <hvt-p5>` is the main
   procedure, and :ref:`P3 <hvt-p3>` records the floating potential.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s6p5`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. Ring
   current before breakdown here, and none at :ref:`NR1S8 <hvt-s-nr1s8>`:
   the spacing for wells at different voltages lies between 6.5 µm and 8 µm.
   Substrate current first, which the simulation predicts: 6.5 µm is already
   enough, and the spacing lies between 5 µm and 6.5 µm. The prediction with
   ring 1 held at 0 V, as in :ref:`P5 <hvt-p5>`, is in :numref:`tab-hvt-p5`.

Limits
   As for :ref:`NR1S5 <hvt-s-nr1s5>`: under assumption A the P-well in the
   gap fails first. Its P+ ring is further out than that of :ref:`NR1S5
   <hvt-s-nr1s5>`.

.. list-table:: NR1S6p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s6p5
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
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 1.01 of :ref:`NT20 <hvt-s-nt20>`

.. _hvt-s-nr1s5b:

NR1S5b
------

.. figure:: hvt-s-NR1S5b.svg
   :name: fig-hvt-s-nr1s5b
   :alt: Plan view and cross-section of NR1S5b: an N-well 30 µm across
         with corners cut 4.7 µm along each side, an N+ contact ring inside
         its edge and a P+ ring 25 µm outside it; one floating ring 2 µm
         wide, gap 5 µm. A Metal5 lead joins the well to a pad at 590, 2695
         µm. A Metal2 lead joins ring 1 to a second pad at 590, 2845 µm.

   NR1S5b in plan view and in cross-section.

.. list-table:: NR1S5b: drawn parameters and position
   :name: tab-hvt-s-nr1s5b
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
     - 2 µm wide, after a gap of 5 µm
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 2 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 590, 2695 µm
   * - Ring 1 pad, centre x, y
     - 590, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A second copy of :ref:`NR1S5 <hvt-s-nr1s5>`, far to its north: the spread
   of the spacing between wells at a gap of 5 µm. :numref:`fig-hvt-s-nr1s5b`
   shows the structure and :numref:`tab-hvt-s-nr1s5b` lists what is drawn.
   Its layout is that of :ref:`NR1S5 <hvt-s-nr1s5>`, shape for shape, shown
   in :numref:`fig-hvt-l-nr1s5`.

How it works
   The drawing is identical to :ref:`NR1S5 <hvt-s-nr1s5>`. Punch-through
   depends on the printed gap more than on anything else, so a gradient in
   lithography shows in it as a shift of the equivalent gap. A gradient
   along the die, in implant dose, oxide thickness or the printed width of a
   gap, would move every far copy the same way, and further for pairs that
   stand further apart. Random spread moves the copies either way.

Compared with
   * :ref:`NR1S5 <hvt-s-nr1s5>`: nothing but the position on the die: 2.5 mm apart.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 590, 2695 µm and the ring 1 pad at 590, 2845
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`, with the same settings and in the
   same session.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nr1s5b`. The
   row of each family's nominal process also gives the family's band, its
   agreement range and the predicted ratio to the reference structure. A
   difference in punch-through is read as a difference in equivalent gap, by
   the equation of :ref:`P3 <hvt-p3>`. A shift beyond the 0.6 µm tolerance
   of :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>` points to a gradient in the
   printed gap, or to the doping if the same shift in volts appears on the
   other copies. The prediction with ring 1 held at 0 V, as in :ref:`P5
   <hvt-p5>`, is in :numref:`tab-hvt-p5`. :numref:`fig-hvt-sr-nr1s5b` plots
   the predicted rise of ring 1.

Limits
   Two copies give a difference, not a distribution.

.. list-table:: NR1S5b: predicted breakdown voltage by process
   :name: tab-hvt-sp-nr1s5b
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
     - 77.9
     - 67.1
     - 67.1 to 71.7
     - 57.0 to 89.6
     - 1.00 of :ref:`NT20 <hvt-s-nt20>`
   * - BLq
     - 85.1
     - 71.7
     - –
     - –
     - –
   * - BD
     - 62.9
     - 60.7
     - 60.7 to 60.7
     - 51.6 to 75.9
     - 0.99 of :ref:`NT20 <hvt-s-nt20>`

.. figure:: hvt-s-NR1S5b-ring.svg
   :name: fig-hvt-sr-nr1s5b
   :alt: Graph of the predicted rise of ring 1 of NR1S5b against well
         voltage, one curve per process that has a result, with a diagonal
         marking ring voltage equal to well voltage. Each curve leaves zero
         after a few volts and then rises below the diagonal.

   Predicted rise of ring 1 of NR1S5b.

.. _hvt-s-nar1s6p5:

NAR1S6p5
--------

.. figure:: hvt-s-NAR1S6p5.svg
   :name: fig-hvt-s-nar1s6p5
   :alt: Plan view and cross-section of NAR1S6p5: an N-well 30 µm
         across with corners cut 4.7 µm along each side, an N+ contact ring
         inside its edge and a P+ ring 27 µm outside it; one floating ring 2
         µm wide, gap 6.5 µm; NAT from 0.6 µm. A Metal5 lead joins the well
         to a pad at 890, 2695 µm. A Metal2 lead joins ring 1 to a second
         pad at 890, 2845 µm.

   NAR1S6p5 in plan view and in cross-section.

.. figure:: ../layout/hvt-l-NAR1S6p5.svg
   :name: fig-hvt-l-nar1s6p5
   :alt: Two views of NAR1S6p5 from above, drawn from the submission
         file. Silicon: a square N-well 30 µm across with a ring of N+
         contacts inside its edge; 1 floating ring round it; the dashed
         outline of the NAT layer; and the P+ ring round all. Metal: Metal1
         over the contacts of the well and of the P+ ring; a Metal2 lead to
         the north for the second pad; the Metal5 lead to the east. A red
         line from the centre to the east marks the cross-section.

   NAR1S6p5 in the submitted layout, with the line A to A′ of the cross-section.

.. list-table:: NAR1S6p5: drawn parameters and position
   :name: tab-hvt-s-nar1s6p5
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
     - 2 µm wide, 27 µm from the well edge
   * - Floating ring 1
     - 2 µm wide, after a gap of 6.5 µm
   * - NAT layer
     - From 0.6 µm outside the well edge to 0.5 µm short of the P+ ring, cut into strips that keep 0.6 µm clear of each ring
   * - Fill block
     - Whole structure
   * - Metal5 lead
     - 6 µm wide
   * - Site
     - Column 3 from the west, row 16 of the floor plan, counted from 0 at the south
   * - Well pad, centre x, y
     - 890, 2695 µm
   * - Ring 1 pad, centre x, y
     - 890, 2845 µm
   * - Substrate
     - Any of the eight SUB pads (:numref:`tab-hvt-pads`)

Purpose
   A contacted ring under NAT 6.5 µm from the well: the gap between 5 µm and
   8 µm where NAT clears the P-well. :numref:`fig-hvt-s-nar1s6p5` shows the
   structure and :numref:`tab-hvt-s-nar1s6p5` lists what is drawn.
   :numref:`fig-hvt-l-nar1s6p5` shows it in the submitted layout.

How it works
   It is :ref:`NR1S6p5 <hvt-s-nr1s6p5>` with NAT over the gap, cut 0.6 µm
   clear of the well and of the ring. If NAT clears the P-well, the
   depletion region crosses 6.5 µm of bare substrate before ring current
   flows.

Compared with
   * :ref:`NR1S6p5 <hvt-s-nr1s6p5>`: NAT over the gap in place of none.
   * :ref:`NAR1S5 <hvt-s-nar1s5>`: a gap of 6.5 µm in place of 5 µm.
   * :ref:`NAR1S8 <hvt-s-nar1s8>`: a gap of 6.5 µm in place of 8 µm.

Measurement
   Procedures :ref:`P1 <hvt-p1>`, :ref:`P3 <hvt-p3>` and :ref:`P5 <hvt-p5>`
   apply. The well pad is at 890, 2695 µm and the ring 1 pad at 890, 2845
   µm. As for :ref:`NR1S5 <hvt-s-nr1s5>`: :ref:`P5 <hvt-p5>` is the main
   procedure.

Predicted
   The simulated breakdown voltages are in :numref:`tab-hvt-sp-nar1s6p5`.
   The row of each family's nominal process also gives the family's band,
   its agreement range and the predicted ratio to the reference structure.
   With :ref:`NAR1S5 <hvt-s-nar1s5>` and :ref:`NAR1S8 <hvt-s-nar1s8>`, the
   spacing for wells at different voltages where NAT clears the edge, to
   within 1.5 µm. The prediction with ring 1 held at 0 V, as in :ref:`P5
   <hvt-p5>`, is in :numref:`tab-hvt-p5`.

Limits
   As for :ref:`NAR1S3 <hvt-s-nar1s3>`. If NAT does not clear the strips,
   the structure repeats :ref:`NR1S6p5 <hvt-s-nr1s6p5>` under assumption A.

.. list-table:: NAR1S6p5: predicted breakdown voltage by process
   :name: tab-hvt-sp-nar1s6p5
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
     - 75.9
     - 67.0
     - 67.0 to 67.0
     - 56.9 to 83.8
     - 1.00 of :ref:`NA0p6 <hvt-s-na0p6>`
   * - AnD
     - 62.9
     - 59.6
     - 59.6 to 59.6
     - 50.7 to 74.5
     - 0.97 of :ref:`NA0p6 <hvt-s-na0p6>`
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
     - 61.7
     - 61.7 to 61.7
     - 52.4 to 77.1
     - 1.01 of :ref:`NT20 <hvt-s-nt20>`

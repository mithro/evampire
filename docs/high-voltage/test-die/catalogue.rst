.. _hvt-catalogue:

Structure catalogue
===================

Each of the 146 standard structures and 11 large wells on the test die has
an entry that states the one question it answers, how it works, what it is
compared with, how it is measured, what the simulation predicts and what it
cannot show. The entries are grouped by what the structures vary.

:doc:`catalogue/plain`
   The plain wells have nothing drawn between the well and the P+ ring.

:doc:`catalogue/corners`
   The corner series cuts the corners of the plain well by different
   lengths, and the size series changes the length of its straight edges.

:doc:`catalogue/p-well`
   A drawn P-well stands in for the P-well that the foundry may generate, at
   a distance that the layout sets.

:doc:`catalogue/nat`
   The NAT layer marks where a native transistor keeps the bare substrate as
   its channel.

:doc:`catalogue/deep-n-well`
   The deep N-well structures are a reference group.

:doc:`catalogue/six-volt`
   These structures lie under the Dualgate layer, which marks the area of
   the thick-oxide 6 V transistors, wholly or in part.

:doc:`catalogue/field-plates`
   A field plate is a conductor joined to the well that extends over the
   oxide beyond the well's edge.

:doc:`catalogue/nat-plates`
   These wells have NAT from 0.6 µm and a metal field plate joined to the
   well over it.

:doc:`catalogue/floating-rings`
   Floating rings are N-well rings round the well that connect to nothing.

:doc:`catalogue/nat-rings`
   These structures repeat the floating rings with NAT over the gaps and the
   zone beyond the last ring.

:doc:`catalogue/contacted-rings`
   A contacted ring has an N+ contact on ring 1 and a second pad.

:doc:`catalogue/gated-diodes`
   A gated diode has a plate over the well edge that is not joined to the
   well and has its own pad.

:doc:`catalogue/capacitance-wells`
   Eleven wells are large enough for their capacitance to be measured

Every figure, parameter, position and predicted value of an entry is
generated from the layout's own data, so the entries follow the layout.
:numref:`tab-hvt-index` lists every structure in the order of the floor plan
(:numref:`fig-hvt-floorplan`).

.. list-table:: Every structure on the die
   :name: tab-hvt-index
   :header-rows: 1
   :widths: 14 22 64

   * - Structure
     - Group
     - Purpose
   * - :ref:`NR1S2 <hvt-s-nr1s2>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - Measures the potential of a floating ring directly
   * - :ref:`NR1S3 <hvt-s-nr1s3>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - Measures the potential of a ring at a gap of 3 µm.
   * - :ref:`NR4S <hvt-s-nr4s>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - Measures the potential of ring 1 when three more rings stand outside it.
   * - :ref:`NR1S5 <hvt-s-nr1s5>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - Gives the spacing between two wells at different voltages
   * - :ref:`NR1S8 <hvt-s-nr1s8>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - The same measurement at a gap of 8 µm, wider than the depletion region of a plain well at its breakdown voltage.
   * - :ref:`NR1S12 <hvt-s-nr1s12>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - The widest gap, 12 µm
   * - :ref:`NGP4 <hvt-s-ngp4>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A polysilicon plate on its own pad
   * - :ref:`NGM1 <hvt-s-ngm1>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A Metal1 plate on its own pad beside a plain N-well
   * - :ref:`NAGM1 <hvt-s-nagm1>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A Metal1 plate on its own pad over NAT
   * - :ref:`NAR1S3 <hvt-s-nar1s3>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 3 µm from the well
   * - :ref:`NAR1S8 <hvt-s-nar1s8>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 8 µm from the well
   * - :ref:`DT20b <hvt-s-dt20b>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - Gives the spread across the die for a deep N-well
   * - :ref:`NT1 <hvt-s-nt1>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Tests whether a P+ region 1 µm from an N-well, with no P-well, is enough to explain the published 14 V.
   * - :ref:`NT5 <hvt-s-nt5>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Finds whether a P+ ring 5 µm away already limits the well.
   * - :ref:`NT20 <hvt-s-nt20>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - The reference structure of the die
   * - :ref:`NW0b <hvt-s-nw0b>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A second copy of :ref:`NW0 <hvt-s-nw0>`, the reference of the ratios when P-well lies against every N-well.
   * - :ref:`NC0 <hvt-s-nc0>`
     - :doc:`Corners and well size <catalogue/corners>`
     - Measures what a square corner costs against a corner cut at 45°.
   * - :ref:`NC15 <hvt-s-nc15>`
     - :doc:`Corners and well size <catalogue/corners>`
     - Tells whether the length of the corner cut matters once the vertex is 135°.
   * - :ref:`NW0 <hvt-s-nw0>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - Reproduces on purpose the junction suspected of setting the published 14 V
   * - :ref:`NW1p5 <hvt-s-nw1p5>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - Tests whether 1.5 µm of clearance from a P-well is enough for an N-well.
   * - :ref:`NW3 <hvt-s-nw3>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - Locates the distance at which a P-well stops lowering the breakdown voltage.
   * - :ref:`NW6 <hvt-s-nw6>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - Confirms that a P-well 6 µm away no longer matters.
   * - :ref:`NA0p6 <hvt-s-na0p6>`
     - :doc:`NAT layer <catalogue/nat>`
     - The main test of the NAT layer
   * - :ref:`NC0b <hvt-s-nc0b>`
     - :doc:`Corners and well size <catalogue/corners>`
     - A second copy of the square-cornered well :ref:`NC0 <hvt-s-nc0>`, for the spread of a breakdown set at a vertex.
   * - :ref:`NA0p6T10 <hvt-s-na0p6t10>`
     - :doc:`NAT layer <catalogue/nat>`
     - Repeats the ring-distance check under NAT with the P+ ring at 10 µm.
   * - :ref:`NA0p6C0 <hvt-s-na0p6c0>`
     - :doc:`NAT layer <catalogue/nat>`
     - Measures the cost of a square corner when NAT, not P-well, lies beside the well.
   * - :ref:`NAM1_3 <hvt-s-nam1-3>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - The shortest Metal1 plate over NAT
   * - :ref:`NAM1_6 <hvt-s-nam1-6>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - The Metal1 plate of middle length over NAT.
   * - :ref:`NAM1_10 <hvt-s-nam1-10>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A Metal1 plate of 10 µm over NAT, to see whether length beyond 6 µm adds anything.
   * - :ref:`NAM2_12 <hvt-s-nam2-12>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A Metal2 plate over NAT, 12 µm long
   * - :ref:`NP1 <hvt-s-np1>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The shortest polysilicon plate
   * - :ref:`NP2 <hvt-s-np2>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A polysilicon plate of 2 µm, the middle of the polysilicon series.
   * - :ref:`NP4 <hvt-s-np4>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A polysilicon plate of 4 µm, most of the depletion width.
   * - :ref:`NM1_3 <hvt-s-nm1-3>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The shortest Metal1 plate
   * - :ref:`NM1_6 <hvt-s-nm1-6>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The Metal1 plate of middle length, 6 µm
   * - :ref:`NM1_10 <hvt-s-nm1-10>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The longest Metal1 plate, 10 µm
   * - :ref:`NM2_6 <hvt-s-nm2-6>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A Metal2 plate of 6 µm
   * - :ref:`NM2_12 <hvt-s-nm2-12>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A Metal2 plate of 12 µm
   * - :ref:`NPM12 <hvt-s-npm12>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A stepped plate of three layers
   * - :ref:`NR1_1p4 <hvt-s-nr1-1p4>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - One ring at the smallest gap the rules allow, 1.4 µm.
   * - :ref:`NR1_2 <hvt-s-nr1-2>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - One ring at a gap of 2 µm
   * - :ref:`NR1_3 <hvt-s-nr1-3>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - One ring at a gap of 3 µm.
   * - :ref:`NR3_1p5 <hvt-s-nr3-1p5>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings with gaps of 1.5 µm, 2 µm and 2.5 µm.
   * - :ref:`NR3_2 <hvt-s-nr3-2>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings with gaps of 2 µm, 2.5 µm and 3 µm
   * - :ref:`NR3W1 <hvt-s-nr3w1>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings only 1 µm wide
   * - :ref:`NR3W3 <hvt-s-nr3w3>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings 3 µm wide
   * - :ref:`NR5_1p4 <hvt-s-nr5-1p4>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Five rings from the smallest gap
   * - :ref:`NR5_2 <hvt-s-nr5-2>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Five rings from a gap of 2 µm
   * - :ref:`NR3M1 <hvt-s-nr3m1>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings with a Metal1 plate over the first gap
   * - :ref:`DT2p6 <hvt-s-dt2p6>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with its P+ ring as close as the rules allow, 2.6 µm.
   * - :ref:`DT20 <hvt-s-dt20>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - The reference deep N-well
   * - :ref:`DC0 <hvt-s-dc0>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with square corners.
   * - :ref:`DM1_6 <hvt-s-dm1-6>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with a Metal1 plate of 6 µm
   * - :ref:`DAo1 <hvt-s-dao1>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with NAT over its edge, so that no P-well can lie beside the junction.
   * - :ref:`NAR1_2 <hvt-s-nar1-2>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - One floating ring under NAT
   * - :ref:`NAR3_2 <hvt-s-nar3-2>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - Three floating rings under NAT, at gaps of 2 µm, 2.5 µm and 3 µm
   * - :ref:`DAo1M1_6 <hvt-s-dao1m1-6>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with NAT over its edge and a Metal1 plate of 6 µm
   * - :ref:`OPEN <hvt-s-open>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The part of every reading that is not the junction
   * - :ref:`NT20b <hvt-s-nt20b>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Gives the spread across one die
   * - :ref:`NA0p6b <hvt-s-na0p6b>`
     - :doc:`NAT layer <catalogue/nat>`
     - Gives the spread across the die for a well under NAT
   * - :ref:`NT20L <hvt-s-nt20l>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Shows whether the Metal5 lead changes the junction it crosses.
   * - :ref:`NT20c <hvt-s-nt20c>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - A third copy of the reference well.
   * - :ref:`NM1_6b <hvt-s-nm1-6b>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A second copy of the Metal1 plate of 6 µm, one of the three plated wells whose ratio to the plain wells decides the deep-layer question.
   * - :ref:`NM1_6L <hvt-s-nm1-6l>`
     - :doc:`Field plates <catalogue/field-plates>`
     - Shows whether the Metal5 lead changes a well that has a Metal1 plate.
   * - :ref:`NM1_6C0 <hvt-s-nm1-6c0>`
     - :doc:`Field plates <catalogue/field-plates>`
     - Shows whether a field plate rescues a square corner.
   * - :ref:`NR1_2L <hvt-s-nr1-2l>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Shows whether the Metal5 lead changes a well that has a floating ring.
   * - :ref:`NT20V <hvt-s-nt20v>`
     - :doc:`6 V area <catalogue/six-volt>`
     - Shows whether an N-well in the 6 V area breaks down differently from one in the 3.3 V area.
   * - :ref:`NT10 <hvt-s-nt10>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Puts the P+ ring 10 µm from the well, so that the distance at which the ring stops mattering is found between :ref:`NT5 <hvt-s-nt5>` and :ref:`NT20 <hvt-s-nt20>`.
   * - :ref:`NA2 <hvt-s-na2>`
     - :doc:`NAT layer <catalogue/nat>`
     - An uncovered strip of 2 µm between the well and NAT
   * - :ref:`DW1p5 <hvt-s-dw1p5>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with a drawn P-well 1.5 µm from its edge, the closest that rule LPW.11 allows
   * - :ref:`DM1_10 <hvt-s-dm1-10>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with a Metal1 plate of 10 µm, beyond the 6 µm of :ref:`DM1_6 <hvt-s-dm1-6>`.
   * - :ref:`DPM12 <hvt-s-dpm12>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with the stepped plate of three layers
   * - :ref:`DAo1C0 <hvt-s-dao1c0>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with square corners and NAT over its edge
   * - :ref:`NAR1S2 <hvt-s-nar1s2>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 2 µm from the well
   * - :ref:`NAR1S5 <hvt-s-nar1s5>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 5 µm from the well
   * - :ref:`NAR1S12 <hvt-s-nar1s12>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 12 µm from the well
   * - :ref:`NGM2 <hvt-s-ngm2>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A Metal2 plate on its own pad beside a plain N-well
   * - :ref:`NAGM2 <hvt-s-nagm2>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A Metal2 plate on its own pad over NAT
   * - :ref:`DGM1 <hvt-s-dgm1>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A Metal1 plate on its own pad over the edge of a deep N-well
   * - :ref:`NR1S6p5 <hvt-s-nr1s6p5>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring 6.5 µm from the well
   * - :ref:`NR1S5b <hvt-s-nr1s5b>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A second copy of :ref:`NR1S5 <hvt-s-nr1s5>`, far to its north
   * - :ref:`NAR1S6p5 <hvt-s-nar1s6p5>`
     - :doc:`Contacted rings <catalogue/contacted-rings>`
     - A contacted ring under NAT 6.5 µm from the well
   * - :ref:`NGM1b <hvt-s-ngm1b>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A second copy of :ref:`NGM1 <hvt-s-ngm1>`, far to its north
   * - :ref:`NAGM1b <hvt-s-nagm1b>`
     - :doc:`Gated diodes <catalogue/gated-diodes>`
     - A second copy of :ref:`NAGM1 <hvt-s-nagm1>`, far to its north
   * - :ref:`NC2 <hvt-s-nc2>`
     - :doc:`Corners and well size <catalogue/corners>`
     - The shortest corner cut
   * - :ref:`NC4 <hvt-s-nc4>`
     - :doc:`Corners and well size <catalogue/corners>`
     - A corner cut of a 4 µm radius, 2.3 µm along each side
   * - :ref:`NA0p6C2 <hvt-s-na0p6c2>`
     - :doc:`NAT layer <catalogue/nat>`
     - A corner cut for a 2 µm radius under NAT
   * - :ref:`NA0p6C4 <hvt-s-na0p6c4>`
     - :doc:`NAT layer <catalogue/nat>`
     - A corner cut for a 4 µm radius under NAT
   * - :ref:`NAM1_6C0 <hvt-s-nam1-6c0>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - Shows whether a Metal1 plate rescues a square corner under NAT, the form of the corner question for a circuit that relies on NAT.
   * - :ref:`NW0V <hvt-s-nw0v>`
     - :doc:`6 V area <catalogue/six-volt>`
     - The N-well touching a drawn P-well, in the 6 V area
   * - :ref:`NT20Vw <hvt-s-nt20vw>`
     - :doc:`6 V area <catalogue/six-volt>`
     - The plain well with only the well and its edge in the 6 V area
   * - :ref:`NA0p6V <hvt-s-na0p6v>`
     - :doc:`6 V area <catalogue/six-volt>`
     - NAT from 0.6 µm in the 6 V area.
   * - :ref:`NT20Vt <hvt-s-nt20vt>`
     - :doc:`6 V area <catalogue/six-volt>`
     - The plain well with only its termination in the 6 V area
   * - :ref:`NW2 <hvt-s-nw2>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A drawn P-well from 2 µm, between :ref:`NW1p5 <hvt-s-nw1p5>` and :ref:`NW3 <hvt-s-nw3>`.
   * - :ref:`NW10 <hvt-s-nw10>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A drawn P-well from 10 µm
   * - :ref:`NT2 <hvt-s-nt2>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Puts the P+ ring 2 µm from the well, the second step of the ring-distance series.
   * - :ref:`NT3 <hvt-s-nt3>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - Puts the P+ ring 3 µm from the well, between :ref:`NT2 <hvt-s-nt2>` and :ref:`NT5 <hvt-s-nt5>`.
   * - :ref:`NA0p6T5 <hvt-s-na0p6t5>`
     - :doc:`NAT layer <catalogue/nat>`
     - The P+ ring 5 µm from a well under NAT
   * - :ref:`NA1 <hvt-s-na1>`
     - :doc:`NAT layer <catalogue/nat>`
     - Widens the uncovered strip between the well and NAT to 1 µm
   * - :ref:`NA4 <hvt-s-na4>`
     - :doc:`NAT layer <catalogue/nat>`
     - The widest uncovered strip, 4 µm
   * - :ref:`NM1_15 <hvt-s-nm1-15>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The longest Metal1 plate, 15 µm
   * - :ref:`NM2_9 <hvt-s-nm2-9>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A Metal2 plate of 9 µm, between :ref:`NM2_6 <hvt-s-nm2-6>` and :ref:`NM2_12 <hvt-s-nm2-12>`
   * - :ref:`NP6 <hvt-s-np6>`
     - :doc:`Field plates <catalogue/field-plates>`
     - The longest polysilicon plate, 6 µm
   * - :ref:`NM12 <hvt-s-nm12>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A stepped plate of two metals on a plain well
   * - :ref:`NAM1_15 <hvt-s-nam1-15>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - The longest Metal1 plate under NAT, 15 µm
   * - :ref:`NAM2_9 <hvt-s-nam2-9>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A Metal2 plate of 9 µm under NAT, between :ref:`NAM2_6 <hvt-s-nam2-6>` and :ref:`NAM2_12 <hvt-s-nam2-12>`
   * - :ref:`NAM2_6 <hvt-s-nam2-6>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A Metal2 plate of 6 µm under NAT
   * - :ref:`NAM12 <hvt-s-nam12>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A stepped plate under NAT
   * - :ref:`NR2_2 <hvt-s-nr2-2>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Two rings at gaps of 2 µm and 2.5 µm
   * - :ref:`NR3_3 <hvt-s-nr3-3>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - Three rings at gaps of 3 µm, 3.5 µm and 4 µm
   * - :ref:`NAR1_3 <hvt-s-nar1-3>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - One floating ring under NAT at a gap of 3 µm
   * - :ref:`NAR2_2 <hvt-s-nar2-2>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - Two floating rings under NAT, at gaps of 2 µm and 2.5 µm
   * - :ref:`NAR5_2 <hvt-s-nar5-2>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - Five floating rings under NAT, from a gap of 2 µm
   * - :ref:`NAR3M1 <hvt-s-nar3m1>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - Three floating rings under NAT with a Metal1 plate over the first gap
   * - :ref:`NH10 <hvt-s-nh10>`
     - :doc:`Corners and well size <catalogue/corners>`
     - A well 20 µm across in place of 30 µm, with the same corners
   * - :ref:`NH35 <hvt-s-nh35>`
     - :doc:`Corners and well size <catalogue/corners>`
     - A well 70 µm across in place of 30 µm
   * - :ref:`DT5 <hvt-s-dt5>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with its P+ ring 5 µm away
   * - :ref:`DT10 <hvt-s-dt10>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A deep N-well with its P+ ring 10 µm away, between :ref:`DT5 <hvt-s-dt5>` and the reference :ref:`DT20 <hvt-s-dt20>`.
   * - :ref:`NA0p6L <hvt-s-na0p6l>`
     - :doc:`NAT layer <catalogue/nat>`
     - Shows whether the Metal5 lead changes a well under NAT, where no P-well shields the surface from it.
   * - :ref:`OPENb <hvt-s-openb>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - A second copy of :ref:`OPEN <hvt-s-open>`, in the north half of the die, about 1.8 mm from the first and nearer the large wells.
   * - :ref:`NT20d <hvt-s-nt20d>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - The fourth copy of the reference well, in the northern half of the die, about 3 mm from :ref:`NT20 <hvt-s-nt20>`.
   * - :ref:`NW0c <hvt-s-nw0c>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - The third copy of :ref:`NW0 <hvt-s-nw0>`, near the north of the die.
   * - :ref:`NA0p6c <hvt-s-na0p6c>`
     - :doc:`NAT layer <catalogue/nat>`
     - A third copy of :ref:`NA0p6 <hvt-s-na0p6>`, about 2.9 mm north of it, for the spread and any gradient along the die of a well under NAT.
   * - :ref:`NM1_6c <hvt-s-nm1-6c>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A third copy of the Metal1 plate of 6 µm, 2.6 mm north of :ref:`NM1_6 <hvt-s-nm1-6>` and 1.8 mm north of :ref:`NM1_6b <hvt-s-nm1-6b>`
   * - :ref:`NC0c <hvt-s-nc0c>`
     - :doc:`Corners and well size <catalogue/corners>`
     - The third copy of the square-cornered well :ref:`NC0 <hvt-s-nc0>`, near the north of the die.
   * - :ref:`NT20Vb <hvt-s-nt20vb>`
     - :doc:`6 V area <catalogue/six-volt>`
     - A second copy of :ref:`NT20V <hvt-s-nt20v>`, the plain well in the 6 V area.
   * - :ref:`DT20c <hvt-s-dt20c>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A third copy of the reference deep N-well, in the north half of the die, about 2.3 mm from :ref:`DT20 <hvt-s-dt20>`.
   * - :ref:`NAM1_6b <hvt-s-nam1-6b>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A second copy of :ref:`NAM1_6 <hvt-s-nam1-6>`, about 2.7 mm north of it.
   * - :ref:`NR1_2b <hvt-s-nr1-2b>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - A second copy of the reference ring :ref:`NR1_2 <hvt-s-nr1-2>`, far to its north, for the spread across the die.
   * - :ref:`NAR1_2b <hvt-s-nar1-2b>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - A second copy of :ref:`NAR1_2 <hvt-s-nar1-2>`, far to the north
   * - :ref:`NP4b <hvt-s-np4b>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A second copy of the polysilicon plate :ref:`NP4 <hvt-s-np4>`, far to the north
   * - :ref:`NM2_12b <hvt-s-nm2-12b>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A second copy of the Metal2 plate :ref:`NM2_12 <hvt-s-nm2-12>`, far to the north
   * - :ref:`NC15b <hvt-s-nc15b>`
     - :doc:`Corners and well size <catalogue/corners>`
     - A second copy of :ref:`NC15 <hvt-s-nc15>`, the longest corner cut, near the north of the die.
   * - :ref:`NT1b <hvt-s-nt1b>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - A second copy of :ref:`NT1 <hvt-s-nt1>`, near the north of the die, for the spread of a well limited by a close P+ ring.
   * - :ref:`NT5b <hvt-s-nt5b>`
     - :doc:`Plain N-wells <catalogue/plain>`
     - A second copy of :ref:`NT5 <hvt-s-nt5>`, near the north of the die.
   * - :ref:`NW1p5b <hvt-s-nw1p5b>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A second copy of :ref:`NW1p5 <hvt-s-nw1p5>`, near the north of the die.
   * - :ref:`NW3b <hvt-s-nw3b>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A second copy of :ref:`NW3 <hvt-s-nw3>`, near the north of the die.
   * - :ref:`NW6b <hvt-s-nw6b>`
     - :doc:`Drawn P-well <catalogue/p-well>`
     - A second copy of :ref:`NW6 <hvt-s-nw6>`, near the north of the die.
   * - :ref:`NA0p6C0b <hvt-s-na0p6c0b>`
     - :doc:`NAT layer <catalogue/nat>`
     - A second copy of :ref:`NA0p6C0 <hvt-s-na0p6c0>`, about 3 mm north of it
   * - :ref:`NM1_6C0b <hvt-s-nm1-6c0b>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A second copy of :ref:`NM1_6C0 <hvt-s-nm1-6c0>`, the plate on a square-cornered well, far to the north.
   * - :ref:`NPM12b <hvt-s-npm12b>`
     - :doc:`Field plates <catalogue/field-plates>`
     - A second copy of the stepped plate :ref:`NPM12 <hvt-s-npm12>`, far to the north.
   * - :ref:`NAM2_12b <hvt-s-nam2-12b>`
     - :doc:`Plates under NAT <catalogue/nat-plates>`
     - A second copy of :ref:`NAM2_12 <hvt-s-nam2-12>`, about 3.2 mm north of it
   * - :ref:`DM1_6b <hvt-s-dm1-6b>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A second copy of :ref:`DM1_6 <hvt-s-dm1-6>`, far from the first
   * - :ref:`DAo1b <hvt-s-dao1b>`
     - :doc:`Deep N-wells <catalogue/deep-n-well>`
     - A second copy of :ref:`DAo1 <hvt-s-dao1>`, far from the first
   * - :ref:`NR3_2b <hvt-s-nr3-2b>`
     - :doc:`Floating rings <catalogue/floating-rings>`
     - A second copy of :ref:`NR3_2 <hvt-s-nr3-2>`, the reference of the multi-ring structures, far to its north.
   * - :ref:`NAR3_2b <hvt-s-nar3-2b>`
     - :doc:`Floating rings under NAT <catalogue/nat-rings>`
     - A second copy of :ref:`NAR3_2 <hvt-s-nar3-2>`, far to the north
   * - :ref:`CVN <hvt-s-cvn>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The largest N-well
   * - :ref:`CVD <hvt-s-cvd>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The large deep N-well
   * - :ref:`CVN2 <hvt-s-cvn2>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The middle N-well
   * - :ref:`CVNA <hvt-s-cvna>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - An N-well whose capacitance can be followed beyond the plain well's breakdown.
   * - :ref:`CVNA2 <hvt-s-cvna2>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The large N-well with NAT
   * - :ref:`CVD2 <hvt-s-cvd2>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The smaller deep N-well
   * - :ref:`CVN3 <hvt-s-cvn3>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The smallest N-well
   * - :ref:`CVNA3 <hvt-s-cvna3>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - The smallest N-well with NAT
   * - :ref:`CVNb <hvt-s-cvnb>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - A second copy of :ref:`CVN <hvt-s-cvn>`, in the second band, about 0.8 mm from the first.
   * - :ref:`CVNV <hvt-s-cvnv>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - An N-well of 100 µm in the 6 V area
   * - :ref:`CVNAb <hvt-s-cvnab>`
     - :doc:`Capacitance wells and open references <catalogue/capacitance-wells>`
     - A second copy of :ref:`CVNA <hvt-s-cvna>`, in the second band.

.. toctree::
   :hidden:

   catalogue/plain
   catalogue/corners
   catalogue/p-well
   catalogue/nat
   catalogue/deep-n-well
   catalogue/six-volt
   catalogue/field-plates
   catalogue/nat-plates
   catalogue/floating-rings
   catalogue/nat-rings
   catalogue/contacted-rings
   catalogue/gated-diodes
   catalogue/capacitance-wells

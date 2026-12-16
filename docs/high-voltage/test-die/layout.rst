.. _hv-test-layout:

Die layout
==========

The submitted layout holds 157 structures and 187 probe pads on 1936 µm by
5122 µm, and no transistor. Every picture of it here is drawn by
``silicon/hvtest/dieviews.py`` from ``hvtest.oas``, the file that goes to
the foundry (:numref:`tab-hvt-l-facts`). North is up, as on the floor plan
(:numref:`fig-hvt-floorplan`).

.. list-table:: The submitted layout at a glance
   :name: tab-hvt-l-facts
   :header-rows: 1
   :widths: 30 70

   * - Property
     - Value
   * - File
     - `silicon/hvtest/hvtest.oas
       <https://github.com/mithro/evampire/blob/main/silicon/hvtest/hvtest.oas>`__,
       with the seal ring and the dummy fill; its checksum is in
       :numref:`tab-hvt-precheck`
   * - Top cell
     - ``hvtest``
   * - Die
     - 1936 µm by 5122 µm, 9.92 mm², the half slot 0p5x1
       (:numref:`tab-hvt-slots`)
   * - Process
     - gf180mcuD, five metal layers, Metal5 at the top
   * - Structures
     - 144 junction structures, 11 large wells for capacitance and two open
       references
   * - Pads
     - 187 bare probe pads, 100 µm square with an opening of 90 µm
   * - Packaging
     - Bare die, with no chip-on-board assembly
   * - Precheck
     - Passed with release 1.8.3 on 16 December 2026
       (:numref:`tab-hvt-precheck-steps`)
   * - Identification
     - The committed file reads G803HVT1 (:ref:`hvt-id-cells`)
   * - Licence
     - Apache 2.0, as the rest of the repository
   * - Measurements
     - None: the die has not been made

Whole die
---------

The number beside each structure in :numref:`fig-hvt-l-die` is that of its
group in :numref:`tab-hvt-groups`. Each group has a page in the catalogue,
with a render of every structure. The name above a pad is drawn in Metal5 on
the die, in capitals (:ref:`hv-test-structures`). The 6 V area, the contacts
and the vias are not drawn at this scale. The renders of the catalogue show
them.

.. figure:: layout/hvt-l-die.png
   :name: fig-hvt-l-die
   :width: 100%
   :alt: Render of the whole die from above on a dark background. Square
         Metal5 pads stand in six columns and 28 rows, each with a name
         above it and a lead running west to a small structure. A white
         disc beside each structure holds its group number. Blue Metal1
         buses frame the columns and join six pads marked SUB along the
         south edge. Two bands of large wells with their pads lie along the
         north edge, each with a SUB pad at its east end. The south-west
         corner holds a QR code, the text HVT1 beside it and the text G803
         above it, turned to read downwards. The seal ring runs round the
         edge. A scale bar of 0.5 mm and a legend of the layers are below.

   The wells, implants, polysilicon and metals of the die, without the dummy
   fill. The numbers are those of the groups.

.. csv-table:: Groups of structures on the die
   :name: tab-hvt-groups
   :file: hvt-tab-groups.csv
   :header-rows: 1
   :widths: 8 30 16 46

Layers
------

The silicon, the metal and the file as submitted are three views of the
same die in :numref:`fig-hvt-l-layers`. The wells, the P+ rings round them
and the NAT layer make up the silicon. The metal connects each P+ ring to
the substrate bus and each well to its pad. Dummy squares of active
silicon, polysilicon and each metal cover the rest to the density that the
process needs, and leave a clear square round each standard structure
(:ref:`hv-test-submission`). Seven of the large wells have no such square,
and the fill runs over them.

.. figure:: layout/hvt-l-die-layers.png
   :name: fig-hvt-l-layers
   :width: 100%
   :alt: Three renders of the die side by side. The first shows wells in
         brown and orange, drawn P-well in blue, the NAT layer in green and
         thin P+ rings, in a grid with nothing between them. The second
         shows the Metal5 pads with their names and leads, and the Metal1
         buses and rings. The third is covered by a fine pattern of dummy
         fill, with a dark square left clear round each standard structure.
         Round each name and under the QR code only grey squares of dummy
         active silicon show. A scale bar of 0.5 mm and a legend are below.

   Silicon, metal, and the file as submitted with its dummy fill.

The die uses no standard cell, memory or I/O cell. What each layer is drawn
for, and the share of the die it covers, are in :numref:`tab-hvt-l-layers`.
The seal ring and the identification cells hold most of Metal2, Metal3,
Metal4 and the P+ implant, so their share has a column of its own. With the
fill, the active silicon, the polysilicon and the metals cover the shares
that the precheck measures (:numref:`tab-hvt-precheck`).

.. csv-table:: Use of the layers, measured on the submitted file
   :name: tab-hvt-l-layers
   :file: layout/hvt-l-layers.csv
   :header-rows: 1
   :widths: 14 36 11 12 15 12

Probe pads
----------

A pad connects to one of five things (:numref:`fig-hvt-l-pads` and
:numref:`tab-hvt-l-pads`). Most connect to the well of one structure. The
contacted rings and the gated diodes have a second pad, for ring 1 or for
the plate. Eight pads connect to the substrate bus, which joins the P+ rings
of all structures. The position of each pad is in the entry of its structure
in the :doc:`catalogue <catalogue>`, and :numref:`tab-hvt-pads` lists the
substrate pads and the second pads.

.. figure:: layout/hvt-l-pads.svg
   :name: fig-hvt-l-pads
   :width: 100%
   :alt: Map of the die lying on its side, north to the right. Coloured
         squares mark the pad openings and grey squares the structures. Six
         rows of 28 pads run along the die: most are orange, for a well.
         Green squares, for ring 1, and purple squares, for a plate, stand
         in the second, fourth, sixteenth and eighteenth position of the
         rows. Two grey pads belong to the open references. Six blue
         substrate pads stand at the south end and two at the north-east.
         Eleven more orange pads stand among the large wells at the north.

   The pad openings, coloured by what each pad connects to.

.. csv-table:: Pad openings by connection
   :name: tab-hvt-l-pads
   :file: layout/hvt-l-pads.csv
   :header-rows: 1
   :widths: 50 20 30

Area
----

The pads take more of the die than the structures do
(:numref:`fig-hvt-l-area` and :numref:`tab-hvt-l-area`). A pad must be wide
enough for a probe needle, while a standard structure is 36 µm to 114 µm
across. A structure counts here out to the edge of its P+ ring. The largest
part is the spacing between sites, which holds only dummy fill.

.. figure:: layout/hvt-l-area.svg
   :name: fig-hvt-l-area
   :width: 100%
   :alt: Bar split by area. Spacing with dummy fill takes 63 %, the probe
         pads 19 %, the standard structures 8 %, and the seal ring, the
         leads, labels and substrate bus, the large wells and the
         identification cells the rest.

   Where the area of the die goes.

.. csv-table:: Area of the die by part
   :name: tab-hvt-l-area
   :file: layout/hvt-l-area.csv
   :header-rows: 1
   :widths: 50 25 25

Corners of the die
------------------

Two corners show what the view of the whole die is too small for. The
south-west corner holds contacted rings, whose second lead runs north in
Metal2 and then east to the second pad (:numref:`fig-hvt-l-corner-sw`). The
substrate bus steps round the identification cells there
(:ref:`hvt-id-cells`).

.. figure:: layout/hvt-l-corner-sw.png
   :name: fig-hvt-l-corner-sw
   :width: 100%
   :alt: Close render of the south-west corner of the die. Two octagonal
         structures, NR1S2 and NR1S3, each have a Metal5 lead east to the
         pad with that name, and a Metal2 lead that runs north and then east
         to a second pad, named NR1S2.R and NR1S3.R. Two pads marked SUB
         hang from the Metal1 bus along the south. In the corner stand a QR
         code, the text HVT1 to its east and the text G803 to its north,
         turned to read downwards. The bus steps east round that text.

   The south-west corner: contacted rings, substrate pads and the
   identification cells.

The large wells stand in two bands at the north
(:numref:`fig-hvt-l-corner-nw`). Their P+ rings reach the bus of their band
through a Metal1 strap each.

.. figure:: layout/hvt-l-corner-nw.png
   :name: fig-hvt-l-corner-nw
   :width: 100%
   :alt: Close render of the north-west corner of the die. In the upper
         band stand the deep N-well CVD2, the small N-well CVN3, CVNA3 with
         the green NAT layer round it, and part of CVNb. In the lower band
         stand CVN, the deep N-well CVD, and CVN2. Each has a Metal5 lead
         east to its pad and a Metal1 strap south to the bus of its band.
         The names of the first row of standard sites show at the bottom.

   The north-west corner: the two bands of large wells.

.. _hv-test-submission:

Die and submission
==================

The test die occupies the half slot 0p5x1 of wafer.space run 3, 1936 µm
by 5122 µm, in the gf180mcuD variant of the process with five metal
layers. It carries bare pads only: no protection against electrostatic
discharge, no pad ring, and no pads at the positions that chip-on-board
assembly needs.

Slot
----

wafer.space sells four slots on a run [HV-WS-SLOTS]_
(:numref:`tab-hvt-slots`). The die uses the half slot 0p5x1, at USD 5000
against USD 3000 for the quarter slot. The quarter slot has room for 78
standard sites and one band of large wells, which is rows 0 to 12 and the
first band of the present die. The half slot doubles the height, and the
extra 90 sites and the second band hold the structures that answer the
questions the quarter slot leaves open (:numref:`tab-hvt-half-slot`).

.. list-table:: Slots of a wafer.space run
   :name: tab-hvt-slots
   :header-rows: 1
   :widths: 20 30 20 30

   * - Slot
     - Die (µm)
     - Price (USD)
     - On this die
   * - 0p5x0p5
     - 1936 × 2531
     - 3000
     - Rows 0 to 12 and the first band only
   * - 0p5x1
     - 1936 × 5122
     - 5000
     - The die as built
   * - 1x0p5
     - 3932 × 2531
     - 5000
     - The same area in the other orientation; the die uses 0p5x1
   * - 1x1
     - 3932 × 5122
     - 8000
     - Not used

.. list-table:: What the half slot holds beyond the quarter slot
   :name: tab-hvt-half-slot
   :header-rows: 1
   :widths: 40 60

   * - Structures
     - Question they answer
   * - Copies of the references and of the structures the decisions rest
       on, 1.7 mm to 3.3 mm from their originals
     - The spread across a die 5 mm tall, and whether a gradient lies
       along it (:ref:`hv-test-method`)
   * - NT2, NT3, NT10; NW2, NW10; NA0p6T5; DT5, DT10
     - Where along the ring-distance and P-well series the breakdown stops
       changing, found between steps instead of bracketed
   * - NC2, NC4, NA0p6C2, NA0p6C4, NAM1_6C0, DAo1C0; NH10, NH35
     - How the breakdown follows the corner cut, and whether it follows
       the length of the straight edges
   * - NA1, NA2, NA4; NA0p6L
     - The width at which the strip beside NAT fills with P-well; the lead
       over a well under NAT
   * - NAM1_15, NAM2_6, NAM12; NAR1_3, NAR2_2, NAR5_2, NAR3M1
     - Plates and rings where NAT clears the edge, as complete as the
       series without NAT
   * - NR1S6p5; NAR1S2, NAR1S4, NAR1S5, NAR1S6p5
     - The spacing between two wells, at 6.5 µm between 5 µm and 8 µm, and
       under NAT at every gap of the series without NAT
   * - NGM2, NAGM2, DGM1
     - The oxide charge apart from the doping, by a second oxide
       thickness; the surface under NAT and beside a deep N-well
   * - NT20Vb, NT20Vw, NT20Vt, NW0V, NA0p6V; CVNV
     - What differs in the 6 V area, whether the well or its termination
       carries it, and whether its capacitance differs
   * - NM1_1p5, NM1_15, NM2_3, NP6, NM12; NR2_2, NR3_3; DW1p5, DM1_10,
       DPM12
     - The lengths, counts and gaps below, between and beyond the steps
       of the first set; NM1_1p5 and NM2_3 lie where the metal series
       still rise; NM12 separates the polysilicon step of NPM12 from the
       NAT of NAM12
   * - CVN3, CVNA3, CVD2, CVNb, CVNAb, OPENb
     - Area and edge capacitance from three sizes with a residual, the
       same split for the deep N-well, and a second open reference

Build steps
-----------

The layout is built by two scripts in ``silicon/hvtest``
(:numref:`fig-hvt-build`). ``chip.py`` draws the structures, pads and
buses, and writes the floor plan that the figures and tables of
:ref:`hv-test-structures` are drawn from. ``flow.py`` then checks the
connections and runs three steps inside the wafer.space precheck
container, which holds the layout tool and the process files
[HV-WS-PRECHECK]_:

.. code-block:: sh

   uv run --with klayout python silicon/hvtest/chip.py raw.gds manifest.json
   uv run python silicon/hvtest/flow.py raw.gds manifest.json WORKDIR

.. figure:: hvt-build.svg
   :name: fig-hvt-build
   :alt: Flow of six steps. 1, chip.py writes raw.gds with the
         structures, pads, buses and identification cells, and
         manifest.json. 2, check_nets.py
         confirms that every pad reaches its own well, ring or plate, and
         that the identification cells stand clear. 3,
         the seal-ring script of the process files adds the ring at the
         die size of 1936 µm by 5122 µm. 4, the fill script adds dummy
         fill, with Metal4 fill allowed under Metal5. 5, the wafer.space
         precheck runs its checks for slot 0p5x1. 6, hvtest.oas is the
         file to submit, with top cell hvtest.

   Steps from the layout generator to the submitted file.

A design-rule check cannot see an open circuit or a wrong connection.
``check_nets.py`` therefore extracts the nets from the drawn shapes and
stops the build unless five things hold. Every well pad reaches the N+
ring of its own well. Every second pad reaches its ring or its plate. All
P+ rings and substrate pads are one net. No two pads share a net. Each
identification cell is placed once, at its position, and no other shape
lies within 5 µm of it (:ref:`hvt-id-cells`).

The seal ring comes from the script in the process files. The fill script
of the same files adds the dummy shapes that the density rules need,
outside the fill blocks of the structures (:numref:`tab-hvt-rules`). Dummy
Metal4 is allowed under Metal5 for this die. The 187 pads are Metal5 and
cover 1.87 mm², about 19 % of the die, and with no Metal4 beneath them
the Metal4 density falls below the 30 % minimum.

The fill depends on the release of the process files
(:numref:`tab-hvt-precheck`). With those of release 1.8.1 the fill script
also places dummy squares of active silicon round the pads, from the
edge of a pad to 7 µm outside it: 2565 squares over the die. With those
of release 1.7.3 these squares are absent. None of these
squares lies within 10 µm of the fill block of a structure, or of the
same square round a large well without a block.

The squares are active silicon without an implant, in the field region
outside every termination zone, so they add no junction and no conductor
to a structure. The pad beside them is Metal5, 5.76 µm above the silicon
(:ref:`hv-test-structures`). At 150 V that is a mean field of
150 V / 5.76 µm = 0.26 MV/cm in the oxide between them. What the
foundry's mask generation makes of such a square is not published
(`Open questions`_).

Checks
------

The precheck is the set of checks that wafer.space runs on every
submission. :numref:`tab-hvt-precheck` gives the result for the submitted
file. The table is drawn from the record of that run,
``silicon/hvtest/PRECHECK.txt``, and so is the next sentence. The record
names the image of the run and its release. The platform runs the latest
image [HV-WS-PLATFORM]_. The last row of the table gives the result of
the committed file with release 1.8.3, which carried the tag ``latest``
on the date shown. A release after that one can add checks.

.. include:: hvt-precheck-note.inc

.. csv-table:: Precheck result of the submitted file
   :name: tab-hvt-precheck
   :file: hvt-tab-precheck.csv
   :header-rows: 1
   :widths: 45 55

The flow of the precheck has 16 steps (:numref:`tab-hvt-precheck-steps`).
Every check must pass but that of the design rules by Magic, which is
advisory.

.. list-table:: Steps of the precheck on the committed file, by release
   :name: tab-hvt-precheck-steps
   :header-rows: 1
   :widths: 46 27 27

   * - Step
     - Release 1.8.1, on 30 November 2026
     - Release 1.8.3, on 16 December 2026
   * - Read the layout; check its top cell and size (3 steps)
     - Passed
     - Passed
   * - Write the identification cells
     - Passed
     - Passed
   * - Render the layout
     - Passed
     - Passed
   * - Density (2 steps)
     - Passed, 0 violations
     - Passed, 0 violations
   * - Polygons without area (2 steps)
     - Passed
     - Passed
   * - Antenna rules (2 steps)
     - Passed, 0 violations
     - Passed, 0 violations
   * - Magic design rules, advisory (2 steps)
     - 0 errors
     - 25 704 errors, all on probe pads
   * - KLayout design rules (2 steps)
     - Passed, 0 violations
     - Passed, 0 violations
   * - Write the layout
     - Passed
     - Passed

The Magic step of the precheck also reports warnings about duplicate
instances of fill cells. They are benign: they do not block the
precheck, and the Magic DRC check of release 1.8.1 is clear.

The Magic DRC check of release 1.8.3 warns of one rule, MSLOTMT.1, that
Metal5 wider than 30 µm needs slots. All its markers lie on the 187 probe
pads, which are 100 µm wide. A pad is not slotted: the design manual keeps
slots 5 µm away from the top metal directly under a pad [HV-GF180-DRM]_
(Section 14.6.3). The KLayout check of the same rule leaves pads out and
finds no violation on the file. The Magic rule does not leave them out.
The precheck passes with the warning, because ``precheck.py`` does not stop
on Magic DRC errors.

Release 1.8.1 of the precheck [HV-WS-PRECHECK]_ also fixes the frame of
a layout, in ``scripts/klayout/check_size.py``. The origin is at (0, 0),
the database unit is 0.001 µm, and the top cell has the size of its slot,
1936 µm by 5122 µm for 0p5x1. One marker layer must hold shapes and four
layers must hold none (:numref:`tab-hvt-frame`). The committed file meets
each condition: its top cell spans (0, 0) to (1936, 5122) µm at a
database unit of 0.001 µm.

.. list-table:: Layers that precheck 1.8.1 requires or forbids, and the
                shapes on them in ``hvtest.oas``
   :name: tab-hvt-frame
   :header-rows: 1
   :widths: 40 30 30

   * - Layer
     - Rule
     - Shapes in the file
   * - GUARD_RING_MK (167/5), the marker of the seal ring
     - Required
     - 1
   * - Via5 (82/0)
     - Forbidden
     - 0
   * - MetalTop (53/0)
     - Forbidden
     - 0
   * - ESD (24/0)
     - Forbidden
     - 0
   * - Layer 96/0, the fuse layers
     - Forbidden
     - 0

``precheck.py`` of that release then runs the checkers for density,
zero-area polygons, antenna, Magic DRC and KLayout DRC. It switches off
the stop on error for Magic DRC alone, so Magic violations are reported
and do not fail the precheck.

Passing these checks means the foundry can make the die. It says nothing
about any structure holding its voltage, since no rule is written for more
than 6 V.

Submitted file
--------------

The file to submit is ``silicon/hvtest/hvtest.oas``, with the single top
cell ``hvtest``. It is the output of the precheck step, which writes the
checked layout back out. :numref:`tab-hvt-precheck` gives its checksum.

The dies arrive bare [HV-WS-SITE]_. They are measured on a probe station,
or wire-bonded by the user to a carrier of their own. The chip-on-board
option of wafer.space is an addition to a slot, at a price, and needs the
library's default pad ring, which this die does not have [HV-WS-PRICE]_.

An order for the die states the items of :numref:`tab-hvt-order-list`.

.. list-table:: Items of the order
   :name: tab-hvt-order-list
   :header-rows: 1
   :widths: 30 70

   * - Item
     - Value
   * - Run
     - wafer.space run 3
   * - Slot
     - 0p5x1 (:numref:`tab-hvt-slots`)
   * - File
     - ``silicon/hvtest/hvtest.oas``, whose SHA-256 checksum equals the
       one in :numref:`tab-hvt-precheck`
   * - Top cell
     - ``hvtest``
   * - Delivery
     - Bare dies. The chip-on-board option is not selected, so the
       precheck requires neither the marker nor the pad mask
   * - Confirmation before purchase
     - On issue 51 of the precheck [HV-WS-ID-ISSUE]_ or in the
       project-template channel of wafer.space: whether a check for the
       identification cells of a bare-die project would also require the
       marker, which this die cannot hold (`Open questions`_)
   * - Project on the platform
     - Created with "Request Chip-on-Board (CoB) packaging" unticked, so
       the platform runs the precheck without ``--cob``
   * - Upload
     - By a URL to the file, with its checksum, which the platform
       verifies after the download
   * - Check on the platform
     - Starts by itself once the checksum is verified, with the latest
       image of the precheck. The file revision must pass before it can
       be submitted
   * - Export compliance
     - Certified on the platform after the check passes, before a slot is
       requested
   * - Dies
     - At least five, from different positions along the reel
       (:ref:`hvt-sample`)
   * - Precheck
     - Passed on the date in :numref:`tab-hvt-precheck`, with the image
       named there, run without ``--cob``

Four cells of the wafer.space library belong to the identification of a
die: :cell:`gf180mcu_ws_ip__qrcode_id`, :cell:`gf180mcu_ws_ip__shuttle_id`,
:cell:`gf180mcu_ws_ip__project_id` and :cell:`gf180mcu_ws_ip__marker`. The
layout that the generator builds holds the first three, at the positions
of the project template, and no marker and no pad ring
(:ref:`hvt-id-cells`). Neither the precheck nor the platform, as
published, requires any of the four for an order of bare dies.

The README of the precheck [HV-WS-PRECHECK]_ reads the same on this point
at releases 1.7.3 and 1.8.1. It lists the checks, and four of them stand
under the line "If the CoB switch is selected:". The precheck then
ensures that the four cells exist, with one instance of each at the
location of the project template. It replaces their contents with the
value of ``--id``, and checks the pad openings against the pad mask of
the slot.

The script ``scripts/klayout/generate_id.py`` of release 1.8.1 agrees
with the README. It stops for a missing cell only under ``if cob:``.
Without ``--cob`` it fills those of the four cells that are present and
passes a layout that has none. A cell with one of the four names must
have the bounding box of the cell it is replaced by, with the option or
without it.

The three cells of the layout therefore receive the ID of the project in
a check without ``--cob``. The script, run on the layout that
``chip.py`` writes with the ID G803HVT1, replaces the three cells and
ends without an error. ``silicon/hvtest/check_id.py`` applies the
script's chip-on-board tests of names, bounding boxes, instance counts
and positions to the three cells, without the precheck image
(:ref:`hv-test-reproduction`). With ``--cob`` the
script would stop for the missing marker, so the layout suits a bare-die
project only.

The platform decides whether the option is passed [HV-WS-PLATFORM]_. At
commit 9ec5795 of its repository,
``wafer_space/projects/precheck_command.py`` builds the command from
``--input``, ``--output``, ``--top``, ``--slot`` and ``--id``. It appends
``--cob`` only when the project's field ``chip_on_board`` is set. That
field is the tick box "Request Chip-on-Board (CoB) packaging" of a
project, and it is off unless ticked.

The same repository gives the steps of a submission
(:numref:`tab-hvt-order-list`). The file is uploaded by a URL with a
checksum. The check starts once the checksum is verified, with the image
tag ``latest``. A file revision must pass it before it can be submitted,
and the reticle is built from the layout that the check writes out. An
export-compliance certification precedes the request for a slot.

Without chip-on-board the pad ring is free. The price page reads "You are
free to use any pad ring configuration — or no pad ring at all."
[HV-WS-PRICE]_ Each slot gives 1000 dies.

``silicon/hvtest/flow.py`` runs the precheck without ``--cob``, as the
platform does for a project with the box unticked, and the file passes
(:numref:`tab-hvt-precheck`). Nothing about the layout depends on the
packaging.

One risk is reduced and not removed. Issue 51 of the precheck
[HV-WS-ID-ISSUE]_, opened on 4 November 2026 and open on 29 November
2026, proposes to fail when no identification cell is found, "whether or
not ``--cob`` is set". It reports four bare-die layouts of run 2 that
passed without the four cells. Release 1.8.1 does not implement the
proposal. The
platform runs the tag ``latest``, so such a change would apply to the
next check with no change on the platform. A check that requires the QR
code and the two text cells, at the template's positions or anywhere,
passes for the layout the generator builds. A check that also requires
the marker fails for it, because the marker's place holds the pad of
CVNAb (:ref:`hvt-id-cells`). Whether the marker would be required of a
bare-die project is therefore confirmed before purchase
(`Open questions`_).

Independent reviews
-------------------

Every review below was made by an AI agent (Claude) that had not worked
on what it examined. The die, its simulation and these pages were made
with AI models of the same family, so the reviews can share their blind
spots. No review by a person is on record.

Four reviews examined the die in its
quarter-slot form, which is rows 0 to 12 and the first band of the
present die: one of the layout, one of the physics, a final one of the
layout and the method together, and a fourth, fresh review with no prior
involvement. Each changed the die (:numref:`tab-hvt-reviews`). Some
structures those reviews removed for lack of room are on the half slot
again. A fifth review, on 29 November 2026, examined the half-slot die as
a whole, and its findings are the rows marked "Fifth". A follow-up
review on the same day examined the layout with the exchange of that
review and the corrected method; its findings are the rows marked
"Follow-up". A verification on the same day ran the analysis on synthetic
measurement sets and read the method as a technician would; its findings
are the rows marked "Verification". A final assessment on the same day
judged the die and the method against four criteria; its findings are the
rows marked "Assessment". A check of the rule of two kinds of evidence on
the same day read the deep-layer decision path by path and ran it on
synthetic sets; its findings are the rows marked "Rule check". A last
check on the same day repeated the runs of the rule check and aimed
further sets at the two rows it had changed; its findings are the rows
marked "Last check". An extraction on 30 November 2026 examined the
committed file with the identification cells; its findings are the rows
marked "Extraction". A check on the same day examined the rule for
light across the well bottom; its findings are the row marked "Light
check". An independent check on 16 December 2026 examined the committed
file and the simulations; its finding is the row marked "Independent
check".

.. list-table:: Findings of the reviews and what changed
   :name: tab-hvt-reviews
   :header-rows: 1
   :widths: 12 44 44

   * - Review
     - Finding
     - Change
   * - Layout
     - The contact to ring 1 was open on two of the three ring-sense
       structures
     - Contacts placed explicitly; ``check_nets.py`` added to the build
   * - Layout
     - Grounded Metal1 of the P+ ring lay 0.6 µm below Metal2 leads that
       can be at the well's voltage
     - No Metal1 or contacts on the P+ ring for 8 µm under such a lead
   * - Layout
     - The P+ ring stood close enough to the last floating ring to limit
       some ring structures
     - P+ ring at least 15 µm beyond the last ring
   * - Layout
     - No structure showed the spread across the die or the effect of the
       Metal5 lead; labels were hard to read
     - Second copies NT20b, DT20b and NA0p6b; NT20L with a wide lead;
       larger labels; a seventh substrate pad
   * - Layout
     - The corner "radius" is one 45° cut, not an arc
     - Stated on :ref:`hv-test-structures`; the corner predictions given
       a direction for each kind of corner
   * - Physics
     - The polysilicon plate was not joined to the oxide under it in the
       simulation, so every polysilicon result was wrong
     - Corrected; a polysilicon plate raises the breakdown voltage
   * - Physics
     - The doping profiles fitted neither the deep N-well's capacitance
       nor its published breakdown voltage
     - Profiles refitted, with a deep P layer; deep N-well group treated
       as a reference
   * - Physics
     - Generated P-well was added on top of rings and of a drawn P-well
     - Removed
   * - Physics
     - Two other explanations of the published 14 V were untested: a P+
       region near the well, and the 6 V area
     - NT1 and NT20V added
   * - Final
     - Punch-through to a contacted ring was measured only at gaps of
       3 µm or less, far below the spacing a 57 V well needs
     - NR1S5, NR1S8 and NR1S12 added, with a contacted ring at 5 µm, 8 µm
       and 12 µm
   * - Final
     - The N-well under NAT had one size, so its edge capacitance could
       not be separated from that of its bottom
     - CVNA2 added, 200 µm across; CVN2 without a fill block, like CVN
   * - Final
     - Six deep N-well structures were predicted to give the same result
       as their neighbours
     - DT5, DT35, DC15, DW3, DW6, DM1_3 and CVD2 removed
   * - Reassessment
     - The ratio that decides the deep-layer question, a plated well over
       a plain one, is predicted only a little above the agreement limit
     - NT20c and NM1_6b added, so that the ratio is formed from means
   * - Reassessment
     - The lead control existed for a plain well only, and no structure
       showed whether a plate rescues a square corner
     - NM1_6L and NR1_2L added, and NM1_6C0; NT35, NA4, NA0p6T35, DT10
       and DAo1T35 removed, each predicted identical to a neighbour
   * - Reassessment
     - No simulation matched procedure P5
     - Ring 1 held at 0 V is simulated for every ring-sense structure
       (:numref:`tab-hvt-p5`)
   * - Final
     - A symmetric tolerance of 15 % did not fit predictions known to run
       high; the capacitance connection and the ring retrace test would
       not have worked as written
     - Ratio to a reference structure made the main comparison; the
       method corrected (:ref:`hv-test-method`)
   * - Final
     - No smoother corner existed as a reference
     - None possible: the rules allow only 45° edges on a well. The
       avalanche light is photographed on three structures instead
   * - Fourth
     - If NAT is what clears the well edge, every ring and ring-sense
       structure was still limited by P-well, so rings and the spacing to
       a neighbouring well were unmeasured where they matter
     - NAR1_2, NAR3_2, NAR1S3 and NAR1S8 added under NAT; DGM1, DW1p5,
       DM1_10, DPM12, DAo1C0, NT10 and NA2 removed to make room
   * - Fourth
     - NW0, the reference under assumption A, and NC0, the square corner,
       had one copy each
     - NW0b and NC0b added
   * - Fourth
     - The Metal1 of a gated plate lay 0.7 µm from the via stack's
       Metal1: 1.14 MV/cm at 80 V
     - Plates start 0.5 µm inside the well edge, 1.2 µm clear: 0.67 MV/cm
   * - Fourth
     - The error of the ionisation model changes sign with doping, so a
       range widened mostly downwards fits only the heavily doped class
     - One-sided junctions tabulated (:numref:`tab-hvt-mc-onesided`);
       agreement range widened by regime
   * - Fourth
     - Ratios against NW0 under B cross the two regimes of the model
     - References chosen by assumption (:numref:`tab-hvt-refs`); a ratio
       across regimes marked as not a test
   * - Fourth
     - The square-corner section is a thin post, probably pessimistic,
       while the 135° vertices are not modelled at all
     - The direction stated for each kind of corner; the corner section at
       several radii
       (:numref:`tab-hvt-mc-radius`)
   * - Fourth
     - The oxide under a polysilicon plate tied to the well may see up to
       3 MV/cm; the capacitance bias of 40 V was too low for the wells
       under NAT; the chuck was a second substrate path
     - Polysilicon plates swept last on each die; a 60 V bias source; the
       chuck returned through the substrate channel (:ref:`hv-test-method`)
   * - Fourth
     - Some readings in the catalogue did not match the simulation; the
       deep N-well reference is a fit; the second simulator checks the
       solver, not the model; NT20V has no copy
     - Each stated where it applies
   * - Fifth
     - The contacted gaps of 12 µm were predicted identical to those of
       8 µm, and the Metal2 plate of 9 µm to those of 6 µm and 12 µm. No
       contacted gap lay between 3 µm and 5 µm, where the punch-through
       voltage rises from 13 V to 55 V, and no metal plate was shorter
       than 3 µm
     - NR1S12, NAR1S12, NM2_9 and NAM2_9 replaced on their sites by
       NR1S4, NAR1S4, NM2_3 and NM1_1p5. The gap of 4 µm is predicted to
       punch through at 29.5 V (:numref:`tab-hvt-p5`)
   * - Fifth
     - One N-well structure above its D prediction selected L, and the
       square corners and the short-distance series can lie there under
       D
     - Only plates and rings that D caps count, and two must agree
       (:numref:`tab-hvt-deep`)
   * - Fifth
     - The structures with two pads were swept to avalanche before their
       other procedures; the hot knee was compared with the first sweep
     - P4 first, and P5 and P3 before P1, on those structures
       (:numref:`tab-hvt-order`); the hot knee compared with the last
       sweep at 25 °C
   * - Fifth
     - The bias limit of P2 was undefined on the first die, as were the
       channels and needles of each procedure, several instrument
       settings and the place of the avalanche photographs
     - Limit from the same die (:numref:`tab-hvt-p2-limit`); channels and
       settings tabulated (:numref:`tab-hvt-channels`,
       :numref:`tab-hvt-instrument`); photographs on copies
   * - Fifth
     - The analysis refused the capital letters that the die prints, and
       needed a substrate current in P5 that two channels do not give
     - Names taken in any letter case; P5 read without the substrate
       current, with the balance reported as not checked
   * - Follow-up
     - Under D with a plain edge weaker than predicted, every capped
       plate and ring exceeds the plain well, and the count of structures
       above their D prediction selected L
     - L needs two thirds of the measured designs above and the pattern
       of L among them; designs that all stop at one voltage are D
       (:numref:`tab-hvt-deep`, :numref:`fig-hvt-deep-pattern`)
   * - Follow-up
     - A structure and its twin under NAT counted as two under B; one
       kind of structure reading high could reach two votes; the reasons
       of some verdicts read as undecided
     - Twins counted as one design; a share between a tenth and two
       thirds decides nothing; each reason gives the count and the place
       of the first-row ratio
   * - Follow-up
     - On the contacted rings P5 and P3 ran to the current limit, so the
       first P1 sweep was the second or third breakdown
     - P5 ends below avalanche, at 90 % of the plain well of the same
       die; the sweep of P3 is the first breakdown sweep
       (:numref:`tab-hvt-order`)
   * - Follow-up
     - The bias limit of CVNV used wells swept after it; the seat check
       named OPEN, which has no junction; the bias tee could discharge
       1.8 mJ into a shorted junction; the first part of P4 asked for
       10 fA where the step may be 12 fA
     - NT20V and NT20Vb swept before CVNV, and each limit reported with
       its source; seat check on NT1; series resistor and film capacitors
       (:numref:`tab-hvt-tee`); 1 fA resolution
   * - Follow-up
     - The time estimate left out the work at 85 °C and the corrections;
       the order figure and its table differed; the source table of the
       predictions named structures that are not on the die
     - Estimate extended (:ref:`hv-test-method`); figure and table agree;
       the source table covers the structures on the die
   * - Verification
     - The capacitance call decided the deep layer alone whenever the
       breakdown rule returned no answer, also against breakdown data
       that opposed it; one plate at 1 selected D
     - The breakdown voltages point to a layer or show nothing, and
       never decide alone. Beside them the capacitance does not decide
       alone either, and one plate at 1 only points to D
       (:numref:`tab-hvt-deep-rule`)
   * - Verification
     - Designs at one voltage were read as the simulated deep layer
       whatever the voltage; the test of one voltage failed at 5 % to 8 %
       of spread between dies, and needed two thirds of the designs to
       exceed, which the table did not
     - The voltage found is stated beside the predicted cap, and another
       voltage gives a pointer to D; the spread runs from the 10th to the
       90th percentile; the test applies at any share
   * - Verification
     - In the bias tee the series resistor lay between the point where
       the meter senses the voltage and the substrate needle, so the
       capacitance of the chuck lowered the reading
     - Resistor in the high current lead only, and the voltage sensed at
       the needle; the chuck joins there (:numref:`fig-hvt-bias-tee`)
   * - Verification
     - The step of P3 was read at the current limit of a sweep that waits
       3 s per step; the ring current that ended P5 was a thousand times
       the level it reads
     - The step is read at the last point below 100 nA, the sweep of P3
       ends at 1 µA with no wait above 100 nA, and P5 ends at 100 nA of
       ring current
   * - Verification
     - The limits of P2 and P5 had to be worked out by hand, and P5 had
       no limit with every copy of NT20 shorted; the seat check had no
       voltage limit, and the grounding of the ring before P3 was not
       stated for an electrometer
     - The script prints every limit from the first sweeps of the die,
       and stand-ins set the limit of P5; a limit of 2 V; zero check of
       the electrometer (:ref:`hv-test-method`)
   * - Verification
     - The current balance left out the record of P3; a P5 sweep that
       entered avalanche was not reported; the example set held sweeps
       without breakdown for structures with no prediction
     - Balance checked on P3; such a P5 sweep listed as inconclusive; the
       example follows the order of work and gives each such structure
       its neighbour's value
   * - Assessment
     - A shorted junction puts a step of 60 V on the capacitance meter's
       high potential input through the bias tee; the safety rules left
       out the substrate needle and the chuck at −60 V
     - The meter's ratings, a clamp or the maker's fixture
       (:numref:`tab-hvt-tee`); both named under safety
   * - Assessment
     - Under L with plates and rings that add nothing, the breakdown
       voltages gave a confident D
     - The breakdown voltages only point to D, and the reason says
       whether the designs stand at the predicted cap; D needs the
       capacitance or the avalanche light to agree
       (:numref:`tab-hvt-deep`)
   * - Assessment
     - The simulated breakdown with ring 1 at 0 V was never measured, and
       a punch-through voltage above the limit of P5 could not be read
     - A last sweep of P5 to the current limit, after the breakdown
       sweeps (:numref:`tab-hvt-order`)
   * - Assessment
     - No measurement gave what the oxide under a plate holds, and no
       table led from each outcome to a design step
     - The oxide sweep P6 on the gated diodes (:numref:`tab-hvt-p6`); the
       outcomes tabulated (:numref:`tab-hvt-outcomes`)
   * - Assessment
     - The figures of P5 and of the order of work left out stops and
       steps; a limit was printed before its wells were swept; the sweeps
       of P3 and P5 were not given as programs; NGP4 has no copy
     - Figures completed; a limit waits for its wells; both programs
       listed (:ref:`hv-test-method`); the limit of NGP4 stated in the
       :doc:`catalogue`
   * - Assessment
     - The page named no items of the order, and did not say whether the
       identification cells of the library are needed
     - :numref:`tab-hvt-order-list`; the precheck requires the cells
       with ``--cob`` only, and the layout holds three of the four
       (:ref:`hvt-id-cells`)
   * - Rule check
     - One plate in the first pass whose ratio agreed with both
       predictions still pointed to L or to D, so the capacitance call
       beside it decided
     - A ratio that agrees with both predictions shows nothing
       (:numref:`tab-hvt-deep-rule`)
   * - Rule check
     - A quotient below 1.075 pointed to D whatever the voltage: so did
       working plates beside rings that add nothing, and plates that
       hold more than the rings
     - No pointer when more than a tenth of the designs stand clearly
       above the predicted cap (:numref:`tab-hvt-deep-rule`)
   * - Rule check
     - The script gave a firm deep-layer answer after the first pass,
       where the method takes the photographs first
     - Such an answer is marked provisional and names the photograph
       still to take; step 3 says what is decided there
       (:numref:`tab-hvt-order`)
   * - Rule check
     - The documented example held no observation of the avalanche light
     - The example carries the light of its process on the five
       photographed copies
   * - Rule check
     - The limits of the rule named one way in which a wrong second
       observation misleads
     - Every remaining way listed (:ref:`hv-test-method`)
   * - Rule check
     - A file that passes without ``--cob`` was called a complete
       bare-die submission by the precheck's definition, which its
       README does not state
     - The text states what the precheck checks; the confirmation with
       wafer.space is an open question and an item of
       :numref:`tab-hvt-order-list`
   * - Last check
     - The reason of a ratio that fits both predictions said that the
       design exceeds its D prediction and agrees with it. The table of
       the rule left out two outcomes and the least number of ring
       designs
     - The reason states what was compared, without the count; every
       outcome has a row (:numref:`tab-hvt-deep-rule`)
   * - Last check
     - The provisional line called a photograph outstanding when it had
       shown no light, when photographs disagreed and when the copy was
       shorted. Photographs that disagreed were set aside beside a firm
       answer
     - Photographs that disagree leave the deep layer undecided; the
       line tells the cases apart and names the next copy
       (:ref:`hv-test-method`)
   * - Last check
     - The limits of the rule gave a bound of 1.3 times the plain well
       that the rule does not have, and left out one kind of set under D
     - The bound removed and the kind added; the list is stated as
       incomplete, with the statement that held in every set
       (:ref:`hv-test-method`)
   * - Extraction
     - ``check_fill.py`` took a dummy shape to be on datatype 4. In the
       precheck's output only dummy active silicon is, so the script saw
       no dummy polysilicon or metal in ``hvtest.oas``
     - The script also counts the shapes of the fill cells, and gives
       the same result on both files (:ref:`hv-test-reproduction`)
   * - Extraction
     - The pages gave the generator's layout for the committed file:
       cells that read 0000 and no shape within 5 µm of a box. They put
       the dummy squares 6.5 µm from every P+ ring but that of NR1S2
     - Each file described as it is, with the distances at NR1S2 and at
       the large wells without a fill block (:ref:`hvt-id-cells`)
   * - Extraction
     - The fill of release 1.8.1 places dummy active silicon round the
       pads, which that of release 1.7.3 does not
     - Stated with its geometry (`Build steps`_); what the foundry makes
       of the squares is an open question
   * - Light check
     - The page equated a D prediction within 5 % of the plain
       reference's with a well that D limits at its bottom; the
       predictions hold no place of breakdown, and a well can lie close
       to the line
     - Stated as a voltage test that stands in for the place, with
       its edge cases (:ref:`hv-test-method`)
   * - Independent check
     - The corner sections differ from a three-dimensional solution of the
       drawn outline by more than the 15 % of "the same" at square corners
     - The estimates and their effect on the ratios stated
       (:numref:`tab-hvt-mc-outline`)

The independent check ran the whole precheck of release 1.8.3 on the
committed file, and every step passed but the advisory one of Magic. Its own
extraction found no open or short between the pads and the structures, and
found each of three faults planted to test it. It reran 18 recorded
simulations, which agree within 0.06 V, and its own two-dimensional program
gave six of them within 0.2 V. It advised submitting the file as it is. Its
estimates, given in its report and held in no file, are in :numref:`tab-hvt-confidence-independent`.

.. list-table:: Confidence stated by the independent check
   :name: tab-hvt-confidence-independent
   :header-rows: 1
   :widths: 80 20

   * - Statement
     - Estimate
   * - The platform accepts the file with the present precheck
     - 97 %
   * - The measurements decide where the surface P-well is
     - 88 %
   * - The measurements decide on the deep layer as well
     - 60 %
   * - A junction termination is shown to hold 57 V
     - 1 in 3

The last figure rests on the process and not on the die: the check expects
the foundry to generate P-well beside N-wells more often than not. The die
then shows that an N-well beside generated P-well does not reach 57 V, which
is a result too.

The final review also put numbers on its confidence three times: for the
die and method as it found them, after the corrections of the rows marked
"Final", and after those marked "Reassessment"
(:numref:`tab-hvt-confidence`). They are one reviewer's estimates, not
measurements. At the last check the reviewer verified the committed file
independently and had nothing further to add to the die.

.. list-table:: Confidence stated by the final review at its three checks
   :name: tab-hvt-confidence
   :header-rows: 1
   :widths: 49 17 17 17

   * - Statement
     - As found
     - After the first corrections
     - After the reassessment's changes
   * - The layout passes the wafer.space precheck
     - 85 %
     - 85 %
     - 87 %
   * - The breakdown measurements work as intended
     - 85 %
     - 87 %
     - 88 %
   * - The method gives patterns and ratios comparable with the simulation
     - 60 %
     - 72 %
     - 75 %
   * - The method gives absolute values comparable with the simulation
     - 35 %
     - 50 %
     - 50 %
   * - The set of structures is sufficient
     - 45 %
     - 60 %
     - 68 %

The final review's last figure is held down by the physics, not the die.
If the P-well is generated everywhere, or the deep P layer lies under the
whole wafer, the result is that a plain junction does not reach the
working voltage, which the die is built to show.

The review named four missing items behind the figure it first gave: a
smoother corner, wider gaps to a contacted well, a 200 µm well under NAT,
and finished predictions for the multi-ring structures. The second and
third are now on the die, the first cannot be drawn, and the fourth is
done.

A fourth review, by an agent with no prior involvement, verified the
connections on the committed file with its own extraction, found no
blocker and advised taping out the layout as it is. It also gave its
confidence three times: as it found the die, after the changes in the
rows marked "Fourth", when it checked the final file again and advised
taping out as it is, and at a third check of the analysis
(:numref:`tab-hvt-confidence-4`). The estimates are that reviewer's
alone.

.. list-table:: Confidence stated by the fourth review at its three checks
   :name: tab-hvt-confidence-4
   :header-rows: 1
   :widths: 52 16 16 16

   * - Statement
     - As found
     - After the changes
     - Third check
   * - The layout passes the wafer.space precheck
     - 95 %
     - 96 %
     - 96 %
   * - The breakdown measurements work as intended
     - 85 %
     - 86 %
     - 86 %
   * - The results are comparable with the simulation as patterns
     - 85 %
     - 87 %
     - 88 %
   * - The results are comparable as ratios, within 15 %
     - 60 %
     - 65 %
     - 65 %
   * - Absolute values fall within the agreement range
     - 40 %
     - 50 %
     - 50 %
   * - The variants suffice, a valid negative result included
     - 70 %
     - 82 %
     - 82 %

At its third check the reviewer ran the self-test of the analysis script
and ten adversarial measurement sets through it. The sets were synthetic:
truth AD; truth AnD; BD on two dies; AL 25 % low; BL 25 % low; BL 25 %
high; and BL at 1.6 times, with structures beyond 150 V.

The other three were AnL with NAT ineffective, BL with the group 1
references shorted, and BL with one die at half value. The decision was
right in nine sets. In the one with the references shorted it was
undecided, appropriately, since the script then had no stand-in for them.

The reviewer also rebuilt predictions.json, p5.json, the figures and the
manifest, byte for byte. Asked whether anything further was worth doing
before tape-out, it answered no. It found the defects of the analysis in
:numref:`tab-hvt-review-defects`, each of which is now fixed in the
script and in the rule of :ref:`hv-test-method` that it applies.

.. list-table:: Defects of the analysis found at the fourth review's
                third check, and their fixes
   :name: tab-hvt-review-defects
   :header-rows: 1
   :widths: 50 50

   * - Defect
     - Fix
   * - A structure that did not break down by 150 V reported its reference
       as not measured
     - The ratio is a lower bound, with a verdict that a bound allows
   * - No check of one die against the others
     - Outlier check by die, outside 0.85 to 1.15, with the decision
       repeated without the die
   * - References shorted on every die left everything undecided and
       uncompared
     - Stand-ins with the same prediction within 2 %, named in the report
       (:numref:`tab-hvt-stand-ins`)
   * - The capacitance call had no outcome for a curve that fits neither
       L nor D, and the synthetic capacitance was an abrupt junction
     - A "neither" outcome with stated bounds; the synthetic sets follow
       the simulated curves
   * - P5 was compared with the nominal substrate only, and the
       tolerance of 0.3 µm counted one well edge
     - P3 and P5 moved to the substrate doping that P2 measures; 0.6 µm,
       two edges of one implant
   * - Values of the model checks were attributed to a reviewer's script
       as a whole
     - Each value names its record, or is stated as an estimate with none
       (:numref:`tab-hvt-mc-source`)

At the second check the reviewer attributed what remains of the two lowest
figures to things only silicon can settle: the doping profiles, the depth
of the deep layer, the vertices and the foundry's handling of NAT with no
transistor. At the third check it held the same view: only measured
silicon, or the foundry's own description of its process, can settle what
holds those two figures down.

The reviewer named what limits each low figure. The absolute values are
held down by the unmeasured doping profiles and the error of the
ionisation coefficients, which cannot be fixed before tape-out. They were
also held down by the one-sided agreement range and the unstated
direction of the corner predictions, which are now fixed. The variants
were held down by the missing ring and spacing structures under NAT and
the single copies of NW0 and NC0, which are now on the die.

The fifth review, by an agent with no prior involvement, made its own
extraction of the layout it was given. It found 179 signal pads on 179
distinct nets and the 8 substrate pads on one net. Every well pad reached
its own well, and every ring or plate pad its ring or plate only. A
second check of 52 structures by flood fill, independent of the first
engine, agreed.

The drawn dimensions of all 157 sites equalled the floor plan, and all 39
copies were identical to their originals. Every pad had one opening of
90 µm at the pad centre of the floor plan, and the labels matched the
names. The highest oxide field the review found was about 0.4 MV/cm at
150 V. It lies where a well lead on Metal5 crosses the grounded Metal1 of
a P+ ring, through about 4 µm of oxide, a thickness estimated from the
documented heights of the metals.

The review advised taping out the layout as it is, with the items of the
method and the analysis in the rows marked "Fifth" corrected before any
measurement. The exchange of four structures in the first of those rows
followed the review, so the extraction above describes the layout before
the exchange. The connection check of the build flow (`Build steps`_)
ran on the layout with the exchange. It checked 157 sites and reported no
problem.

The review gave its confidence once (:numref:`tab-hvt-confidence-5`),
before the corrections. The estimates are that reviewer's alone. The last
two are held down by which process assumption is true, not by the layout.
Under A every N-well breaks down near 18 V, and under D every N-well is
capped near 63 V.

.. list-table:: Confidence stated by the fifth review
   :name: tab-hvt-confidence-5
   :header-rows: 1
   :widths: 70 30

   * - Statement
     - As found
   * - Most structures give a usable breakdown measurement
     - 88 %
   * - The measurements tell the process assumptions apart
     - 75 %: about 85 % for the surface P-well and about 60 % for the
       deep layer
   * - Ratios of measured to simulated values calibrate the simulation
       within one regime
     - 45 %
   * - The variants suffice for a design decision between 60 V and 100 V
     - 40 %

The follow-up review made its own extraction of the layout with the
exchange, before the identification cells. It found 187 pad openings at the pad centres of the floor
plan, 179 signal pads on 179 distinct nets, and the 8 substrate pads on
one net. The four exchanged structures have the drawn dimensions of the
floor plan, and their well pads, ring pads and plates are connected as
intended. A comparison with the layout before the exchange showed
differences only in the four sites, their labels and the dummy fill near
them. The review found nothing that blocks tape-out.

Its estimates describe the method and the analysis as it found them,
before the changes in the rows marked "Follow-up"
(:numref:`tab-hvt-confidence-6`). They are that reviewer's alone, and no
estimate exists for the state after those changes.

.. list-table:: Confidence stated by the follow-up review
   :name: tab-hvt-confidence-6
   :header-rows: 1
   :widths: 70 30

   * - Statement
     - As found
   * - Most structures give a usable breakdown measurement
     - 85 %
   * - The method and the analysis as written lead to a correct process
       decision
     - 70 %: about 85 % for the surface P-well and 65 % to 70 % for the
       deep layer

The verification ran the analysis on about 640 synthetic measurement
sets, each with no capacitance call, with one that agreed with the true
process and with one that contradicted it. The decision on the surface
P-well was never wrong. The deep-layer decision gave a confident wrong
answer only where the capacitance call contradicted the breakdown data,
or where a single plate decided. The first two rows marked "Verification"
correct those rules.

The table of the order of work, its figure and the prose agreed, and the
self-tests and the documented example ran. The verification found nothing
that blocks measurement. Its estimates describe the method and the
analysis as it found them, before the changes in the rows marked
"Verification" (:numref:`tab-hvt-confidence-7`). They are that reviewer's
alone, and no estimate exists for the state after those changes.

.. list-table:: Confidence stated by the verification of the analysis
   :name: tab-hvt-confidence-7
   :header-rows: 1
   :widths: 60 40

   * - Statement
     - As found
   * - Most structures give a usable breakdown value
     - 88 %
   * - The decision is correct, or honestly undecided
     - 93 % for the surface P-well and 85 % for the deep layer
   * - The decision is correct and not undecided
     - 75 % for the surface P-well and 50 % for the deep layer

The final assessment judged four criteria: a layout that can be
submitted, a method comparable with the simulation, tests that work, and
variants that suffice. It judged each met, with minor issues, which are
the rows marked "Assessment". It recommended no change to the layout.

Its own checks agreed with the record. The SHA-256 checksum of the file
it examined equalled that of the precheck record of that file. That
layout, without the identification cells, has
187 pad openings at the pad centres of the floor plan, 179 signal pads on
179 distinct nets, and the 8 substrate pads on one net. The drawn
dimensions and the connections of twelve structures equal the floor plan.
The assessment reproduced the circuit of the bias tee and its arithmetic,
and the constants of the pages equal those of the code.

It ran the analysis on 660 synthetic measurement sets. The decision on
the surface P-well was never wrong. With no capacitance call, or one that
agreed, the deep-layer decision gave no wrong answer under faults of the
usual kinds. It gave 17 confident wrong answers of one kind, which the
second row marked "Assessment" addresses. Breakdown voltages alone only
point to an answer, and the capacitance or the avalanche light has to
agree before it stands.

The assessment also read all 20 pages of the test die as rendered, at
widths of 1280 px and 400 px, in light and in dark mode. No page scrolled
sideways, and 18 problems of figures and tables were corrected.

Its estimates describe the die, the method and the analysis as it found
them, before the changes in the rows marked "Assessment"
(:numref:`tab-hvt-confidence-8`). They are that reviewer's alone, and no
estimate exists for the state after those changes. The last figure is
limited by the process, not by the set of variants
(:numref:`tab-hvt-outcomes`).

.. list-table:: Confidence stated by the final assessment
   :name: tab-hvt-confidence-8
   :header-rows: 1
   :widths: 60 40

   * - Statement
     - As found
   * - The platform accepts the file
     - About 90 %
   * - Most structures give a usable breakdown value
     - 88 %
   * - The decision is correct, or honestly undecided
     - 96 % for the surface P-well and 88 % for the deep layer
   * - The decision is correct and not undecided
     - 78 % for the surface P-well and 55 % for the deep layer
   * - The die gives a usable result of some kind, a firm negative
       included
     - About 85 %
   * - The die gives a termination or a spacing rule that holds 57 V or
       more with margin
     - 35 % to 40 %

The check of the rule of two kinds of evidence read the code of the
deep-layer decision path by path. No path gives a firm answer on one kind
of evidence under An or B, and none ignores an observation that
contradicts. It ran the analysis on 692 synthetic measurement sets, each
with eight combinations of a capacitance call and a light observation,
true or wrong.

The decision on the surface P-well was never wrong. The deep-layer
decision was never wrong without a wrong second observation, and a true
photograph removed every wrong answer where one existed. The rule is not
too timid. Of the sets with the capacitance measured on every die, 192
hold the nominal predictions with a spread of 3 % or 8 % between dies,
and 42 hold every prediction scaled by 0.7 to 1.3. All 234 were decided
correctly.

The check found nothing that blocks measurement. The six rows marked
"Rule check" correct its minor findings. Its estimates describe the rule
as it found it, before those changes: about 88 % that the deep-layer
decision is correct or honestly undecided, and about 55 % that it is
correct and not undecided. They are that reviewer's alone, and no
estimate exists for the state after those changes.

The last check, on 29 November 2026, repeated the 692 sets of the rule
check with its own run, and its results equalled the author's exactly. It
ran 1432 further sets aimed at the two rows of
:numref:`tab-hvt-deep-rule` that the rule check had changed. In neither
campaign was a deep-layer answer wrong without a wrong second
observation.

On the 1432 sets the decision on the surface P-well was never wrong: it
was right on 1388 and undecided on 44. The 234 sets with the capacitance
on every die, at a spread of 3 % or 8 %, were again all decided
correctly. The findings concerned the wording of a reason and of the
rule's table, the provisional line and the list of limits, and they are
the rows marked "Last check". The check found nothing that blocks
measurement.

The extraction of 30 November 2026 ran its own scripts on the committed
file, whose checksum is in :numref:`tab-hvt-precheck`. It found 179
signal pads on 179 distinct nets, and the 8 substrate pads on one net
that holds the P+ ring of every structure. Column 1 has two independent
Metal1 paths to the substrate pads. All 187 pads have their opening at
the pad centre of the floor plan.

No shape of an identification cell is on any net, and the nearest drawn
shape is the strap, 5.0 µm away. The three cells are present once each,
at the boxes of the project template, and the QR code decodes to
G803HVT1 (:ref:`hvt-id-cells`).

A comparison with the file before the identification cells showed
differences on the drawn layers in four places only. They are the boxes
of the identification cells, the substrate bus round the shuttle cell and
the NDMY of NR1S2. The fourth is the substrate pad at x of 620 µm with
its label, which the earlier file has at x of 160 µm. The other
drawn layers of NR1S2 are identical. The dummy fill differs as the two
releases of the process files make it (`Build steps`_). The extraction
found nothing that blocks submission, and its findings are the rows
marked "Extraction".

The light check reran 2476 earlier synthetic sets and found every answer
unchanged. Light across the bottom counts for D on 113 structures under
B and 39 under An. Of 1200 further sets with light records as the
physics would show them, none gave a wrong deep-layer answer with fewer
than two wrong observations, and the surface P-well was right in all.
It found nothing that blocks measurement.

The reviews left three things open. No simulation represents a vertex in
three dimensions. The effect of the Metal5 lead is bounded by four
structures, for a plain well, a plate, a ring and a well under NAT, and
not simulated. No silicon has been measured, so every
prediction rests on public numbers alone.

Open questions
--------------

* Does a release of the precheck after the one that
  :numref:`tab-hvt-precheck` names add a check that the file does not pass? The
  platform runs the latest image, so the check at upload answers it.
* Does the Metal4 fill under a pad change what the pad holds at 150 V? The
  fill floats, 0.9 µm below the pad.
* Does the foundry's mask generation treat dummy active silicon without
  an implant in a way that matters beside a pad at 150 V? The fill of
  release 1.8.1 places such squares up to the edge of a pad
  (`Build steps`_).
* Would a check for the identification cells of a bare-die project
  require the marker as well? Issue 51 of the precheck proposes to fail
  a layout without an identification cell [HV-WS-ID-ISSUE]_. The layout
  holds the QR code and the two text cells, and cannot hold the marker
  at the template's position (:ref:`hvt-id-cells`). To be confirmed
  there, or in the project-template channel of wafer.space, before
  purchase.

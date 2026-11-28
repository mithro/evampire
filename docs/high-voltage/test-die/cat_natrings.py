"""Catalogue texts: floating rings under NAT.

catalogue.py joins these modules; its docstring describes the fields.

SPDX-License-Identifier: Apache-2.0
"""

E = {}

# ---- rings under NAT -------------------------------------------------------
# NAT keeps 0.6 um from the well and from each side of every ring, so the
# layer is cut into strips. Under A those strips hold P-well and the
# structures are limited by it; under An and B they are bare substrate.
E["NAR1_2"] = dict(
    p="One floating ring under NAT: what a ring gains where no P-well "
      "lies between it and the well.",
    w="The ring is 2 µm wide at a gap of 2 µm. NAT is cut into strips "
      "that keep 0.6 µm from the well and from each side of the ring, as "
      "rules NAT.3 and NAT.10 require. If NAT clears the P-well and the strips stay "
      "empty, the ring sits in bare substrate and acts as in {NR1_2} "
      "under assumption B.",
    c=[("NR1_2", "NAT round the ring in place of none"),
       ("NA0p6", "one floating ring in place of none"),
       ("NAR1_3", "a gap of 2 µm in place of 3 µm"),
       ("NAR2_2", "one ring in place of two"),
       ("NAR1_2b", "nothing: a second copy far to the north")],
    m="",
    r="Above {NA0p6} by the predicted ratio: a ring works under NAT, "
      "and the die's route to the working voltage can use rings. Equal to "
      "{NA0p6} and {NT20} at a low value: P-well fills the strips.",
    l="Three uncovered strips lie beside the ring and the well, each "
      "0.6 µm wide. A narrow strip may hold P-well even where NAT clears "
      "the wide parts, and the structure cannot tell which strip failed.")
E["NAR3_2"] = dict(
    p="Three floating rings under NAT, at gaps of 2 µm, 2.5 µm and 3 µm: "
      "the multi-ring termination where no P-well lies between the rings.",
    w="The rings repeat those of {NR3_2}, with the P+ ring 30 µm out. NAT "
      "covers the gaps and the zone beyond the last ring, in strips that "
      "keep 0.6 µm from every ring. With the strips empty, each ring "
      "picks up from the one inside it in bare substrate.",
    c=[("NR3_2", "NAT round the rings in place of none"),
       ("NAR2_2", "three rings in place of two"),
       ("NAR5_2", "three rings in place of five"),
       ("NAR3M1", "no plate in place of a Metal1 plate over the first "
                  "gap"),
       ("NAR3_2b", "nothing: a second copy far to the north")],
    m="",
    r="Above {NAR2_2}: ring 3 takes a share under NAT as it does in "
      "bare substrate.",
    l="Seven uncovered strips lie beside the rings and the well. The "
      "multi-ring simulations take hours each, so this prediction may "
      "come late or not converge.")

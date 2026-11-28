"""The written part of the structure catalogue: one entry per structure.

gen_catalogue.py joins these texts with the drawn parameters
(silicon/hvtest/structures.json), the positions (manifest.json) and the
predictions (predictions.json). It stops if a structure on the die has no
entry here, or an entry names a structure that is not on the die.

Fields of an entry: p purpose, w how it works, c compared with (structure,
what differs), m measurement (added to the generated list of procedures
and pads), r how to read the result (optional), l limits. In the texts,
{NAME} links to a structure's entry and {P1} to {P5} to a procedure.
Simulated voltages do not belong here: they are in the generated tables.
The entries are split over the cat_*.py modules by group, each module
under 400 lines; cat_groups.py holds the introduction of each group.

SPDX-License-Identifier: Apache-2.0
"""

import cat_deep
import cat_deep2
import cat_nat
import cat_nat2
import cat_natrings
import cat_plain
import cat_plain2
import cat_plates
import cat_plates2
import cat_rings
import cat_rings2
from cat_groups import GROUPS  # noqa: F401

E = {}
for _module in (cat_plain, cat_plain2, cat_nat, cat_nat2, cat_plates,
                cat_plates2, cat_natrings, cat_rings, cat_rings2, cat_deep,
                cat_deep2):
    _twice = sorted(set(E) & set(_module.E))
    if _twice:
        raise SystemExit(f"catalogue texts: {_twice} defined twice")
    E.update(_module.E)

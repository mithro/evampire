"""Self-test of the process decision on synthetic sets built to mislead it.

    uv run --with pytest pytest docs/high-voltage/test-die/test_decide.py

The sets are SYNTHETIC (synth.py). Each puts single structures, or whole
kinds of structure, away from the prediction of the true process, and
checks that the deep-layer answer of deeplayer.py rests only on structures
that the D assumption caps, on more than one of them, and that an
undecided result states what was observed.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import deeplayer  # noqa: E402
import pred_data as pd  # noqa: E402
import synth  # noqa: E402


def run(tmp_path, hyp, **kw):
    synth.make(tmp_path / "m", hyp, **kw)
    return analyse.Result(tmp_path / "m")


def test_voters_are_capped_structures_only():
    """Plates and rings vote; corners and the short-distance series do
    not; a structure and its copies are one voter."""
    for pw, plate in (("B", "NM1_6"), ("An", "NAM1_6")):
        v = deeplayer.voters(pw)
        assert plate in v and len(v) >= 10, sorted(v)
        for name, (members, _, rd, rl) in v.items():
            p = pd.STRUCTS[name]
            assert p["corner"] > 0 and (p["plates"] or p["rings"]), name
            assert abs(rd - 1) <= deeplayer.CAPPED and rl >= 1.15, name
            assert name not in "bcd" and members[0] == name
        for name in ("NC0", "NC0b", "NA0p6C0", "NM1_6C0", "NT1", "NT2",
                     "NW1p5", "NW2", "NT20", "NM1_6b", "NH35"):
            assert name not in v, name
    assert deeplayer.voters("B")["NM1_6"][0] == ("NM1_6", "NM1_6b", "NM1_6c")
    assert "NR1_2" in deeplayer.voters("B")
    assert "NM1_6" not in deeplayer.voters("An")     # limited by P-well


@pytest.mark.parametrize("edits", [
    {("NC0", None): 1.2, ("NC0b", None): 1.2, ("NC0c", None): 1.2},
    {("NT1", None): 1.25},
    {("NW1p5", None): 1.2},
    {("NA0p6C0", None): 1.2, ("NM1_6C0", None): 1.3, ("NT2", None): 1.3,
     ("NW2", None): 1.3},
], ids=["square corners", "NT1", "NW1p5", "several uncapped"])
def test_uncapped_structures_do_not_select_l(tmp_path, edits):
    """True process BD: structures whose D prediction lies below the cap
    measure above it, which the corner sections make likely."""
    r = run(tmp_path, "BD", edits=edits)
    assert (r.pwell, r.deep) == ("B", "D"), (r.pwell_why, r.deep_why)


def test_one_capped_structure_does_not_select_l(tmp_path):
    """One plate and its copy 30 % high under BD count once: D stands, and
    the report names the structure."""
    r = run(tmp_path, "BD", edits={("NM2_12", None): 1.3,
                                   ("NM2_12b", None): 1.3})
    assert r.deep == "D" and "NM2_12" in r.deep_why and "alone" in r.deep_why
    # without the plate of the first row, one structure is only a pointer
    lost = {(n, None): "short" for n in deeplayer.DEEP["B"][0]}
    r = run(tmp_path / "p", "BD", edits={("NM2_12", None): 1.3, **lost})
    assert r.deep is None and "needs 2 independent" in r.deep_why
    # two independent structures against a plate ratio of 1: undecided
    r = run(tmp_path / "q", "BD", edits={("NM2_12", None): 1.3,
                                         ("NR1_2", None): 1.3})
    assert r.deep is None and "plate ratio is 1" in r.deep_why


def test_flat_nat_does_not_select_l(tmp_path):
    """Like A, with NAT at a flat 30 V and every other N-well at 14 V: the
    square corner under NAT lies above its low D prediction, and must not
    make the answer An and L."""
    edits = {(n, None): ("volts", 30.0 if p["nat_gap"] is not None else 14.0)
             for n, p in pd.STRUCTS.items() if p["kind"] == "nw"}
    r = run(tmp_path, "AL", edits=edits)
    assert (r.pwell, r.deep) != ("An", "L"), (r.pwell_why, r.deep_why)
    assert r.pwell == "An" and r.deep == "D", (r.pwell_why, r.deep_why)


def test_correct_answers_still_hold(tmp_path):
    """BL at three quarters with the spread of the dies is B and L; so is
    BL with every plate shorted, through the rings."""
    r = run(tmp_path, "BL", factor=0.75)
    assert (r.pwell, r.deep) == ("B", "L"), (r.pwell_why, r.deep_why)
    assert "independent" in r.deep_why
    plates = {(n, None): "short" for n, p in pd.STRUCTS.items() if p["plates"]}
    r = run(tmp_path / "s", "BL", edits=plates)
    assert (r.pwell, r.deep) == ("B", "L"), (r.pwell_why, r.deep_why)


def test_pointer_and_capacitance(tmp_path):
    """The first pass has one capped structure: its ratio points to L and
    the capacitance confirms it; a capacitance that says D leaves the
    answer undecided."""
    assert deeplayer.deep(None, None, [])[0] is None

    class One:
        notes = []
        s = {}

        def ratio(self, names, refs, pw=None):
            return (1.3, 5, False) if names[0] == "NM1_6" else (None, 0, False)

    got = deeplayer.deep(One(), "B", [], ("L", "s below the threshold"))
    assert got[0] == "L" and "only NM1_6" in got[1]
    got = deeplayer.deep(One(), "B", [], ("D", "s above the threshold"))
    assert got[0] is None and "while the capacitance selects D" in got[1]
    got = deeplayer.deep(One(), "B", [])
    assert got[0] is None


def test_undecided_reason_states_what_was_seen(tmp_path):
    """Every N-well at 35 V and NW0 at 18 V: less than the factor of two
    of B. The reason names that, and no row it did not match."""
    edits = {(n, None): ("volts", 35.0) for n, p in pd.STRUCTS.items()
             if p["kind"] == "nw"}
    edits.update({(n, None): ("volts", 18.0) for n in ("NW0", "NW0b", "NW0c")})
    r = run(tmp_path, "BL", edits=edits)
    assert r.pwell is None and r.deep is None
    assert "fourth row" not in r.pwell_why and "stops the generation" \
        not in r.pwell_why
    assert "at least 2 times NW0" in r.pwell_why
    # the fourth row itself: plain wells low, a distant drawn P-well high
    edits = {(n, None): ("volts", 14.0) for n, p in pd.STRUCTS.items()
             if p["kind"] == "nw"}
    edits.update({(n, None): ("volts", 60.0) for n in ("NW6", "NW6b")})
    r = run(tmp_path / "f", "AL", edits=edits)
    assert r.pwell is None and "fourth row" in r.pwell_why

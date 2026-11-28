"""Self-test of the process decision on synthetic sets built to mislead it.

    uv run --with pytest pytest docs/high-voltage/test-die/test_decide.py

The sets are SYNTHETIC (synth.py). Each puts single structures, or whole
kinds of structure, away from the prediction of the true process, and
checks that the deep-layer answer of deeplayer.py rests only on designs
that the D assumption caps, on the share of them that exceed, and on the
pattern of L among them, and that an undecided result states what was
observed.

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
    not; a structure, its copies and, under B, its twin under NAT are one
    design."""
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
    assert set(deeplayer.voters("B")["NM1_6"][0]) == {
        "NM1_6", "NM1_6b", "NM1_6c", "NAM1_6", "NAM1_6b"}
    assert "NAM1_6" not in deeplayer.voters("B")     # one design with NM1_6
    assert deeplayer.voters("An")["NAM1_6"][0] == ("NAM1_6", "NAM1_6b")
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


def high(names, x):
    """Edits that put every member of the named designs at x times."""
    v = deeplayer.voters("B")
    return {(m, None): x for n in names for m in v[n][0]}


def test_few_capped_designs_do_not_select_l(tmp_path):
    """Under BD, up to a tenth of the capped designs high are outliers
    and D stands; more than a tenth and fewer than two thirds decide
    nothing."""
    r = run(tmp_path, "BD", edits=high(["NM2_12"], 1.3))
    assert r.deep == "D" and "outliers: NM2_12" in r.deep_why
    assert "1 of 33 measured capped designs exceed" in r.deep_why
    r = run(tmp_path / "q", "BD", edits=high(["NM2_12", "NR1_2"], 1.25))
    assert r.deep == "D" and "2 of 33" in r.deep_why
    assert "NM2_12" in r.deep_why and "NR1_2" in r.deep_why
    # every Metal1 plate 20 % high: a kind of structure, not the layer
    m1 = [n for n, p in pd.STRUCTS.items() if "m1" in p["plates"]]
    r = run(tmp_path / "m", "BD", edits={(n, None): 1.2 for n in m1})
    assert r.deep is None and "more than a tenth" in r.deep_why
    # the first row lost: D rests on the others only with the capacitance
    lost = {(n, None): "short" for n in deeplayer.DEEP["B"][0]}
    r = run(tmp_path / "p", "BD", edits={**high(["NM2_12"], 1.3), **lost})
    assert r.deep is None and "no die has both NM1_6" in r.deep_why


def test_first_row_outlier_with_capacitance(tmp_path):
    """Under BD the plate of the first row alone 25 % high: undecided on
    the breakdown ratios, D once the capacitance says D."""
    edits = high(["NM1_6"], 1.25)
    r = run(tmp_path, "BD", edits=edits)
    assert r.deep is None and "does not agree with D" in r.deep_why
    r = run(tmp_path / "c", "BD", edits=edits, extra=True, dies=2)
    assert r.deep == "D", r.deep_why
    assert "outliers: NM1_6" in r.deep_why and "1 of 33" in r.deep_why


def weak_edge(hyp, pw, x):
    """Every N-well that is not a capped design and is predicted above
    40 V reads x times its prediction."""
    capped = {m for v in deeplayer.voters(pw).values() for m in v[0]}
    return {(n, None): x for n, p in pd.STRUCTS.items()
            if p["kind"] == "nw" and n not in capped
            and (synth.nominal(n, hyp) or 0) > 40}


@pytest.mark.parametrize("hyp,x", [("BD", 0.85), ("BD", 0.8), ("BD", 0.75),
                                   ("AnD", 0.8)])
def test_weak_plain_edge_under_d(tmp_path, hyp, x):
    """True D with a plain edge weaker than predicted: every capped design
    exceeds the plain well, but all stop at one voltage, which is D."""
    r = run(tmp_path, hyp, edits=weak_edge(hyp, hyp[:-1], x))
    assert (r.pwell, r.deep) == (hyp[:-1], "D"), (r.pwell_why, r.deep_why)
    assert "all stop at one voltage" in r.deep_why
    assert "weaker than its prediction" in r.deep_why


def test_weak_plain_edge_with_capacitance(tmp_path):
    r = run(tmp_path, "BD", edits=weak_edge("BD", "B", 0.8), extra=True,
            dies=2)
    assert r.deep == "D" and "the capacitance agrees" in r.deep_why
    # the same weak edge under L: the pattern of L holds, so L stands
    r = run(tmp_path / "l", "BL", edits=weak_edge("BL", "B", 0.85))
    assert (r.pwell, r.deep) == ("B", "L"), (r.pwell_why, r.deep_why)
    assert "as L predicts" in r.deep_why


@pytest.mark.parametrize("hyp", ["BL", "AnL"])
def test_half_way_is_undecided(tmp_path, hyp):
    """Every value half-way between L and D: neither share is met, and
    the reason says where the first-row ratio lies."""
    other = hyp[:-1] + "D"
    edits = {}
    for n, p in pd.STRUCTS.items():
        a, b = synth.nominal(n, hyp), synth.nominal(n, other)
        if a and b and p["kind"] != "open":
            edits[(n, None)] = ("volts", (a + b) / 2)
    r = run(tmp_path, hyp, edits=edits)
    assert r.pwell == hyp[:-1] and r.deep is None, r.deep_why
    assert "lies between the two predictions" in r.deep_why


def test_one_kind_alone_is_a_pointer(tmp_path):
    """BL with every ring dead: the plates exceed, but plates alone cannot
    show the pattern of L, so the capacitance has to confirm."""
    rings = {(n, None): "short" for n, p in pd.STRUCTS.items() if p["rings"]}
    r = run(tmp_path, "BL", edits=rings)
    assert r.deep is None and "too few designs of different kinds" \
        in r.deep_why
    r = run(tmp_path / "c", "BL", edits=rings, extra=True, dies=2)
    assert r.deep == "L" and "the capacitance confirms it" in r.deep_why


@pytest.mark.parametrize("seed", [1, 2, 4])
def test_noisy_dies_under_d(tmp_path, seed):
    """BD with a spread of 12 % between dies decides D."""
    r = run(tmp_path, "BD", spread=0.12, seed=seed)
    assert (r.pwell, r.deep) == ("B", "D"), (r.pwell_why, r.deep_why)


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
    assert "33 of 33" in r.deep_why and "as L predicts" in r.deep_why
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

        def value(self, names, sub=False):
            return 80.0

    got = deeplayer.deep(One(), "B", [], ("L", "s below the threshold"))
    assert got[0] == "L" and "only NM1_6" in got[1]
    assert "point to L" in got[1] and "the capacitance confirms it" in got[1]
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

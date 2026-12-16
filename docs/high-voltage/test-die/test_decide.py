"""Self-test of the process decision on synthetic sets built to mislead it.

    uv run --with pytest pytest docs/high-voltage/test-die/test_decide.py

The sets are SYNTHETIC (synth.py). Each puts single structures, or whole
kinds of structure, away from the prediction of the true process, and
checks that the deep-layer answer of deeplayer.py rests only on designs
that the D assumption caps, on the share of them that exceed, and on the
pattern of L among them, that an undecided result states what was
observed, that the breakdown voltages alone only point to an answer, and
that the capacitance call never overrules breakdown data that point the
other way.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import decide  # noqa: E402
import deeplayer  # noqa: E402
import pred_data as pd  # noqa: E402
import synth  # noqa: E402


def run(tmp_path, hyp, **kw):
    synth.make(tmp_path / "m", hyp, **kw)
    return analyse.Result(tmp_path / "m")


def points(r, to):
    """The breakdown voltages point to `to`, and nothing confirms it."""
    return r.deep is None and f"point to {to}" in r.deep_why \
        and r.deep_why.endswith("confirms it")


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
    assert r.pwell == "B" and points(r, "D"), (r.pwell_why, r.deep_why)


def high(names, x):
    """Edits that put every member of the named designs at x times."""
    v = deeplayer.voters("B")
    return {(m, None): x for n in names for m in v[n][0]}


def test_few_capped_designs_do_not_select_l(tmp_path):
    """Under BD, up to a tenth of the capped designs high are outliers
    and the pointer to D stands; more than a tenth and fewer than two
    thirds point nowhere."""
    r = run(tmp_path, "BD", edits=high(["NM2_12"], 1.3))
    assert points(r, "D") and "outliers: NM2_12" in r.deep_why
    assert "1 of 33 measured capped designs exceed" in r.deep_why
    r = run(tmp_path / "q", "BD", edits=high(["NM2_12", "NR1_2"], 1.25))
    assert points(r, "D") and "2 of 33" in r.deep_why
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
    exceeds the plain well, but all stop at one voltage, which points to
    D."""
    r = run(tmp_path, hyp, edits=weak_edge(hyp, hyp[:-1], x))
    assert r.pwell == hyp[:-1] and points(r, "D"), (r.pwell_why, r.deep_why)
    assert "all stop at one voltage" in r.deep_why
    assert "weaker than its prediction" in r.deep_why


def test_weak_plain_edge_with_capacitance(tmp_path):
    r = run(tmp_path, "BD", edits=weak_edge("BD", "B", 0.8), extra=True,
            dies=2)
    assert r.deep == "D" and "the capacitance confirms it" in r.deep_why
    # the same weak edge under L: the pattern of L holds, and points to L
    r = run(tmp_path / "l", "BL", edits=weak_edge("BL", "B", 0.85))
    assert r.pwell == "B" and points(r, "L"), (r.pwell_why, r.deep_why)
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
    """BD with a spread of 12 % between dies points to D."""
    r = run(tmp_path, "BD", spread=0.12, seed=seed)
    assert r.pwell == "B" and points(r, "D"), (r.pwell_why, r.deep_why)


def test_flat_nat_does_not_select_l(tmp_path):
    """Like A, with NAT at a flat 30 V and every other N-well at 14 V: the
    square corner under NAT lies above its low D prediction, and must not
    make the answer An and L."""
    edits = {(n, None): ("volts", 30.0 if p["nat_gap"] is not None else 14.0)
             for n, p in pd.STRUCTS.items() if p["kind"] == "nw"}
    r = run(tmp_path, "AL", edits=edits)
    assert (r.pwell, r.deep) != ("An", "L"), (r.pwell_why, r.deep_why)
    # 30 V is not the predicted cap of 61 V: a pointer to D, not D
    assert r.pwell == "An" and r.deep is None, (r.pwell_why, r.deep_why)
    assert "point to D" in r.deep_why and "not at the predicted cap" \
        in r.deep_why, r.deep_why


def test_correct_answers_still_hold(tmp_path):
    """BL at three quarters with the spread of the dies is B and points
    to L; so does BL with every plate shorted, through the rings."""
    r = run(tmp_path, "BL", factor=0.75)
    assert r.pwell == "B" and points(r, "L"), (r.pwell_why, r.deep_why)
    assert "33 of 33" in r.deep_why and "as L predicts" in r.deep_why
    plates = {(n, None): "short" for n, p in pd.STRUCTS.items() if p["plates"]}
    r = run(tmp_path / "s", "BL", edits=plates)
    assert r.pwell == "B" and points(r, "L"), (r.pwell_why, r.deep_why)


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
    assert got[0] is None and "point to L" in got[1]
    assert "neither the capacitance (no capacitance result) nor the " \
        "avalanche light (no photograph recorded) confirms it" in got[1]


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


# The sets below are those of the review of 29 November 2026
# (submission.rst): each puts the breakdown data and the capacitance call
# at odds, or leaves one design to decide.
CALLS = {None: (None, "no capacitance result"), "L": ("L", "call L"),
         "D": ("D", "call D")}


def build(hyp, capv=None, weak=None, plates=None, rings=None, dead=None,
          first=False):
    """Edits for process hyp: every N-well capped at capv volts, the plain
    edges times weak, the plate or ring structures times a factor, the
    structures of one kind ("plates", "rings") shorted, or the first pass
    alone. A structure without a prediction is left out."""
    edits = {}
    for n, p in pd.STRUCTS.items():
        v = synth.nominal(n, hyp)
        if p["kind"] == "open":
            continue
        if v is None or (first and n not in decide.FIRST_P1):
            edits[(n, None)] = "drop"
            continue
        if capv and p["kind"] == "nw":
            v = min(v, capv)
        plate, ring = bool(p["plates"]) and not p["rings"], bool(p["rings"])
        if weak and p["kind"] == "nw" and not plate and not ring and v > 40:
            v *= weak
        if plates and plate and v > 40:
            v *= plates
        if rings and ring and v > 40:
            v *= rings
        edits[(n, None)] = "short" if dead and {"plates": bool(p["plates"]),
                                                "rings": ring}[dead] \
            else ("volts", v)
    return edits


def calls(tmp_path, hyp, spread=0.03, seed=1, **kw):
    """{capacitance call: (answer, reason)} of the deep layer on a set."""
    synth.make(tmp_path / "m", hyp, spread=spread, seed=seed,
               edits=build(hyp, **kw))
    r = analyse.Result(tmp_path / "m")
    assert r.pwell == hyp[:-1], r.pwell_why
    return {c: deeplayer.deep(r.data, r.pwell, [], CALLS[c]) for c in CALLS}


def test_deeper_blanket_layer_is_not_l(tmp_path):
    """Cases A, B and W3. A blanket layer deeper than simulated caps
    every design at 75 V or 85 V. The capacitance reading L does not make
    that L, and the breakdown alone gives a pointer to D with the voltage
    found beside the predicted cap."""
    got = calls(tmp_path / "a", "BL", capv=75)
    assert got["L"][0] is None and "point to D" in got["L"][1], got["L"]
    assert "while the capacitance selects L" in got["L"][1]
    assert got[None][0] is None and got["D"][0] == "D"
    got = calls(tmp_path / "b", "BL", capv=85, spread=0.08, seed=5)
    assert got["L"][0] is None and "point to D" in got["L"][1], got["L"]
    assert got[None][0] is None and got["D"][0] == "D"
    got = calls(tmp_path / "w", "BL", capv=85)
    assert "a common limit at 84." in got[None][1], got[None]
    assert "not at the predicted cap of 61.1 V" in got[None][1], got[None]
    assert got[None][0] is None and got["L"][0] is None
    assert got["D"][0] == "D" and "the capacitance confirms it" in got["D"][1]
    # a cap at the predicted voltage above a weak plain edge points to D,
    # and is D once the capacitance agrees
    got = calls(tmp_path / "p", "BD", weak=0.8)
    assert got[None][0] is None and "point to D" in got[None][1], got[None]
    assert "at the 61.1 V predicted" in got[None][1]
    assert got["D"][0] == "D" and got["L"][0] is None


def test_capacitance_does_not_overrule_d_data(tmp_path):
    """Cases C and F. Under BD no design exceeds, with the plain edge
    10 % weak or with every plate structure shorted: a capacitance call
    of L leaves the answer undecided."""
    for tag, kw in (("c", {"weak": 0.9}), ("f", {"dead": "plates"})):
        got = calls(tmp_path / tag, "BD", **kw)
        assert got["L"][0] is None and "point to D" in got["L"][1], got["L"]
        assert got["D"][0] == "D", got["D"]
        assert "0 of" in got["L"][1]
    assert "no die has both NM1_6" in got["L"][1]


@pytest.mark.parametrize("hyp", ["BL", "AnL"])
def test_capacitance_does_not_overrule_l_data(tmp_path, hyp):
    """Cases D and G. Under L with ineffective plates the rings still
    stand 1.3 to 1.6 times the plain well, and with rings 10 % weak every
    design still exceeds: a capacitance call of D does not make that D,
    and one of L confirms L."""
    for tag, kw in (("d", {"plates": 0.8}), ("d9", {"plates": 0.9}),
                    ("g", {"rings": 0.9})):
        got = calls(tmp_path / tag, hyp, **kw)
        assert got["D"][0] is None, (tag, got["D"])
        assert got["L"][0] == "L", (tag, got["L"])
        assert "point to L" in got["D"][1], (tag, got["D"])
    assert "ring designs stand above the plain well" in got["D"][1]


def test_one_plate_alone_does_not_select_d(tmp_path):
    """W2. Under BL with an ineffective Metal1 plate, the first pass has
    one capped design at 1: a pointer to D, which a capacitance call of L
    contradicts. The whole die with every ring dead has no ring design,
    and gives a pointer as well."""
    got = calls(tmp_path / "e", "BL", plates=0.8, first=True)
    assert got[None][0] is None and "point to D" in got[None][1]
    assert "only 1 capped design was measured, and D needs 6" in got[None][1]
    assert got["L"][0] is None and "while the capacitance selects L" \
        in got["L"][1]
    got = calls(tmp_path / "r", "BL", plates=0.8, dead="rings")
    assert got[None][0] is None and got["L"][0] is None
    assert "no ring design is among those measured" in got[None][1]


@pytest.mark.parametrize("hyp", ["BD", "AnD"])
@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5, 6])
def test_weak_plain_edge_with_spread(tmp_path, hyp, seed):
    """True D, the plain edge at 0.8, 8 % between dies: the breakdown
    voltages point to D, also when the designs scatter too far for one
    voltage; D with a capacitance call of D, and never L, also with a
    call of L."""
    got = calls(tmp_path, hyp, weak=0.8, spread=0.08, seed=seed)
    assert got[None][0] is None and "point to D" in got[None][1], got[None]
    assert got["L"][0] is None and got["D"][0] == "D", got


def test_pattern_with_lower_bounds():
    """Designs without breakdown in the highest third leave a quotient
    above 1.15 standing, since it is a lower bound; in the lowest third
    they make it an upper bound, which is no test."""
    row = deeplayer.Row
    low = [row(1.2, 1.2, False, False, True)] * 2
    mid = [row(1.3, 1.35, False, True, True)] * 2
    top = [row(1.5, 1.6, True, True, True)] * 2
    assert deeplayer.pattern(low + mid + top)[0] == "L"
    weak = [row(1.3, 1.6, True, True, True)] * 2
    assert deeplayer.pattern(low + mid + weak)[0] is None
    bound = [row(1.2, 1.2, True, False, True)] * 2
    assert deeplayer.pattern(bound + mid + top)[0] is None
    # 33 designs within 15 % from the 10th to the 90th percentile
    flat = [row(1.25 + 0.002 * k, 1.2 + 0.01 * k, False, k > 16, True)
            for k in range(33)]
    assert deeplayer.pattern(flat)[0] == "one"
    flat[0] = row(0.9, 1.2, False, False, False)      # one stray design
    assert deeplayer.pattern(flat)[0] == "one"
    wide = [row(1.0 + 0.4 * (k % 2), 1.2 + 0.01 * k, False, k > 16, True)
            for k in range(33)]
    assert deeplayer.pattern(wide)[0] == "flat"

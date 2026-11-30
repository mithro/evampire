"""Self-test of what the breakdown voltages alone cannot tell, and of the
avalanche light that tells it.

    uv run --with pytest pytest docs/high-voltage/test-die/test_light.py

The sets are SYNTHETIC (synth.py). Under L, terminations that add nothing
leave every capped design at the plain well's voltage, as a cap does. The
tests check that such a set only points to D, at the voltage of the
predicted cap as away from it, and that the optional column `light` of a
P1 record confirms or contradicts the pointer as the capacitance call
does.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import deeplayer  # noqa: E402
import light  # noqa: E402
import measure  # noqa: E402
import pred_data as pd  # noqa: E402
import synth  # noqa: E402

NONE = (None, "no capacitance result")


def nothing_added(pw, scale):
    """Truth L: every capped design stops 5 % above its plain reference,
    and every N-well reads scale times its prediction."""
    hyp = pw + "L"
    capped = {m for v in deeplayer.voters(pw).values() for m in v[0]}
    edits = {}
    for n, p in pd.STRUCTS.items():
        v = synth.nominal(n, hyp)
        if p["kind"] != "nw" or v is None:
            continue
        ref = synth.nominal(pd.ratio_value(n, hyp)[0], hyp)
        edits[(n, None)] = ("volts", scale * (min(v, 1.05 * ref)
                                              if n in capped else v))
    return edits


def result(tmp_path, pw, scale, seen=None, on="NR3_2b"):
    d = tmp_path / "m"
    synth.make(d, pw + "L", edits=nothing_added(pw, scale))
    for st, what in (seen or {}).items() if isinstance(seen, dict) \
            else ([(on, seen)] if seen else []):
        synth.write(d, "SYN1", st, "P1", 9, synth.diode(60.0), light=what)
    return analyse.Result(d)


@pytest.mark.parametrize("pw", ["B", "An"])
def test_terminations_that_add_nothing(tmp_path, pw):
    """At 1.2 times the prediction everything stands near 84 V, not at the
    61 V of the cap. At 0.8 times it stands near 56 V, which is the cap
    within 15 %. Both point to D, and neither is D without a second kind
    of evidence."""
    r = result(tmp_path / "hi", pw, 1.2)
    assert r.pwell == pw and r.deep is None, r.deep_why
    assert "point to D" in r.deep_why and "the plate ratio is 1" \
        in r.deep_why, r.deep_why
    assert "not at the predicted cap of 61.1 V" in r.deep_why
    r = result(tmp_path / "lo", pw, 0.8)
    assert r.deep is None and "point to D" in r.deep_why, r.deep_why
    assert "the plate adds nothing" in r.deep_why
    assert "neither the capacitance (no P2 records of the large wells) " \
        "nor the avalanche light (no photograph recorded) confirms it" \
        in r.deep_why
    assert r.families == [pw + "L", pw + "D"]


def test_light_confirms_and_contradicts(tmp_path):
    """Light at the edge of a capped design contradicts breakdown
    voltages that point to D; light across the bottom confirms them, at
    the predicted cap and away from it."""
    r = result(tmp_path / "e", "B", 0.8, "edge")
    assert r.light[0] == "L" and r.deep is None, r.deep_why
    assert "point to D" in r.deep_why
    assert "the avalanche light selects L" in r.deep_why
    r = result(tmp_path / "b", "B", 0.8, "bottom")
    assert r.deep == "D" and "the avalanche light confirms it" in r.deep_why
    r = result(tmp_path / "p", "B", 1.2, "bottom")
    assert r.deep == "D" and "the avalanche light confirms it" in r.deep_why
    r = result(tmp_path / "q", "B", 1.2, "edge")
    assert r.deep is None and "point to D" in r.deep_why


def test_light_beside_the_capacitance(tmp_path):
    """The capacitance and the light must agree with each other; together
    they confirm; under A the light does not decide."""
    r = result(tmp_path, "B", 1.2, "bottom")
    got = deeplayer.deep(r.data, "B", [], ("L", "synthetic"), r.light)
    assert got[0] is None and "while the avalanche light selects D" in got[1]
    got = deeplayer.deep(r.data, "B", [], ("D", "synthetic"), r.light)
    assert got[0] == "D" and "the capacitance and the avalanche light " \
        "confirm it" in got[1], got
    got = deeplayer.deep(r.data, "A", [], NONE, ("D", "synthetic"))
    assert got[0] is None and "does not decide alone" in got[1], got


def test_two_kinds_of_evidence():
    """With breakdown voltages that show nothing, the capacitance alone
    or the light alone does not decide under B, and the two together do.
    Under A the capacitance is the only kind, and the reason says so."""
    class Nothing:
        notes = []
        s = {}

        def ratio(self, names, refs, pw=None):
            return None, 0, False

        def value(self, names, sub=False):
            return None

    cap, seen = ("L", "call L"), ("L", "light at the edge")
    got = deeplayer.deep(Nothing(), "B", [], cap)
    assert got[0] is None and "does not decide alone" in got[1], got
    got = deeplayer.deep(Nothing(), "B", [], light=seen)
    assert got[0] is None and "does not decide alone" in got[1], got
    got = deeplayer.deep(Nothing(), "B", [], cap, seen)
    assert got[0] == "L" and "the capacitance and the avalanche light " \
        "select L" in got[1], got
    got = deeplayer.deep(Nothing(), "B", [], cap, ("D", "light below"))
    assert got[0] is None and "while the avalanche light selects D" in got[1]
    got = deeplayer.deep(Nothing(), "A", [], cap)
    assert got[0] == "L" and "rests on one kind of evidence" in got[1], got
    assert deeplayer.deep(Nothing(), "A", [])[0] is None


def test_light_call():
    """Where the light counts: at the edge on a capped design, and across
    the bottom where D limits the bottom; never under A."""
    assert light.call({}, "B")[0] is None
    assert light.call({"NT20c": {"R1": "bottom"}}, "B")[0] == "D"
    assert light.call({"NT20c": {"R1": "edge"}}, "B")[0] is None
    assert light.call({"NR3_2b": {"R1": "edge"}}, "B")[0] == "L"
    assert light.call({"NR3_2b": {"R1": "edge"}}, "An")[0] is None
    assert light.call({"NAR3_2b": {"R1": "edge"}}, "An")[0] == "L"
    assert light.call({"NR3_2b": {"R1": "none seen"}}, "B")[0] is None
    assert light.call({"DT20c": {"R1": "bottom"}}, "B")[0] is None
    assert "not counted" not in light.call({"DT20c": {"R1": "bottom"}}, "B")[1]
    assert light.call({"NR3_2b": {"R1": "bottom"}}, "A")[0] is None
    assert not light.call({"NR3_2b": {"R1": "edge", "R2": "none seen"}},
                          "B").clash
    got = light.call({"NR3_2b": {"R1": "bottom", "R2": "edge"}}, "B")
    assert got[0] is None and got.clash and "the photographs disagree: " \
        "light across the bottom on NR3_2b (R1) and at the edge on " \
        "NR3_2b (R2)" in got[1], got
    got = light.call({"NT20c": {"R1": "bottom"}, "NR3_2b": {"R1": "edge"}},
                     "B")
    assert got[0] is None and got.clash and "NT20c (R1)" in got[1], got


def test_bottom_where_d_limits_the_bottom():
    """Light across the bottom counts for D on every N-well that the
    simulation under D limits at its bottom. On a square corner, and under
    An on a well outside NAT, it contradicts the simulation: the reason
    says so, and the record is not counted."""
    for pw in ("B", "An"):
        was = {m for members, *_ in deeplayer.voters(pw).values()
               for m in members} | set(deeplayer.DEEP[pw][1])
        assert all(light.bottom_under_d(n, pw) for n in was), pw
    assert light.bottom_under_d("NC15b", "B")
    assert not any(light.bottom_under_d(n, "B") for n in ("NC0b", "DT20c"))
    assert not any(light.bottom_under_d(n, "An")
                   for n in ("NT20c", "NC15b", "NR3_2b", "NC0b"))
    got = light.call({"NC15b": {"R1": "bottom"}}, "B")
    assert got[0] == "D" and "NC15b" in got[1] and "not counted" not in got[1]
    for name, pw in (("NC0b", "B"), ("NT20c", "An"), ("NR3_2b", "An")):
        got = light.call({name: {"R1": "bottom"}}, pw)
        assert got[0] is None and not got.clash, got
        assert got[1].startswith("no light across the bottom of a well that "
                                 "D would limit there") and (
            f"Light across the bottom of {name} is not counted: it "
            "contradicts the simulation") in got[1], got
    got = light.call({"CVN": {"R1": "bottom"}}, "B")
    assert got[0] is None and "of CVN is not counted: no simulation" in got[1]
    got = light.call({"NC0b": {"R1": "bottom"}, "NR3_2b": {"R1": "edge"}}, "B")
    assert got[0] == "L" and not got.clash and "of NC0b is not counted" in got[1]
    got = light.call({"NC0b": {"R1": "bottom"}, "NC15b": {"R2": "bottom"}}, "B")
    assert got[0] == "D" and "bottom on NC15b:" in got[1] \
        and "of NC0b is not counted" in got[1], got


def test_light_column(tmp_path):
    """The column is optional, read from P1 records, and holds one of
    three values."""
    synth.write(tmp_path, "R1", "NR3_2b", "P1", 4, synth.diode(60.0),
                light="none seen")
    w = measure.read(tmp_path / "R1.NR3_2b.P1.4.csv")
    assert w.light == "none seen"
    synth.write(tmp_path, "R1", "NT20", "P1", 1, synth.diode(60.0))
    assert measure.read(tmp_path / "R1.NT20.P1.1.csv").light is None
    synth.write(tmp_path, "R1", "NT20c", "P1", 4, synth.diode(60.0),
                light="everywhere")
    with pytest.raises(measure.RecordError, match="light is 'everywhere'"):
        measure.read(tmp_path / "R1.NT20c.P1.4.csv")


# The sets below are those of the check of the rule of two kinds of
# evidence (submission.rst, rows marked "Rule check").
def levels(pw, plates, rings):
    """Truth L with every capped plate design at `plates` times its plain
    reference and every capped ring design at `rings` times it."""
    hyp = pw + "L"
    edits = {}
    for members, *_ in deeplayer.voters(pw).values():
        for n in members:
            ref = synth.nominal(pd.ratio_value(n, hyp)[0], hyp)
            k = rings if pd.STRUCTS[n]["rings"] else plates
            edits[(n, None)] = ("volts", k * ref)
    return edits


@pytest.mark.parametrize("pw", ["B", "An"])
@pytest.mark.parametrize("plates,rings", [(1.25, 1.0), (1.5, 1.2)])
def test_neither_l_nor_the_predicted_cap(tmp_path, pw, plates, rings):
    """Working plates beside rings that add nothing, or plates that hold
    more than the rings: flat, against L, yet clearly above the predicted
    cap. Nothing points to D, so a capacitance call of D alone, or light
    across the bottom alone, leaves the deep layer undecided."""
    synth.make(tmp_path / "m", pw + "L", edits=levels(pw, plates, rings))
    r = analyse.Result(tmp_path / "m")
    assert r.pwell == pw and r.deep is None, r.deep_why
    assert "against the pattern of L and against the predicted cap" \
        in r.deep_why, r.deep_why
    if (pw, plates) == ("B", 1.25):
        assert "18 of 33 measured capped designs exceed" in r.deep_why
        assert "yet 18 of the designs that exceed stand above" in r.deep_why
    below = light.call({light.RING[pw]: {"SYN1": "bottom"}}, pw)
    assert below[0] == "D"
    for cap, seen in ((("D", "call D"), light.call({}, pw)), (NONE, below)):
        got = deeplayer.deep(r.data, pw, [], cap, seen)
        assert got[0] is None and "does not decide alone" in got[1], got
    got = deeplayer.deep(r.data, pw, [], ("D", "call D"), below)
    assert got[0] == "D" and "select D" in got[1], got


def test_ratio_that_fits_both_shows_nothing():
    """One plate in the first pass at 1.10 or 1.13 lies within 15 % of 1
    and of the 1.27 of L: no pointer, and a capacitance call beside it
    does not decide. The reason names what was compared, and no count of
    designs that exceed: 1.13 exceeds the 0.97 of D by more than 15 %.
    At 1.0 it points to D and at 1.3 to L."""
    class One:
        notes = []
        s = {}

        def __init__(self, m):
            self.m = m

        def ratio(self, names, refs, pw=None):
            return (self.m, 5, False) if names[0] == "NM1_6" \
                else (None, 0, False)

        def value(self, names, sub=False):
            return 67.0 * self.m

    for m in (1.10, 1.13):
        for call in "LD":
            got = deeplayer.deep(One(m), "B", [], (call, "call " + call))
            assert got[0] is None and "does not decide alone" in got[1], got
            assert "the one measured capped design lies within 15 % of " \
                "its L prediction, and of its D prediction or of 1, the " \
                "ratio of a plate or ring that adds nothing: NM1_6 at " \
                f"{m:.2f}, with 1.27 predicted under L and 0.97 under D" \
                in got[1], got
            assert "exceed" not in got[1] and "agrees with both" \
                not in got[1], got
    got = deeplayer.deep(One(1.0), "B", [], ("D", "call D"))
    assert got[0] == "D" and "point to D" in got[1], got
    got = deeplayer.deep(One(1.3), "B", [], ("L", "call L"))
    assert got[0] == "L" and "point to L" in got[1], got


def test_outstanding_photograph_and_example(tmp_path):
    """An answer from the breakdown voltages and the capacitance names
    the photograph still to take. The example set carries the light of
    BL on the photographed copies, and its answer rests on all three."""
    none = light.call({}, "B")
    assert light.copies("B") == ["NR3_2b", "NAR3_2b", "NAR1_2b", "NR1_2b"]
    assert light.copies("An") == ["NAR3_2b", "NAR1_2b"]
    assert "NR3_2b is outstanding" in light.outstanding("B", "L", none)
    assert "NAR3_2b is outstanding" in light.outstanding("An", "D", none)
    assert light.outstanding("B", None, none) is None
    assert light.outstanding("A", "L", none) is None
    assert light.outstanding("B", "L", ("L", "seen")) is None
    synth.make(tmp_path / "c", "BL", dies=2, extra=True)
    r = analyse.Result(tmp_path / "c")
    assert r.deep == "L" and "- Provisional: L rests on the breakdown " \
        "voltages and the capacitance" in analyse.report(r)
    synth.make(tmp_path / "e", "BL", dies=2, sweeps=3, extra=True, light=True)
    r = analyse.Result(tmp_path / "e")
    seen = light.observations(r.sweeps)
    assert {n: set(by.values()) for n, by in seen.items()} == {
        "NT20c": {"edge"}, "NC0b": {"edge"}, "NC15b": {"edge"},
        "NR3_2b": {"edge"}, "DT20c": {"bottom"}}
    assert r.light[0] == "L" and r.deep == "L", r.deep_why
    assert "the capacitance and the avalanche light confirm it" in r.deep_why
    assert "Provisional" not in analyse.report(r)
    assert synth.seen("NR3_2b", "BD") == "bottom" \
        and synth.seen("NC0b", "BD") == "edge" \
        and synth.seen("NR3_2b", "AnD") == "edge" \
        and synth.seen("NAR3_2b", "AnD") == "bottom"


class Lost:
    """Stands for decide.Data: the named structures were swept and broke
    down on no die."""

    def __init__(self, *names):
        self.s = dict.fromkeys(names)

    def measured(self, name):
        return name not in self.s


def test_photograph_without_light_or_structure():
    """A photograph that showed no light is not outstanding and does not
    confirm. A copy lost on every die passes the photograph to the next
    copy of a capped ring design, and with none left the report says so."""
    dark = {"NR3_2b": {"R1": "none seen"}}
    got = light.outstanding("B", "L", light.call(dark, "B"), dark)
    assert "The photograph of NR3_2b showed no light, which does not " \
        "confirm L: the answer stays provisional." in got, got
    assert "outstanding" not in got
    other = {"NT20c": {"R1": "edge"}}
    got = light.outstanding("B", "D", light.call(other, "B"), other)
    assert "The photograph of NR3_2b is outstanding" in got, got
    got = light.outstanding("B", "L", light.call({}, "B"), {},
                            Lost("NR3_2b"))
    assert "NR3_2b: lost on every die. The photograph of NAR3_2b is " \
        "outstanding" in got, got
    got = light.outstanding("An", "L", light.call({}, "An"), {},
                            Lost("NAR3_2b", "NAR1_2b"))
    assert "NAR3_2b, NAR1_2b: lost on every die. No copy of a capped ring " \
        "design is left to photograph" in got and "outstanding" not in got
    dark = {"NAR3_2b": {"R1": "none seen"}}
    got = light.outstanding("B", "L", light.call(dark, "B"), dark,
                            Lost("NR3_2b"))
    assert "The photograph of NAR3_2b showed no light" in got, got


def test_shorted_ring_copy_in_the_report(tmp_path):
    """With NR3_2b shorted on every die the report names NAR3_2b."""
    synth.make(tmp_path / "m", "BL", dies=2, extra=True,
               edits={("NR3_2b", None): "short"})
    r = analyse.Result(tmp_path / "m")
    assert r.deep == "L", r.deep_why
    text = analyse.report(r)
    assert "NR3_2b: lost on every die. The photograph of NAR3_2b is " \
        "outstanding" in text


@pytest.mark.parametrize("seen", [
    {"NR3_2b": "edge", "NT20c": "bottom"},        # a plain copy against it
    {"NR3_2b": "bottom", "NAR3_2b": "edge"}])     # two copies of one design
def test_photographs_that_disagree(tmp_path, seen):
    """Breakdown voltages and capacitance agree on L. Photographs that
    disagree with each other give no call, and the answer is undecided:
    one of them contradicts it. The report names the records, and no
    photograph is called outstanding."""
    d = tmp_path / "m"
    synth.make(d, "BL", dies=2, extra=True)
    assert analyse.Result(d).deep == "L"
    for st, what in seen.items():
        synth.write(d, "SYN1", st, "P1", 9, synth.diode(60.0), light=what)
    r = analyse.Result(d)
    assert r.light[0] is None and r.light.clash
    assert r.deep is None and "the photographs disagree" in r.deep_why
    assert "no observation that contradicts is set aside" in r.deep_why
    assert "point to L" in r.deep_why and "the capacitance selects L" \
        in r.deep_why, r.deep_why
    assert all(f"{st} (SYN1)" in r.deep_why for st in seen), r.deep_why
    assert "Provisional" not in analyse.report(r)


def test_two_records_of_one_die_are_both_kept(tmp_path):
    """A second record of the same structure on the same die that differs
    is not dropped: the two disagree, on one die as on two."""
    d = tmp_path / "m"
    synth.make(d, "BL", dies=2, extra=True)
    synth.write(d, "SYN1", "NR3_2b", "P1", 8, synth.diode(60.0), light="edge")
    synth.write(d, "SYN1", "NR3_2b", "P1", 9, synth.diode(60.0),
                light="bottom")
    r = analyse.Result(d)
    assert r.seen["NR3_2b"] == {"SYN1": "edge", "SYN1, sweep 9": "bottom"}
    assert r.light.clash and r.deep is None, r.deep_why
    synth.write(d, "SYN1", "NR3_2b", "P1", 9, synth.diode(60.0), light="edge")
    r = analyse.Result(d)
    assert r.seen["NR3_2b"] == {"SYN1": "edge"} and r.deep == "L"

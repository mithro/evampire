"""Self-test of analyse.py on synthetic measurement sets.

    uv run --with pytest pytest docs/high-voltage/test-die/test_analyse.py

Each test writes SYNTHETIC records with synth.py, ideal diode sweeps at
the predicted breakdown voltage of one process times a factor, with a
die-to-die spread from a fixed seed, and checks what analyse.py makes of
them: the decision, the extracted voltages, the verdicts and the edge
cases of method.rst.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import cv  # noqa: E402
import p1rules  # noqa: E402
import rules  # noqa: E402
import synth  # noqa: E402

HYPOTHESES = ["AL", "AnL", "AnD", "BL", "BD"]


def run(tmp_path, hyp, **kw):
    truth = synth.make(tmp_path / "m", hyp, **kw)
    return truth, analyse.Result(tmp_path / "m", kw.pop("family", None))


@pytest.mark.parametrize("hyp", HYPOTHESES)
def test_decision_and_agreement(tmp_path, hyp):
    truth, r = run(tmp_path, hyp)
    assert not r.errors and not r.unusable
    assert r.pwell == hyp[:-1], r.pwell_why
    # no capacitance and no photograph: the breakdown voltages point to
    # the layer without deciding, and under A they say nothing
    assert r.deep is None and r.families == [hyp[:-1] + "L", hyp[:-1] + "D"]
    assert (f"point to {hyp[-1]}" in r.deep_why) == (hyp[:-1] != "A"), \
        r.deep_why
    for (st, die), bv in truth.items():
        b = r.first[(st, die)]
        if bv is None:
            assert b.kind == "none"
        else:
            assert b.kind == "bv" and abs(b.bv - bv) <= synth.STEP, (st, die)
    rows = [row for row in r.rows if row["range"] and not row["bound"]
            and row["family"] == hyp]       # the rows of the true family
    assert len(rows) > 50
    for row in rows:
        assert row["absolute"] == "in range", row
        assert row["ratio"] != "disagrees", row


@pytest.mark.parametrize("hyp", ["AL", "BL", "BD"])
def test_out_of_range_at_one_and_a_half(tmp_path, hyp):
    _, r = run(tmp_path, hyp, factor=1.5)
    r = analyse.Result(tmp_path / "m", hyp)      # the family named by hand
    rows = [row for row in r.rows if row["range"]]
    above = 0
    for row in rows:
        hi = row["range"][1]
        if row["median"] > hi:
            assert row["absolute"].startswith("above"), row
            above += 1
        elif not row["bound"]:
            assert row["absolute"] == "in range", row
        if row["ratio"] not in ("reference",):
            assert row["ratio"] != "disagrees", row  # ratios cancel a factor
    assert above >= 0.8 * len(rows)
    named = {row["name"]: row for row in r.rows}
    assert named["NT5"]["absolute"].startswith("above")


def test_edge_cases(tmp_path):
    edits = {("NT5", 2): "short", ("NR4S", None): "none",
             ("NT20", None): "drop"}
    _, r = run(tmp_path, "BL", edits=edits)
    assert r.pwell == "B" and "point to L" in r.deep_why
    nt5 = r.summ["NT5"]
    assert nt5.shorts == ["SYN2"] and nt5.n == 4
    assert any(i.startswith("NT5: short") for i in r.issues)
    nr4s = {row["name"]: row for row in r.rows}["NR4S"]
    assert nr4s["bound"] and nr4s["absolute"].startswith(
        "above (no breakdown below 150.0 V)")
    assert any(i.startswith("NR4S: no breakdown below 150.0 V")
               for i in r.issues)
    assert "NT20" not in r.summ
    nw6 = {row["name"]: row for row in r.rows}["NW6"]
    # the reference is the mean of the copies of NT20, so losing one copy
    # needs no stand-in
    assert nw6["ref"] == "NT20" and nw6["m_ratio"]
    assert nw6["ratio"] == "agrees" and nw6["absolute"] == "in range"
    assert not any("stand in" in i for i in r.issues)


def test_single_die(tmp_path):
    _, r = run(tmp_path, "BD", dies=1)
    assert r.pwell == "B" and "point to D" in r.deep_why
    assert all(row["n"] == 1 for row in r.rows)
    assert any("at least 5" in i for i in r.issues)


def test_walk_out_and_temperature(tmp_path):
    _, r = run(tmp_path, "BL", dies=2, sweeps=3, extra=True)
    assert not any("walk-out" in i for i in r.issues)    # 0.2 V: one step
    assert not any("85 °C" in i for i in r.issues)       # the knee moved up
    assert {row["name"] for row in r.other["P5"]} >= {"NR1S2", "NR1S3"}


def test_cli_report_and_errors(tmp_path, capsys):
    synth.make(tmp_path / "m", "BL", dies=2)
    out = tmp_path / "report.md"
    assert analyse.main([str(tmp_path / "m"), "--out", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert "Surface P-well: **B**" in text and "| NW6 | BL |" in text
    bad = tmp_path / "m" / "SYN1.NT1.P1.1.csv"
    lines = bad.read_text(encoding="utf-8").splitlines()
    lines[3] = lines[3].replace("SYN1,NT1,P1,1,up,25,1", "SYN1,NT1,P1,1,up,25,x")
    bad.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert analyse.main([str(tmp_path / "m")]) == 2
    err = capsys.readouterr().err
    assert "SYN1.NT1.P1.1.csv: row 4: column v_well_v is not a number" in err


def test_example(tmp_path):
    assert analyse.main(["--example", str(tmp_path / "ex")]) == 0
    assert "SYNTHETIC" in (tmp_path / "ex" / "README.txt").read_text()
    r = analyse.Result(tmp_path / "ex")
    assert (r.pwell, r.deep, r.families) == ("B", "L", ["BL"])


@pytest.mark.parametrize("factor", [0.7, 1.5])
@pytest.mark.parametrize("hyp", HYPOTHESES)
def test_scaled_decision(tmp_path, hyp, factor):
    """Every prediction scaled by one factor: the pattern still decides,
    and under A the capacitance answers the deep-layer question."""
    _, r = run(tmp_path, hyp, factor=factor, dies=3, extra=True)
    assert r.pwell == hyp[:-1], r.pwell_why
    assert r.deep == hyp[-1], r.deep_why
    assert r.families == [hyp]


def test_layer_rule():
    """Thresholds half-way between the recorded curves, normalised to 0 V;
    5 V is the lowest bias whose two values lie 0.05 apart."""
    assert rules.layer_rule(3) is None          # L and D too close
    lo, d, thr = rules.layer_rule(10)
    assert lo < thr < d and rules.layer_bias(12) == 10
    assert [round(rules.layer_rule(v)[2], 3) for v in (5, 7, 10)] == [
        0.93, 0.925, 0.925]
    assert rules.layer_bias(8) == 7 and rules.layer_bias(6) == 5
    assert rules.layer_bias(4) is None


def test_ring_and_punch_through(tmp_path):
    """P3 and P5 recovered from synthetic sweeps, and the verdicts."""
    _, r = run(tmp_path, "BL", dies=2, extra=True)
    p3 = {row["name"]: row for row in r.other["P3"]}
    p5 = {row["name"]: row for row in r.other["P5"]}
    for name in ("NR4S", "NR1S2", "NR1S3", "NR1S5"):
        on = rules.ring_prediction(name, "BL")[0]
        assert abs(p3[name]["onset"] - on) <= synth.STEP, name
        assert p3[name]["verdict"] == "agrees"
        pt = rules.p5_entry(name, "BL")["punch_through_v"]
        assert abs(p5[name]["pt"] - pt) <= synth.STEP, name
        assert p5[name]["verdict"] == "agrees"
    assert p5["NR1S8"]["pt"] is None
    assert p5["NR1S8"]["verdict"].startswith("agrees")
    # a structure not yet simulated has no verdict to give
    assert all(row["step_verdict"] == "agrees" for row in r.other["P3"]
               if rules.ring_prediction(row["name"], "BL"))
    # twice the predicted voltage at 3 um: about 0.8 um of gap too wide
    v = rules.pt_verdict("NR1S3", "BL", "P5", 26.4, 70)
    assert v.startswith("disagrees: equivalent gap +")
    assert rules.pt_verdict("NR1S3", "BL", "P5", None, 40).startswith(
        "disagrees: none by 40.0 V")
    assert rules.pt_verdict("NR1S3", "BL", "P5", None, 12).startswith(
        "inconclusive")
    assert rules.pt_range("NR1S2", "AnL", "P5") == rules.pt_range(
        "NR1S2", "AL", "P5")


def test_current_balance(tmp_path):
    _, r = run(tmp_path, "BL", dies=2, edits={("NT5", 1): "leak"})
    bad = [i for i in r.issues if "returned current" in i]
    assert len(bad) == 1 and bad[0].startswith("NT5 on SYN1, P1 sweep 1")
    assert "30 %" in bad[0]


def test_gated_diode(tmp_path):
    _, r = run(tmp_path, "BL", dies=2, extra=True)
    rows = {(row["name"], row["plate"]): row for row in r.other["P4"]}
    assert rows[("NGM1", 0.0)]["verdict"] == "in range"
    assert rows[("NGM1", 0.0)]["ratio"] == "agrees"
    assert rows[("NGM1", 10.0)]["verdict"] == "no prediction"
    dop = {st: n for st, n, _ in r.other["P4doping"]}
    for st in ("NGM1", "NGP4", "NAGM1"):
        assert abs(dop[st] / rules.SUB_NOMINAL - 1) < 0.05, st
    _, r = run(tmp_path / "a", "AL", dies=1, extra=True)
    p4a = [row for row in r.other["P4a"] if row["name"] == "NGM1"]
    assert p4a and all(row["vt"] is None and row["estimate"] is None
                       for row in p4a)


def test_ratio_lower_bound(tmp_path):
    """A structure without breakdown by 150 V gives a lower bound on its
    ratio, with a verdict that a lower bound allows."""
    _, r = run(tmp_path, "BL", factor=1.6)
    # rings beyond 150 V hide the pattern of L, so the deep layer needs
    # the capacitance here, and the family is named by hand
    assert r.pwell == "B" and r.deep is None and "broke down" in r.deep_why
    r = analyse.Result(tmp_path / "m", "BL")
    rows = {row["name"]: row for row in r.rows}
    nr4s = rows["NR4S"]
    assert nr4s["bound"] and nr4s["m_bound"] and nr4s["ref"] == "NT20"
    ref = sum(r.summ[n].median for n in p1rules.G1) / len(p1rules.G1)
    assert abs(nr4s["m_ratio"] - 150 / ref) < 0.03
    assert nr4s["ratio"] == "agrees: the lower bound is within the range"
    assert f"| NT20 | > {nr4s['m_ratio']:.2f} | 1.59 |" in analyse.report(r)
    v = p1rules.ratio_verdict
    assert v(2.0, 1.5, True).startswith("disagrees")
    assert v(1.0, 1.5, True).startswith("inconclusive")
    assert v(1.4, 1.5, False) == "agrees"
    assert p1rules.bound_median([(1.0, False), (1.2, False), (3.0, True)]) \
        == (1.2, False)
    assert p1rules.bound_median([(1.0, False), (1.1, True), (3.0, True)]) \
        == (1.1, True)


def add_die(src, die, dst):
    """Copy the records of SYN1 in src into dst as die `die`."""
    for f in pathlib.Path(src).glob("SYN1.*.csv"):
        lines = f.read_text(encoding="utf-8").splitlines()
        body = [die + line[len("SYN1"):] for line in lines[1:]]
        (pathlib.Path(dst) / f.name.replace("SYN1", die, 1)).write_text(
            "\n".join([lines[0]] + body) + "\n", encoding="utf-8")


def test_outlier_die(tmp_path):
    """One die at half the value of five others is flagged, the medians
    keep it, and the report repeats the decision without it."""
    _, r = run(tmp_path, "BL")
    assert not r.outliers and all(abs(f - 1) < 0.05
                                  for f, _ in r.factors.values())
    synth.make(tmp_path / "o", "BL", factor=0.5, dies=1, seed=7)
    add_die(tmp_path / "o", "SYN6", tmp_path / "m")
    r = analyse.Result(tmp_path / "m")
    assert r.outliers == ["SYN6"] and abs(r.factors["SYN6"][0] - 0.5) < 0.03
    assert any(i.startswith("SYN6: its structures lie at 0.5") for i in r.issues)
    assert r.pwell == "B" and "point to L" in r.deep_why
    assert r.without.dies == ["SYN1", "SYN2", "SYN3", "SYN4", "SYN5"]
    assert r.without.pwell == "B" and "point to L" in r.without.deep_why
    text = analyse.report(r)
    row = f"| SYN6 | {r.factors['SYN6'][0]:.2f} |"
    assert row in text and "Without SYN6: surface P-well **B**" in text
    _, r2 = run(tmp_path / "two", "BL", dies=2)
    assert r2.factors == {} and not r2.outliers


def test_reference_stand_ins(tmp_path):
    """References lost on every die are replaced by structures with the
    same prediction, and the replacement is named."""
    assert p1rules.tiers(p1rules.G1)[0][:2] == ("NT20L", "NT20V")
    assert p1rules.tiers(p1rules.G1)[-1][0] == "NT5"
    assert p1rules.tiers(p1rules.G3) == (("NA0p6T10",),)
    dt = p1rules.tiers(p1rules.DT20)
    assert dt[-1] == ("DT2p6",)
    assert p1rules.tiers(p1rules.NW0) == ()          # only under A
    assert p1rules.tiers(p1rules.NW0, "A")[0][0] == "NT20"
    assert not p1rules.same_prediction("NT20", "NT1")
    lost = {(n, None): "short" for n in p1rules.G1}
    _, r = run(tmp_path / "b", "BL", edits=lost)
    assert r.pwell == "B" and "point to L" in r.deep_why, r.deep_why
    assert any("NT20L, NT20V, NT20Vb stand in" in i for i in r.issues)
    rows = [x for x in r.rows if x["ratio"] not in ("reference", "not simulated",
                                                   "no predicted ratio")
            and not x["ratio"].startswith("across") and x["family"] == "BL"]
    assert len(rows) > 40 and all("disagrees" not in x["ratio"] for x in rows)
    assert all(x["ref"].endswith("stand in)") for x in rows if
               x["ref"].startswith("NT20"))
    more = {**lost, **{(n, None): "short" for n in p1rules.LEAD_6V
                       + ("NT10", "NT5", "NT5b")}}
    _, r = run(tmp_path / "c", "BL", edits=more)
    assert r.pwell is None and any("no stand-in was measured" in i
                                   for i in r.issues)
    g3 = {(n, None): "short" for n in p1rules.G3}
    _, r = run(tmp_path / "an", "AnL", edits=g3)
    assert r.pwell == "An" and any("NA0p6T10 stand in" in i for i in r.issues)
    lost = {(n, None): "short" for n in p1rules.DT20}
    _, r = run(tmp_path / "d", "BL", edits=lost)
    dc0 = {x["name"]: x for x in r.rows}["DC0"]
    assert dc0["ref"] == f"DT20 ({', '.join(dt[0])} stand in)"
    assert dc0["m_ratio"]


def test_punch_through_doping(tmp_path):
    """P5 read at the doping P2 gives; over the simulated range without P2;
    the scaling reproduces NR3_2 at the three simulated dopings."""
    k = rules.gap_fit("BL", "P3")[0]
    v0 = dict(rules.doping_points())[1.0]
    for f, v in rules.doping_points():
        assert abs(rules.pt_scaled(v0, f, k) / v - 1) < 0.02, (f, v)
    assert rules.GAP_TOL == 0.6
    _, lo, hi = rules.pt_range("NR1S2", "BL", "P5")
    assert (round(lo, 1), round(hi, 1)) == (0.7, 9.3)
    _, r = run(tmp_path / "lo", "BL", dies=2, extra=True, dope=0.6)
    assert abs(r.cap["dope"] - 0.6) < 0.02
    p5 = {row["name"]: row for row in r.other["P5"]}
    for name in ("NR1S2", "NR1S3", "NR1S5"):
        assert p5[name]["verdict"] == "agrees", (name, p5[name])
    # the nominal range alone would reject the wide gap
    assert rules.pt_verdict("NR1S5", "BL", "P5", p5["NR1S5"]["pt"], 150
                            ).startswith("disagrees")
    for f in (tmp_path / "lo" / "m").glob("*.P2.1.csv"):
        f.unlink()
    r = analyse.Result(tmp_path / "lo" / "m")
    assert r.cap["dope"] is None
    assert all(row["verdict"].startswith("agrees") for row in r.other["P5"]
               if rules.p5_entry(row["name"], "BL"))


def test_model_check_records():
    """Each value of model_checks.json that names a record equals it; set
    GF180_TCAD to a gf180-tcad checkout to check against the records."""
    import json
    import os
    import pred_extra as px
    rows = px.CHECKS["one_sided"]["rows"]
    assert [r["record"] is None for r in rows] == [False, False, True, False]
    root = pathlib.Path(os.environ.get("GF180_TCAD", "/nonexistent"))
    rec = root / "results" / "hv-junction"
    if not rec.is_dir():
        pytest.skip("GF180_TCAD names no gf180-tcad checkout")
    diodes = json.loads((rec / "diodes.json").read_text())["diodes"]
    for r in rows:
        if r["record"]:
            key = r["record"].split("key ")[1]
            assert round(diodes[key]["bv_v"], 2) == r["integral_v"]
    radius = json.loads((rec / "radius.json").read_text())["cases"]
    for c in px.CHECKS["corner_radius"]["cases"]:
        if c["radius_um"] < 8:
            case = f"NC0r{c['radius_um']:.1f}|{c['process']}|corner"
            assert round(radius[case]["bv_v"], 1) == c["volts"], case
    cap = json.loads((rec / "capacitance.json").read_text())
    mc = px.CHECKS["capacitance"]
    assert mc["volts"] == cap["bias_v"]
    assert mc["without_layer"] == cap["L"]["over_model"]
    assert mc["with_layer"] == cap["D"]["over_model"]
    main = json.loads((rec / "main.json").read_text())["cases"]
    assert round(main["NC0|BL|corner"]["reached_v"], 1) == \
        px.CHECKS["corner"]["last_volts"]


def test_copies_across_the_die(tmp_path):
    """Each copy against its original on the same die: a gradient of 5 %
    agrees, one of 20 % differs, and the report lists every pair."""
    pairs = p1rules.copies()
    assert ("NT20", "NT20d") in [(o, c) for o, c, _ in pairs]
    assert pairs[0][2] > 2000 and len(pairs) >= 30

    class B:
        kind = "bv"

        def __init__(self, bv):
            self.bv = bv
    first = {("NT20", "D1"): B(100.0), ("NT20d", "D1"): B(105.0),
             ("NW0", "D1"): B(10.0), ("NW0c", "D1"): B(12.0)}
    got = {c: (m, v) for _, c, _, m, _, v in p1rules.copy_ratios(first)}
    assert got["NT20d"] == (1.05, "agrees") and got["NW0c"][1] == "differs"
    _, r = run(tmp_path, "BL")
    text = analyse.report(r)
    assert "## Copies across the die" in text and "| NT20 | NT20d |" in text


def test_first_pass(tmp_path):
    """The first pass of method.rst alone reaches the decision."""
    import decide
    keep = set(decide.FIRST_P1) | set(decide.FIRST_P2)
    drop = {(n, None): "drop" for n in synth.pd.STRUCTS if n not in keep}
    _, r = run(tmp_path, "BL", dies=3, extra=True, edits=drop)
    assert (r.pwell, r.deep) == ("B", "L"), (r.pwell_why, r.deep_why)
    assert len(r.cap["pairs"]) == 1 and r.cap["call"] == "L"

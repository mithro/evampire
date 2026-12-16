"""Self-test of how analyse.py reads records that differ from the ideal.

    uv run --with pytest pytest docs/high-voltage/test-die/test_records.py

The sets are SYNTHETIC (synth.py), edited file by file: structure names in
the capitals the die prints, a hot sweep after walk-out, P5 recorded with
two channels, a capacitance sweep beyond the bias limit of its die, the
limits of P5 without a plain well, the record of P3 as a breakdown sweep,
a P5 sweep that ends in avalanche, and gated diodes that hold their limit.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import measure  # noqa: E402
import p1rules  # noqa: E402
import pred_data as pd  # noqa: E402
import limits  # noqa: E402
import synth  # noqa: E402


def test_names_in_any_letter_case(tmp_path):
    """The die prints NA0P6, NT20VW and CVNAB: each maps to its structure,
    and only a name that is on the die in no case is refused."""
    assert len({n.upper() for n in pd.STRUCTS}) == len(pd.STRUCTS)
    for seen, name in (("NA0P6", "NA0p6"), ("NT20VW", "NT20Vw"),
                       ("CVNAB", "CVNAb"), ("NR3_2B", "NR3_2b"),
                       ("nt20", "NT20"), ("NM1_1P5", "NM1_1p5")):
        assert measure.canonical(seen, pd.STRUCTS) == name
    assert measure.canonical("NX9", pd.STRUCTS) is None
    m = tmp_path / "m"
    synth.make(m, "BL", dies=1)
    # capitals in the file name and in the column
    old = m / "SYN1.NA0p6.P1.1.csv"
    (m / "SYN1.NA0P6.P1.1.csv").write_text(
        old.read_text().replace(",NA0p6,", ",NA0P6,"))
    old.unlink()
    # capitals in the file name only
    (m / "SYN1.NT20Vw.P1.1.csv").rename(m / "SYN1.NT20VW.P1.1.csv")
    (m / "SYN1.NX9.P1.1.csv").write_text(
        (m / "SYN1.NT20.P1.1.csv").read_text().replace(",NT20,", ",NX9,"))
    r = analyse.Result(m)
    assert not r.errors
    assert "NA0p6" in r.summ and "NT20Vw" in r.summ and "NA0P6" not in r.summ
    assert len(r.unusable) == 1 and "NX9" in r.unusable[0]
    assert r.pwell == "B"


def hot_set(tmp_path, hot):
    m = tmp_path / "m"
    synth.make(m, "BL", dies=1)
    for idx, bv in ((1, 100.0), (2, 101.5), (3, 103.0)):
        synth.write(m, "SYN1", "NT20", "P1", idx, synth.diode(bv))
    synth.write(m, "SYN1", "NT20", "P1", 4, synth.diode(hot), temp=85.0)
    return [i for i in analyse.Result(m).issues if i.startswith("NT20 on")]


def test_light_column_holds_one_observation(tmp_path):
    """The column `light` may be filled on one row or on all. Two different
    values in one record are rejected, not read as the first."""
    synth.write(tmp_path, "R1", "NT20d", "P1", 4, synth.diode(60.0),
                light="edge")
    path = tmp_path / "R1.NT20d.P1.4.csv"
    rows = path.read_text().splitlines()
    blank = [r[:-len("edge")] for r in rows[1:-1]]
    path.write_text("\n".join(rows[:1] + blank + rows[-1:]) + "\n")
    assert measure.read(path).light == "edge"
    path.write_text("\n".join(rows[:-1] + [blank[0] + "bottom"]) + "\n")
    with pytest.raises(measure.RecordError, match="row %d: light is 'bottom'"
                       ", and an earlier row says 'edge'" % len(rows)):
        measure.read(path)


def test_hot_sweep_against_last_room_sweep(tmp_path):
    """Walk-out of 3 V over three sweeps: a hot knee at 102 V lies above
    the first sweep and below the last, so it has not moved up."""
    issues = hot_set(tmp_path / "a", 102.0)
    assert any("walk-out, 100.0 V" in i for i in issues)
    assert any("does not move up at 85 °C (103.0 V on the last sweep" in i
               for i in issues), issues
    issues = hot_set(tmp_path / "b", 107.0)
    assert not any("85 °C" in i for i in issues), issues


def test_p5_with_two_channels(tmp_path):
    """P5 without a substrate current: read, with the mechanism from the
    well current less the ring current, and the balance not checked."""
    m = tmp_path / "m"
    synth.make(m, "BL", dies=1, extra=True)
    full = {row["name"]: row for row in analyse.Result(m).other["P5"]}
    k = measure.COLUMNS.index("i_sub_a")
    for f in m.glob("SYN1.*.P5.*.csv"):
        lines = [line.split(",") for line in f.read_text().splitlines()]
        for cells in lines[1:]:
            cells[k] = ""
        f.write_text("\n".join(",".join(c) for c in lines) + "\n")
    r = analyse.Result(m)
    assert not r.errors
    two = {row["name"]: row for row in r.other["P5"]}
    for name in ("NR1S2", "NR1S5", "NR1S8"):
        assert two[name]["pt"] == full[name]["pt"]
        assert two[name]["verdict"] == full[name]["verdict"]
    w = [w for w in r.sweeps if w.procedure == "P5" and w.sweep == 1]
    assert measure.punch([x for x in w if x.structure == "NR1S2"][0])[2] \
        == "punch-through"
    assert measure.punch([x for x in w if x.structure == "NR1S8"][0])[2] \
        == "neither"                 # the sweep ended at its voltage limit
    assert all(measure.balance(x) is None for x in w)
    assert any(i.startswith("Substrate current not recorded in P5 on SYN1")
               for i in r.issues)
    assert not any("returned current" in i for i in r.issues)


class First:
    kind, limit = "bv", 150.0

    def __init__(self, bv):
        self.bv = bv


def test_p2_bias_limit(tmp_path):
    """80 % of the lowest breakdown of the same die's small wells with the
    same edge, and at most 60 V."""
    got = {"NW0": 18.0, "NT20": 76.0, "NT5": 70.0, "NA0p6": 62.0,
           "NA0p6T10": 64.0, "DT20": 30.0, "NT20V": 16.0}

    def first(n):
        return First(got[n]) if n in got else None

    lim, by, missing = limits.p2_bias_limit("CVN", first)
    assert (round(lim, 1), by) == (14.4, "NW0") and "NT5b" in missing
    assert round(limits.p2_bias_limit("CVNA", first)[0], 1) == 49.6
    assert limits.p2_bias_limit("CVD", first)[:2] == (24.0, "DT20")
    assert round(limits.p2_bias_limit("CVNV", first)[0], 1) == 12.8
    assert limits.p2_bias_limit("CVN", lambda n: First(100.0))[::2] \
        == (60.0, [])
    assert limits.p2_bias_limit("CVN", lambda n: None)[:2] == (None, None)
    # P5 ends at nine tenths of the plain well, with or without NAT
    assert limits.p5_limit("NR1S8", first)[:2] == (0.9 * 76.0, "NT20")
    assert limits.p5_limit("NAR1S8", first)[:2] == (0.9 * 62.0, "NA0p6")
    m = tmp_path / "m"
    synth.make(m, "AL", dies=1, extra=True)
    assert not any("beyond the limit" in i for i in analyse.Result(m).issues)
    rows = synth.cv_rows("CVN", "L")     # no simulated curve beyond 10 V
    rows += [{**r, "v_well_v": r["v_well_v"] + 10} for r in rows[2:]]
    synth.write(m, "SYN1", "CVN", "P2", 1, rows)
    r = analyse.Result(m)
    bad = [i for i in r.issues if "beyond the limit" in i]
    assert len(bad) == 1 and bad[0].startswith(
        "CVN on SYN1, P2: swept to 20.00 V, beyond the limit of")
    text = analyse.report(r)
    assert "## Voltage limits of P2 and P5" in text
    assert "| SYN1 | CVN | P2 | 13.5 | NT20 |" in text and "| NR1S8 | P5 |" in text
    # a reference not swept is named; with none swept there is no limit
    for f in list(m.glob("SYN1.NT20V*.P1.1.csv")) + list(
            m.glob("SYN1.NA0p6*.P1.1.csv")):
        f.unlink()
    issues = analyse.Result(m).issues
    assert any(i.startswith("CVNV on SYN1, P2: the limit of") and
               "not swept on that die: NT20V, NT20Vb" in i for i in issues)
    assert any(i.startswith("CVNA on SYN1, P2: none of NA0p6") and
               "no limit to be checked against" in i for i in issues)
    # a synthetic set stays within the limit of its own die
    synth.make(tmp_path / "low", "AL", factor=0.6, dies=1, extra=True)
    r = analyse.Result(tmp_path / "low")
    assert not any("beyond the limit" in i for i in r.issues)
    top = max(max(w.col("v_well_v")) for w in r.sweeps
              if w.procedure == "P2" and w.structure == "CVN")
    assert 7.0 <= top < 10.0


def test_p5_limit_fallbacks():
    """No breakdown counts at the voltage reached; with every copy of the
    plain well shorted its stand-ins set the limit, and with none of them
    there is no limit, so P5 is not run on that die."""
    class B:
        def __init__(self, kind, bv=None, limit=150.0):
            self.kind, self.bv, self.limit = kind, bv, limit
    none = {n: B("none") for n in pd.REF_MEMBERS["NT20"]}
    assert limits.p5_limit("NR1S8", none.get)[:2] == (135.0, "NT20")
    short = {n: B("short") for n in pd.REF_MEMBERS["NT20"]}
    assert limits.p5_limit("NR1S8", short.get) == (None, None, [])
    lim, by, _ = limits.p5_limit("NR1S8", {**short, "NT10": B("bv", 70.0),
                                           "NT5": B("bv", 60.0)}.get)
    assert (round(lim, 1), by) == (63.0, "NT10")      # the first tier swept
    lim, by, _ = limits.p5_limit("NAR1S8", {"NA0p6T10": B("bv", 60.0)}.get)
    assert (lim, by) == (54.0, "NA0p6T10")
    assert limits.P5_RING == limits.P5_SUB == 1e-7
    assert round(limits.P5_RING / measure.P5_LEVEL) == 100


def test_p3_record_and_planned_limits(tmp_path, capsys):
    """The P3 sweep ends at 1 uA and is the first breakdown sweep; its step
    is read below 100 nA, and its current balance is checked. --limits
    lists the limit of every P2 and P5 sweep before any is made."""
    m = tmp_path / "m"
    truth = synth.make(m, "BL", dies=2, extra=True, edits={
        ("NR1S3", 1): "leak"})
    r = analyse.Result(m)
    w = next(w for w in r.sweeps if w.procedure == "P3"
             and (w.structure, w.die) == ("NR1S2", "SYN1"))
    amps = w.amps("i_well_a")
    assert measure.BV_LEVEL <= amps[-1] < 1e-5 and amps[-2] < measure.BV_LEVEL
    onset, step, top, at = measure.ring_onset(w)
    assert at < top and max(a for v, a in zip(w.col("v_well_v"), amps)
                            if v <= at) < measure.LOW_LEVEL
    assert abs(r.first[("NR1S2", "SYN1")].bv - truth[("NR1S2", "SYN1")]) \
        <= synth.STEP
    row = {x["name"]: x for x in r.other["P3"]}["NR1S2"]
    assert row["at"] < row["top"] and row["step_verdict"] == "agrees"
    # the leak of P1 is not in the P3 record, which synth writes ideal
    assert not any("P3 sweep" in i for i in r.issues)
    lines = w.path.read_text().splitlines()
    k = measure.COLUMNS.index("i_sub_a")
    cells = lines[-1].split(",")
    cells[k] = f"{0.5 * float(cells[k]):.6g}"
    w.path.write_text("\n".join(lines[:-1] + [",".join(cells)]) + "\n")
    r = analyse.Result(m)
    assert any(i.startswith("NR1S2 on SYN1, P3 sweep 1: the returned "
                            "current differs") for i in r.issues)
    # large wells: P1 on the first die only
    assert ("CVN", "SYN1") in r.first and ("CVN", "SYN2") not in r.first
    # the limits before any P2 or P5 sweep exists
    for f in list(m.glob("*.P2.1.csv")) + list(m.glob("*.P5.1.csv")):
        f.unlink()
    assert analyse.main([str(m), "--limits"]) == 0
    text = capsys.readouterr().out
    assert text.startswith("## Voltage limits of P2 and P5")
    lim = 0.9 * min(r.first[(n, "SYN2")].bv for n in pd.REF_MEMBERS["NT20"])
    assert f"| SYN2 | NR1S8 | P5 | {lim:.1f} | " in text
    assert "| SYN2 | CVNA | P2 |" in text and "| not yet |" in text
    assert text.count("| P5 |") == 2 * 14 and text.count("| P2 |") == 2 * 11


def test_p5_into_avalanche_is_listed(tmp_path):
    """A P5 sweep that ends on the substrate current is listed, since the
    sweep of P3 after it is then not the first avalanche."""
    m = tmp_path / "m"
    synth.make(m, "BL", dies=1, extra=True)
    assert not any("ended in avalanche" in i for i in analyse.Result(m).issues)
    synth.write(m, "SYN1", "NR1S8", "P5", 1, synth.p5_rows(None, 40.0))
    hits = [i for i in analyse.Result(m).issues if "ended in avalanche" in i]
    assert len(hits) == 1 and hits[0].startswith("NR1S8 on SYN1, P5")


def test_example_follows_the_page(tmp_path):
    """The documented example has no inconclusive item: a structure
    without a value under BL takes its neighbour's, and the large wells
    have their breakdown sweep on one die."""
    assert analyse.main(["--example", str(tmp_path / "ex")]) == 0
    r = analyse.Result(tmp_path / "ex")
    assert r.issues == [], r.issues
    assert all(synth.nominal(n, f) is not None for n in pd.STRUCTS
               for f in ("BL", "BD", "AnL", "AnD", "AL")
               if pd.STRUCTS[n]["kind"] != "open")
    assert r.summ["CVN"].n == 1 and r.summ["NAR5_2"].n == 5


def hold(folder, die, st, top):
    """Replace the P4 breakdown sweep of st on die, plate at 0 V, by one
    that reaches top volts without breakdown."""
    old = next(w for w in measure.read_dir(folder)[0]
               if w.procedure == "P4" and (w.die, w.structure) == (die, st)
               and measure.gated_part(w) == 2
               and abs(w.col("v_aux_v")[0]) < 0.05)
    synth.write(folder, die, st, "P4", old.sweep,
                [{"v_well_v": float(v), "i_well_a": 1e-12, "v_aux_v": 0.0,
                  "i_aux_a": 0.0} for v in range(int(top) + 1)])


def test_gated_diode_without_breakdown(tmp_path):
    """P4 sweeps that end at their voltage limit are lower bounds: they
    stay in the count and the median, and the report lists them."""
    folder = tmp_path / "m"
    synth.make(folder, "BL", dies=5, extra=True)

    def row():
        r = analyse.Result(folder)
        assert not r.errors
        got = [x for x in r.other["P4"]
               if x["name"] == "NGM1" and x["plate"] == 0.0]
        assert len(got) == 1
        return got[0], [i for i in r.issues if i.startswith("NGM1, P4")], r

    base, notes, _ = row()
    assert base["dies"] == 5 and not base["bound"] and not notes
    hold(folder, "SYN1", "NGM1", 80)            # one die: the median is exact
    one, notes, _ = row()
    assert one["dies"] == 5 and not one["bound"] and len(notes) == 1
    assert one["verdict"] == "in range" and "80.0 V on SYN1" in notes[0]
    for die in ("SYN2", "SYN3", "SYN4"):        # four of five hold
        hold(folder, die, "NGM1", 80)
    four, notes, r = row()
    assert four["dies"] == 5 and four["bound"] and four["bv"] == 80.0
    assert four["verdict"] != "in range" and four["ratio"] != "agrees"
    assert "| NGM1 | 0 | > 80.0 | 5 |" in analyse.report(r)
    hold(folder, "SYN5", "NGM1", 80)            # all hold: the row stays
    every, notes, _ = row()
    assert every["bound"] and every["dies"] == 5 and "SYN5" in notes[0]


def test_median_of_an_even_number_of_dies(tmp_path):
    """Of an even number of values the median is the mean of the middle
    two: it is a lower bound as soon as the upper of them is one."""
    f = p1rules.bound_median
    assert f([(1.1, False), (2.2, True)]) == (pytest.approx(1.65), True)
    assert f([(50, False), (55, False), (80, True), (80, True)])[1]
    assert f([(50, False), (55, False), (60, False), (80, True)]) == (57.5, False)
    assert f([(50, False), (55, False), (80, True)]) == (55, False)
    assert f([(40, True), (55, False), (60, False)])[1]
    for dies, held in ((2, 1), (4, 2)):
        folder = tmp_path / f"m{dies}"
        synth.make(folder, "BL", dies=dies, extra=True)
        for k in range(held):
            hold(folder, f"SYN{k + 1}", "NGM1", 80)
        r = analyse.Result(folder)
        row = next(x for x in r.other["P4"]
                   if x["name"] == "NGM1" and x["plate"] == 0.0)
        assert row["dies"] == dies and row["bound"] and row["m_bound"]
        assert row["verdict"].startswith("inconclusive")
        assert row["ratio"] != "agrees"
    # P1: half of the dies of a ring structure hold to the end of the sweep
    folder = tmp_path / "p1"
    synth.make(folder, "BL", dies=2)
    old = [w for w in measure.read_dir(folder)[0]
           if w.procedure == "P1" and (w.die, w.structure) == ("SYN1", "NR3_2")]
    assert old
    for w in old:
        synth.write(folder, "SYN1", "NR3_2", "P1", w.sweep,
                    [{"v_well_v": float(v), "i_well_a": 1e-12}
                     for v in range(151)])
    r = analyse.Result(folder, "BL")
    row = next(x for x in r.rows if x["name"] == "NR3_2")
    assert row["bound"] and row["m_bound"] and row["ratio"] != "agrees"


def stop_early(folder, die, volts, names=None):
    """End the P1 sweeps of a die at volts, before any breakdown, for the
    structures named or for all of them."""
    for w in measure.read_dir(folder)[0]:
        if w.procedure == "P1" and w.die == die \
                and (names is None or w.structure in names):
            synth.write(folder, die, w.structure, "P1", w.sweep,
                        [{"v_well_v": 0.5 * k, "i_well_a": 1e-12}
                         for k in range(int(2 * volts) + 1)])


def test_one_die_stopped_early_keeps_the_decision(tmp_path):
    """A sweep stopped early on one die of five leaves its structure in the
    decision, so it neither hides the check that rests on the structure
    nor loses the answer."""
    low = tmp_path / "ring"     # NT10 low on every die: the ring is first
    synth.make(low, "BL", extra=True, edits={("NT10", None): 0.7})
    before = analyse.Result(low)
    assert before.pwell is None and "reached first" in before.pwell_why
    stop_early(low, "SYN1", 30, ("NT10",))
    after = analyse.Result(low)
    assert after.pwell is None and "reached first" in after.pwell_why

    good = tmp_path / "good"
    synth.make(good, "BL", extra=True)
    stop_early(good, "SYN1", 40)
    r = analyse.Result(good)
    assert (r.pwell, r.deep) == ("B", "L"), (r.pwell_why, r.deep_why)
    s = r.summ["NM1_6"]
    assert s.open_dies == ["SYN1"] and s.bound and not s.unresolved
    row = next(x for x in r.rows if x["name"] == "NM1_6")
    assert row["absolute"] == \
        f"inconclusive: the median, {s.median:.1f} V, is a lower bound"


def test_import_leaves_out_superseded_rows(tmp_path, capsys):
    """A row recorded with other parameters than the present case is not
    imported, so a case without a present result shows none."""
    import hashlib
    import json
    import import_predictions as ip
    now = {"X|BL|edge": {"fine": 0.1}, "Y|BL|edge": {"fine": 0.1},
           "Z|BL|edge": {"fine": 0.1}}
    (tmp_path / "cases.json").write_text(json.dumps(now))

    def row(params):
        text = json.dumps(params, sort_keys=True)
        return {"params_sha256": hashlib.sha256(text.encode()).hexdigest()}
    rows = {"X|BL|edge": row({"fine": 0.1}), "Y|BL|edge": row({"fine": 0.2}),
            "OLD|BL|edge": row({"fine": 0.1})}
    # a superseded row of a later record does not hide a present one
    later = {"X|BL|edge": row({"fine": 0.3})}
    assert ip.present([rows, later], tmp_path / "cases.json") \
        == {"X|BL|edge": rows["X|BL|edge"]}
    out = capsys.readouterr().out
    assert "superseded: ['OLD|BL|edge', 'Y|BL|edge']" in out
    assert "without a row: ['Y|BL|edge', 'Z|BL|edge']" in out
    with pytest.raises(SystemExit):
        ip.present([{"Y|BL|edge": rows["Y|BL|edge"]}], tmp_path / "cases.json")

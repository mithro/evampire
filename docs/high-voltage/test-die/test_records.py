"""Self-test of how analyse.py reads records that differ from the ideal.

    uv run --with pytest pytest docs/high-voltage/test-die/test_records.py

The sets are SYNTHETIC (synth.py), edited file by file: structure names in
the capitals the die prints, a hot sweep after walk-out, P5 recorded with
two channels, and a capacitance sweep beyond the bias limit of its die.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import measure  # noqa: E402
import pred_data as pd  # noqa: E402
import rules  # noqa: E402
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
    for f in m.glob("SYN1.*.P5.1.csv"):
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
    w = [w for w in r.sweeps if w.procedure == "P5"]
    assert measure.punch([x for x in w if x.structure == "NR1S2"][0])[2] \
        == "punch-through"
    assert measure.punch([x for x in w if x.structure == "NR1S8"][0])[2] \
        == "avalanche"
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

    lim, by = rules.p2_bias_limit("CVN", first)
    assert (round(lim, 1), by) == (14.4, "NW0")
    assert round(rules.p2_bias_limit("CVNA", first)[0], 1) == 49.6
    assert rules.p2_bias_limit("CVD", first) == (24.0, "DT20")
    assert round(rules.p2_bias_limit("CVNV", first)[0], 1) == 12.8
    assert rules.p2_bias_limit("CVN", lambda n: First(100.0))[0] == 60.0
    assert rules.p2_bias_limit("CVN", lambda n: None) == (None, None)
    m = tmp_path / "m"
    synth.make(m, "AL", dies=1, extra=True)
    assert not any("P2 bias" in i for i in analyse.Result(m).issues)
    rows = synth.cv_rows("CVN", "L")     # no simulated curve beyond 10 V
    rows += [{**r, "v_well_v": r["v_well_v"] + 10} for r in rows[2:]]
    synth.write(m, "SYN1", "CVN", "P2", 1, rows)
    bad = [i for i in analyse.Result(m).issues if "P2 bias" in i]
    assert len(bad) == 1 and bad[0].startswith(
        "CVN on SYN1: P2 bias to 20.00 V, beyond the limit of")
    # a synthetic set stays within the limit of its own die
    synth.make(tmp_path / "low", "AL", factor=0.6, dies=1, extra=True)
    r = analyse.Result(tmp_path / "low")
    assert not any("P2 bias" in i for i in r.issues)
    top = max(max(w.col("v_well_v")) for w in r.sweeps
              if w.procedure == "P2" and w.structure == "CVN")
    assert 7.0 <= top < 10.0

"""Self-test of the final P5 sweep, the oxide sweep P6 and the limits
that wait for their reference wells.

    uv run --with pytest pytest docs/high-voltage/test-die/test_endsweeps.py

The sets are SYNTHETIC (synth.py); no value in them is a measurement.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import endsweeps  # noqa: E402
import limits  # noqa: E402
import pred_data as pd  # noqa: E402
import rules  # noqa: E402
import synth  # noqa: E402


def rows_of(r, key):
    return {x["name"]: x for x in r.other[key]}


def test_final_p5_under_bd(tmp_path):
    """Under BD the gap of 5 um punches through above the limit of the
    first sweep: the first sweep reads none and the final one reads it.
    Where no ring current comes first, at 8 um, the breakdown with the
    ring at 0 V is compared with p5.json."""
    m = tmp_path / "m"
    synth.make(m, "BD", dies=3, extra=True)
    r = analyse.Result(m)
    assert r.families == ["BD"]
    e = rules.p5_entry("NR1S5", "BD")
    first, final = rows_of(r, "P5")["NR1S5"], rows_of(r, "P5final")["NR1S5"]
    lim = limits.p5_limit("NR1S5", lambda n: r.first.get((n, "SYN1")))[0]
    assert lim < e["punch_through_v"] and first["pt"] is None
    assert abs(final["pt"] - e["punch_through_v"]) <= synth.STEP
    assert final["verdict"] == "agrees"
    wide, e = rows_of(r, "P5final")["NR1S8"], rules.p5_entry("NR1S8", "BD")
    assert wide["pt"] is None and wide["end"] == "avalanche"
    assert abs(wide["bv"] - e["breakdown_v"]) <= synth.STEP
    assert wide["bv_verdict"] == "in range"
    # the final sweep is beyond the limit of the first, and is not flagged
    assert not any("beyond the limit" in i or "ended in avalanche" in i
                   for i in r.issues), r.issues
    text = analyse.report(r)
    assert "### P5, final sweep to the current limit" in text
    assert f"| {e['breakdown_v']:.1f} |" in text


def test_final_p5_ends_on_the_ring(tmp_path):
    """Under BL the narrow gaps pass the current limit into the ring far
    below the breakdown with the ring at 0 V, which is then not reached;
    a breakdown outside its range is named."""
    m = tmp_path / "m"
    synth.make(m, "BL", dies=3, extra=True)
    r = analyse.Result(m)
    row = rows_of(r, "P5final")["NR1S2"]
    assert row["bv"] is None and row["end"] == "ring current"
    assert row["bv_verdict"].startswith("not reached: the sweep ended at")
    assert row["top"] < 20 < row["bv_pred"]
    b = rules.p5_entry("NR1S8", "BL")["breakdown_v"]
    for k in (1, 2, 3):
        synth.write(m, f"SYN{k}", "NR1S8", "P5", 2,
                    synth.p5_rows(None, 0.6 * b, final=True))
    row = rows_of(analyse.Result(m), "P5final")["NR1S8"]
    assert abs(row["bv"] - 0.6 * b) <= synth.STEP
    assert row["bv_verdict"] == "below the range"
    # two channels: the substrate current is the well less the ring
    k = analyse.measure.COLUMNS.index("i_sub_a")
    for f in m.glob("SYN*.NR1S8.P5.2.csv"):
        cells = [line.split(",") for line in f.read_text().splitlines()]
        for c in cells[1:]:
            c[k] = ""
        f.write_text("\n".join(",".join(c) for c in cells) + "\n")
    again = rows_of(analyse.Result(m), "P5final")["NR1S8"]
    assert abs(again["bv"] - row["bv"]) < 0.01


def test_oxide_sweep(tmp_path):
    """P6: the synthetic polysilicon plate conducts at 140 V, and the
    metal plates hold the 150 V of the sweep, a lower bound."""
    m = tmp_path / "m"
    synth.make(m, "BL", dies=3, extra=True)
    r = analyse.Result(m)
    got = rows_of(r, "P6")
    assert len(got) == sum(1 for p in pd.STRUCTS.values() if p["gate"]) == 8
    poly, m1, m2 = got["NGP4"], got["NGM1"], got["NGM2"]
    assert not poly["bound"] and abs(poly["volts"] - synth.OXIDE_SYN) < 0.01
    assert abs(poly["t_um"] - 0.312) < 0.001
    assert abs(poly["field"] - 140 / 0.312 / 100) < 0.01      # MV/cm
    assert m1["bound"] and m1["volts"] == endsweeps.OX_TOP
    assert abs(m1["t_um"] - 1.18) < 0.005 and abs(m2["t_um"] - 2.30) < 0.005
    text = analyse.report(r)
    assert "| NGM1 | Metal1 | 1.18 | 3 | > 150.0 | > 1.27 |" in text
    assert "| NGP4 | polysilicon | 0.31 | 3 | 140.0 | 4.49 |" in text
    # the first part of P4 on NGP4 is untouched by the P6 record
    assert {x["well"] for x in r.other["P4a"] if x["name"] == "NGP4"} \
        == {0.0, 2.0}


def test_limits_wait_for_their_references(tmp_path, capsys):
    """After the first pass CVNV has no limit yet: NT20V and NT20Vb are
    swept later. The table names them, gives no number, and gives one
    once they are swept or declared lost."""
    m = tmp_path / "m"
    late = ("NT20V", "NT20Vb")
    synth.make(m, "BL", dies=1, edits={(n, None): "drop" for n in late})
    assert analyse.main([str(m), "--limits"]) == 0
    text = capsys.readouterr().out
    assert "| SYN1 | CVNV | P2 | wait: NT20V, NT20Vb not swept | – | " \
        "NT20V, NT20Vb | not yet |" in text
    assert "| SYN1 | CVN | P2 | 14." in text        # NW0 at 17.8 V sets it
    assert "wait" in analyse.report(analyse.Result(m))
    assert analyse.main([str(m), "--limits", "--lost", "SYN1.NT20V",
                         "--lost", "SYN1.nt20vb"]) == 0
    text = capsys.readouterr().out
    assert "| SYN1 | CVNV | P2 | 14." in text
    assert "NT20V (lost), NT20Vb (lost)" in text and "wait:" not in text
    synth.write(m, "SYN1", "NT20V", "P1", 1, synth.diode(60.0))
    assert analyse.main([str(m), "--limits", "--lost", "SYN1.NT20Vb"]) == 0
    text = capsys.readouterr().out
    assert "| SYN1 | CVNV | P2 | 14." in text and "NT20Vb (lost)" in text

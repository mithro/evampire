"""Self-test of the capacitance reduction (P2) of analyse.py.

    uv run --with pytest pytest docs/high-voltage/test-die

As test_analyse.py, on SYNTHETIC records from synth.py: the three-size
fit of area and edge with its residual, the layer call, the deep N-well
split, the N-well in the 6 V area, and a curve that fits neither L nor D.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import sys

import pytest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import analyse  # noqa: E402
import cv  # noqa: E402
import rules  # noqa: E402
import synth  # noqa: E402
from test_analyse import run  # noqa: E402


@pytest.mark.parametrize("hyp,call,s", [("BL", "L", 0.827), ("BD", "D", 1.023)])
def test_capacitance(tmp_path, hyp, call, s):
    """P2 on the simulated curves: s at 10 V as simulated, the right call
    from both pairs, and the doping that the same reduction finds on the
    simulated curve."""
    _, r = run(tmp_path, hyp, dies=2, extra=True)
    assert r.cap["call"] == call, r.cap["why"]
    assert len(r.cap["pairs"]) == 2 and not r.cap["issues"]
    for row in r.cap["pairs"]:
        assert row["call"] == call and row["v"] == 10
        assert row["resid"] < 1e-4, row        # three sizes, an exact model
        assert abs(row["s"] - s) < 0.005, row
        assert abs(row["n_sub"] / cv.reference_doping(call) - 1) < 0.01, row
        assert abs(row["cp0"] * 1e6 / synth.ph.NW_CP - 1) < 0.01
    assert abs(r.cap["dope"] - 1) < 0.01
    # synth.py writes the N-well model for every large well, CVD and CVD2
    # included, so the deep split recovers it; CVNV equals CVN2
    deep = r.cap["deep"]
    assert deep["dies"] == 2 and abs(deep["ca"] / (synth.ph.NW_CA) - 1) < 0.01
    assert abs(r.cap["six"][0] - 1) < 1e-6 and r.cap["open"] < 1e-18


def test_capacitance_residual(tmp_path):
    """A smallest well that reads 15 % high leaves a residual above
    rules.CAP_RESID, and its set gives no call."""
    synth.make(tmp_path / "m", "BL", dies=2, extra=True)
    for f in (tmp_path / "m").glob("*.CVN3.P2.1.csv"):
        rows = synth.cv_rows("CVN3", "L")
        for row in rows:
            row["c_f"] = synth.OPEN_C + 1.15 * (row["c_f"] - synth.OPEN_C)
        synth.write(tmp_path / "m", f.name.split(".")[0], "CVN3", "P2", 1,
                    rows)
    r = analyse.Result(tmp_path / "m")
    plain = {row["pair"][0]: row for row in r.cap["pairs"]}["CVN"]
    assert plain["resid"] > rules.CAP_RESID and plain["call"] is None
    assert plain["withheld"] == "L" and "withheld" in r.cap["why"]
    assert r.cap["call"] == "L"           # the set under NAT still calls


def test_capacitance_profile():
    """cv.profile on one-sided junctions in closed form: the doping of a
    uniform substrate, and a rise at a step to three times it 1.5 um
    down."""
    n, d, q, eps = rules.SUB_NOMINAL, 1.5e-4, synth.ph.Q, synth.ph.EPS
    vs = [0.25 * k for k in range(41)]
    for step in (False, True):
        def width(v):
            w = (2 * eps * (v + 0.7) / (q * n)) ** 0.5
            if step and w > d:      # V + Vbi = q/(2 eps) (N d^2 + 3N (W^2 - d^2))
                w = ((2 * eps * (v + 0.7) / q - n * d * d) / (3 * n)
                     + d * d) ** 0.5
            return w
        prof = cv.profile(vs, [eps / width(v) for v in vs])
        shallow = [x for v, _, x in prof if v <= 1.5]
        assert all(abs(x / n - 1) < 0.05 for x in shallow)
        assert (max(x for *_, x in prof) > 2 * n) == step


def test_capacitance_neither(tmp_path):
    """A ratio that fits neither simulated curve is called neither, and
    the breakdown voltages then point to the layer without deciding."""
    lo, thr, hi = rules.layer_window(10)
    assert (round(lo, 3), round(thr, 3), round(hi, 3)) == (0.777, 0.925, 1.073)
    assert [rules.layer_call(x, 10) for x in (0.70, 0.83, 0.95, 1.2)] == [
        "neither", "L", "D", "neither"]
    synth.make(tmp_path / "m", "BL", dies=2, extra=True)
    for f in (tmp_path / "m").glob("*.P2.1.csv"):
        st = f.name.split(".")[1]
        rows = synth.cv_rows(st, "L")
        for row in rows:     # an abrupt junction: s = 0.67 at 10 V
            v = row["v_well_v"]
            area = 0 if st.startswith("OPEN") else synth.ph.octagon(
                synth.pd.STRUCTS[st]["half"], synth.pd.STRUCTS[st]["corner"])[0]
            row["c_f"] += area * 1e-8 * cv.model(0) * (
                (1 + v / 0.7) ** -0.5 - cv.model(v) / cv.model(0)
                * cv.sim_ratio("L", v))
        synth.write(tmp_path / "m", f.name.split(".")[0], st, "P2", 1, rows)
    r = analyse.Result(tmp_path / "m")
    assert r.cap["call"] is None and "neither" in r.cap["why"], r.cap["why"]
    assert all(row["call"] == "neither" for row in r.cap["pairs"])
    assert r.pwell == "B" and r.deep is None, r.deep_why
    assert "point to L" in r.deep_why and "neither the capacitance" \
        in r.deep_why



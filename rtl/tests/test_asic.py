"""The LibreLane configuration and the report of its results, without running
the flow (which needs Docker and about half an hour per core).

SPDX-License-Identifier: Apache-2.0
"""

import pytest

from evampire_rtl import asic, asic_report

NAMES = [f"sram_r{r}_b{b}" for r in range(2) for b in range(4)]


def boxes(instances, margin=0.0):
    w, h = asic.MACRO_SIZE
    return [(x - margin, y - margin, x + w + margin, y + h + margin)
            for x, y in (i["location"] for i in instances.values())]


def test_macros_fit_the_die_without_overlap():
    instances = asic._macro_instances(NAMES)
    assert len(instances) == 8
    placed = boxes(instances, asic.MACRO_KEEPOUT)
    for x0, y0, x1, y1 in placed:
        assert 0 <= x0 and x1 <= asic.DIE[0] and 0 <= y0 and y1 <= asic.DIE[1]
    for i, a in enumerate(placed):
        for b in placed[i + 1:]:
            apart = a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]
            assert apart, (a, b)


def test_config_names_every_macro_and_its_keepout():
    cfg = asic.config("evampire", ["evampire.v"], NAMES)
    macro = cfg["MACROS"][asic.MACRO]
    assert sorted(macro["instances"]) == NAMES
    assert set(macro["lib"]) == set(asic.MACRO_LIB_CORNERS)
    obstructions = cfg["ROUTING_OBSTRUCTIONS"]
    assert len(obstructions) == 8
    for (layer, *box), want in zip(obstructions, boxes(macro["instances"],
                                                       asic.MACRO_KEEPOUT)):
        assert layer == "Metal3"
        assert box == pytest.approx(want)
    assert cfg["CLOCK_PERIOD"] == pytest.approx(20.0)
    # Sign-off DRC is KLayout's.
    assert cfg["RUN_MAGIC_DRC"] is False


def metrics(**override):
    m = {f"design__instance__count__class:{c}": 10
         for c in asic_report.LOGIC_CLASSES}
    m.update({f"design__instance__area__class:{c}": 1000.0
              for c in asic_report.LOGIC_CLASSES})
    for name in ("timing__setup__ws", "timing__hold__ws"):
        for x in ("min", "nom", "max"):
            for corner, lib in asic_report.CORNERS.items():
                m[f"{name}__corner:{x}_{lib}"] = 5.0
    m.update({"design__lvs_error__count": 0, "klayout__drc_error__count": 0,
              "antenna__violating__nets": 0,
              "design__max_cap_violation__count": 0,
              "design__max_slew_violation__count": 0})
    m.update(override)
    return m


# A frequencies.rpt as LibreLane writes it, cut to two clocks.
FREQUENCIES = """\
┏━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Corner/Clock Name    ┃ clk      ┃ eth_clk125 ┃
┡━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━┩
│ nom_tt_025C_5v00     │ 73.8871  │ 150.7379   │
│ nom_ss_125C_4v50     │ 40.5957  │ 84.1196    │
│ nom_ff_n40C_5v50     │ 114.9643 │ 231.1653   │
│ min_tt_025C_5v00     │ 76.3272  │ 154.0275   │
│ min_ss_125C_4v50     │ 41.8776  │ 85.6568    │
│ min_ff_n40C_5v50     │ 118.4934 │ 236.2589   │
│ max_tt_025C_5v00     │ 71.1533  │ 146.9979   │
│ max_ss_125C_4v50     │ 39.1289  │ 82.2923    │
│ max_ff_n40C_5v50     │ 111.0112 │ 225.3604   │
│ Worst Corner         │ 39.1289  │ 82.2923    │
│ Best Corner          │ 118.4934 │ 236.2589   │
└──────────────────────┴──────────┴────────────┘
"""


def freq():
    f = asic_report.frequencies(FREQUENCIES)
    # The two receive clocks, a little faster than the transmit clock.
    f["eth0_rx_clk"] = {k: v + 1 for k, v in f["eth_clk125"].items()}
    f["eth1_rx_clk"] = {k: v + 2 for k, v in f["eth_clk125"].items()}
    return f


def test_frequencies_reads_every_corner_of_every_clock():
    f = asic_report.frequencies(FREQUENCIES)
    assert set(f) == {"clk", "eth_clk125"}
    assert len(f["clk"]) == 9
    assert f["eth_clk125"]["max_ss_125C_4v50"] == 82.2923


def test_summary_takes_the_worst_extraction_corner():
    m = metrics(**{"timing__setup__ws__corner:max_ss_125C_4v50": -2.0,
                   "timing__hold__ws__corner:min_ff_n40C_5v50": 0.25})
    row = asic_report.summary("serv", m, freq())
    assert row["Logic cells"] == 80
    assert row["Flip-flops"] == 10
    assert row["Logic area (mm²)"] == "0.008"
    assert row["Setup slack ss (ns)"] == "-2.00"
    assert row["Setup slack tt (ns)"] == "5.00"
    assert row["Hold slack (ns)"] == "0.25"
    # The slowest of the min, nom and max extractions; for Ethernet, of the
    # slowest of its clocks.
    assert row["Processor clock at ss (MHz)"] == "39.1"
    assert row["Processor clock at tt (MHz)"] == "71.2"
    assert row["Ethernet clocks at ss (MHz)"] == "82.3"
    assert row["Ethernet clocks at tt (MHz)"] == "147.0"


SYNTH_LOG = """\
20. Executing PROC_CLEAN pass (remove empty switches from decision trees).

21. Executing CHECK pass (checking for obvious problems).
Checking module VexRiscv...
{first}
Found and reported {n_first} problems.

181. Executing CHECK pass (checking for obvious problems).
{later}
Found and reported {n_later} problems.
"""

UNDRIVEN = [r"Warning: Wire VexRiscv.\IBusSimplePlugin_rspJoin_fetchRsp_isRvc"
            " is used but has no driver.",
            r"Warning: Wire VexRiscv.\CsrPlugin_mtvec_mode [1] is used but"
            " has no driver."]


def write_log(tmp_path, first=(), later=(), n_first=None, n_later=None):
    path = tmp_path / "yosys-synthesis.log"
    path.write_text(SYNTH_LOG.format(
        first="\n".join(first), later="\n".join(later),
        n_first=len(first) if n_first is None else n_first,
        n_later=len(later) if n_later is None else n_later))
    return path


def test_check_allows_known_undriven_wires_of_that_core_only(tmp_path):
    log = write_log(tmp_path, first=UNDRIVEN)
    assert asic.check_synthesis(log, "vexriscv") == []
    assert asic.check_synthesis(log, "serv") == UNDRIVEN


def test_check_rejects_other_problems(tmp_path):
    loop = "Warning: found logic loop in module VexRiscv:"
    log = write_log(tmp_path, first=UNDRIVEN + [loop])
    assert asic.check_synthesis(log, "vexriscv") == [loop]


def test_check_rejects_any_problem_after_synthesis(tmp_path):
    log = write_log(tmp_path, later=UNDRIVEN[:1])
    assert asic.check_synthesis(log, "vexriscv") == UNDRIVEN[:1]


def test_check_rejects_problems_it_cannot_see(tmp_path):
    # A problem that Yosys counts but does not print as a warning.
    log = write_log(tmp_path, n_later=1)
    assert len(asic.check_synthesis(log, "serv")) == 1


def test_check_needs_a_check_pass(tmp_path):
    path = tmp_path / "yosys-synthesis.log"
    path.write_text("1. Executing Verilog frontend.\n")
    assert asic.check_synthesis(path, "serv") != []


def test_only_cores_with_known_wires_skip_librelanes_check():
    for cpu in ("vexriscv", "serv", "picorv32"):
        cfg = asic.config("evampire", ["evampire.v"], NAMES, cpu)
        assert cfg["ERROR_ON_SYNTH_CHECKS"] is (cpu not in asic.KNOWN_UNDRIVEN)


def test_check_reports_a_pass_without_a_count(tmp_path):
    path = tmp_path / "yosys-synthesis.log"
    path.write_text("21. Executing CHECK pass (checking for obvious problems).\n"
                    "Checking module VexRiscv...\n")
    assert asic.check_synthesis(path, "vexriscv") == [
        "check pass 1 has no count of problems"]


def test_signoff_fails_on_any_violation_or_missing_metric():
    clean = {name: 0 for name in asic.SIGNOFF_METRICS}
    assert asic.check_signoff(clean) == []
    assert asic.check_signoff({**clean, "antenna__violating__nets": 1}) == [
        "antenna__violating__nets = 1"]
    missing = dict(clean)
    del missing["design__lvs_error__count"]
    assert asic.check_signoff(missing) == ["design__lvs_error__count = missing"]


def write_run(work, synth_log=True, metrics=None):
    import json
    flow = work / "runs" / "flow"
    if synth_log:
        d = flow / "07-yosys-synthesis"
        d.mkdir(parents=True)
        (d / "yosys-synthesis.log").write_text(
            SYNTH_LOG.format(first="", later="", n_first=0, n_later=0))
    if metrics is not None:
        (flow / "final").mkdir(parents=True)
        (flow / "final" / "metrics.json").write_text(json.dumps(metrics))


def test_run_check_finds_the_synthesis_log_at_any_step(tmp_path):
    write_run(tmp_path, metrics={name: 0 for name in asic.SIGNOFF_METRICS})
    assert asic.check_run(tmp_path, "vexriscv") == []


def test_run_check_fails_without_its_inputs(tmp_path):
    problems = asic.check_run(tmp_path, "vexriscv")
    assert "no synthesis log in the run" in problems
    assert "no final metrics.json in the run" in problems


def test_run_check_fails_on_an_antenna_violation(tmp_path):
    write_run(tmp_path, metrics={**{n: 0 for n in asic.SIGNOFF_METRICS},
                                 "antenna__violating__pins": 2})
    assert asic.check_run(tmp_path, "serv") == [
        "sign-off: antenna__violating__pins = 2"]


def test_macros_that_do_not_fit_are_an_error():
    with pytest.raises(ValueError):
        asic._macro_instances([f"sram_r{r}_b0" for r in range(8)])


def test_each_frame_slot_has_a_row_above_the_data_sram():
    names = NAMES + [f"rx_buffer_b{b}" for b in range(3)] + [f"tx_buffer_b{b}" for b in range(3)]
    rows = asic._macro_rows(names)
    assert {rows[f"rx_buffer_b{b}"] for b in range(3)} == {(2, 0), (2, 1), (2, 2)}
    assert {rows[f"tx_buffer_b{b}"] for b in range(3)} == {(3, 0), (3, 1), (3, 2)}
    assert asic.macro_groups(names) == ["rx_buffer", "sram", "tx_buffer"]
    cfg = asic.config("evampire", ["evampire.v"], names)
    assert sorted(cfg["PDN_MACRO_CONNECTIONS"]) == [
        "rx_buffer_b.* VDD VSS VDD VSS", "sram_r.* VDD VSS VDD VSS",
        "tx_buffer_b.* VDD VSS VDD VSS"]
    assert len(cfg["MACROS"][asic.MACRO]["instances"]) == 14


def test_a_running_flow_of_the_same_core_is_found(monkeypatch):
    # Two flows in one work directory spoil each other's results, so a run
    # looks for a container of the same core first, and only of that core.
    class Done:
        stdout = ("evampire-asic-serv-123\nevampire-asic-picorv32-9\n"
                  "evampire-asic-vexriscv2-5\nother\n")

    monkeypatch.setattr(asic.subprocess, "run", lambda *a, **k: Done())
    assert asic.running_flows("serv") == ["evampire-asic-serv-123"]
    assert asic.running_flows("vexriscv") == []
    with pytest.raises(SystemExit, match="already running"):
        monkeypatch.setattr("sys.argv", ["asic", "--cpu-type", "serv"])
        asic.main()

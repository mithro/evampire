"""The FPGA target's Verilog, without running the FPGA tools.

The full build (``evampire_rtl.fpga``) needs openXC7 and takes minutes; these
tests write the Verilog only.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib

import pytest
from litex.soc.integration.builder import Builder

from evampire_rtl import deps, fpga

BUILD = pathlib.Path(__file__).resolve().parent.parent / "build" / "tests" / "fpga"


@pytest.fixture(scope="module")
def verilog():
    deps.ensure_all()
    soc = fpga._soc("serv", flash_init=[0x13, 0, 0, 0])
    builder = Builder(soc, output_dir=str(BUILD), compile_software=False)
    builder.build(run=False)
    return (pathlib.Path(builder.gateware_dir) / "sqrl_acorn.v").read_text()


def test_constraints_put_the_uart_on_k2_and_j2(verilog):
    xdc = (BUILD / "gateware" / "sqrl_acorn.xdc").read_text()
    assert "set_property LOC K2 [get_ports {serial_tx}]" in xdc
    assert "set_property LOC J2 [get_ports {serial_rx}]" in xdc


def test_no_io_registers_on_the_internal_flash_pins(verilog):
    # The SPI flash pins are inside the FPGA. A 7-series IDDR or ODDR must sit
    # at a pad, and nextpnr refuses one fed by logic.
    for primitive in ("IDDR", "ODDR"):
        assert f"{primitive} #(" not in verilog, primitive


def test_the_flash_model_holds_the_program(verilog):
    # The program given to the flash model is its memory's contents.
    inits = [p.read_text().split() for p in (BUILD / "gateware").glob("*.init")]
    assert ["13", "00", "00", "00"] in [i[:4] for i in inits]


NEXTPNR_LOG = """\
Info: Device utilisation:
Info: 	          SLICE_LUTX:  1994/269200     0%
Info: 	           SLICE_FFX:   961/269200     0%
Info: 	            RAMB18E1:    11/  730     1%
Info: 	            RAMB36E1:     1/  365     0%
Info: Max frequency for clock   'clkout_buf': 85.35 MHz (PASS at 50.00 MHz)
Info: Device utilisation:
Info: 	          SLICE_LUTX:  2062/269200     0%
Info: 	           SLICE_FFX:   961/269200     0%
Info: 	            RAMB18E1:    11/  730     1%
Info: 	            RAMB36E1:     1/  365     0%
Info: Max frequency for clock 'clkin_signal': 1095.29 MHz (PASS at 50.00 MHz)
Info: Max frequency for clock   'clkout_buf': 95.48 MHz (PASS at 50.00 MHz)
"""

TRANSCRIPT = """\
 BIOS CRC passed (4391c5f8)
CPU:\t\tSERV @ 50MHz
Memspeed at 0x20000000 (Sequential, 4.0KiB)...
   Read speed: 257.9KiB/s
litex> help

LiteX BIOS, available commands:
litex>
"""


def test_report_takes_the_last_figures_of_nextpnr():
    from evampire_rtl import fpga_report
    counts, fmax = fpga_report.nextpnr_results(NEXTPNR_LOG)
    assert counts["SLICE_LUTX"] == (2062, 269200)
    assert counts["RAMB18E1"] == (11, 730)
    assert fmax == 95.48


def test_report_reads_the_bios_on_the_board():
    from evampire_rtl import fpga_report
    row = fpga_report.summary("serv", NEXTPNR_LOG, TRANSCRIPT)
    assert row["BIOS ran on the Acorn"] == "yes"
    assert fpga_report.board_results(TRANSCRIPT)["cpu"] == "SERV @ 50MHz"
    assert row["Flash reads, sequential (KiB/s)"] == "257.9"
    assert row["System clock limit (MHz)"] == "95.5"
    assert fpga_report.summary("serv", NEXTPNR_LOG, None)["BIOS ran on the Acorn"] == "not run"
    assert fpga_report.summary("serv", NEXTPNR_LOG, "nothing")["BIOS ran on the Acorn"] == "no"


def test_transcript_strips_colour_and_line_noise():
    from evampire_rtl.acorn import transcript
    raw = "\ufffd\r\n\x1b[1mCPU\x1b[0m:\t\tSERV @ 50MHz\r\n\r\n\x1b[92;1mlitex\x1b[0m> \r\n"
    assert transcript(raw) == "CPU:\t\tSERV @ 50MHz\n\nlitex> \n"


def test_remote_script_is_valid_shell():
    import subprocess
    from evampire_rtl import acorn
    script = acorn.remote_script(commands=("ident", "it's"))
    subprocess.run(["sh", "-n"], input=script, text=True, check=True)
    # The board is put back on every exit, before its own output is printed.
    assert "trap 'restore; rm -f $uart $restored' EXIT" in script
    assert script.index("restore\ntrap - EXIT") < script.index('echo "@@ uart begin"')


def test_hold_is_bounded_by_the_claim():
    from evampire_rtl import acorn
    with pytest.raises(ValueError):
        acorn.remote_script(hold_s=acorn.MAX_HOLD_S + 1)


def test_fpga_env_on_a_fresh_deps_dir(tmp_path, monkeypatch):
    """fpga_env sets up a build in a deps directory that has none of its
    files yet, and again in one that has them."""
    import os
    from evampire_rtl import deps
    suite = tmp_path / "suite"
    suite.mkdir()
    (suite / "yosys").write_text("#!/bin/sh\necho yosys\n")
    seen = []
    monkeypatch.setattr(deps, "ensure_openxc7", lambda d=None: tmp_path / "openxc7")
    monkeypatch.setattr(deps, "ensure_oss_cad_suite", lambda d=None: suite)
    monkeypatch.setattr(deps, "ensure_chipdb",
                        lambda part, d=None: seen.append(part) or tmp_path / "chipdb")
    monkeypatch.setattr(deps, "prjxray_db", lambda d=None: tmp_path / "xray")
    monkeypatch.setenv("PATH", os.environ["PATH"])
    for _ in range(2):
        deps.fpga_env("xc7a200tfbg484-3", tmp_path / "deps")
    assert seen == ["xc7a200tfbg484-3"] * 2
    wrapper = tmp_path / "deps" / "fpga-bin" / "yosys"
    assert str(suite / "yosys") in wrapper.read_text()
    assert os.access(wrapper, os.X_OK)
    assert os.environ["CHIPDB"] == str(tmp_path / "chipdb")

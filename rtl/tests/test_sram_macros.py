"""The data SRAM built from the foundry's macros works, against the PDK's own
simulation model of the macro.

The wrapper's Verilog is simulated with Icarus Verilog together with the
PDK's model of ``gf180mcu_fd_ip_sram__sram512x8m8wm1``. A testbench writes
words over Wishbone, some with only some byte lanes enabled, and reads them
back. This tests the data and the byte lanes only: the model's timing
checks (setup, hold, cycle time) are in a ``specify`` block, which Icarus
Verilog ignores, so the timing is checked by the static timing analysis of
the place and route (``evampire_rtl.asic``) instead.

Needs Icarus Verilog and the PDK libraries (``evampire_rtl.pdk``).

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import shutil
import subprocess

import pytest
from migen.fhdl.verilog import convert

from evampire_rtl import pdk
from evampire_rtl.sram import MACRO, Gf180Sram

BUILD = pathlib.Path(__file__).resolve().parent.parent / "build" / "tests" / "sram"

# The clock period, 100 ns, is longer than the macro's 55.6 ns minimum
# cycle (its Tcyc), although the simulation does not check it.
TESTBENCH = """\
`timescale 1ns / 1ps
module tb;
  reg clk = 0, rst = 1;
  always #50 clk = ~clk;
  reg  [9:0]  adr = 0;
  reg  [31:0] dat_w = 0;
  wire [31:0] dat_r;
  reg  [3:0]  sel = 0;
  // Unknown at first, as at power-up: the macro's model only works once it
  // has seen CEN high and then falling, which a real power-up gives.
  reg  cyc, stb, we;
  initial begin #1 cyc = 0; stb = 0; we = 0; end
  wire ack;
  integer errors = 0, i;
  reg [31:0] want [0:1023];

  top dut(.sys_clk(clk), .sys_rst(rst), .adr(adr), .dat_w(dat_w),
          .dat_r(dat_r), .sel(sel), .cyc(cyc), .stb(stb), .we(we), .ack(ack));

  task write(input [9:0] a, input [31:0] d, input [3:0] s);
    begin
      @(negedge clk); adr = a; dat_w = d; sel = s; we = 1; cyc = 1; stb = 1;
      @(posedge clk); while (!ack) @(posedge clk);
      @(negedge clk); cyc = 0; stb = 0; we = 0;
    end
  endtask

  task check(input [9:0] a);
    begin
      @(negedge clk); adr = a; sel = 4'hf; we = 0; cyc = 1; stb = 1;
      @(posedge clk); while (!ack) @(posedge clk);
      if (dat_r !== want[a]) begin
        $display("MISMATCH at %0d: read %h, expected %h", a, dat_r, want[a]);
        errors = errors + 1;
      end
      @(negedge clk); cyc = 0; stb = 0;
    end
  endtask

  initial begin
    repeat (4) @(posedge clk);
    rst = 0;
    // Whole words, in both rows of macros.
    for (i = 0; i < 1024; i = i + 37) begin
      want[i] = 32'h9e3779b9 * (i + 1);
      write(i, want[i], 4'hf);
    end
    // Single bytes and halves over words already written.
    write(37, 32'haabbccdd, 4'b0001); want[37][7:0]   = 8'hdd;
    write(74, 32'h11223344, 4'b1000); want[74][31:24] = 8'h11;
    write(555, 32'h55667788, 4'b0110); want[555][23:8] = 16'h6677;
    for (i = 0; i < 1024; i = i + 37) check(i);
    if (errors == 0) $display("SRAM PASS");
    $finish;
  end
endmodule
"""


def test_sram_against_the_pdk_model():
    if shutil.which("iverilog") is None:
        pytest.skip("Icarus Verilog is not installed")
    variant = pdk.ensure_pdk()
    model = (variant / "libs.ref" / pdk.SRAM_LIBRARY / "verilog" / f"{MACRO}.v")
    BUILD.mkdir(parents=True, exist_ok=True)

    sram = Gf180Sram(4096)
    bus = sram.bus
    ios = {bus.adr, bus.dat_w, bus.dat_r, bus.sel, bus.cyc, bus.stb, bus.we, bus.ack}
    verilog = convert(sram, ios=ios, name="top")
    # The ports take the names of the bus signals.
    text = str(verilog)
    for name in ("adr", "dat_w", "dat_r", "sel", "cyc", "stb", "we", "ack"):
        text = text.replace(f"bus_{name}", name)
    (BUILD / "sram.v").write_text(text)
    (BUILD / "tb.v").write_text(TESTBENCH)

    sim = BUILD / "tb.vvp"
    subprocess.run(["iverilog", "-g2012", "-o", str(sim), str(BUILD / "tb.v"),
                    str(BUILD / "sram.v"), str(model)], check=True)
    run = subprocess.run(["vvp", str(sim)], capture_output=True, text=True,
                         check=True)
    (BUILD / "tb.log").write_text(run.stdout)
    assert "SRAM PASS" in run.stdout, run.stdout

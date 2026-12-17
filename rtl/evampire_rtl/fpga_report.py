"""The results of the FPGA builds and of their runs on an Acorn, for the docs.

Reads, for each core, nextpnr's log of its build (``evampire_rtl.fpga``) and
the transcript of its UART from a run on an Acorn at fpgas.online
(``evampire_rtl.acorn --transcript``), and writes ``results.csv`` into the
directory given: the FPGA resources used, the highest system clock that
nextpnr found, and what the BIOS printed on the board.

The board runs need a claim on a shared board, so neither they nor this
report run in CI; ``make -C rtl fpga-boards`` runs them, writes the
transcripts and then this report.

Usage: uv run python -m evampire_rtl.fpga_report DOCS_DIR

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import csv
import pathlib
import re

from evampire_rtl import fpga
from evampire_rtl.soc import CPU_TYPES

# nextpnr-xilinx's names for the cells it counts, and the table's names.
CELLS = {"SLICE_LUTX": "LUTs", "SLICE_FFX": "Flip-flops",
         "RAMB18E1": "18 Kb block RAMs", "RAMB36E1": "36 Kb block RAMs"}


def nextpnr_results(log_text):
    """Cell counts of the final utilisation and the last maximum frequency
    of the system clock, from nextpnr's log."""
    counts = {}
    for cell in CELLS:
        found = re.findall(rf"^Info:\s+{cell}:\s+(\d+)/\s*(\d+)", log_text, re.M)
        counts[cell] = (int(found[-1][0]), int(found[-1][1])) if found else (0, 0)
    # The system clock: every clock but the oscillator's input, which only
    # feeds the PLL. nextpnr names it after a net, which differs by core.
    fmax = re.findall(r"Max frequency for clock\s+'(?!clkin_signal')[^']+': ([0-9.]+) MHz",
                      log_text)
    return counts, float(fmax[-1]) if fmax else None


def board_results(transcript):
    """What the BIOS printed on the board: the CPU line and whether it gave
    its prompt and answered a command."""
    cpu = re.search(r"^CPU:\s*(.+)$", transcript, re.M)
    speed = re.search(r"Sequential.*?\n\s*Read speed: ([0-9.]+) ?KiB/s", transcript, re.S)
    return {
        "cpu": cpu.group(1).strip() if cpu else "",
        "crc": "BIOS CRC passed" in transcript,
        "prompt": "litex>" in transcript and "available commands" in transcript,
        "flash": speed.group(1) if speed else "",
    }


def summary(cpu, log_text, transcript):
    counts, fmax = nextpnr_results(log_text)
    row = {"Core": cpu}
    for cell, name in CELLS.items():
        used, total = counts[cell]
        row[name] = used
    row["System clock limit (MHz)"] = f"{fmax:.1f}" if fmax else ""
    board = board_results(transcript) if transcript else None
    # Yes: the BIOS passed its CRC check, gave its prompt and answered.
    row["BIOS ran on the Acorn"] = (
        "not run" if board is None
        else "yes" if board["crc"] and board["prompt"]
        else "no")
    row["Flash reads, sequential (KiB/s)"] = board["flash"] if board else ""
    return row


def report(docs_dir, cpus=CPU_TYPES, build_dir=fpga.BUILD_DIR):
    docs_dir = pathlib.Path(docs_dir)
    docs_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for cpu in cpus:
        log = pathlib.Path(build_dir) / cpu / "gateware" / fpga.NEXTPNR_LOG
        transcript = docs_dir / f"uart-{cpu}.txt"
        rows.append(summary(cpu, log.read_text(),
                            transcript.read_text() if transcript.exists() else None))
    # One column per core, so that the table fits a narrow screen.
    with open(docs_dir / "results.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["Result"] + [r["Core"] for r in rows])
        for key in list(rows[0])[1:]:
            writer.writerow([key] + [r[key] for r in rows])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("docs_dir")
    parser.add_argument("--cpu-type", action="append", choices=CPU_TYPES)
    args = parser.parse_args()
    report(args.docs_dir, cpus=args.cpu_type or CPU_TYPES)


if __name__ == "__main__":
    main()

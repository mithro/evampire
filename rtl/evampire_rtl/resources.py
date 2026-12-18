"""Measure what the chip's RTL costs on gf180mcu: memory bits and logic area.

Memory is the expensive resource on gf180mcu, so every memory is listed on
its own, with two prices for building it:

* as flip-flops: its bits times the area of the smallest flip-flop
  (``dffq_1``). This counts the storage only, not the address decoding and
  multiplexers around it, so it is a lower limit;
* as the foundry's SRAM macros (``gf180mcu_fd_ip_sram``): words of 8 bits
  with one port that either reads or writes, tiled to the memory's depth
  and width. Only memories with one read and one write port are priced
  this way, and their read and write must then never fall in the same
  cycle. A ROM, or a memory with more ports, gets no macro price.

The rest of the design is synthesised with Yosys to the gf180mcu standard
cells, with every memory left out as a black box, which gives the logic's
cell count, flip-flop count and area.

Usage:
  uv run python -m evampire_rtl.resources              # every CPU
  uv run python -m evampire_rtl.resources --check      # also check budgets
  uv run python -m evampire_rtl.resources --docs DIR   # also write CSV tables

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import csv
import dataclasses
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib

from evampire_rtl import chip, deps, pdk
from evampire_rtl.sram import MACRO
from evampire_rtl.soc import CPU_TYPES

RTL_DIR = pathlib.Path(__file__).resolve().parent.parent
BUILD_DIR = RTL_DIR / "build"
BUDGETS = RTL_DIR / "budgets.toml"

# The smallest flip-flop, the price of one bit of storage.
FLOP_CELL = f"{pdk.CELL_LIBRARY}__dffq_1"


@dataclasses.dataclass
class Memory:
    name: str
    depth: int
    width: int
    read_ports: int
    write_ports: int
    clocked_read: bool

    @property
    def bits(self):
        return self.depth * self.width

    @property
    def is_rom(self):
        return self.write_ports == 0

    @property
    def macro_candidate(self):
        """One read and one write port: the macros' single port could serve
        both if they never fall in the same cycle. The macros read on a clock
        edge, so the memory must as well."""
        return (self.read_ports == 1 and self.write_ports == 1
                and self.clocked_read)


def sram_tiling(depth, width, macros):
    """Return ({macro: count}, area_um2) to build depth x width from macros.

    Each column of macros gives 8 bits of width. Down each column, whole
    copies of the deepest macro are used, then the smallest macro that holds
    the remaining words.
    """
    by_depth = sorted(macros.items(), key=lambda m: m[1][0])
    deepest_name, (deepest, _, _) = by_depth[-1]
    columns = math.ceil(width / 8)
    counts = {}
    whole, rest = divmod(depth, deepest)
    if whole:
        counts[deepest_name] = whole * columns
    if rest:
        name = next(n for n, (d, _, _) in by_depth if d >= rest)
        counts[name] = counts.get(name, 0) + columns
    area = sum(n * macros[m][1] * macros[m][2] for m, n in counts.items())
    return counts, area


def _yosys(script, cwd, log):
    """Run the pinned Yosys on a script, in ``cwd``, logging to ``log``.

    The ROM contents are ``.init`` files that the Verilog names without a
    directory, so Yosys must run in the directory that holds them. ABC's
    scratch files go in TMPDIR, which is set to the build directory.
    """
    env = dict(os.environ, TMPDIR=str(cwd))
    yosys = deps.ensure_oss_cad_suite() / "yosys"
    with open(log, "w") as out:
        # The script is named relative to cwd: its path, too, changes the
        # result.
        result = subprocess.run([str(yosys), "-q", "-s", pathlib.Path(script).name],
                                cwd=cwd,
                                env=env, stdout=out, stderr=subprocess.STDOUT)
    if result.returncode != 0:
        raise RuntimeError(f"Yosys failed with {result.returncode}; see {log}")


_SCRIPT = """\
# The cell library, as black boxes with port directions, so that "check"
# sees which nets the mapped cells drive.
read_liberty -lib {liberty}
read_verilog -lib {macro_blackbox}
read_verilog -sv {sources}
hierarchy -top {top}
proc
flatten
opt -purge
memory -nomap
# memory_dff moves a read's output register into the memory but can leave
# the register's cell behind with its outputs cut; opt removes those bits,
# which would otherwise read undriven nets and fail the checks below.
opt -purge
write_json memories.json
# A net driven partly by a memory and partly by constants would become an
# inout port of the black box below, leaving its users undriven. Split nets
# so that each part has a single driver.
splitnets -driver
setattr -set submod "memories" t:$mem_v2
submod
check -assert
blackbox {top}_memories
synth -top {top} -flatten
dfflibmap -liberty {liberty}
abc -liberty {liberty}
opt_clean
check -assert
tee -q -o logic.json stat -json -liberty {liberty}
"""

# Flip-flop and latch cells of the gf180mcu library: dffq, dffrnq, sdffq,
# latq and their variants.
_STORAGE_CELL = re.compile(r"__(s?dff|lat)[a-z]*_\d+$")


def _memories(netlist):
    memories = []
    for module in netlist["modules"].values():
        for name, cell in module["cells"].items():
            if cell["type"] != "$mem_v2":
                continue
            p = cell["parameters"]
            memories.append(Memory(
                name        = cell["attributes"].get("hdlname", name).replace(" ", "."),
                depth       = int(p["SIZE"], 2),
                width       = int(p["WIDTH"], 2),
                read_ports  = int(p["RD_PORTS"], 2),
                write_ports = int(p["WR_PORTS"], 2),
                # One bit per read port, set for a port read on a clock edge.
                clocked_read = "0" not in p["RD_CLK_ENABLE"][-int(p["RD_PORTS"], 2):]))
    return sorted(memories, key=lambda m: (-m.bits, m.name))


def _cell_area(liberty, cell):
    """Return the area of one cell, in square micrometres, from a Liberty file."""
    text = pathlib.Path(liberty).read_text()
    match = re.search(r'\bcell\s*\(\s*"?' + re.escape(cell)
                      + r'"?\s*\)\s*\{[^{}]*?\barea\s*:\s*([0-9.eE+-]+)\s*;', text)
    if not match:
        raise RuntimeError(f"no area for {cell} in {liberty}")
    return float(match.group(1))


def macro_groups(verilog):
    """The SRAM macros of the chip's Verilog, by memory: a dict of a
    memory's name to (rows, lanes). The data SRAM's macros are named
    ``sram_r<row>_b<lane>`` (``sram.py``), the others ``<name>_b<lane>``
    (``ethernet/mac.py``)."""
    found = {}
    for inst in re.findall(rf"\b{MACRO}\s+(\w+)\s*\(", verilog):
        m = re.fullmatch(r"(\w+?)_r(\d+)_b(\d+)", inst) or re.fullmatch(r"(\w+?)()_b(\d+)", inst)
        if m is None:
            raise RuntimeError(f"an SRAM macro named {inst}, which names no memory")
        found.setdefault(m.group(1), set()).add((m.group(2), m.group(3)))
    return {name: (len({r for r, _ in cells}), len({b for _, b in cells}))
            for name, cells in sorted(found.items())}


def measure(cpu_type, build_dir=BUILD_DIR):
    """Build the chip for one CPU and return its resource report as a dict."""
    variant = pdk.ensure_pdk()
    liberty = pdk.cell_liberty(variant)
    macros = pdk.sram_macro_sizes(variant)
    built = chip.build(pathlib.Path(build_dir) / "chip" / cpu_type, cpu_type)
    work = built.gateware_dir
    # Yosys's results depend on the paths it is given, so every file is
    # named relative to the work directory: the sources are copied there by
    # chip.build, and the cell library is linked there.
    cells = work / "cells.lib"
    cells.unlink(missing_ok=True)
    cells.symlink_to(liberty)
    # The SRAM macros are black boxes: their ports, for synthesis.
    blackbox = work / "sram_macro_blackbox.v"
    shutil.copyfile(pdk.sram_blackbox(variant, MACRO), blackbox)
    script = work / "resources.ys"
    script.write_text(_SCRIPT.format(
        sources        = " ".join(str(s) for s in built.sources),
        top            = built.top,
        liberty        = cells.name,
        macro_blackbox = blackbox.name))
    _yosys(script, work, work / "resources.log")

    netlist = json.loads((work / "memories.json").read_text())
    stat = json.loads((work / "logic.json").read_text())
    flop_area = _cell_area(liberty, FLOP_CELL)
    top = stat["modules"][f"\\{built.top}"]
    flops = sum(n for t, n in top["num_cells_by_type"].items()
                if _STORAGE_CELL.search(t))
    # SRAM macros instantiated by the RTL (evampire_rtl.sram) are cells of
    # the synthesised design, not logic.
    macro_count = top["num_cells_by_type"].get(MACRO, 0)

    memories = []
    for m in _memories(netlist):
        entry = {
            "name": m.name, "depth": m.depth, "width": m.width, "bits": m.bits,
            "read_ports": m.read_ports, "write_ports": m.write_ports,
            "rom": m.is_rom,
            "flop_area_um2": round(m.bits * flop_area),
            "sram_macros": None, "sram_area_um2": None}
        if m.macro_candidate:
            counts, area = sram_tiling(m.depth, m.width, macros)
            entry["sram_macros"] = counts
            entry["sram_area_um2"] = round(area)
        memories.append(entry)
    if macro_count:
        depth, width_um, height_um = macros[MACRO.split("__")[1]]
        groups = macro_groups((work / built.sources[-1]).read_text())
        if sum(rows * lanes for rows, lanes in groups.values()) != macro_count:
            raise RuntimeError(f"{macro_count} macros synthesised, but their instance names "
                               f"give {groups}")
        for name, (rows, lanes) in groups.items():
            count = rows * lanes
            bits = count * depth * 8
            memories.append({
                "name": f"{name} ({count} macros)", "depth": rows * depth,
                "width": 8 * lanes, "bits": bits, "read_ports": 1, "write_ports": 1,
                "rom": False, "flop_area_um2": round(bits * flop_area),
                "sram_macros": {MACRO.split("__")[1]: count},
                "sram_area_um2": round(count * width_um * height_um)})
        memories.sort(key=lambda m: (-m["bits"], m["name"]))
    return {
        "cpu_type": cpu_type,
        "pdk_commit": pdk.PDK_COMMIT,
        "liberty": liberty.name,
        "flop_cell_area_um2": flop_area,
        "logic": {"cells": top["num_cells"] - macro_count, "flops": flops,
                  "area_um2": round(float(top["area"]))},
        "memories": memories,
        "ram_bits": sum(m["bits"] for m in memories if not m["rom"]),
        "rom_bits": sum(m["bits"] for m in memories if m["rom"]),
    }


def check_budgets(reports, budgets_path=BUDGETS):
    """Return a list of the budgets that the reports exceed."""
    budgets = tomllib.loads(pathlib.Path(budgets_path).read_text())
    failures = []
    for report in reports:
        budget = budgets[report["cpu_type"]]
        measured = {
            "ram_bits": report["ram_bits"],
            "rom_bits": report["rom_bits"],
            "logic_flops": report["logic"]["flops"],
            "logic_area_um2": report["logic"]["area_um2"],
        }
        for key, value in measured.items():
            if value > budget[key]:
                failures.append(f"{report['cpu_type']}: {key} is {value}, "
                                f"over its budget of {budget[key]}")
    return failures


def write_docs_tables(reports, docs_dir):
    """Write the CSV tables and the area chart that docs/rtl/resources.rst
    includes."""
    docs_dir = pathlib.Path(docs_dir)
    docs_dir.mkdir(parents=True, exist_ok=True)
    (docs_dir / "area.svg").write_text(area_chart(reports))
    with open(docs_dir / "summary.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["CPU", "RAM (bits)", "ROM (bits)", "Logic cells",
                      "Logic flip-flops", "Logic area (mm²)"])
        for r in reports:
            out.writerow([r["cpu_type"], r["ram_bits"], r["rom_bits"],
                          r["logic"]["cells"], r["logic"]["flops"],
                          f"{r['logic']['area_um2'] / 1e6:.3f}"])
    for r in reports:
        with open(docs_dir / f"memories-{r['cpu_type']}.csv", "w", newline="") as f:
            out = csv.writer(f, lineterminator="\n")
            out.writerow(["Memory", "Words × bits", "Bits", "Ports (read, write)",
                          "As flip-flops (mm²)", "As SRAM macros (mm²)"])
            for m in r["memories"]:
                macros = ("—" if m["sram_area_um2"] is None
                          else f"{m['sram_area_um2'] / 1e6:.3f}")
                out.writerow([m["name"], f"{m['depth']} × {m['width']}", m["bits"],
                              f"{m['read_ports']}, {m['write_ports']}",
                              f"{m['flop_area_um2'] / 1e6:.3f}", macros])


def area_breakdown(report):
    """Return (logic, ram, rom) areas in mm² for one CPU.

    Each RAM is priced at the cheaper of flip-flops and SRAM macros, and the
    ROM at flip-flops, the only way of the two to build it.
    """
    ram = rom = 0.0
    for m in report["memories"]:
        prices = [m["flop_area_um2"]]
        if m["sram_area_um2"] is not None:
            prices.append(m["sram_area_um2"])
        if m["rom"]:
            rom += m["flop_area_um2"]
        else:
            ram += min(prices)
    return report["logic"]["area_um2"] / 1e6, ram / 1e6, rom / 1e6


_COLOURS = {"Logic": "#4e79a7", "RAM": "#f28e2b", "ROM": "#bab0ac"}


def area_chart(reports):
    """Return an SVG bar chart of each CPU's logic, RAM and ROM area."""
    rows = [(r["cpu_type"], area_breakdown(r)) for r in reports]
    largest = max(sum(parts) for _, parts in rows)
    # The smallest round step that needs at most 10 ticks to pass the
    # largest bar.
    step = next(s for s in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20, 50)
                if math.ceil(largest / s) <= 10)
    ticks = math.ceil(largest / step)
    scale = 300 / (ticks * step)
    left, top, bar, gap = 80, 30, 26, 16
    height = top + len(rows) * (bar + gap) + 50
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="420" height="{height}" '
           f'viewBox="0 0 420 {height}" font-family="sans-serif" font-size="12">',
           f'<rect width="420" height="{height}" fill="white"/>']
    for i in range(ticks + 1):
        x_mm2 = round(i * step, 1)
        x = left + x_mm2 * scale
        svg.append(f'<line x1="{x:.1f}" y1="{top - 6}" x2="{x:.1f}" '
                   f'y2="{top + len(rows) * (bar + gap) - gap + 6}" stroke="#ddd"/>')
        svg.append(f'<text x="{x:.1f}" y="{top - 10}" text-anchor="middle">{x_mm2:g}</text>')
    for i, (cpu, parts) in enumerate(rows):
        y = top + i * (bar + gap)
        svg.append(f'<text x="{left - 8}" y="{y + bar / 2 + 4}" text-anchor="end">{cpu}</text>')
        x = left
        for (label, colour), value in zip(_COLOURS.items(), parts):
            svg.append(f'<rect x="{x:.1f}" y="{y}" width="{value * scale:.1f}" '
                       f'height="{bar}" fill="{colour}"/>')
            x += value * scale
        svg.append(f'<text x="{x + 6:.1f}" y="{y + bar / 2 + 4}">{sum(parts):.1f}</text>')
    y = top + len(rows) * (bar + gap) + 14
    svg.append(f'<text x="{left + 150}" y="{y}" text-anchor="middle">Area (mm²)</text>')
    x = left
    for label, colour in _COLOURS.items():
        svg.append(f'<rect x="{x}" y="{y + 10}" width="12" height="12" fill="{colour}"/>')
        svg.append(f'<text x="{x + 16}" y="{y + 20}">{label}</text>')
        x += 70
    svg.append("</svg>")
    return "\n".join(svg) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cpu-type", action="append", choices=CPU_TYPES,
                        help="CPU to measure; repeat for several (default: all)")
    parser.add_argument("--check", action="store_true",
                        help=f"fail if a CPU exceeds its budget in {BUDGETS.name}")
    parser.add_argument("--docs", metavar="DIR",
                        help="write the CSV tables for the documentation here")
    args = parser.parse_args()
    reports = [measure(c) for c in (args.cpu_type or CPU_TYPES)]
    out = BUILD_DIR / "resources"
    out.mkdir(parents=True, exist_ok=True)
    for r in reports:
        (out / f"{r['cpu_type']}.json").write_text(json.dumps(r, indent=2) + "\n")
        print(f"{r['cpu_type']}: RAM {r['ram_bits']} bits, ROM {r['rom_bits']} bits, "
              f"logic {r['logic']['cells']} cells, {r['logic']['flops']} flip-flops, "
              f"{r['logic']['area_um2'] / 1e6:.3f} mm²; report in {out}")
    if args.docs:
        write_docs_tables(reports, args.docs)
    if args.check:
        failures = check_budgets(reports)
        for failure in failures:
            print(failure, file=sys.stderr)
        if failures:
            sys.exit(1)


if __name__ == "__main__":
    main()

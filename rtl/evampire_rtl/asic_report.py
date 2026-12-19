"""The results of the LibreLane runs (``evampire_rtl.asic``), for the docs.

Reads ``build/asic/<cpu>/runs/flow/final`` of each core and writes, into the
directory given:

- ``results.csv``: logic, timing at each process corner, and the sign-off
  checks, one column per core;
- ``floorplan.svg``: each core's block, with the SRAM macros and the
  density of its logic cells;
- ``timing.svg``: the setup slack of each core at each process corner.

CI runs the flow for the default core only and does not compare these
files, so they are rewritten by hand after a run of every core, as
``make -C rtl asic`` does.

Usage: uv run python -m evampire_rtl.asic_report [--cpu-type TYPE] DOCS_DIR

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import csv
import json
import pathlib
import re

from evampire_rtl import asic
from evampire_rtl.soc import CPU_TYPES

# The cell classes of LibreLane's metrics that are the design's logic; the
# rest (fill, tap and end-cap cells, the macros) only fill the rows or are
# counted separately.
LOGIC_CLASSES = ("multi_input_combinational_cell", "sequential_cell",
                 "inverter", "buffer", "timing_repair_buffer",
                 "clock_buffer", "clock_inverter", "antenna_cell")

# Process corners, and the names LibreLane gives them for each extraction
# corner (min_, nom_ and max_ wiring).
CORNERS = {"tt": "tt_025C_5v00", "ss": "ss_125C_4v50", "ff": "ff_n40C_5v50"}
CORNER_NAMES = {"tt": "tt, 25 °C, 5.0 V", "ss": "ss, 125 °C, 4.5 V",
                "ff": "ff, −40 °C, 5.5 V"}

# Cells that are not logic, by name, for the density map.
NOT_LOGIC = re.compile(r"__(fill|filltie|endcap|tap)|"
                       + re.escape(asic.MACRO))

BIN_UM = 50  # the density map's squares


def final_dir(cpu, build_dir=asic.BUILD_DIR):
    return pathlib.Path(build_dir) / cpu / "runs" / "flow" / "final"


def worst(metrics, name, corner):
    """The worst value of a metric over the three wiring extractions."""
    return min(metrics[f"{name}__corner:{x}_{CORNERS[corner]}"]
               for x in ("min", "nom", "max"))


# The clocks of the block (asic_data/evampire.sdc): the processor's, the
# three Ethernet clocks, which share their 125 MHz target, and the USB
# serial port's 48 MHz clock.
PROCESSOR_CLOCK = "clk"
ETHERNET_CLOCKS = ("eth_clk125", "eth0_rx_clk", "eth1_rx_clk")
USB_CLOCK = "usb_clk48"


def frequencies(text):
    """The fastest clock, in MHz, of each clock at each corner, from the
    frequencies.rpt of LibreLane's sign-off timing step: a dict of clock
    name to a dict of corner (such as "max_ss_125C_4v50") to MHz."""
    clocks, table = None, {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("┃│").replace("┃", "│").split("│")]
        if cells and cells[0] == "Corner/Clock Name":
            clocks = cells[1:]
            table = {c: {} for c in clocks}
        elif clocks and len(cells) == len(clocks) + 1 and re.match(r"(min|nom|max)_", cells[0]):
            for clock, value in zip(clocks, cells[1:]):
                table[clock][cells[0]] = float(value)
    if not table:
        raise ValueError("no clock table in the frequencies report")
    return table


def fastest(freq, clocks, corner):
    """The fastest clock that every one of ``clocks`` meets at the process
    ``corner``, over the three wiring extractions."""
    return min(freq[c][f"{x}_{CORNERS[corner]}"] for c in clocks for x in ("min", "nom", "max"))


def frequencies_report(cpu, build_dir=asic.BUILD_DIR):
    """frequencies.rpt of the core's last sign-off timing step."""
    steps = sorted((pathlib.Path(build_dir) / cpu / "runs" / "flow").glob("*-openroad-stapostpnr"),
                   key=lambda p: int(p.name.split("-")[0]))
    if not steps:
        raise FileNotFoundError(f"no sign-off timing step in the run of {cpu}")
    return (steps[-1] / "frequencies.rpt").read_text()


def summary(cpu, metrics, freq):
    """One row of results.csv. ``freq`` is what ``frequencies`` returns."""
    cells = sum(metrics[f"design__instance__count__class:{c}"]
                for c in LOGIC_CLASSES)
    area = sum(metrics[f"design__instance__area__class:{c}"]
               for c in LOGIC_CLASSES)
    setup = {c: worst(metrics, "timing__setup__ws", c) for c in CORNERS}
    hold = min(worst(metrics, "timing__hold__ws", c) for c in CORNERS)
    lvs = metrics["design__lvs_error__count"]
    row = {
        "Core": cpu,
        "Logic cells": cells,
        "Flip-flops": metrics["design__instance__count__class:sequential_cell"],
        "Logic area (mm²)": f"{area / 1e6:.3f}",
        "Setup slack tt (ns)": f"{setup['tt']:.2f}",
        "Setup slack ss (ns)": f"{setup['ss']:.2f}",
        "Setup slack ff (ns)": f"{setup['ff']:.2f}",
        "Hold slack (ns)": f"{hold:.2f}",
        # The fastest clock each domain meets; the targets are 50 MHz for
        # the processor and 125 MHz for Ethernet.
        "Processor clock at ss (MHz)": f"{fastest(freq, [PROCESSOR_CLOCK], 'ss'):.1f}",
        "Processor clock at tt (MHz)": f"{fastest(freq, [PROCESSOR_CLOCK], 'tt'):.1f}",
        "Ethernet clocks at ss (MHz)": f"{fastest(freq, ETHERNET_CLOCKS, 'ss'):.1f}",
        "Ethernet clocks at tt (MHz)": f"{fastest(freq, ETHERNET_CLOCKS, 'tt'):.1f}",
        "DRC errors": metrics["klayout__drc_error__count"],
        "LVS errors": lvs,
        "Antenna nets": metrics["antenna__violating__nets"],
        # Over every corner; warnings, not sign-off failures.
        "Max cap pins": metrics["design__max_cap_violation__count"],
        "Max slew pins": metrics["design__max_slew_violation__count"],
    }
    if USB_CLOCK in freq:
        # The target is 48 MHz.
        usb = {f"USB clock at {c} (MHz)": f"{fastest(freq, [USB_CLOCK], c):.1f}"
               for c in ("ss", "tt")}
        keys = list(row)
        at = keys.index("DRC errors")
        row = dict([(k, row[k]) for k in keys[:at]] + list(usb.items())
                   + [(k, row[k]) for k in keys[at:]])
    return row


def logic_bins(def_path):
    """Logic cells per BIN_UM square, from the placed DEF."""
    text = def_path.read_text()
    units = int(re.search(r"UNITS DISTANCE MICRONS (\d+)", text).group(1))
    comps = text[text.index("\nCOMPONENTS"):text.index("\nEND COMPONENTS")]
    bins = {}
    for m in re.finditer(r"^\s*- \S+ (\S+) \+ (?:PLACED|FIXED) \( (\d+) (\d+) \)",
                         comps, re.M):
        if NOT_LOGIC.search(m.group(1)):
            continue
        key = (int(m.group(2)) // units // BIN_UM,
               int(m.group(3)) // units // BIN_UM)
        bins[key] = bins.get(key, 0) + 1
    return bins


def floorplan_svg(panels):
    """``panels`` is a list of (cpu, bins, macro locations)."""
    w, h = asic.DIE
    s = 0.2  # px per µm
    gap, top = 30, 40
    pw, ph = w * s, h * s
    peak = max(max(b.values()) for _, b, _ in panels)
    width = len(panels) * pw + (len(panels) - 1) * gap
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" '
           f'viewBox="0 0 {width:.0f} {ph + top + 80:.0f}" '
           f'width="{width:.0f}" height="{ph + top + 80:.0f}" '
           f'font-family="sans-serif" font-size="14">']
    for i, (cpu, bins, macros) in enumerate(panels):
        x0 = i * (pw + gap)
        out.append(f'<text x="{x0 + pw / 2:.1f}" y="24" text-anchor="middle" '
                   f'font-weight="bold">{cpu}</text>')
        out.append(f'<rect x="{x0:.1f}" y="{top}" width="{pw:.1f}" '
                   f'height="{ph:.1f}" fill="#ffffff" stroke="#000000"/>')
        for (bx, by), n in sorted(bins.items()):
            # SVG's y runs down; the layout's runs up.
            y = top + ph - (by + 1) * BIN_UM * s
            out.append(f'<rect x="{x0 + bx * BIN_UM * s:.1f}" y="{y:.1f}" '
                       f'width="{BIN_UM * s:.1f}" height="{BIN_UM * s:.1f}" '
                       f'fill="#1f6fb4" fill-opacity="{n / peak:.3f}"/>')
        for mx, my in macros:
            mw, mh = asic.MACRO_SIZE
            out.append(f'<rect x="{x0 + mx * s:.1f}" '
                       f'y="{top + ph - (my + mh) * s:.1f}" '
                       f'width="{mw * s:.1f}" height="{mh * s:.1f}" '
                       f'fill="#e8a33d" stroke="#7a4f0e"/>')
        out.append(f'<rect x="{x0:.1f}" y="{top}" width="{pw:.1f}" '
                   f'height="{ph:.1f}" fill="none" stroke="#000000"/>')
    # Scale bar: 500 µm.
    y = top + ph + 30
    out.append(f'<line x1="0" y1="{y}" x2="{500 * s:.0f}" y2="{y}" '
               f'stroke="#000000" stroke-width="3"/>')
    out.append(f'<text x="{500 * s + 8:.0f}" y="{y + 5}">500 µm</text>')
    y += 30
    out.append(f'<rect x="0" y="{y - 12}" width="16" height="16" '
               f'fill="#e8a33d" stroke="#7a4f0e"/>')
    out.append(f'<text x="22" y="{y + 1}">SRAM macro</text>')
    out.append(f'<rect x="140" y="{y - 12}" width="16" height="16" '
               f'fill="#1f6fb4"/>')
    out.append(f'<text x="162" y="{y + 1}">logic cells (darker: denser)</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def timing_svg(rows):
    """Setup slack at each process corner, a group of bars per core."""
    lo = min(-4.0, min(float(r[f"Setup slack {c} (ns)"]) for r in rows for c in CORNERS))
    hi = max(14.0, max(float(r[f"Setup slack {c} (ns)"]) for r in rows for c in CORNERS))
    left, top, plot_h, bar, group_gap = 60, 20, 260, 34, 40
    colours = {"tt": "#1f6fb4", "ss": "#c0392b", "ff": "#2e8b57"}
    group_w = bar * len(CORNERS)
    width = left + len(rows) * (group_w + group_gap) + 10
    height = top + plot_h + 40 + 24 * len(CORNERS)

    def y(v):
        return top + (hi - v) / (hi - lo) * plot_h

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
           f'width="{width}" height="{height}" font-family="sans-serif" font-size="14">']
    for v in range(int(lo // 2 * 2), int(hi) + 1, 2):
        out.append(f'<line x1="{left}" y1="{y(v):.1f}" x2="{width - 10}" y2="{y(v):.1f}" '
                   f'stroke="{"#000000" if v == 0 else "#dddddd"}"/>')
        out.append(f'<text x="{left - 6}" y="{y(v) + 5:.1f}" text-anchor="end">{v}</text>')
    out.append(f'<text x="14" y="{top + plot_h / 2:.0f}" text-anchor="middle" '
               f'transform="rotate(-90 14 {top + plot_h / 2:.0f})">setup slack (ns)</text>')
    for i, r in enumerate(rows):
        x0 = left + group_gap / 2 + i * (group_w + group_gap)
        for j, c in enumerate(CORNERS):
            v = float(r[f"Setup slack {c} (ns)"])
            y0, y1 = sorted((y(0), y(v)))
            out.append(f'<rect x="{x0 + j * bar + 2:.1f}" y="{y0:.1f}" width="{bar - 4}" '
                       f'height="{y1 - y0:.1f}" fill="{colours[c]}"/>')
        out.append(f'<text x="{x0 + group_w / 2:.1f}" y="{top + plot_h + 22}" '
                   f'text-anchor="middle" font-weight="bold">{r["Core"]}</text>')
    for j, c in enumerate(CORNERS):
        ly = top + plot_h + 50 + 24 * j
        out.append(f'<rect x="{left}" y="{ly - 12}" width="16" height="16" fill="{colours[c]}"/>')
        out.append(f'<text x="{left + 22}" y="{ly + 1}">{CORNER_NAMES[c]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def report(docs_dir, cpus=CPU_TYPES, build_dir=asic.BUILD_DIR):
    docs_dir = pathlib.Path(docs_dir)
    docs_dir.mkdir(parents=True, exist_ok=True)
    rows, panels = [], []
    for cpu in cpus:
        final = final_dir(cpu, build_dir)
        rows.append(summary(cpu, json.loads((final / "metrics.json").read_text()),
                            frequencies(frequencies_report(cpu, build_dir))))
        config = json.loads((pathlib.Path(build_dir) / cpu / "config.json").read_text())
        macros = [i["location"] for i in
                  config["MACROS"][asic.MACRO]["instances"].values()]
        top = config["DESIGN_NAME"]
        panels.append((cpu, logic_bins(final / "def" / f"{top}.def"), macros))
    # One column per core, so that the table fits a narrow screen.
    with open(docs_dir / "results.csv", "w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["Result"] + [r["Core"] for r in rows])
        for key in list(rows[0])[1:]:
            writer.writerow([key] + [r[key] for r in rows])
    (docs_dir / "floorplan.svg").write_text(floorplan_svg(panels))
    (docs_dir / "timing.svg").write_text(timing_svg(rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("docs_dir")
    parser.add_argument("--cpu-type", action="append", choices=CPU_TYPES,
                        help="report only this core (repeatable); "
                             "default: every core")
    args = parser.parse_args()
    report(args.docs_dir, cpus=args.cpu_type or CPU_TYPES)


if __name__ == "__main__":
    main()

"""Place and route the chip's RTL on gf180mcu with LibreLane.

The flow runs inside wafer.space's ``gf180mcu-precheck`` image, pinned by its
digest, which holds LibreLane, its tools and the gf180mcuD PDK. ``build``
writes the chip's Verilog (``evampire_rtl.chip``) and a LibreLane
configuration into ``build/asic/<cpu>``; ``run`` runs LibreLane's classic
flow there: synthesis, floorplan, placement, clock tree, routing and the
sign-off checks (DRC, LVS, timing).

The result is a hard block, not yet a chip: its pins are LibreLane's I/O
pins, not pads, and the Ethernet and power blocks are not in it.

The data SRAM is eight ``gf180mcu_fd_ip_sram__sram512x8m8wm1`` macros
(``evampire_rtl.sram``), placed by this module in two rows of four along the
bottom of the block.

Usage: uv run python -m evampire_rtl.asic [--cpu-type TYPE]

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import json
import os
import pathlib
import re
import shutil
import signal
import subprocess

from evampire_rtl import chip
from evampire_rtl.soc import CPU_TYPES
from evampire_rtl.sram import MACRO

IMAGE = ("ghcr.io/wafer-space/gf180mcu-precheck@sha256:"
         "f5b6e2c3c8e307b7aa99b7d4fc8011455fb08390fa61a16033424b3f0671d063")
PDK = "gf180mcuD"
PDK_ROOT = "/workspace/gf180mcu"  # inside the image

BUILD_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "asic"
DATA_DIR = pathlib.Path(__file__).resolve().parent / "asic_data"

# The clock period, in ns: the 50 MHz that chip.py builds the BIOS for.
CLOCK_PERIOD_NS = 1e9 / chip.SYS_CLK_FREQ

# The block, in µm. The macros are 431.86 µm by 484.88 µm (their LEF): the
# data SRAM's two rows of four, then a row for each frame slot, and the
# logic above them.
DIE = (2000, 3200)
MACRO_SIZE = (431.86, 484.88)
MACRO_ORIGIN = (60, 60)
MACRO_GAP = (40, 40)
# Routing keeps this far, in µm, from each macro on Metal3: the macros'
# wide Metal3 power shapes need more space than the router gives an
# ordinary edge (rule M3.2b). Their signal pins are on Metal2.
MACRO_KEEPOUT = 2.0

# The timing corners of the PDK's LibreLane configuration, by the Liberty
# file of the macro that each uses.
MACRO_LIB_CORNERS = {
    "*_tt_025C_5v00": "tt_025C_5v00",
    "*_ss_125C_4v50": "ss_125C_4v50",
    "*_ff_n40C_5v50": "ff_n40C_5v50",
}


def _macro_rows(names):
    """The row and lane of each macro: the data SRAM's
    (``sram_r<row>_b<lane>``) in its own rows, then each other memory's
    (``<memory>_b<lane>``) in a row of its own, in name order."""
    places = {}
    sram_rows = 0
    others = {}
    for name in names:
        m = re.fullmatch(r"sram_r(\d+)_b(\d+)", name)
        if m:
            row, lane = map(int, m.groups())
            places[name] = (row, lane)
            sram_rows = max(sram_rows, row + 1)
            continue
        m = re.fullmatch(r"(\w+?)_b(\d+)", name)
        if m is None:
            raise ValueError(f"an SRAM macro named {name}, which names no memory")
        others.setdefault(m.group(1), []).append((int(m.group(2)), name))
    for i, memory in enumerate(sorted(others)):
        for lane, name in others[memory]:
            places[name] = (sram_rows + i, lane)
    return places


def macro_groups(names):
    """The memories that the macros form, by name: ``sram`` and the
    others' names."""
    return sorted({"sram" if re.fullmatch(r"sram_r\d+_b\d+", n) else
                   re.fullmatch(r"(\w+?)_b\d+", n).group(1) for n in names})


def _macro_instances(names):
    """Place the macros in rows of lanes (``_macro_rows``)."""
    instances = {}
    for name, (row, lane) in sorted(_macro_rows(names).items()):
        x = MACRO_ORIGIN[0] + lane * (MACRO_SIZE[0] + MACRO_GAP[0])
        y = MACRO_ORIGIN[1] + row * (MACRO_SIZE[1] + MACRO_GAP[1])
        if (x + MACRO_SIZE[0] + MACRO_KEEPOUT > DIE[0]
                or y + MACRO_SIZE[1] + MACRO_KEEPOUT > DIE[1]):
            raise ValueError(f"{name} does not fit the {DIE[0]} by {DIE[1]} µm "
                             f"block; make DIE larger for this SRAM size")
        instances[name] = {"location": [round(x, 2), round(y, 2)],
                           "orientation": "N"}
    return instances


def _keepouts(instances):
    """Metal3 routing obstructions round the macros."""
    k = MACRO_KEEPOUT
    return [["Metal3", round(x - k, 2), round(y - k, 2),
             round(x + MACRO_SIZE[0] + k, 2), round(y + MACRO_SIZE[1] + k, 2)]
            for x, y in (i["location"] for i in instances.values())]


# Wires that a core's upstream Verilog uses but never drives. Yosys's first
# check, on the design as read, reports them; optimisation removes them and
# the logic that reads them, and the checks after synthesis find nothing.
# LibreLane can only stop on every check problem or on none, so for these
# cores it is told not to, and check_synthesis() allows only these.
KNOWN_UNDRIVEN = {
    # VexRiscv_Min.v: the compressed-instruction flag of a core without
    # compressed instructions, and the vectored-interrupt mode of mtvec.
    "vexriscv": (r"VexRiscv\.\\IBusSimplePlugin_rspJoin_fetchRsp_isRvc",
                 r"VexRiscv\.\\CsrPlugin_mtvec_mode \[[01]\]"),
}


def check_synthesis(log_path, cpu_type):
    """Return the synthesis check problems that are not allowed: every
    problem of the checks after the first, and those of the first that
    KNOWN_UNDRIVEN does not name."""
    allowed = [re.compile(rf"Warning: Wire {w} is used but has no driver\.")
               for w in KNOWN_UNDRIVEN.get(cpu_type, ())]
    passes = re.split(r"^[\d.]+ Executing CHECK pass[^\n]*\n",
                      pathlib.Path(log_path).read_text(), flags=re.M)[1:]
    if not passes:
        return ["no CHECK pass in the synthesis log"]
    bad = []
    for i, text in enumerate(passes):
        found = re.search(r"Found and reported (\d+) problems", text)
        if found is None:
            bad.append(f"check pass {i + 1} has no count of problems")
            continue
        warnings = re.findall(r"^Warning: .*$", text[:found.start()], re.M)
        if len(warnings) != int(found.group(1)):
            bad.append(f"check pass {i + 1}: {found.group(0)}, but "
                       f"{len(warnings)} warnings")
        for line in warnings:
            if i > 0 or not any(a.fullmatch(line) for a in allowed):
                bad.append(line)
    return bad


# The sign-off metrics of LibreLane's final metrics.json that must be 0.
# LibreLane itself stops on DRC and LVS errors, but only reports antenna
# violations.
SIGNOFF_METRICS = (
    "klayout__drc_error__count",
    "design__lvs_error__count",
    "route__drc_errors",
    "antenna__violating__nets",
    "antenna__violating__pins",
)


def check_signoff(metrics):
    """Return the sign-off metrics that are missing or not 0."""
    return [f"{name} = {metrics.get(name, 'missing')}"
            for name in SIGNOFF_METRICS if metrics.get(name) != 0]


def check_run(work, cpu_type):
    """Return the problems of a finished run that LibreLane does not stop
    on: the synthesis checks (check_synthesis) and the sign-off metrics."""
    flow = pathlib.Path(work) / "runs" / "flow"
    problems = []
    logs = sorted(flow.glob("*-yosys-synthesis/yosys-synthesis.log"))
    if not logs:
        problems.append("no synthesis log in the run")
    for log in logs:
        problems += [f"synthesis check: {p}" for p in check_synthesis(log, cpu_type)]
    metrics = flow / "final" / "metrics.json"
    if not metrics.exists():
        problems.append("no final metrics.json in the run")
    else:
        problems += [f"sign-off: {p}" for p in
                     check_signoff(json.loads(metrics.read_text()))]
    return problems


def config(top, sources, macro_names, cpu_type=None):
    """The LibreLane configuration, as a dict."""
    ref = f"pdk_dir::libs.ref/gf180mcu_fd_ip_sram"
    instances = _macro_instances(macro_names)
    return {
        "DESIGN_NAME": top,
        "VERILOG_FILES": [f"dir::src/{s}" for s in sources],
        # The processor's clock and the three Ethernet clocks, which the
        # constraints (asic_data/evampire.sdc) declare; CLOCK_PERIOD is the
        # processor's.
        "CLOCK_PORT": ["clk", "eth_clk125", "eth0_rx_clk", "eth1_rx_clk", "usb_clk48"],
        "CLOCK_PERIOD": round(CLOCK_PERIOD_NS, 3),
        "PNR_SDC_FILE": "dir::evampire.sdc",
        "SIGNOFF_SDC_FILE": "dir::evampire.sdc",
        "FP_SIZING": "absolute",
        "DIE_AREA": [0, 0, DIE[0], DIE[1]],
        # Cells packed to 60 % rather than 40 %: on the 3.2 mm block at 40 %
        # every run missed 125 MHz on a different few paths, mostly wire
        # (VexRiscv at 119.5 MHz with the CC helpers), and long Metal2 runs
        # broke the antenna rule. At 65 %, with the power port helpers, the
        # placer could not legalise four of VexRiscv's cells after the clock
        # tree; in a trial at 55 % with the CC helpers, VexRiscv missed
        # 125 MHz at the typical corner with the largest wire parasitics
        # (124.4 MHz). At 60 %, with the diodes
        # below, all three cores pass, each above 125 MHz
        # (docs/rtl/asic/results.csv).
        "PL_TARGET_DENSITY_PCT": 60,
        # Repair setup timing after clock-tree synthesis to 0.3 ns, not
        # 0.05 ns, beyond the limit: on the 3.2 mm block the routed wires
        # took PicoRV32's 125 MHz paths up to 0.29 ns over at the typical
        # corner after a repair to 0.05 ns.
        "PL_RESIZER_SETUP_SLACK_MARGIN": 0.3,
        # And hold timing to 0.25 ns, not 0.1 ns: routing took one path of
        # VexRiscv's SPI flash interface 0.04 ns under at the fast corner.
        "PL_RESIZER_HOLD_SLACK_MARGIN": 0.25,
        # Repair setup timing once more after global routing, with the
        # wires' estimated parasitics: on the 3.2 mm block a repair before
        # routing alone left PicoRV32's 125 MHz clock at 120.6 MHz at the
        # typical corner, a different set of paths each run. It aims 0.3 ns
        # inside the limit: at 0.1 ns, VexRiscv with the CC helpers of
        # the USB Type-C port kept one path, mostly wire, at 123.1 MHz.
        "RUN_POST_GRT_RESIZER_TIMING": True,
        "GRT_RESIZER_SETUP_SLACK_MARGIN": 0.3,
        "MACROS": {
            MACRO: {
                "gds": [f"{ref}/gds/{MACRO}.gds"],
                "lef": [f"{ref}/lef/{MACRO}.lef"],
                # Its ports, so that lint and synthesis know the module.
                "vh": [f"{ref}/verilog/{MACRO}__blackbox.v"],
                "lib": {corner: [f"{ref}/lib/{MACRO}__{lib}.lib"]
                        for corner, lib in MACRO_LIB_CORNERS.items()},
                "instances": instances,
            },
        },
        "PDN_MACRO_CONNECTIONS": [
            f"{'sram_r' if g == 'sram' else g + '_b'}.* VDD VSS VDD VSS"
            for g in macro_groups(macro_names)],
        # LibreLane's grid script, which also connects Metal4 straps to the
        # macros' Metal3 power pins (asic_data/pdn_cfg.tcl).
        "PDN_CFG": "dir::pdn_cfg.tcl",
        # Magic's stream-out of the SRAM macros leaves dozens of their
        # internal cells as extra top cells; KLayout's is one clean cell.
        "PRIMARY_GDSII_STREAMOUT_TOOL": "klayout",
        "ROUTING_OBSTRUCTIONS": _keepouts(instances),
        # Repair antennas to 20 % below the limit, not 10 %, in up to five
        # passes: with the defaults one net was left 0.05 % over.
        "GRT_ANTENNA_REPAIR_MARGIN": 20,
        "GRT_ANTENNA_REPAIR_ITERS": 5,
        # The detailed router repairs them again, in up to six passes, not
        # three: on the 3.2 mm block three passes took SERV from 88
        # violations to 10, 3, and left 2.
        "DRT_ANTENNA_REPAIR_ITERS": 6,
        # Diodes beside the sinks of nets longer than 200 µm, placed before
        # routing: without them a net or two was always left, such as SERV's
        # cpu_tx_length1[0] at 1.09 times the limit, a straight Metal2 run
        # to one flip-flop that six repair passes, a 60 % or 80 % repair
        # margin after global routing, or jumpers alone did not fix (the
        # diodes those repairs add join the net above Metal2). At 300 µm one
        # net of VexRiscv was still left at 65 % density, a register of the
        # processor's clock to its synchroniser. At 200 µm they come to
        # about 20 000 diodes on VexRiscv and 22 500 on PicoRV32, about
        # 0.1 mm².
        "RUN_HEURISTIC_DIODE_INSERTION": True,
        "HEURISTIC_ANTENNA_THRESHOLD": 200,
        # Sign-off DRC is KLayout's, the deck the wafer.space precheck runs.
        # Magic's deck flags about 20 000 shapes inside the foundry's SRAM
        # macros that KLayout's passes, and takes 12 minutes to do so.
        "RUN_MAGIC_DRC": False,
        # check_synthesis() checks the synthesis instead, for these cores.
        "ERROR_ON_SYNTH_CHECKS": cpu_type not in KNOWN_UNDRIVEN,
        "meta": {"version": 2},
    }


def build(cpu_type=CPU_TYPES[0], build_dir=BUILD_DIR):
    """Write the chip's Verilog and the LibreLane configuration. Returns the
    work directory."""
    work = pathlib.Path(build_dir).resolve() / cpu_type
    built = chip.build(work / "chip", cpu_type)
    src = work / "src"
    shutil.rmtree(src, ignore_errors=True)
    src.mkdir(parents=True)
    for name in built.sources:
        text = (built.gateware_dir / name).read_text()
        # Memory contents are loaded by file name, from the directory Yosys
        # runs in, which LibreLane chooses; name them by their path in the
        # container instead.
        text = re.sub(r'\$readmemh\("([^"/]+)"',
                      lambda m: f'$readmemh("/work/src/{m.group(1)}"', text)
        (src / name).write_text(text)
    for init in built.gateware_dir.glob("*.init"):
        shutil.copyfile(init, src / init.name)
    top_text = (src / built.sources[-1]).read_text()
    macro_names = sorted(re.findall(rf"\b{MACRO}\s+(\w+)\s*\(", top_text))
    if not macro_names:
        raise RuntimeError("no SRAM macros found in the chip's Verilog")
    for name in ("pdn_cfg.tcl", "evampire.sdc"):
        shutil.copyfile(DATA_DIR / name, work / name)
    (work / "config.json").write_text(
        json.dumps(config(built.top, built.sources, macro_names, cpu_type), indent=2) + "\n")
    return work


def _container_prefix(cpu_type):
    return f"evampire-asic-{cpu_type}-"


def running_flows(cpu_type):
    """The containers of this core's flows that are running. One can
    outlive its client when the client is killed without the chance to
    stop it, and two flows in one work directory spoil each other's
    results, so a run refuses to start while there is one."""
    names = subprocess.run(["docker", "ps", "--format", "{{.Names}}"],
                           capture_output=True, text=True, check=True).stdout.split()
    return [n for n in names if n.startswith(_container_prefix(cpu_type))]


def run(work, log):
    """Run LibreLane's classic flow on ``work`` in the pinned image."""
    # The image's tools need root (its Nix store is root's), so the flow runs
    # as root, with no network, and hands its files back afterwards, as
    # silicon/hvtest/flow.py does. It runs from the image's own directory,
    # where the wrapper of its tools finds the Nix flake that sets them up.
    flow = (f"librelane --manual-pdk --pdk-root {PDK_ROOT} --pdk {PDK} "
            f"--run-tag flow --overwrite /work/config.json")
    own = f"chown -R {os.getuid()}:{os.getgid()} /work"
    # The container outlives a docker client that is killed, so it is named,
    # and stopped if this run is interrupted or terminated.
    name = f"{_container_prefix(pathlib.Path(work).name)}{os.getpid()}"
    cmd = ["docker", "run", "--rm", "--name", name, "--network=none",
           "-v", f"{work}:/work", IMAGE,
           "sh", "-c", f"({flow}); rc=$?; {own}; exit $rc"]

    def terminated(signum, frame):
        raise SystemExit(128 + signum)

    previous = signal.signal(signal.SIGTERM, terminated)
    try:
        with open(log, "w") as out:
            return subprocess.run(cmd, stdout=out, stderr=subprocess.STDOUT).returncode
    except BaseException:
        subprocess.run(["docker", "stop", "-t", "10", name],
                       stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        raise
    finally:
        signal.signal(signal.SIGTERM, previous)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--cpu-type", default=CPU_TYPES[0], choices=CPU_TYPES)
    parser.add_argument("--config-only", action="store_true",
                        help="write the configuration without running the flow")
    parser.add_argument("--print-image", action="store_true",
                        help="print the pinned image's name and exit")
    args = parser.parse_args()
    if args.print_image:
        print(IMAGE)
        return
    if not args.config_only:
        others = running_flows(args.cpu_type)
        if others:
            raise SystemExit(f"a flow of {args.cpu_type} is already running "
                             f"({' '.join(others)}); stop it with docker stop first")
    work = build(args.cpu_type)
    print(f"configuration in {work / 'config.json'}")
    if not args.config_only:
        log = work / "flow.log"
        code = run(work, log)
        problems = check_run(work, args.cpu_type)
        for line in problems:
            print(line)
        if problems and code == 0:
            code = 1
        print(f"LibreLane exited with {code}; log in {log}")
        raise SystemExit(code)


if __name__ == "__main__":
    main()

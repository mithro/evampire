"""The gf180mcu PDK files that the resource report and the ASIC flow read.

``ciel`` downloads the PDK at the commit that wafer.space's flow uses (the
``PDK_COMMIT`` of its gf180mcu-precheck repository), with only the libraries
named in ``LIBRARIES``. The download is about 2 GB and lands in
``rtl/build/pdk``, shared by every build.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import re
import subprocess
import sys

PDK_COMMIT = "18519922fbe66f4bb44388c662ab9bb1daa19f53"
PDK_VARIANT = "gf180mcuD"

# The 7-track 5 V standard cells, which LibreLane uses for gf180mcuD by
# default, and the foundry's SRAM macros.
CELL_LIBRARY = "gf180mcu_fd_sc_mcu7t5v0"
SRAM_LIBRARY = "gf180mcu_fd_ip_sram"
LIBRARIES = (CELL_LIBRARY, SRAM_LIBRARY)

# The typical corner. Cell areas are the same at every corner; only timing
# and power differ.
CORNER = "tt_025C_5v00"

PDK_ROOT = pathlib.Path(__file__).resolve().parent.parent / "build" / "pdk"

# The foundry's SRAM macros: words of 8 bits, one read/write port, with a
# write mask ("m8wm1").
SRAM_MACROS = ("sram64x8m8wm1", "sram128x8m8wm1", "sram256x8m8wm1", "sram512x8m8wm1")


def ensure_pdk(pdk_root=PDK_ROOT):
    """Download the PDK libraries once and return the variant's directory."""
    pdk_root = pathlib.Path(pdk_root).resolve()
    variant = pdk_root / PDK_VARIANT
    if _missing(variant):
        cmd = [sys.executable, "-m", "ciel", "enable",
               "--pdk-family", "gf180mcu", "--pdk-root", str(pdk_root)]
        for library in LIBRARIES:
            cmd += ["-l", library]
        subprocess.run(cmd + [PDK_COMMIT], check=True)
    missing = _missing(variant)
    if missing:
        raise RuntimeError(f"ciel did not install {', '.join(map(str, missing))}")
    return variant


def _missing(variant):
    """The files this module reads that are not there yet."""
    needed = [cell_liberty(variant)] + [_sram_lef(variant, m) for m in SRAM_MACROS]
    return [f for f in needed if not f.is_file()]


def _sram_lef(variant, macro):
    return (pathlib.Path(variant) / "libs.ref" / SRAM_LIBRARY / "lef"
            / f"{SRAM_LIBRARY}__{macro}.lef")


def cell_liberty(variant):
    return (pathlib.Path(variant) / "libs.ref" / CELL_LIBRARY / "lib"
            / f"{CELL_LIBRARY}__{CORNER}.lib")


def sram_blackbox(variant, macro):
    """The Verilog black box of a macro: its ports, without its behaviour."""
    return (pathlib.Path(variant) / "libs.ref" / SRAM_LIBRARY / "verilog"
            / f"{macro}__blackbox.v")


def sram_macro_sizes(variant):
    """Return {macro name: (depth, width_um, height_um)} from the macros' LEF."""
    sizes = {}
    for macro in SRAM_MACROS:
        lef = _sram_lef(variant, macro).read_text()
        match = re.search(r"^\s*SIZE\s+([0-9.]+)\s+BY\s+([0-9.]+)\s*;", lef, re.M)
        if not match:
            raise RuntimeError(f"no SIZE in the LEF of {macro}")
        depth = int(re.match(r"sram(\d+)x8", macro).group(1))
        sizes[macro] = (depth, float(match.group(1)), float(match.group(2)))
    return sizes

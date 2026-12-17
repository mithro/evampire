"""Build evampire's firmware, in C or in Rust, for a LiteX build of the SoC.

Both firmwares carry out the port speed policy over MDIO (``rtl/firmware``,
docs/rtl/firmware.rst). The BIOS boots one from the SPI flash at
``FIRMWARE_OFFSET``, where it runs in place: ``image`` puts in front of it
the header that the BIOS's ``flashboot`` checks, its length and its CRC-32.

Each build reads the LiteX build's software tree, so the SoC's first build
pass (which writes the headers, ``csr.json`` and the libraries) comes first:

* ``build_c`` runs ``firmware/c/Makefile`` there, with LiteX's compiler
  flags, its crt0 for the processor core, and its C library.
* ``build_rust`` runs ``cargo`` with the pinned Rust release
  (``deps.ensure_rust``), with the register addresses written from
  ``csr.json`` into ``csr.rs``.

SPDX-License-Identifier: Apache-2.0
"""

import json
import pathlib
import re
import shutil
import struct
import subprocess
import zlib

from evampire_rtl import deps
from evampire_rtl.soc import PROGRAM_OFFSET, PROGRAM_SIZE, SPIFLASH_ORIGIN

SOURCE_DIR = pathlib.Path(__file__).resolve().parent.parent / "firmware"
LANGUAGES = ("c", "rust")

# The firmware's place in the SPI flash: after the BIOS.
FIRMWARE_OFFSET = PROGRAM_OFFSET + PROGRAM_SIZE
FIRMWARE_SIZE = 0x10000
FIRMWARE_ADDRESS = SPIFLASH_ORIGIN + FIRMWARE_OFFSET
HEADER_SIZE = 8

# The registers the Rust firmware uses, by their names in csr.json.
RUST_CSRS = ("uart_rxtx", "uart_txfull", "ethphy_mdio_w", "ethphy_mdio_r",
             "ethernet_control", "ethernet_cpu_rx_address", "ethernet_cpu_rx_mask",
             "ethernet_cpu_rx_status", "ethernet_cpu_rx_data", "ethernet_cpu_rx_release",
             "ethernet_cpu_tx_data", "ethernet_cpu_tx_control", "ethernet_cpu_tx_start",
             "ethernet_cpu_tx_status")


def boot_firmware(soc):
    """Make the BIOS of ``soc`` boot the firmware from the flash at once,
    without first waiting for a program over the UART."""
    soc.add_constant("FLASH_BOOT_ADDRESS", FIRMWARE_ADDRESS)
    soc.add_constant("SERIAL_BOOT_DISABLE")


def image(code):
    """``code`` with the header the BIOS checks before it boots it."""
    if len(code) + HEADER_SIZE > FIRMWARE_SIZE:
        raise RuntimeError(f"the firmware is {len(code)} bytes, more than the "
                           f"{FIRMWARE_SIZE - HEADER_SIZE} set aside in the flash")
    return struct.pack("<II", len(code), zlib.crc32(code)) + code


def _regions(software_dir, out_dir):
    """Write ``firmware_regions.ld``: the firmware's place in the flash, and
    the SRAM of the build's ``regions.ld``."""
    text = (software_dir / "include" / "generated" / "regions.ld").read_text()
    sram = re.search(r"^\s*sram\s*:\s*ORIGIN\s*=\s*(0x[0-9a-fA-F]+),\s*LENGTH\s*=\s*(0x[0-9a-fA-F]+)",
                     text, re.M)
    if sram is None:
        raise RuntimeError("no sram region in the build's regions.ld")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "firmware_regions.ld").write_text(
        "MEMORY {\n"
        f"\tflash : ORIGIN = 0x{FIRMWARE_ADDRESS + HEADER_SIZE:08x}, "
        f"LENGTH = 0x{FIRMWARE_SIZE - HEADER_SIZE:08x}\n"
        f"\tsram : ORIGIN = {sram.group(1)}, LENGTH = {sram.group(2)}\n"
        "}\n")


def _run(cmd, log, env=None, cwd=None):
    with open(log, "w") as out:
        result = subprocess.run(cmd, stdout=out, stderr=subprocess.STDOUT, env=env, cwd=cwd)
    if result.returncode != 0:
        raise RuntimeError(f"{cmd[0]} failed ({result.returncode}); log in {log}")


def build_c(build_dir):
    """Build the C firmware for the LiteX build in ``build_dir``. Returns its
    code, without the header."""
    deps.ensure_all()
    software = pathlib.Path(build_dir).resolve() / "software"
    work = software / "firmware-c"
    _regions(software, work)
    _run(["make", "-C", str(work), "-f", str(SOURCE_DIR / "c" / "Makefile"),
          f"BUILDINC_DIRECTORY={software / 'include'}", f"SRC_DIR={SOURCE_DIR / 'c'}"],
         work / "build.log")
    return (work / "firmware.bin").read_bytes()


def _csr_rs(csr_json, path):
    """Write the Rust constants of the registers that the firmware uses."""
    registers = json.loads(pathlib.Path(csr_json).read_text())["csr_registers"]
    lines = ["// Register addresses, from the LiteX build's csr.json.\n"]
    for name in RUST_CSRS:
        lines.append(f"pub const {name.upper()}: usize = 0x{registers[name]['addr']:08x};\n")
    path.write_text("".join(lines))


def build_rust(build_dir):
    """Build the Rust firmware for the LiteX build in ``build_dir``, whose
    ``csr.json`` gives the register addresses. Returns its code, without
    the header."""
    build_dir = pathlib.Path(build_dir).resolve()
    software = build_dir / "software"
    work = software / "firmware-rust"
    _regions(software, work)
    _csr_rs(build_dir / "csr.json", work / "csr.rs")
    env = deps.ensure_rust()
    env["CARGO_TARGET_DIR"] = str(work / "target")
    env["EVAMPIRE_CSR_RS"] = str(work / "csr.rs")
    env["RUSTFLAGS"] = " ".join([
        f"-C link-arg=-T{SOURCE_DIR / 'rust' / 'link.ld'}",
        f"-C link-arg=-L{work}",
    ])
    _run(["cargo", "build", "--release", "--locked", "--bin", "firmware",
          "--target", deps.RUST_TARGET,
          "--manifest-path", str(SOURCE_DIR / "rust" / "Cargo.toml")],
         work / "build.log", env=env)
    elf = work / "target" / deps.RUST_TARGET / "release" / "firmware"
    objcopy = shutil.which(f"{deps.GCC_TRIPLE}-objcopy")
    if objcopy is None:
        deps.ensure_riscv_gcc()
        objcopy = shutil.which(f"{deps.GCC_TRIPLE}-objcopy")
    _run([objcopy, "-O", "binary", str(elf), str(work / "firmware.bin")], work / "objcopy.log")
    return (work / "firmware.bin").read_bytes()


def build(build_dir, language):
    """The firmware in ``language`` ("c" or "rust") as the BIOS boots it."""
    builders = {"c": build_c, "rust": build_rust}
    return image(builders[language](build_dir))

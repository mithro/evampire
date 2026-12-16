"""Fetch the tools and sources that the pinned Python packages do not carry.

These are downloaded into ``rtl/build/deps``, once, and shared by every
build:

* picolibc, the C library of the LiteX BIOS. The LiteX packages are pinned
  to source archives of single commits (see ``pyproject.toml``), so they
  install without git. An archive has no git submodules, and
  ``pythondata-software-picolibc`` keeps picolibc in one, so its ``data``
  directory installs empty. The package records the picolibc commit it was
  made from, so that commit is downloaded and the package pointed at it.
* the RISC-V GCC, the xPack build of ``riscv-none-elf-gcc``. The ROM holds
  the compiled BIOS, so the ROM's size, which the resource report measures,
  depends on the compiler. Pinning one compiler gives the same ROM on every
  machine, whatever GCC the system has.
* the OSS CAD Suite, for the Yosys and ABC that the resource report
  synthesises with, the same build on every machine.

Each archive is unpacked into a temporary directory and renamed into place,
so an interrupted run never leaves a partial tree that a later run would
take for a complete one.

SPDX-License-Identifier: Apache-2.0
"""

import hashlib
import os
import pathlib
import shutil
import tarfile
import tempfile
import urllib.request

import pythondata_software_picolibc

PICOLIBC_URL = "https://github.com/litex-hub/picolibc/archive/{commit}.tar.gz"

# The xPack GNU RISC-V Embedded GCC, with the SHA-256 that its release
# publishes beside the archive.
GCC_VERSION = "15.2.0-1"
GCC_TRIPLE = "riscv-none-elf"
GCC_URL = ("https://github.com/xpack-dev-tools/riscv-none-elf-gcc-xpack/releases/"
           f"download/v{GCC_VERSION}/xpack-riscv-none-elf-gcc-{GCC_VERSION}-linux-x64.tar.gz")
GCC_SHA256 = "aaaa8060c914851a3e5ee1ba82cc3d6f80972f90638a05c6e823a37557a33758"

# YosysHQ's OSS CAD Suite, a dated build of Yosys, ABC, nextpnr and the other
# open-source FPGA and ASIC tools, with the SHA-256 that GitHub publishes for
# the release asset. Native builds: the WebAssembly Yosys from PyPI crashed
# without a message inside ABC on some designs.
OSS_CAD_SUITE_DATE = "2026-12-15"
OSS_CAD_SUITE_URL = ("https://github.com/YosysHQ/oss-cad-suite-build/releases/download/"
                     f"{OSS_CAD_SUITE_DATE}/oss-cad-suite-linux-x64-"
                     f"{OSS_CAD_SUITE_DATE.replace('-', '')}.tgz")
OSS_CAD_SUITE_SHA256 = "e50876177d6f86a6c8b732105e4ea8e59b0516038860732548d824c2e0a88acc"

# Where downloads go: rtl/build/deps, shared by every build.
DEPS_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "deps"

# Seconds to wait for the server before giving up, so that a stalled
# download fails instead of hanging a CI job.
DOWNLOAD_TIMEOUT = 120

# A file that every picolibc tree has, to tell a complete tree from an empty
# or half-extracted one.
_PICOLIBC_MARKER = "libc/stdio/printf.c"
_GCC_MARKER = f"bin/{GCC_TRIPLE}-gcc"


def _fetch(url, deps, top, marker, sha256=None, name=None, extract_filter="data"):
    """Download ``url``, a .tar.gz whose top directory is ``top``, into
    ``deps/name`` (``name`` defaults to ``top``), unless the marker file is
    already there."""
    target = deps / (name or top)
    if (target / marker).is_file():
        return target
    deps.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=deps) as scratch:
        scratch = pathlib.Path(scratch)
        archive = scratch / "archive.tar.gz"
        digest = hashlib.sha256()
        with urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT) as response, \
                open(archive, "wb") as out:
            while chunk := response.read(1 << 20):
                digest.update(chunk)
                out.write(chunk)
        if sha256 is not None and digest.hexdigest() != sha256:
            raise RuntimeError(f"{url} has SHA-256 {digest.hexdigest()}, "
                               f"expected {sha256}")
        with tarfile.open(archive) as tar:
            tar.extractall(scratch, filter=extract_filter)
        unpacked = scratch / top
        if not (unpacked / marker).is_file():
            raise RuntimeError(f"the archive {url} did not contain {top}/{marker}")
        try:
            unpacked.rename(target)
        except OSError:
            # Another build renamed its copy into place first.
            if not (target / marker).is_file():
                raise
    return target


def ensure_picolibc(deps_dir=DEPS_DIR):
    """Make ``pythondata_software_picolibc.data_location`` hold picolibc.

    Uses the installed data when it is complete, otherwise the recorded
    commit, downloaded once. Returns the directory used.
    """
    if (pathlib.Path(pythondata_software_picolibc.data_location)
            / _PICOLIBC_MARKER).is_file():
        return pythondata_software_picolibc.data_location
    commit = pythondata_software_picolibc.data_git_hash
    target = _fetch(PICOLIBC_URL.format(commit=commit),
                    pathlib.Path(deps_dir).resolve(),
                    f"picolibc-{commit}", _PICOLIBC_MARKER)
    # LiteX's builder looks the package up with importlib, which returns this
    # same module object, so it sees the new location.
    pythondata_software_picolibc.data_location = str(target)
    return str(target)


def ensure_riscv_gcc(deps_dir=DEPS_DIR):
    """Download the pinned RISC-V GCC once and make LiteX use it.

    Puts its ``bin`` first on PATH and names its triple in
    ``LITEX_ENV_CC_TRIPLE``, which LiteX tries before any other. Both are
    inherited by the ``make`` that builds the BIOS. Returns the ``bin``
    directory.
    """
    target = _fetch(GCC_URL, pathlib.Path(deps_dir).resolve(),
                    f"xpack-riscv-none-elf-gcc-{GCC_VERSION}", _GCC_MARKER,
                    sha256=GCC_SHA256)
    bin_dir = str(target / "bin")
    path = os.environ.get("PATH", "").split(os.pathsep)
    if path[0] != bin_dir:
        os.environ["PATH"] = os.pathsep.join([bin_dir] + path)
    os.environ["LITEX_ENV_CC_TRIPLE"] = GCC_TRIPLE
    return bin_dir


def ensure_oss_cad_suite(deps_dir=DEPS_DIR):
    """Download the pinned OSS CAD Suite once and return its ``bin``
    directory. Its programs are wrappers that set up their own libraries,
    so they are run by path, without changing PATH."""
    # The archive holds symbolic links between its own files, which the
    # "data" filter refuses; "tar" still keeps every file inside the target.
    target = _fetch(OSS_CAD_SUITE_URL, pathlib.Path(deps_dir).resolve(),
                    "oss-cad-suite", "bin/yosys", sha256=OSS_CAD_SUITE_SHA256,
                    name=f"oss-cad-suite-{OSS_CAD_SUITE_DATE}", extract_filter="tar")
    return target / "bin"


def make_reproducible():
    """Keep the date and the git revision of the checkout out of the BIOS.

    The BIOS prints the date it was built (``__DATE__``, ``__TIME__``) and
    the git revision that LiteX finds above its package directory, which in
    ``rtl/.venv`` is this repository's own commit. Both would make the ROM
    differ between machines and commits. GCC takes the date from
    ``SOURCE_DATE_EPOCH``, here the start of 2026, and a git ceiling at the
    directory above LiteX's package stops git finding a repository, so LiteX
    prints "--------".
    """
    import litex
    os.environ["SOURCE_DATE_EPOCH"] = str(SOURCE_DATE_EPOCH)
    os.environ["GIT_CEILING_DIRECTORIES"] = str(
        pathlib.Path(litex.__file__).resolve().parent.parent)


# 2026-01-01T00:00:00Z.
SOURCE_DATE_EPOCH = 1767225600


def ensure_all(deps_dir=DEPS_DIR):
    """Everything a build needs: picolibc, the RISC-V GCC, and an environment
    in which the BIOS comes out the same on every machine."""
    ensure_picolibc(deps_dir)
    ensure_riscv_gcc(deps_dir)
    make_reproducible()

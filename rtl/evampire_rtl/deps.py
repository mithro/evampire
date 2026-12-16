"""Fetch the tools and sources that the pinned Python packages do not carry.

Two things are downloaded into ``rtl/build/deps``, once, and shared by every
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

# Where downloads go: rtl/build/deps, shared by every build.
DEPS_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "deps"

# Seconds to wait for the server before giving up, so that a stalled
# download fails instead of hanging a CI job.
DOWNLOAD_TIMEOUT = 120

# A file that every picolibc tree has, to tell a complete tree from an empty
# or half-extracted one.
_PICOLIBC_MARKER = "libc/stdio/printf.c"
_GCC_MARKER = f"bin/{GCC_TRIPLE}-gcc"


def _fetch(url, deps, top, marker, sha256=None):
    """Download ``url``, a .tar.gz whose top directory is ``top``, into
    ``deps/top``, unless ``deps/top/marker`` already exists."""
    target = deps / top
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
            tar.extractall(scratch, filter="data")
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


def ensure_all(deps_dir=DEPS_DIR):
    """Everything a build needs: picolibc and the RISC-V GCC."""
    ensure_picolibc(deps_dir)
    ensure_riscv_gcc(deps_dir)

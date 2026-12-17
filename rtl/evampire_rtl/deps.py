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
* the Rust toolchain of the Rust firmware, one pinned release, through
  rustup.

Each archive is unpacked into a temporary directory and renamed into place,
so an interrupted run never leaves a partial tree that a later run would
take for a complete one.

SPDX-License-Identifier: Apache-2.0
"""

import hashlib
import os
import pathlib
import shutil
import subprocess
import sys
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

# openXC7, the open-source place and route for Xilinx 7-series FPGAs:
# nextpnr-xilinx, the Project X-Ray tools and their database, as the snap
# package of its latest release (the SHA-256 is of the file downloaded on
# 2026-12-16). The snap is a squashfs image; it is unpacked, not installed.
OPENXC7_VERSION = "0.8.2"
OPENXC7_URL = ("https://github.com/openXC7/openXC7-snap/releases/download/"
               f"{OPENXC7_VERSION}/openxc7_{OPENXC7_VERSION}_amd64.snap")
OPENXC7_SHA256 = "6b2e07ce99ef33d3a4e41e2fd2eb916f26bb0ece34a97216ed840a0032e98587"

# The snap's programs name the snap's own loader, which exists only under
# snapd, as their interpreter. They run on the host's loader with the snap's
# libraries, so each is started through a wrapper.
_OPENXC7_NATIVE = """#!/bin/sh
root="$(dirname "$(readlink -f "$0")")/../root"
exec /lib64/ld-linux-x86-64.so.2 \\
    --library-path "$root/usr/lib/x86_64-linux-gnu:$root/lib/x86_64-linux-gnu" \\
    "$root/usr/bin/{tool}" "$@"
"""
# Its Python programs run on the snap's Python, with the snap's packages.
_OPENXC7_PYTHON = """#!/bin/sh
root="$(dirname "$(readlink -f "$0")")/../root"
PYTHONPATH="$root/usr/lib/python3/dist-packages:$root/lib/python3.8/site-packages:$root/opt/prjxray" \\
PYTHONNOUSERSITE=1 \\
exec /lib64/ld-linux-x86-64.so.2 \\
    --library-path "$root/usr/lib/x86_64-linux-gnu:$root/lib/x86_64-linux-gnu" \\
    "$root/usr/bin/python3.8" -c 'import sys; from {module} import main; sys.exit(main())' "$@"
"""
_OPENXC7_NATIVE_TOOLS = ("nextpnr-xilinx", "bbasm", "xc7frames2bit")
_OPENXC7_PYTHON_TOOLS = {"fasm2frames": "utils.fasm2frames"}

# Where downloads go: rtl/build/deps, shared by every build.
DEPS_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "deps"

# Seconds to wait for the server before giving up, so that a stalled
# download fails instead of hanging a CI job.
DOWNLOAD_TIMEOUT = 120

# A file that every picolibc tree has, to tell a complete tree from an empty
# or half-extracted one.
_PICOLIBC_MARKER = "libc/stdio/printf.c"
_GCC_MARKER = f"bin/{GCC_TRIPLE}-gcc"


def _fetch(url, deps, top, marker, sha256=None, name=None):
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


def ensure_oss_cad_suite(deps_dir=DEPS_DIR):
    """Download the pinned OSS CAD Suite once and return its ``bin``
    directory. Its programs are wrappers that set up their own libraries,
    so they are run by path, without changing PATH."""
    target = _fetch(OSS_CAD_SUITE_URL, pathlib.Path(deps_dir).resolve(),
                    "oss-cad-suite", "bin/yosys", sha256=OSS_CAD_SUITE_SHA256,
                    name=f"oss-cad-suite-{OSS_CAD_SUITE_DATE}")
    return target / "bin"


def _download(url, dest, sha256):
    """Download ``url`` to ``dest``, checking its SHA-256."""
    digest = hashlib.sha256()
    with urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT) as response, \
            open(dest, "wb") as out:
        while chunk := response.read(1 << 20):
            digest.update(chunk)
            out.write(chunk)
    if digest.hexdigest() != sha256:
        raise RuntimeError(f"{url} has SHA-256 {digest.hexdigest()}, expected {sha256}")


def ensure_openxc7(deps_dir=DEPS_DIR):
    """Download and unpack the pinned openXC7 snap once. Returns its
    directory, which holds ``bin`` (wrappers for its programs) and ``root``
    (the snap's files)."""
    deps = pathlib.Path(deps_dir).resolve()
    target = deps / f"openxc7-{OPENXC7_VERSION}"
    marker = target / "bin" / "nextpnr-xilinx"
    if marker.is_file():
        return target
    deps.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=deps) as scratch:
        scratch = pathlib.Path(scratch)
        snap = scratch / "openxc7.snap"
        _download(OPENXC7_URL, snap, OPENXC7_SHA256)
        tree = scratch / "openxc7"
        tree.mkdir()
        with open(scratch / "unsquashfs.log", "w") as log:
            subprocess.run(["unsquashfs", "-n", "-f", "-d", str(tree / "root"), str(snap)],
                           check=True, stdout=log, stderr=subprocess.STDOUT)
        snap.unlink()
        bin_dir = tree / "bin"
        bin_dir.mkdir()
        for tool in _OPENXC7_NATIVE_TOOLS:
            (bin_dir / tool).write_text(_OPENXC7_NATIVE.format(tool=tool))
        for tool, module in _OPENXC7_PYTHON_TOOLS.items():
            (bin_dir / tool).write_text(_OPENXC7_PYTHON.format(module=module))
        for wrapper in bin_dir.iterdir():
            wrapper.chmod(0o755)
        try:
            tree.rename(target)
        except OSError:
            if not marker.is_file():
                raise
    return target


def ensure_chipdb(part, deps_dir=DEPS_DIR):
    """Build nextpnr-xilinx's chip database for ``part`` (a Project X-Ray
    part name such as ``xc7a200tfbg484-3``) once, from the X-Ray database in
    the snap. Returns the directory that holds it, named as LiteX looks it
    up: the part without its speed grade, ``xc7a200tfbg484.bin``."""
    openxc7 = ensure_openxc7(deps_dir)
    chipdb_dir = pathlib.Path(deps_dir).resolve() / f"chipdb-{OPENXC7_VERSION}"
    target = chipdb_dir / (part.rsplit("-", 1)[0] + ".bin")
    if target.is_file():
        return chipdb_dir
    chipdb_dir.mkdir(parents=True, exist_ok=True)
    nextpnr = openxc7 / "root" / "opt" / "nextpnr-xilinx"
    with tempfile.TemporaryDirectory(dir=chipdb_dir) as scratch:
        scratch = pathlib.Path(scratch)
        bba, out = scratch / "chipdb.bba", scratch / "chipdb.bin"
        with open(chipdb_dir / f"{part}.log", "w") as log:
            # bbaexport.py needs only the standard library.
            subprocess.run([sys.executable, str(nextpnr / "python" / "bbaexport.py"),
                            "--device", part, "--bba", str(bba)],
                           check=True, stdout=log, stderr=subprocess.STDOUT)
            subprocess.run([str(openxc7 / "bin" / "bbasm"), "-l", str(bba), str(out)],
                           check=True, stdout=log, stderr=subprocess.STDOUT)
        out.rename(target)
    return chipdb_dir


def prjxray_db(deps_dir=DEPS_DIR):
    """The Project X-Ray database in the openXC7 snap."""
    return (ensure_openxc7(deps_dir) / "root" / "opt" / "nextpnr-xilinx"
            / "external" / "prjxray-db")


def fpga_env(part, deps_dir=DEPS_DIR):
    """Set up the environment in which LiteX's ``openxc7`` toolchain builds
    for ``part``: the openXC7 programs and the pinned Yosys first on PATH,
    and the chip and X-Ray databases in ``CHIPDB`` and ``PRJXRAY_DB_DIR``.

    Yosys comes from the OSS CAD Suite through a script in a directory of its
    own, so that the suite's other programs do not take the place of the
    system's on PATH."""
    deps = pathlib.Path(deps_dir).resolve()
    openxc7 = ensure_openxc7(deps)
    yosys_dir = deps / "fpga-bin"
    yosys_dir.mkdir(parents=True, exist_ok=True)
    # A script, not a link: the suite's wrapper finds its libraries from the
    # path it is started by.
    wrapper = yosys_dir / "yosys"
    text = f'#!/bin/sh\nexec "{ensure_oss_cad_suite(deps) / "yosys"}" "$@"\n'
    if not wrapper.is_file() or wrapper.read_text() != text:
        # Renamed into place, so that a build running beside this one never
        # finds it missing or half written.
        written = yosys_dir / f"yosys.{os.getpid()}"
        written.write_text(text)
        written.chmod(0o755)
        written.replace(wrapper)
    path = os.environ.get("PATH", "").split(os.pathsep)
    for d in (str(yosys_dir), str(openxc7 / "bin")):
        if d not in path:
            path.insert(0, d)
    os.environ["PATH"] = os.pathsep.join(path)
    os.environ["CHIPDB"] = str(ensure_chipdb(part, deps))
    os.environ["PRJXRAY_DB_DIR"] = str(prjxray_db(deps))


# The Rust toolchain of the Rust firmware (rtl/firmware/rust): rustup, pinned
# by its checksum, installs one pinned release with the standard library for
# the processor's instruction set. rustup checks every component it fetches
# against the release's manifest.
RUSTUP_VERSION = "1.29.3"
RUSTUP_URL = ("https://static.rust-lang.org/rustup/archive/{version}/"
              "x86_64-unknown-linux-gnu/rustup-init")
RUSTUP_SHA256 = "b1c8cb14e30889e7e2999e6b69e62d9e9b9ffc0f4df8180564d306d9680e6c55"
RUST_VERSION = "1.100.1"
RUST_TARGET = "riscv32i-unknown-none-elf"


def rust_env(deps_dir=DEPS_DIR):
    """The environment in which ``cargo`` runs the pinned toolchain."""
    root = pathlib.Path(deps_dir).resolve() / f"rust-{RUST_VERSION}"
    env = dict(os.environ)
    env["RUSTUP_HOME"] = str(root / "rustup")
    env["CARGO_HOME"] = str(root / "cargo")
    env["RUSTUP_TOOLCHAIN"] = RUST_VERSION
    env["PATH"] = str(root / "cargo" / "bin") + os.pathsep + env.get("PATH", "")
    return env


def ensure_rust(deps_dir=DEPS_DIR):
    """Install the pinned Rust release once, with the standard library of
    ``RUST_TARGET``. Returns the environment that ``rust_env`` gives."""
    deps = pathlib.Path(deps_dir).resolve()
    target = deps / f"rust-{RUST_VERSION}"
    marker = target / "ready"
    if marker.is_file():
        return rust_env(deps_dir)
    deps.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(target, ignore_errors=True)
    target.mkdir()
    init = target / "rustup-init"
    _download(RUSTUP_URL.format(version=RUSTUP_VERSION), init, RUSTUP_SHA256)
    init.chmod(0o755)
    env = rust_env(deps_dir)
    with open(target / "install.log", "w") as log:
        subprocess.run([str(init), "-y", "--no-modify-path", "--profile", "minimal",
                        "--default-toolchain", RUST_VERSION, "--target", RUST_TARGET],
                       check=True, env=env, stdout=log, stderr=subprocess.STDOUT)
    init.unlink()
    marker.write_text(RUST_VERSION + "\n")
    return env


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

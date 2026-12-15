"""Fetch the parts of LiteX's data packages that their source archives lack.

The LiteX packages are pinned to source archives of single commits (see
``pyproject.toml``), so they install without git. An archive has no git
submodules, and ``pythondata-software-picolibc`` keeps picolibc in one, so its
``data`` directory installs empty. The package records the picolibc commit
it was made from, so this module downloads an archive of that commit into
rtl/build/deps and points the package at it.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import shutil
import tarfile
import tempfile
import urllib.request

import pythondata_software_picolibc

PICOLIBC_URL = "https://github.com/litex-hub/picolibc/archive/{commit}.tar.gz"

# Where downloads go: rtl/build/deps, shared by every build.
DEPS_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "deps"

# Seconds to wait for the server before giving up, so that a stalled
# download fails instead of hanging a CI job.
DOWNLOAD_TIMEOUT = 120

# A file that every picolibc tree has, to tell a complete tree from an empty
# or half-extracted one.
_MARKER = "libc/stdio/printf.c"


def _has_picolibc(directory):
    return (pathlib.Path(directory) / _MARKER).is_file()


def ensure_picolibc(deps_dir=DEPS_DIR):
    """Make ``pythondata_software_picolibc.data_location`` hold picolibc.

    Uses the installed data when it is complete. Otherwise downloads the
    recorded commit into ``deps_dir`` once, shared by every build, and
    returns the directory used.

    The archive is unpacked into a temporary directory and renamed into
    place, so an interrupted run never leaves a partial tree that a later
    run would take for a complete one.
    """
    if _has_picolibc(pythondata_software_picolibc.data_location):
        return pythondata_software_picolibc.data_location
    commit = pythondata_software_picolibc.data_git_hash
    deps = pathlib.Path(deps_dir).resolve()
    target = deps / f"picolibc-{commit}"
    if not _has_picolibc(target):
        deps.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=deps) as scratch:
            scratch = pathlib.Path(scratch)
            archive = scratch / "picolibc.tar.gz"
            url = PICOLIBC_URL.format(commit=commit)
            with urllib.request.urlopen(url, timeout=DOWNLOAD_TIMEOUT) as response, \
                    open(archive, "wb") as out:
                shutil.copyfileobj(response, out)
            with tarfile.open(archive) as tar:
                tar.extractall(scratch, filter="data")
            unpacked = scratch / f"picolibc-{commit}"
            if not _has_picolibc(unpacked):
                raise RuntimeError(
                    f"the picolibc archive for {commit} did not contain {_MARKER}")
            try:
                unpacked.rename(target)
            except OSError:
                # Another build renamed its copy into place first.
                if not _has_picolibc(target):
                    raise
    # LiteX's builder looks the package up with importlib, which returns this
    # same module object, so it sees the new location.
    pythondata_software_picolibc.data_location = str(target)
    return str(target)

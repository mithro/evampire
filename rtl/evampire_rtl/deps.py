"""Fetch the parts of LiteX's data packages that their source archives lack.

The LiteX packages are pinned to source archives of single commits (see
``pyproject.toml``), so they install without git. An archive has no git
submodules, and ``pythondata-software-picolibc`` keeps picolibc in one, so its
``data`` directory installs empty. The package records the picolibc commit
it was made from, so this module downloads an archive of that commit into
the build directory and points the package at it.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import tarfile
import urllib.request

import pythondata_software_picolibc

PICOLIBC_URL = "https://github.com/litex-hub/picolibc/archive/{commit}.tar.gz"

# A file that every picolibc tree has, to tell a complete tree from an empty
# or half-extracted one.
_MARKER = "libc/stdio/printf.c"


def _has_picolibc(directory):
    return (pathlib.Path(directory) / _MARKER).is_file()


def ensure_picolibc(build_dir):
    """Make ``pythondata_software_picolibc.data_location`` hold picolibc.

    Uses the installed data when it is complete. Otherwise downloads the
    recorded commit into ``<build_dir>/deps`` once, and returns the directory
    used.
    """
    if _has_picolibc(pythondata_software_picolibc.data_location):
        return pythondata_software_picolibc.data_location
    commit = pythondata_software_picolibc.data_git_hash
    deps = pathlib.Path(build_dir).resolve() / "deps"
    target = deps / f"picolibc-{commit}"
    if not _has_picolibc(target):
        deps.mkdir(parents=True, exist_ok=True)
        archive = deps / f"picolibc-{commit}.tar.gz"
        partial = archive.with_suffix(".part")
        urllib.request.urlretrieve(PICOLIBC_URL.format(commit=commit), partial)
        partial.rename(archive)
        with tarfile.open(archive) as tar:
            tar.extractall(deps, filter="data")
        archive.unlink()
        if not _has_picolibc(target):
            raise RuntimeError(
                f"the picolibc archive for {commit} did not contain {_MARKER}")
    # LiteX's builder looks the package up with importlib, which returns this
    # same module object, so it sees the new location.
    pythondata_software_picolibc.data_location = str(target)
    return str(target)

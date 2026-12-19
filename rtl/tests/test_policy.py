"""The port speed policy of both firmwares, on the host: the C policy
built with the host's C compiler and the Rust one with ``cargo test``, each
against every case of ``firmware/policy_cases.txt``.

SPDX-License-Identifier: Apache-2.0
"""

import shutil
import subprocess

import pytest

from evampire_rtl import deps
from evampire_rtl.firmware import SOURCE_DIR

CASES = SOURCE_DIR / "policy_cases.txt"


def _expected():
    rows = []
    for line in CASES.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            rows.append(line.split(":")[1].split())
    return rows


def test_the_cases_cover_every_action():
    actions = {row[2] for row in _expected()} | {row[3] for row in _expected()}
    assert actions == {"0", "1", "2", "3"}


@pytest.mark.skipif(shutil.which("cc") is None, reason="no host C compiler")
def test_c_policy(tmp_path):
    exe = tmp_path / "policy_cases"
    c = SOURCE_DIR / "c"
    subprocess.run(["cc", "-std=c99", "-Wall", "-Werror", "-o", str(exe),
                    str(c / "policy.c"), str(c / "policy_cases.c")], check=True)
    result = subprocess.run([str(exe)], input=CASES.read_text(), capture_output=True,
                            text=True, check=True)
    got = [line.split() for line in result.stdout.splitlines()]
    assert got == _expected()


def test_rust_policy(tmp_path):
    env = deps.ensure_rust()
    env["CARGO_TARGET_DIR"] = str(tmp_path / "target")
    result = subprocess.run(
        ["cargo", "test", "--locked", "--lib",
         "--manifest-path", str(SOURCE_DIR / "rust" / "Cargo.toml"),
         "--", "policy_cases", "resolve_picks_the_best_common_mode"],
        env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "2 passed" in result.stdout

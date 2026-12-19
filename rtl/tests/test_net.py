"""The ARP and ping responder of both firmwares, on the host: the C one
built with the host's C compiler and the Rust one with ``cargo test``, each
against every case of ``firmware/net_cases.txt``, which the Python
reference in ``firmware/net_cases.py`` writes.

SPDX-License-Identifier: Apache-2.0
"""

import importlib.util
import shutil
import subprocess

import pytest

from evampire_rtl import deps
from evampire_rtl.firmware import SOURCE_DIR

CASES = SOURCE_DIR / "net_cases.txt"


def reference():
    """The module ``firmware/net_cases.py``."""
    spec = importlib.util.spec_from_file_location("net_cases", SOURCE_DIR / "net_cases.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_cases_are_those_of_the_reference():
    """``net_cases.txt`` is what ``net_cases.py`` writes."""
    ref = reference()
    lines = []
    for name, frame in ref.cases():
        r = ref.reply(frame)
        lines.append(f"{name} {frame.hex()} {r.hex() if r else '-'}")
    assert CASES.read_text() == "\n".join(lines) + "\n"


def test_the_reference_replies_are_well_formed():
    """Each reply the reference gives has good IPv4 and ICMP checksums, is
    sent to the asker from the chip's address, and an echo reply carries
    the request's data."""
    ref = reference()
    replies = 0
    for name, frame in ref.cases():
        r = ref.reply(frame)
        if r is None:
            continue
        replies += 1
        assert r[0:6] == frame[6:12] and r[6:12] == ref.MAC, name
        if r[12:14] == b"\x08\x00":
            ip, ihl = r[14:], (r[14] & 15) * 4
            assert ref.checksum(ip[:ihl]) == 0, name
            assert ref.checksum(ip[ihl:]) == 0, name
            assert ip[ihl] == 0 and ip[12:16] == ref.IP, name
            assert ip[ihl + 8:] == frame[14 + ihl + 8:14 + len(ip)], name
        else:
            assert r[20:22] == b"\x00\x02" and r[28:32] == ref.IP, name
    assert replies >= 8


@pytest.mark.skipif(shutil.which("cc") is None, reason="no host C compiler")
def test_c_net(tmp_path):
    exe = tmp_path / "net_cases"
    c = SOURCE_DIR / "c"
    subprocess.run(["cc", "-std=c99", "-Wall", "-Werror", "-o", str(exe),
                    str(c / "net.c"), str(c / "net_cases.c")], check=True)
    result = subprocess.run([str(exe), str(CASES)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.strip().endswith("0 failed")


def test_rust_net(tmp_path):
    env = deps.ensure_rust()
    env["CARGO_TARGET_DIR"] = str(tmp_path / "target")
    result = subprocess.run(
        ["cargo", "test", "--locked", "--lib",
         "--manifest-path", str(SOURCE_DIR / "rust" / "Cargo.toml"), "--", "net_cases"],
        env=env, capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "1 passed" in result.stdout

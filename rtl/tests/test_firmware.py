"""Both firmwares, booted by the BIOS from the SPI flash in Verilator, with
the Ethernet ports and two transceiver models on the MDIO line.

The BIOS checks the firmware's CRC in the flash and jumps to it; the
firmware reads both transceivers over MDIO, applies the port speed policy
and sets the forwarding register, and prints what it decided.

SPDX-License-Identifier: Apache-2.0
"""

import pathlib

import pytest

from evampire_rtl import sim
from evampire_rtl.ethernet.loopback import DP83867, KSZ9031, transceiver
from evampire_rtl.firmware import LANGUAGES
from evampire_rtl.soc import CPU_TYPES

BUILD_DIR = pathlib.Path(__file__).resolve().parent.parent / "build" / "tests" / "firmware"

NAMES = {"c": "C", "rust": "Rust"}

# Seconds of simulation, not counting the build: the BIOS's boot and
# checksum of the firmware take most of it. SERV, being bit-serial, gets
# longer.
TIMEOUTS = {"vexriscv": 600, "serv": 1800, "picorv32": 600}


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("cpu_type", CPU_TYPES)
def test_firmware_turns_forwarding_on(cpu_type, language):
    """Both links up at 1000 Mbit/s in full duplex: forwarding on."""
    binary = sim.build(BUILD_DIR / f"{cpu_type}-{language}", cpu_type,
                       ethernet=sim.TRANSCEIVERS, firmware=language)
    output = sim.run(binary, until="Mbit/s", timeout=TIMEOUTS[cpu_type])
    assert "Executing booted program" in output
    assert f"evampire firmware ({NAMES[language]})" in output
    assert "A up 1000 full, B up 1000 full; forwarding on, 1000 Mbit/s" in output


@pytest.mark.parametrize("language", LANGUAGES)
def test_firmware_restricts_the_faster_port_vexriscv(language):
    """Port B's partner offers only 10 and 100 Mbit/s: the firmware takes
    1000 Mbit/s out of port A's advertisement, and once port A has come up
    again at 100 Mbit/s it turns forwarding on at that speed."""
    transceivers = {1: transceiver(DP83867),
                    2: transceiver(KSZ9031, partner_1000=False)}
    binary = sim.build(BUILD_DIR / f"vexriscv-{language}-slow", "vexriscv",
                       ethernet=transceivers, firmware=language)
    output = sim.run(binary, until="forwarding on, 100 Mbit/s", timeout=TIMEOUTS["vexriscv"])
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    # Each pass prints its actions, then the state if it changed.
    first = lines.index("A: restricted to 100 Mbit/s")
    assert lines[first + 1] == "A up 1000 full, B up 100 full; forwarding off, 100 Mbit/s"
    assert lines[first + 2] == "A up 100 full, B up 100 full; forwarding on, 100 Mbit/s"


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("cpu_type", CPU_TYPES)
def test_firmware_sends_and_receives_lldp(cpu_type, language):
    """With each port's output wired to the other's input, the firmware's
    LLDP frame out of each port comes back on the other, through the
    processor's transmit and receive paths, as it was sent (padded to 60
    bytes); the forwarding path does not forward it."""
    binary = sim.build(BUILD_DIR / f"{cpu_type}-{language}", cpu_type,
                       ethernet=sim.TRANSCEIVERS, firmware=language)
    output = sim.run(binary, until="LLDP self-test done", timeout=TIMEOUTS[cpu_type])
    assert "LLDP out of A: 60 bytes received on B, as sent" in output
    assert "LLDP out of B: 60 bytes received on A, as sent" in output


def _net_reference():
    """The responder's Python reference, firmware/net_cases.py."""
    import importlib.util
    from evampire_rtl.firmware import SOURCE_DIR
    spec = importlib.util.spec_from_file_location("net_cases", SOURCE_DIR / "net_cases.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _reply(output, name):
    """The bytes of the line ``<name> reply on A: ...``, which must be
    there."""
    for line in output.splitlines():
        if line.startswith(f"{name} reply on A:"):
            return bytes.fromhex(line.split(":", 1)[1].replace(" ", ""))
    raise AssertionError(f"no {name} reply in:\n{output}")


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("cpu_type", CPU_TYPES)
def test_firmware_answers_arp_and_ping(cpu_type, language):
    """With each port's output wired to the other's input, the firmware
    plays a host on port A: its ARP request and ping come in on B, where
    its responder answers them, and the answers come back on A. Each
    answer, as received, is the reference's reply to the request, padded
    to 60 bytes where it is shorter."""
    binary = sim.build(BUILD_DIR / f"{cpu_type}-{language}", cpu_type,
                       ethernet=sim.TRANSCEIVERS, firmware=language)
    output = sim.run(binary, until="ARP and ping self-test done",
                     timeout=TIMEOUTS[cpu_type])
    ref = _net_reference()
    arp = ref.arp(1, ref.HOST_MAC, ref.HOST_IP, bytes(6), ref.IP)
    ping = ref.ping()
    for name, request in (("ARP", arp), ("ping", ping)):
        want = ref.reply(request)
        want += bytes(max(0, 60 - len(want)))
        assert _reply(output, name) == want, name

"""Run a bitstream on an Acorn at fpgas.online and record its UART.

fpgas.online's welland site has SQRL Acorn CLE-215+ cards, each on a
Raspberry Pi 5 that anyone may use over ssh. This module follows the site's
steps for loading a design into an Acorn's FPGA ("How to load a design onto
an Acorn from its board page", docs.fpgas.online):

1. claim the board through the site's broker (``fpgas-online claim``), which
   refuses a board somebody is using;
2. copy the bitstream into the Pi's ``~/Uploads``;
3. take the card off the PCIe bus (loading it while it is on the bus reboots
   the Pi) and make ``gpiochip0`` the header's GPIO chip, which the loader
   opens;
4. record the card's serial port, ``/dev/ttyAMA0``, while ``openFPGALoader``
   loads the bitstream into the FPGA over JTAG, and send the BIOS a few
   commands;
5. load the site's own design back and put the card back on the bus, so the
   board is as it was found, delete the upload and release the claim.

The load goes into the FPGA's SRAM; the card's flash is never written.

ssh uses the private set-up of ``~/.config/fpgas-online`` (an ssh config with
one ``fpgas-welland-<host>`` entry per Pi, the site's password and an askpass
script that reads it), as the site's skill describes.

Usage: uv run python -m evampire_rtl.acorn BITSTREAM [--host pi-sw2-p41]
       [--commands "ident" "help"] [--log OUT.json] [--transcript OUT.txt]

SPDX-License-Identifier: Apache-2.0
"""

import argparse
import json
import os
import pathlib
import re
import shlex
import subprocess
import time

FO_DIR = pathlib.Path(os.environ.get("XDG_CONFIG_HOME", pathlib.Path.home() / ".config")) / "fpgas-online"
BROKER = ["uvx", "--from", "fpgas-online-mcp@latest", "fpgas-online"]

# The site's ready design for a CLE-215+, which the card's flash also holds.
READY_DESIGN = "/usr/share/fpgas-online/acorn-pcie/images/acorn-cle-215p-sqrl_acorn.bit"
PCI_SLOT = "0001:01:00.0"
# The loader's cable: the Pi header's GPIOs TDI:TDO:TCK:TMS.
JTAG_PINS = "10:9:11:8"

DEFAULT_HOSTS = [f"pi-sw2-p{p}" for p in (41, 42, 43, 44, 46, 47)]

# How long a claim lasts, and the most a run may take within it: the load
# takes about a minute and a half, and the site's design as long again.
CLAIM_MINUTES = 20
RUN_TIMEOUT_S = 15 * 60
MAX_HOLD_S = 5 * 60
# Each load on the Pi is stopped after this; a load takes about 95 s.
LOAD_TIMEOUT_S = 240
# After an interrupted or timed-out run, how long to wait, still holding the
# claim, for the Pi to finish putting the board back.
RESTORE_WAIT_S = 2 * LOAD_TIMEOUT_S + 60
# The ssh and scp before the script starts; a scp of a 10 MB bitstream takes
# seconds.
COPY_TIMEOUT_S = 120

# The remote part, run with sh on the Pi. It prints markers that ``run``
# reads; everything else it prints is the board's own output (untrusted).
_REMOTE = r"""
set -u
up=$HOME/Uploads
bit=$up/evampire.bit
uart=$up/evampire-uart.txt
restored=$up/evampire-restore.txt
reader=
restored_once=
# /dev/gpiochip0 as found: absent or a link (to what). The script only
# ever makes or changes a link there, never replaces a device node, and puts
# back exactly what it found.
if [ -L /dev/gpiochip0 ]; then chip0="link $(readlink /dev/gpiochip0)"
else chip0=absent
fi
# Put the board back as it was found: the site's design loaded, the card on
# the PCIe bus, /dev/gpiochip0 as it was and no files left. Run on every
# exit, including an interrupted one or a dropped connection; it writes to a
# file, which the end of the script prints, so a closed connection cannot
# stop it half way.
restore() {{
  [ -n "$restored_once" ] && return
  restored_once=1
  trap '' HUP INT TERM PIPE
  [ -n "$reader" ] && kill $reader
  {{
    timeout {load_s} openFPGALoader --cable libgpiod --pins {pins} {ready} > $up/restore-load.txt 2>&1
    echo "@@ restore: $(grep -a -E 'done [01]' $up/restore-load.txt | tail -1)"
    # The card's PCIe link can take some seconds to train after the load.
    for i in $(seq 15); do
      echo 1 | sudo tee /sys/bus/pci/rescan > /dev/null
      sleep 1
      [ -e /sys/bus/pci/devices/{slot} ] && break
    done
    echo "@@ card after: $(lspci -nn -s {slot} | head -1)"
    if [ -n "$linked" ]; then
      case "$chip0" in
        absent) sudo rm -f /dev/gpiochip0 ;;
        *) sudo ln -sfn "${{chip0#link }}" /dev/gpiochip0 ;;
      esac
    fi
    echo "@@ gpiochip0 after: $(ls -l /dev/gpiochip0)"
  }} > $restored 2>&1
  rm -f $bit $up/load.txt $up/restore-load.txt
}}
echo "@@ card before: $(lspci -nn -s {slot} | head -1)"
rp1=$(sudo gpiodetect | awk '/pinctrl-rp1/ {{print $1; exit}}')
if [ -z "$rp1" ]; then
  echo "@@ abort: no pinctrl-rp1 GPIO chip"
  rm -f $bit
  exit 1
fi
# An interrupted run also removes the texts that a finished one prints.
linked=
if [ "$(readlink -f /dev/gpiochip0)" != "/dev/$rp1" ] && [ -c /dev/gpiochip0 ] && [ ! -L /dev/gpiochip0 ]; then
  echo "@@ abort: /dev/gpiochip0 is another chip's device node"
  rm -f $bit
  exit 1
fi
trap 'restore; rm -f $uart $restored; exit 1' HUP INT TERM PIPE
trap 'restore; rm -f $uart $restored' EXIT
if [ -e /sys/bus/pci/devices/{slot} ]; then
  echo 1 | sudo tee /sys/bus/pci/devices/{slot}/remove > /dev/null
fi
if [ "$(readlink -f /dev/gpiochip0)" != "/dev/$rp1" ]; then
  sudo ln -sfn /dev/$rp1 /dev/gpiochip0
  linked=1
fi
echo "@@ gpiochip0: $(readlink -f /dev/gpiochip0) (header chip $rp1)"
timeout 5 stty -F /dev/ttyAMA0 {baud} raw -echo -echoe -echok -crtscts
: > $uart
# Read from before the load: the BIOS prints its banner as soon as the FPGA
# starts. The load itself takes longer than the BIOS, so no timeout here.
cat /dev/ttyAMA0 > $uart &
reader=$!
t0=$(date +%s)
timeout {load_s} openFPGALoader --cable libgpiod --pins {pins} $bit > $up/load.txt 2>&1
echo "@@ load-exit: $?"
echo "@@ load-seconds: $(( $(date +%s) - t0 ))"
echo "@@ load: $(grep -a -E 'done [01]' $up/load.txt | tail -1)"
echo "@@ uart users: $(fuser /dev/ttyAMA0 2>&1)"
sleep {boot}
for c in {commands}; do
  printf '%s\r' "$c" > /dev/ttyAMA0
  sleep 1
done
# The design's heartbeat and running pins, on the Pi's GPIO3 and GPIO4.
for i in 1 2 3 4 5 6; do
  echo "@@ gpio $i: $(timeout 5 gpioget $rp1 3 4 2>&1 || timeout 5 gpioget -c $rp1 3 4 2>&1)"
  sleep 0.3
done
# Edges of the heartbeat, with times, to measure the system clock.
echo "@@ edges begin"
# Line-buffered and stopped with SIGINT, so that what it saw is printed even
# when it is stopped before its eight events (libgpiod 1 and 2 differ).
echo "@@ gpiomon version: $(gpiomon --version 2>&1 | head -1)"
stdbuf -oL timeout -s INT 4 gpiomon -n 8 $rp1 3 2>&1 ||
  stdbuf -oL timeout -s INT 4 gpiomon --num-events=8 -c $rp1 3 2>&1
echo "@@ gpiomon exit: $?"
echo "@@ edges end"
sleep {listen}
kill $reader
reader=
sleep {hold}
restore
trap - EXIT
cat $restored
rm -f $restored
# The board's own output comes last: nothing after it is read as a marker.
echo "@@ uart begin"
cat $uart
echo
echo "@@ uart end"
rm -f $uart
"""


def _ssh_env():
    env = dict(os.environ)
    env["SSH_ASKPASS"] = str(FO_DIR / "askpass")
    env["SSH_ASKPASS_REQUIRE"] = "force"
    return env


def _ssh(host, *args, **kwargs):
    return subprocess.run(["ssh", "-F", str(FO_DIR / "ssh_config"),
                           f"fpgas-welland-{host}", *args],
                          env=_ssh_env(), **kwargs)


def claim(host, purpose, minutes=20):
    """Claim ``welland:<host>``; return the claim's id, or None when the
    broker refuses (the board is in use or held)."""
    out = subprocess.run(BROKER + ["claim", "--json", f"welland:{host}",
                                   "--purpose", purpose, "--minutes", str(minutes)],
                         capture_output=True, text=True)
    try:
        answer = json.loads(out.stdout)
    except json.JSONDecodeError:
        answer = {}
    claim_id = answer.get("claim_id") or (answer.get("claim") or {}).get("id")
    if out.returncode != 0 or not claim_id:
        print(f"{host}: not claimed: {(out.stdout + out.stderr).strip()[-500:]}")
        return None
    return claim_id


def release(claim_id):
    subprocess.run(BROKER + ["release", claim_id], check=False)


def _record(host, video, seconds):
    """Start recording the camera over ``host``'s card (welland's HLS stream
    of it) into ``video``; returns the ffmpeg process."""
    url = f"https://welland.fpgas.online/live/{host}.m3u8"
    with open(f"{video}.log", "w") as log:
        return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-t", str(seconds),
                                 "-i", url, "-c", "copy", str(video)],
                                stdout=subprocess.DEVNULL, stderr=log)


def remote_script(commands=("ident", "help"), boot_s=3, listen_s=15, hold_s=0):
    """The shell script that runs on the Pi."""
    if hold_s > MAX_HOLD_S:
        raise ValueError(f"--hold is at most {MAX_HOLD_S} s, within the claim")
    return _REMOTE.format(slot=PCI_SLOT, pins=JTAG_PINS, ready=READY_DESIGN, hold=hold_s,
                          load_s=LOAD_TIMEOUT_S,
                          baud=115200, listen=listen_s, boot=boot_s,
                          commands=" ".join(shlex.quote(c) for c in commands))


def run(bitstream, host, commands=("ident", "help"), boot_s=3, listen_s=15,
        hold_s=0, video=None):
    """Load ``bitstream`` on ``host`` and return a dict of what happened:
    the loader's result, the UART text, and the card before and after.
    ``hold_s`` keeps the design loaded that much longer before the site's
    design goes back; ``video`` records the camera over the card meanwhile."""
    bitstream = pathlib.Path(bitstream)
    up = _ssh(host, "mkdir -p ~/Uploads", capture_output=True, text=True,
              timeout=COPY_TIMEOUT_S)
    if up.returncode != 0:
        raise RuntimeError(f"ssh to {host} failed: {up.stderr.strip()[-300:]}")
    try:
        subprocess.run(["scp", "-F", str(FO_DIR / "ssh_config"), "-q", str(bitstream),
                        f"fpgas-welland-{host}:Uploads/evampire.bit"],
                       env=_ssh_env(), check=True, timeout=COPY_TIMEOUT_S)
    except (KeyboardInterrupt, subprocess.TimeoutExpired, subprocess.CalledProcessError):
        # Nothing has changed on the board yet; remove a partial copy.
        _ssh(host, "rm -f ~/Uploads/evampire.bit", timeout=COPY_TIMEOUT_S)
        raise
    recorder = _record(host, video, 120 + hold_s) if video else None
    script = remote_script(commands, boot_s, listen_s, hold_s)
    # Bytes, not text: text mode would turn the UART's carriage returns into
    # line feeds, and a byte that is not UTF-8 (the line as the FPGA starts)
    # would stop the decoding.
    # Ends well before the claim does; the script restores the board itself
    # when ssh is cut.
    out = _ssh(host, "sh -s", input=script.encode(), capture_output=True,
               timeout=RUN_TIMEOUT_S)
    if recorder is not None:
        recorder.terminate()
        recorder.wait()
    text = out.stdout.decode(errors="replace")
    result = {"host": host, "exit": out.returncode}
    # Markers come only from before the board's own UART text.
    head = text.split("\n@@ uart begin\n", 1)[0]
    for key in ("abort", "card before", "gpiochip0", "load-exit", "load-seconds", "load",
                "uart users", "restore", "card after"):
        m = re.search(rf"^@@ {key}: (.*)$", head, re.M)
        result[key] = m.group(1).strip() if m else None
    m = re.search(r"^@@ uart begin\n(.*?)^@@ uart end", text, re.M | re.S)
    result["uart"] = m.group(1) if m else ""
    result["stderr"] = out.stderr.decode(errors="replace")[-2000:]
    result["remote"] = text
    return result


def wait_restored(host, hold_s=0):
    """Wait until ``host``'s card is back on the PCIe bus and no file of
    ours is left, which the Pi's restore does last. Returns whether it
    happened in time. The restore may start after the hold, so the wait
    covers it."""
    wait_s = RESTORE_WAIT_S + hold_s
    # The bracket keeps pgrep from matching this command's own shell.
    check = (f"[ -e /sys/bus/pci/devices/{PCI_SLOT} ] && "
             "[ -z \"$(pgrep -f 'openFPGALoade[r]')\" ] && "
             "[ -z \"$(ls -A ~/Uploads | grep '^evampire')\" ]")
    deadline = time.monotonic() + wait_s
    while time.monotonic() < deadline:
        try:
            if _ssh(host, check, capture_output=True, timeout=30).returncode == 0:
                return True
        except subprocess.TimeoutExpired:
            pass
        time.sleep(10)
    return False


def transcript(uart):
    """The UART text as a terminal shows it: without colour codes, carriage
    returns or the noise byte the line may carry as the FPGA starts."""
    text = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", uart).replace("\r\n", "\n")
    text = "".join(c for c in text if c in "\n\t" or (c.isprintable() and c != "\ufffd"))
    return text.strip("\n") + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("bitstream")
    parser.add_argument("--host", action="append",
                        help="welland Pi to use (repeatable; the first free one is "
                             "used). Default: every Acorn host.")
    parser.add_argument("--commands", nargs="*", default=["ident", "help"])
    parser.add_argument("--log", help="write the result here as JSON")
    parser.add_argument("--hold", type=int, default=0,
                        help="seconds to keep the design loaded after the commands")
    parser.add_argument("--video", help="record the camera over the card into this file")
    parser.add_argument("--transcript",
                        help="write the UART text here, without colour codes")
    args = parser.parse_args()
    for host in args.host or DEFAULT_HOSTS:
        claim_id = claim(host, "evampire RTL: load the SoC and read its UART",
                         minutes=CLAIM_MINUTES)
        if claim_id is None:
            continue
        try:
            result = run(args.bitstream, host, args.commands, hold_s=args.hold,
                         video=args.video)
        except (KeyboardInterrupt, subprocess.TimeoutExpired):
            # The Pi puts the board back by itself when the connection goes;
            # keep the claim until it has, so that nobody loads the board
            # meanwhile.
            print(f"{host}: interrupted; waiting for the board to be put back")
            restored = wait_restored(host, args.hold)
            print(f"{host}: {'put back' if restored else 'NOT confirmed put back'}")
            raise
        finally:
            release(claim_id)
        print(json.dumps({k: v for k, v in result.items() if k != "uart"}, indent=2))
        print(result["uart"])
        if args.log:
            pathlib.Path(args.log).write_text(json.dumps(result, indent=2) + "\n")
        if args.transcript:
            pathlib.Path(args.transcript).write_text(transcript(result["uart"]))
        ok = "done 1" in (result["load"] or "") and "10ee:7021" in (result["card after"] or "")
        raise SystemExit(0 if ok else 1)
    raise SystemExit("no Acorn could be claimed")


if __name__ == "__main__":
    main()

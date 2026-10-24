"""Admit one cooperative foreground job for this local account."""

import json
import os
import subprocess
import sys

from .store import lock


def probe(*args):
    return subprocess.check_output(
        args, text=True, timeout=10, stderr=subprocess.DEVNULL
    ).strip()


def admit(read=probe, reuse=None):
    if read("sysctl", "-n", "kern.memorystatus_vm_pressure_level") != "1":
        raise ValueError("pressure")
    if "xcodebuild" in read("ps", "-Ac", "-o", "comm=").splitlines():
        raise ValueError("active build")
    devices = json.loads(read("xcrun", "simctl", "list", "devices", "-j"))["devices"]
    if any(
        d["state"] not in ("Booted", "Shutdown")
        for group in devices.values()
        for d in group
    ):
        raise ValueError("device changing state")
    active = [
        d["udid"]
        for group in devices.values()
        for d in group
        if d["state"] != "Shutdown"
    ]
    if reuse and not active:
        raise ValueError("requested device not active")
    if active and (not reuse or active != [reuse]):
        raise ValueError("busy simulator")


def run(argv, mac_checks=False, reuse=None):
    if argv[:1] == ["--"]:
        argv = argv[1:]
    if not argv or (reuse and not mac_checks):
        raise ValueError("invalid command")
    with lock("foreground.lock") as fd:
        if mac_checks:
            if sys.platform != "darwin":
                raise ValueError("requires macOS")
            admit(reuse=reuse)
        os.set_inheritable(fd, True)
        os.execvp(argv[0], argv)

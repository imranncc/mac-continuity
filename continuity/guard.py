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
    if not argv or not argv[0] or (reuse and not mac_checks):
        raise ValueError("invalid command")
    if os.environ.get("WORKSPACE_CONTINUITY_ACTIVE") == "1":
        raise ValueError("nested foreground command")
    if any("\x00" in arg for arg in argv):
        raise ValueError("invalid command")
    with lock("foreground.lock") as fd:
        if mac_checks:
            if sys.platform != "darwin":
                raise ValueError("requires macOS")
            admit(reuse=reuse)
        os.set_inheritable(fd, True)
        previous = os.environ.get("WORKSPACE_CONTINUITY_ACTIVE")
        os.environ["WORKSPACE_CONTINUITY_ACTIVE"] = "1"
        try:
            os.execvp(argv[0], argv)
        finally:
            if previous is None:
                os.environ.pop("WORKSPACE_CONTINUITY_ACTIVE", None)
            else:
                os.environ["WORKSPACE_CONTINUITY_ACTIVE"] = previous


def probe_state(read=probe):
    try:
        admit(read)
    except ValueError as exc:
        known = {
            "pressure": "memory",
            "active build": "build",
            "busy simulator": "device",
            "device changing state": "transition",
        }
        return dict(eligible=False, reason=known.get(str(exc), "unverified"))
    except (OSError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return dict(eligible=False, reason="unverified")
    return dict(eligible=True, reason="idle")


def busy():
    try:
        with lock("foreground.lock"):
            return dict(busy=False)
    except BlockingIOError:
        return dict(busy=True)

"""Faults in a fictional local transport. No network access."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from continuity.config import label
from continuity.context import digest


def deliver(source, destination, peer, interrupt=False):
    name = label(peer) + ".continuity.json"
    origin, target = source / name, destination / name
    if origin.is_symlink() or target.is_symlink() or source.samefile(destination):
        raise ValueError("separate exchanges required")
    data = origin.read_bytes()
    with tempfile.TemporaryDirectory(dir=destination) as staging:
        path = Path(staging) / "incoming"
        path.write_bytes(data[: len(data) // 2])
        if interrupt:
            return "interrupted"
        path.write_bytes(data)
        if digest(path.read_bytes()) != digest(data):
            raise ValueError("copy failed")
        os.replace(path, target)
    return "delivered"


def flip_byte(path):
    """Keep JSON readable while changing only the note."""
    data = json.loads(path.read_text())
    data["payload"]["snapshot"]["notes"][0]["text"] += "!"
    path.write_text(json.dumps(data))


def damage_trial(cfg, reader):
    from continuity.receive import status
    from continuity.store import target

    peer = cfg["peer"]
    deliver(cfg["hub"], reader["hub"], peer)
    flip_byte(target(reader, peer))
    broken = status(reader, [peer])[peer]["state"]
    deliver(cfg["hub"], reader["hub"], peer)
    return [broken, status(reader, [peer])[peer]["state"]]


def elapsed_states(reader, peer, issued):
    from unittest.mock import patch

    from continuity.receive import inspect_peer

    times = (issued - 1, issued, issued + reader["ttl"], issued + reader["ttl"] + 1)
    states = []
    for now in times:
        with patch("time.time", return_value=now):
            view = inspect_peer(reader, peer)
        states.append([view["state"], "reference_only" in view])
    return states


def competing_writer(config, approval):
    from continuity.store import lock

    env = dict(os.environ, HOME=str(config.parent))
    argv = [
        sys.executable,
        "-B",
        "-m",
        "continuity",
        str(config),
        "publish",
        "--approve",
        approval,
    ]
    with lock("publish.lock"):
        child = subprocess.run(
            argv, env=env, capture_output=True, text=True, timeout=10
        )
    if child.returncode == 0 or "lock busy" not in child.stderr:
        raise AssertionError("contender did not defer")
    return "deferred"


def split_accounts(other_config, approval):
    from continuity.store import lock

    with lock("publish.lock"):
        argv = [
            sys.executable,
            "-B",
            "-m",
            "continuity",
            str(other_config),
            "publish",
            "--approve",
            approval,
        ]
        result = subprocess.check_output(
            argv,
            env=dict(os.environ, HOME=str(other_config.parent)),
            timeout=10,
            text=True,
        )
    return json.loads(result)["published"]


def out_of_order(reader, peer, expected, versions):
    from continuity.receive import verify

    states = []
    for directory in versions:
        deliver(directory, reader["hub"], peer)
        states.append(verify(reader, peer, expected)["state"])
    return states

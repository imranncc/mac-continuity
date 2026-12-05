"""Faults in a fictional local transport. No network access."""

import os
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

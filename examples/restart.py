"""Reopen an isolated reader without retaining a live process."""

import json
import os
import subprocess
import sys
from pathlib import Path


def reopen(root):
    argv = [
        sys.executable,
        "-B",
        "-m",
        "continuity",
        str(root / "second.json"),
        "bookmarks",
    ]
    result = subprocess.check_output(
        argv,
        cwd=Path(__file__).resolve().parents[1],
        env=dict(os.environ, HOME=str(root / "second")),
        timeout=10,
    )
    expected = (root / "second/archive/Field Notes").resolve()
    if json.loads(result) != {"cedar/atlas": [str(expected)]}:
        raise ValueError("reader did not recover its workspace")
    return "bookmark restored"

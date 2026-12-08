"""Offline exercise with two synthetic homes. Only fictional inputs are approved."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def exercise(root):
    if any(root.iterdir()):
        raise ValueError("the rehearsal requires an empty directory")
    sender = json.loads((HERE / "cedar.json").read_text())
    receiver = json.loads((HERE / "birch.json").read_text())
    if (
        sender.get("hub") != "exchange"
        or receiver.get("hub") != "exchange"
        or sender.get("bases") != {"desk": "first/work"}
        or receiver.get("bases") != {"desk": "second/archive"}
        or receiver.get("inputs")
        or sender.get("inputs")
    ):
        raise ValueError("use unmodified examples only")
    sender.update(
        publish=True,
        inputs=[
            dict(file="handoff.txt", format="handoff", project="atlas"),
            dict(file="turns.jsonl", format="codex", project=None),
        ],
    )
    (root / "exchange").mkdir()
    for cfg, home in [(sender, "first"), (receiver, "second")]:
        (root / home).mkdir()
        (root / (home + ".json")).write_text(json.dumps(cfg))
    (root / "first/work/Field Notes").mkdir(parents=True)
    for item in sender["inputs"]:
        file = item["file"]
        source = HERE / file
        if source.is_symlink() or source.resolve().parent != HERE:
            raise ValueError("use regular fixtures only")
        (root / file).write_bytes(source.read_bytes())

    def cli(home, *args):
        argv = [
            sys.executable,
            "-B",
            "-m",
            "continuity",
            str(root / (home + ".json")),
            *args,
        ]
        return json.loads(
            subprocess.check_output(
                argv,
                cwd=HERE.parent,
                env=dict(os.environ, HOME=str(root / home)),
                timeout=10,
            )
        )

    before = cli("second", "inspect", "cedar")
    if before != {"state": "missing"}:
        raise ValueError("unexpected initial state")
    snapshot = cli("first", "preview")
    result = cli("first", "publish", "--approve", snapshot["approval"])
    waiting = cli("second", "inspect", "cedar")
    (root / "second/archive/Field Notes").mkdir(parents=True)
    current = cli("second", "inspect", "cedar")
    if current["checksum"] != result["checksum"]:
        raise ValueError("receipt mismatch")
    saved = cli(
        "second", "register", "cedar", "atlas", "--checksum", result["checksum"]
    )
    inspect_exchange(root)
    if __package__:
        from .restart import reopen
    else:
        from restart import reopen
    reopen(root)
    if waiting["availability"]["atlas"] != "waiting" or saved["state"] != "registered":
        raise ValueError("unexpected registration sequence")
    return [
        before["state"],
        waiting["availability"]["atlas"],
        current["availability"]["atlas"],
        saved["state"],
        current["reference_only"]["notes"][0]["text"],
    ]


def inspect_exchange(root):
    """Check the exact boundary after the simulated registration."""
    shared = list((root / "exchange").iterdir())
    if len(shared) != 1 or shared[0].name != "cedar.continuity.json":
        raise ValueError("unexpected shared files")
    text = shared[0].read_text()
    if any(name in text for name in (str(root), "handoff.txt", "turns.jsonl")):
        raise ValueError("local detail escaped")
    state = root / "second/.workspace-continuity/bookmarks.json"
    if json.loads(state.read_text()) != {
        "cedar/atlas": [str((root / "second/archive/Field Notes").resolve())]
    }:
        raise ValueError("wrong receiving home")
    return "private paths verified"


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        print("\n".join(exercise(Path(directory))))

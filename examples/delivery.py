"""Simulate a slow provider by moving fictional snapshots one at a time."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def exercise(base):
    left = base / "first"
    right = base / "second"
    for home in (left, right):
        (home / "exchange").mkdir(parents=True)
        (home / "projects/Trails").mkdir(parents=True)

    def call(home, *args, refused=False):
        command = [sys.executable, "-B", "-m", "continuity", "local.json", *args]
        command[4] = str(home / "local.json")
        result = subprocess.run(
            command,
            cwd=Path(__file__).resolve().parents[1],
            env=dict(os.environ, HOME=str(home)),
            timeout=10,
            capture_output=True,
            text=True,
        )
        if refused:
            if not result.returncode or "Publication refused" not in result.stderr:
                raise RuntimeError("unexpected write result")
            return
        if result.returncode:
            raise RuntimeError("fictional command failed: " + args[0])
        return json.loads(result.stdout)

    for home, alias in [(left, "oak"), (right, "elm")]:
        call(
            home,
            "init",
            "--peer",
            alias,
            "--hub",
            str(home / "exchange"),
            "--base",
            str(home / "projects"),
            "--project",
            "atlas",
            "--folder",
            "Trails",
        )
        local = home / "local.json"
        config = json.loads(local.read_text())
        config.update(
            publish=True,
            inputs=[dict(file="note.txt", project="atlas", format="handoff")],
        )
        local.write_text(json.dumps(config))

    def deliver(sender, receiver, alias, receipt):
        name = alias + ".continuity.json"
        shutil.copyfile(sender / "exchange" / name, receiver / "exchange" / name)
        observed = call(receiver, "status", alias)[alias]
        if observed["checksum"] != receipt or observed["ready"] != 1:
            raise RuntimeError("delivery mismatch")

    note = left / "note.txt"
    note.write_text("Bridge closed")
    initial = call(left, "preview")
    receipt = call(left, "publish", "--approve", initial["approval"])["checksum"]
    before = call(right, "status", "oak")["oak"]["state"]
    deliver(left, right, "oak", receipt)
    call(right, "register", "oak", "atlas", "--checksum", receipt)
    note.write_text("Bridge reopened")
    update = call(left, "preview")
    call(
        left,
        "publish",
        "--approve",
        update["approval"],
        "--previous",
        "wrong",
        refused=True,
    )
    updated = call(
        left, "publish", "--approve", update["approval"], "--previous", receipt
    )
    old = call(right, "find", "oak", "bridge", "--project", "atlas")
    deliver(left, right, "oak", updated["checksum"])
    new = call(right, "find", "oak", "bridge", "--project", "atlas")
    (right / "note.txt").write_text("Map updated")
    reply = call(right, "publish", "--approve", call(right, "preview")["approval"])
    deliver(right, left, "elm", reply["checksum"])
    answer = call(left, "find", "elm", "map")
    return [before] + [view["reference_only"][0]["text"] for view in (old, new, answer)]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        print("\n".join(exercise(Path(directory))))

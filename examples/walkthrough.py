"""Run the setup, approval and recovery guide against fictional folders."""

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path


def walkthrough(root):
    if any(root.iterdir()):
        raise ValueError("empty rehearsal folder required")
    hub = root / "transfer"
    hub.mkdir()
    writer, reader = root / "first", root / "second"
    for home in [writer, reader]:
        (home / "projects" / "Trails").mkdir(parents=True)
    (writer / "projects" / "Harbor").mkdir()
    (writer / "note.txt").write_text("The north trail is open.")

    def cli(home, *args):
        out = subprocess.check_output(
            [sys.executable, "-B", "-m", "continuity", str(home / "local.json"), *args],
            env=dict(os.environ, HOME=str(home)),
            cwd=Path(__file__).resolve().parents[1],
            text=True,
            timeout=10,
        )
        return json.loads(out)

    def change(*args):
        revision = cli(writer, "settings")["revision"]
        return cli(writer, *args, "--revision", revision)

    for home, peer in [(writer, "oak"), (reader, "elm")]:
        cli(
            home,
            "init",
            "--peer",
            peer,
            "--hub",
            str(hub),
            "--base",
            str(home / "projects"),
        )
    change("attach", "map", "work", "Trails")
    change("attach", "port", "work", "Harbor")
    change("select", "handoff", "note.txt", "--project", "map")
    change("sharing", "on")
    review = cli(writer, "preview")
    if review["snapshot"]["notes"] != [
        dict(project="map", role="handoff", text="The north trail is open.")
    ]:
        raise RuntimeError("unexpected fixture")
    key = cli(writer, "publish", "--approve", review["approval"])["checksum"]
    change("sharing", "off")
    args = ["oak", "--checksum", key]
    if cli(reader, "verify", "oak", key)["state"] != "matched":
        raise RuntimeError("unverified rehearsal")
    pending = cli(reader, "reconcile", *args, "--dry-run")
    first = cli(reader, "reconcile", *args)
    if pending["would_add"] != first["added"] or first["waiting"] != ["port"]:
        raise RuntimeError("inconsistent rehearsal")
    (reader / "projects/Harbor").mkdir()
    second = cli(reader, "reconcile", *args)
    state = cli(reader, "acceptance", *args)
    hub.rename(root / "offline")
    before = cli(reader, "saved")["revision"]
    cli(reader, "checkpoint", before)
    cli(reader, "forget", "oak", "map", "--revision", before)
    after = cli(reader, "saved")["revision"]
    cli(reader, "restore", before, "--revision", after)
    if cli(reader, "saved")["revision"] != before:
        raise RuntimeError("unexpected local revision")
    cli(reader, "discard", before)
    return [
        "Initial additions: " + str(len(first["added"])),
        "Delayed additions: " + str(len(second["added"])),
        "Matched projects: " + str(state["registration"]["same"]),
        "Offline recovery: verified",
    ]


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        print(chr(10).join(walkthrough(Path(tmp).resolve())))

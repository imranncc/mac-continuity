"""Fictional accounts for the portable command tests."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from continuity.config import load


class Workspace(unittest.TestCase):
    def setUp(self):
        sandbox = tempfile.TemporaryDirectory()
        self.addCleanup(sandbox.cleanup)
        self.root = Path(sandbox.name).resolve()
        self.home = self.root / "left"
        self.other = self.root / "right"
        self.hub = self.root / "exchange"
        self.hub.mkdir()
        self.folder = self.home / "work" / "Trails"
        self.folder.mkdir(parents=True)
        (self.other / "desk").mkdir(parents=True)
        env = patch.dict(os.environ, HOME=str(self.home))
        env.start()
        self.addCleanup(env.stop)
        self.item = dict(base="desk", relative="Trails")
        self.spec = dict(
            peer="oak",
            hub=str(self.hub),
            bases={"desk": "work"},
            projects={"map": [self.item]},
            publish=True,
        )
        self.config = self.home / "config.json"
        self.cfg = self.save()
        self.right = self.other / "config.json"
        self.right.write_text(
            json.dumps(
                dict(peer="elm", hub=str(self.hub), bases={"desk": "desk"}, projects={})
            )
        )
        self.reader = load(self.right)
        self.note = self.home / "draft.txt"
        self.note.write_text("Trail open")
        self.input = dict(format="handoff", project="map", file="draft.txt")

    def save(self):
        self.config.write_text(json.dumps(self.spec))
        return load(self.config)

    def call(self, *args, right=False, ok=True):
        path = self.right if right else self.config
        proc = subprocess.run(
            [sys.executable, "-B", "-m", "continuity", str(path), *args],
            env=dict(os.environ, HOME=str(path.parent)),
            text=True,
            timeout=10,
            capture_output=True,
        )
        self.assertEqual(proc.returncode == 0, ok, proc.stderr)
        if not ok:
            self.assertNotIn(str(self.root), proc.stderr)
            self.assertNotIn("Traceback", proc.stderr)
            return proc.stderr
        return json.loads(proc.stdout)


def issue_fixture(owner, **changes):
    import time

    from continuity.context import digest, encode, preview
    from continuity.store import replace, target

    snapshot = preview(owner.cfg)["snapshot"]
    snapshot.update(changes)
    payload = dict(snapshot=snapshot, issued=int(time.time()))
    checksum = digest(encode(payload))
    replace(target(owner.cfg, "oak"), dict(payload=payload, checksum=checksum))
    return checksum

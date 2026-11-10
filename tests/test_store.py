import json
import os
import unittest
from unittest.mock import patch

import test_config
from continuity.context import preview
from continuity.store import lock, publish, target


class Local(test_config.Fixture):
    def setUp(self):
        super().setUp()
        env = patch.dict(os.environ, HOME=str(self.home))
        env.start()
        self.addCleanup(env.stop)
        self.path = target(self.cfg, "cedar")
        self.key = preview(self.cfg)["approval"]


class Write(Local, unittest.TestCase):
    def test_denied(self):
        for value in (False, "true", 1):
            self.cfg["publish"] = value
            with self.assertRaises(ValueError):
                publish(self.cfg, self.key)
        self.assertFalse(self.path.exists())

    def test_change(self):
        self.cfg["publish"] = True
        for field, new in [("projects", {}), ("hub", self.home)]:
            with self.assertRaises(ValueError):
                publish(dict(self.cfg, **{field: new}), self.key)
        self.assertFalse(self.path.exists())

    def test_replace(self):
        self.cfg["publish"] = True
        result = publish(self.cfg, self.key)
        before = self.path.read_bytes()
        self.assertEqual(json.loads(before)["checksum"], result["checksum"])
        self.assertEqual(self.path.stat().st_mode & 0o777, 0o600)
        with patch("os.replace", side_effect=OSError), self.assertRaises(OSError):
            publish(self.cfg, self.key, result["checksum"])
        self.assertEqual(self.path.read_bytes(), before)
        self.assertEqual(list(self.path.parent.iterdir()), [self.path])

    def test_parallel(self):
        self.cfg["publish"] = True
        with lock("publish.lock"), self.assertRaises(BlockingIOError):
            publish(self.cfg, self.key)
        self.assertFalse(self.path.exists())

    def test_edited_handoff(self):
        note = self.home / "fiction.txt"
        note.write_text("initial draft")
        cfg = dict(
            self.cfg,
            publish=True,
            inputs=[dict(file=note, format="handoff", project="atlas")],
        )
        key = preview(cfg)["approval"]
        note.write_text("second draft")
        with self.assertRaises(ValueError):
            publish(cfg, key)
        self.assertFalse(self.path.exists())

    def test_link(self):
        self.path.symlink_to(self.file)
        before = self.file.read_bytes()
        with self.assertRaises(ValueError):
            publish(dict(self.cfg, publish=True), self.key)
        self.assertEqual(self.file.read_bytes(), before)

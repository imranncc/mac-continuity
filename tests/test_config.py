import json
import tempfile
import unittest
from pathlib import Path

from continuity.config import inventory, load, locate


class Fixture:
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        (self.home / "exchange").mkdir()
        (self.home / "work" / "Field Notes").mkdir(parents=True)
        self.root = dict(base="desk", relative="Field Notes")
        self.spec = dict(
            peer="cedar",
            hub="exchange",
            bases={"desk": "work"},
            projects={"atlas": [self.root]},
        )
        self.file = self.home / "local.json"
        self.file.write_text(json.dumps(self.spec))
        self.cfg = load(self.file)


class Homes(Fixture, unittest.TestCase):
    def test_missing(self):
        self.assertEqual(inventory(self.cfg), {"atlas": ["ready"]})
        self.cfg["bases"].clear()
        self.assertEqual(inventory(self.cfg), {"atlas": ["waiting"]})

    def test_escape(self):
        (self.home / "work/link").symlink_to(self.home)
        for value in ("", ".", "../work", "/tmp", "link", "link/sub"):
            with self.assertRaises(ValueError):
                locate(self.cfg, dict(base="desk", relative=value))

    def test_alias(self):
        self.spec["peer"] = "../bad"
        self.file.write_text(json.dumps(self.spec))
        with self.assertRaises(ValueError):
            load(self.file)

    def test_private_config(self):
        path = self.home / "exchange/config.json"
        path.write_text(json.dumps(dict(self.spec, hub=".")))
        with self.assertRaises(ValueError):
            load(path)

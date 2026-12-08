import json
import unittest

from continuity.config import load
from continuity.context import preview
from test_config import Fixture


class Selection(Fixture, unittest.TestCase):
    def test_ambiguous(self):
        self.file.write_text(
            '{"publish": false, "publish": true,' + json.dumps(self.spec)[1:]
        )
        with self.assertRaises(ValueError):
            load(self.file)

    def test_duplicate_selection(self):
        item = dict(file="draft", project=None, format="handoff")
        self.spec["inputs"] = [item, dict(item, file="./draft")]
        self.file.write_text(json.dumps(self.spec))
        with self.assertRaises(ValueError):
            load(self.file)

    def test_empty_export(self):
        source = self.home / "turn"
        self.cfg["inputs"] = [dict(file=source, project=None, format="codex")]
        for value in ("", '{"type":"tool"}', '{"type":"tool","type":"ignored"}'):
            source.write_text(value)
            with self.assertRaises(ValueError):
                preview(self.cfg)

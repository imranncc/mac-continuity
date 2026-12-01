import unittest

from continuity.context import preview
from continuity.receive import find
from continuity.store import publish
from test_receive import Pair


class Search(Pair, unittest.TestCase):
    def test_scope(self):
        a = self.home / "first"
        b = self.home / "second"
        a.write_text("Legend for trails")
        b.write_text("Legend for rivers")
        cfg = dict(
            self.cfg,
            publish=True,
            inputs=[
                dict(project="atlas", file=a, format="memory"),
                dict(project=None, file=b, format="handoff"),
            ],
        )
        publish(cfg, preview(cfg)["approval"], self.view()["checksum"])
        for scope, expected in [
            ({}, [1, 2]),
            (dict(unassigned=True), [2]),
            (dict(project="atlas"), [1]),
        ]:
            view = find(self.reader, "cedar", "LEGEND", **scope)
            self.assertEqual([r["position"] for r in view["reference_only"]], expected)
        self.time.return_value = 131
        self.assertNotIn("reference_only", find(self.reader, "cedar", "Legend"))

    def test_empty(self):
        with self.assertRaises(ValueError):
            find(self.reader, "cedar", "  ")

import unittest

from continuity.bookmarks import bookmarks, reconcile
from continuity.context import preview
from continuity.store import publish
from test_receive import Pair


class Batch(Pair, unittest.TestCase):
    def issue(self, other):
        (self.home / "work/Cove").mkdir()
        (self.home / "archive/Field Notes").mkdir(parents=True)
        self.cfg["projects"]["bay"] = [dict(base="desk", relative=other)]
        result = publish(
            dict(self.cfg, publish=True),
            preview(self.cfg)["approval"],
            self.view()["checksum"],
        )
        return result["checksum"]

    def test_hydration(self):
        key = self.issue("Cove")
        first = reconcile(self.reader, "cedar", key)
        self.assertEqual(first, dict(added=["atlas"], waiting=["bay"], unchanged=[]))
        (self.home / "archive/Cove").mkdir()
        second = reconcile(self.reader, "cedar", key)
        self.assertEqual(second, dict(added=["bay"], waiting=[], unchanged=["atlas"]))
        self.assertEqual(reconcile(self.reader, "cedar", key)["added"], [])

    def test_conflicting_batch(self):
        key = self.issue("Field Notes")
        with self.assertRaises(ValueError):
            reconcile(self.reader, "cedar", key)
        self.assertEqual(bookmarks(), {})

    def test_changed_receipt(self):
        old = self.view()["checksum"]
        self.issue("Cove")
        with self.assertRaises(ValueError):
            reconcile(self.reader, "cedar", old)
        self.assertEqual(bookmarks(), {})

import unittest

from continuity.bookmarks import bookmarks, register
from test_receive import Pair


class Bookmark(Pair, unittest.TestCase):
    def test_retry(self):
        key = self.view()["checksum"]
        with self.assertRaises(ValueError):
            register(self.reader, "cedar", "atlas", key)
        root = self.home / "archive/Field Notes"
        root.mkdir(parents=True)
        for expected in ["registered", "unchanged"]:
            state = register(self.reader, "cedar", "atlas", key)
            self.assertEqual(state["state"], expected)
        self.assertEqual(bookmarks(), {"cedar/atlas": [str(root)]})
        self.reader["bases"] = self.cfg["bases"]
        with self.assertRaises(ValueError):
            register(self.reader, "cedar", "atlas", key)

    def test_consent(self):
        (self.home / "archive/Field Notes").mkdir(parents=True)
        with self.assertRaises(ValueError):
            register(self.reader, "cedar", "atlas", "unreviewed")
        self.assertEqual(bookmarks(), {})

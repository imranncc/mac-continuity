import unittest

from continuity.bookmarks import register
from test_receive import Pair


class Aliases(Pair, unittest.TestCase):
    def test_duplicate_identity(self):
        first = self.home / "archive/Field Notes"
        first.mkdir(parents=True)
        register(self.reader, "cedar", "atlas", self.view()["checksum"])
        from continuity.bookmarks import conflicts

        self.assertTrue(conflicts([str(first)], [[str(first / ".." / first.name)]]))
        self.assertFalse(conflicts([str(first)], [[str(self.home / "absent")]]))

import tempfile
import unittest
from pathlib import Path

from examples.delivery import exercise


class Delivery(unittest.TestCase):
    def test_delayed_reply(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.assertEqual(
                exercise(root),
                ["missing", "Bridge closed", "Bridge reopened", "Map updated"],
            )
            for file in root.glob("*/exchange/*"):
                self.assertNotIn(str(root), file.read_text())
                self.assertNotIn("note.txt", file.read_text())

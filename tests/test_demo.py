import tempfile
import unittest
from pathlib import Path

from examples.demo import exercise


class Demo(unittest.TestCase):
    def test_handoff(self):
        with tempfile.TemporaryDirectory() as folder:
            result = exercise(Path(folder))
            self.assertEqual(result[:4], ["missing", "waiting", "ready", "registered"])
            self.assertIn("trailheads", result[4])
            data = (Path(folder) / "exchange/cedar.continuity.json").read_text()
            self.assertNotIn(folder, data)
            self.assertNotIn("handoff.txt", data)

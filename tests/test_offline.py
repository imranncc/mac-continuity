import json
import subprocess
import sys
import unittest

from continuity.bookmarks import register
from test_receive import Pair


class Offline(Pair, unittest.TestCase):
    def test_disconnected(self):
        folder = self.home / "archive/Field Notes"
        folder.mkdir(parents=True)
        register(self.reader, "cedar", "atlas", self.view()["checksum"])
        self.cfg["hub"].rename(self.home / "offline")
        result = subprocess.check_output(
            [sys.executable, "-B", "-m", "continuity", str(self.file), "bookmarks"],
            text=True,
            timeout=10,
        )
        self.assertEqual(json.loads(result), {"cedar/atlas": [str(folder)]})
        self.assertFalse(self.cfg["hub"].exists())

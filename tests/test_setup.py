import unittest

from continuity.config import inventory, load
from continuity.setup import initialize
from test_config import Fixture


class Setup(Fixture, unittest.TestCase):
    def test_sender(self):
        path = self.home / "writer.json"
        initialize(
            path,
            "oak",
            self.home / "exchange",
            self.home / "work",
            "rivers",
            "Field Notes",
        )
        cfg = load(path)
        self.assertIs(cfg["publish"], False)
        self.assertEqual(inventory(cfg), {"rivers": ["ready"]})
        self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        self.assertEqual(list((self.home / "exchange").iterdir()), [])

    def test_no_clobber(self):
        before = self.file.read_bytes()
        with self.assertRaises(FileExistsError):
            initialize(self.file, "oak", self.cfg["hub"], self.home)
        self.assertEqual(before, self.file.read_bytes())
        with self.assertRaises(ValueError):
            initialize(self.cfg["hub"] / "bad", "oak", self.cfg["hub"], self.home)

    def test_incomplete_pair(self):
        with self.assertRaises(ValueError):
            initialize(
                self.home / "new",
                "oak",
                self.cfg["hub"],
                self.home,
                None,
                "Field Notes",
            )

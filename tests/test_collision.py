import unittest

from continuity.store import publish
from test_store import Local


class Collision(Local, unittest.TestCase):
    def test_foreign_content(self):
        for original in (
            b"broken",
            b"{}",
            b'{"payload": {"snapshot": {"peer": "other"}}}',
        ):
            self.path.write_bytes(original)
            with self.assertRaises((ValueError, KeyError)):
                publish(dict(self.cfg, publish=True), self.key)
            self.assertEqual(self.path.read_bytes(), original)

    def test_compare_before_replace(self):
        cfg = dict(self.cfg, publish=True)
        first = publish(cfg, self.key)
        old = self.path.read_bytes()
        for prior in (None, "mismatch"):
            with self.assertRaises(ValueError):
                publish(cfg, self.key, prior)
            self.assertEqual(self.path.read_bytes(), old)
        publish(cfg, self.key, first["checksum"])
        self.path.unlink()
        with self.assertRaises(ValueError):
            publish(cfg, self.key, first["checksum"])

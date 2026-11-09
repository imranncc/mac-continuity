from support import Workspace


class Phase03(Workspace):
    def test_linked_lock(self):
        import os

        from continuity.store import lock, private_dir

        os.link(self.note, private_dir() / "job.lock")
        with self.assertRaises(ValueError), lock("job.lock"):
            self.fail()
        self.assertEqual(self.note.read_text(), "Trail open")

    def test_split_link(self):
        import os

        from continuity.store import replace

        linked = self.home / "alias"
        os.link(self.note, linked)
        with self.assertRaises(ValueError):
            replace(linked, {"note": "changed"})
        self.assertTrue(linked.samefile(self.note))

    def test_short_write(self):
        import tempfile
        from unittest.mock import patch

        from continuity.store import replace

        original = tempfile.NamedTemporaryFile

        def short(**kwargs):
            stream = original(**kwargs)
            stream.write = lambda value: 1
            return stream

        with patch("tempfile.NamedTemporaryFile", short), self.assertRaises(OSError):
            replace(self.note, {"text": "new"})
        self.assertEqual(self.note.read_text(), "Trail open")
        self.assertFalse(list(self.home.glob("tmp*")))

    def test_durability(self):
        from unittest.mock import patch

        from continuity.store import replace

        with (
            patch("os.fsync", side_effect=OSError),
            self.assertRaisesRegex(OSError, "staging flush"),
        ):
            replace(self.note, {})
        self.assertEqual(self.note.read_text(), "Trail open")
        import runpy
        import sys

        with (
            patch.object(sys, "argv", ["continuity", str(self.config), "check"]),
            patch("pathlib.Path.open", side_effect=PermissionError),
            self.assertRaisesRegex(SystemExit, "Access denied"),
        ):
            runpy.run_module("continuity.__main__", run_name="__main__")

    def test_lost_ack(self):
        from unittest.mock import patch

        from continuity.context import preview
        from continuity.store import publish, target

        def race(path, data):
            path.write_text("changed")

        with patch("continuity.store.replace", race), self.assertRaises(OSError):
            publish(self.cfg, preview(self.cfg)["approval"])
        self.assertEqual(target(self.cfg, "oak").read_text(), "changed")

    def test_recover(self):
        from unittest.mock import patch

        from continuity.context import preview
        from continuity.store import publish, receipt, target

        with (
            patch("continuity.config.read", side_effect=OSError),
            self.assertRaises(OSError),
        ):
            publish(self.cfg, preview(self.cfg)["approval"])
        path = target(self.cfg, "oak")
        stamp = path.stat().st_mtime_ns
        import json

        self.assertEqual(
            receipt(self.cfg)["checksum"], json.loads(path.read_text())["checksum"]
        )
        self.assertEqual(path.stat().st_mtime_ns, stamp)

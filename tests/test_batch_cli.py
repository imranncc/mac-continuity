import json
import subprocess
import sys
import unittest

from continuity.store import publish
from test_store import Local


class Receipt(Local, unittest.TestCase):
    def test_cli_retry(self):
        key = publish(dict(self.cfg, publish=True), self.key)["checksum"]
        self.file.write_text(
            json.dumps(
                dict(self.spec, peer="birch", projects={}, bases={"desk": "archive"})
            )
        )
        argv = [
            sys.executable,
            "-B",
            "-m",
            "continuity",
            str(self.file),
            "reconcile",
            "cedar",
            "--checksum",
        ]
        denied = subprocess.run(
            argv + ["wrong"], capture_output=True, text=True, timeout=10
        )
        self.assertNotEqual(denied.returncode, 0)
        self.assertIn("Catalog not applied", denied.stderr)
        self.assertNotIn(str(self.home), denied.stderr)
        for field in ("waiting", "added", "unchanged"):
            result = json.loads(subprocess.check_output(argv + [key], timeout=10))
            self.assertEqual(result[field], ["atlas"])
            if field == "waiting":
                (self.home / "archive/Field Notes").mkdir(parents=True)

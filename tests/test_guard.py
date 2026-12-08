import json
import subprocess
import sys
import unittest

from continuity.guard import admit, run
from continuity.store import lock
from test_store import Local


class Gate(Local, unittest.TestCase):
    def test_probes(self):
        def check(pressure="1", process="", live=(), reuse=None):
            devices = [dict(udid=i, state="Booted") for i in live]
            values = iter(
                [pressure, process, json.dumps(dict(devices={"set": devices}))]
            )
            admit(lambda *args: next(values), reuse)

        check()
        check(live=["a"], reuse="a")
        for options in [
            dict(pressure="2"),
            dict(process="xcodebuild"),
            dict(live=["a"]),
            dict(live=["a"], reuse="b"),
            dict(live=["a", "b"], reuse="a"),
        ]:
            with self.assertRaises(ValueError):
                check(**options)

    def test_exec(self):
        # The child must still hold the descriptor after exec.
        code = """from continuity.store import lock
try:
    with lock('foreground.lock'):
        raise SystemExit(9)
except BlockingIOError:
    raise SystemExit(7)
"""
        argv = [
            sys.executable,
            "-B",
            "-m",
            "continuity",
            str(self.file),
            "run",
            sys.executable,
            "-B",
            "-c",
            code,
        ]
        result = subprocess.run(argv, timeout=10)
        self.assertEqual(result.returncode, 7)
        with lock("foreground.lock"):
            with self.assertRaises(BlockingIOError):
                run(["unused"])
        with self.assertRaises(FileNotFoundError):
            run([str(self.home / "absent")])
        with lock("foreground.lock"):
            pass

from support import Workspace


class Phase11(Workspace):
    def test_rollup(self):
        from support import issue_fixture

        issue_fixture(self)
        result = self.call("rollup", "oak", "fir", right=True)
        self.assertEqual(
            result, {"peers": 2, "states": {"current": 1, "missing": 1}, "waiting": 1}
        )

    def test_transcript(self):
        from pathlib import Path

        from continuity.receive import report
        from continuity.store import target

        from support import issue_fixture

        issue_fixture(self)
        target(self.reader, "fir").write_text("corrupt")
        self.assertEqual(
            report(self.reader, ["fir", "oak", "elmwood"]) + "\n",
            Path("examples/diagnosis.txt").read_text(),
        )

    def test_exit_code(self):
        import subprocess
        import sys

        from support import issue_fixture

        issue_fixture(self)
        for expected in (3, 0):
            proc = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    "-m",
                    "continuity",
                    str(self.right),
                    "ready",
                    "oak",
                ],
                capture_output=True,
                timeout=10,
            )
            self.assertEqual((proc.returncode, proc.stdout), (expected, b""))
            if expected:
                (self.other / "desk/Trails").mkdir()

    def test_seconds(self):
        from unittest.mock import patch

        from continuity.receive import deadlines

        from support import issue_fixture

        self.reader["ttl"] = 5
        with patch("time.time", return_value=100):
            issue_fixture(self)
        for now, expected in [
            (97, {"clock_lead_seconds": 3}),
            (105, {"valid_for_seconds": 0}),
            (106, {"overdue_seconds": 1}),
        ]:
            with patch("time.time", return_value=now):
                self.assertEqual(deadlines(self.reader, ["oak"])["oak"], expected)

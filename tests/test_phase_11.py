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

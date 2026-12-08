from support import Workspace


class Phase11(Workspace):
    def test_rollup(self):
        from support import issue_fixture

        issue_fixture(self)
        result = self.call("rollup", "oak", "fir", right=True)
        self.assertEqual(
            result, {"peers": 2, "states": {"current": 1, "missing": 1}, "waiting": 1}
        )

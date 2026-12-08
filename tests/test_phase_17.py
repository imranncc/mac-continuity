from support import Workspace


class Phase17(Workspace):
    def test_receipt(self):
        from support import issue_fixture

        key = issue_fixture(self)
        (self.other / "desk/Trails").mkdir()
        args = ["oak", "--checksum", key]
        before = self.call("acceptance", *args, right=True)
        self.assertEqual(before, dict(state="matched", registration={"new": 1}))
        self.call("reconcile", *args, right=True)
        after = self.call("acceptance", *args, right=True)
        self.assertEqual(after["registration"], {"same": 1})

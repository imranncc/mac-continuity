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

    def test_bounded(self):
        from unittest.mock import patch

        from continuity.acceptance import acceptance
        from continuity.receive import inspect_peer

        from support import issue_fixture

        key = issue_fixture(self, projects={f"map{i}": [self.item] for i in range(40)})
        with patch("continuity.acceptance.inspect_peer", wraps=inspect_peer) as read:
            self.assertEqual(
                acceptance(self.reader, "oak", key)["registration"], {"waiting": 40}
            )
            self.assertEqual(read.call_count, 2)
        view = inspect_peer(self.reader, "oak")
        with patch(
            "continuity.acceptance.inspect_peer",
            side_effect=[view, dict(view, availability={})],
        ):
            self.assertEqual(acceptance(self.reader, "oak", key), {"state": "changed"})

    def test_expected(self):
        from support import issue_fixture

        key = issue_fixture(self)
        result = self.call("scope", "oak", "other", "--checksum", key, right=True)
        self.assertEqual(result, dict(state="different", missing=1, unexpected=1))

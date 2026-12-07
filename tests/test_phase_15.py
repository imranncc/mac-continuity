from support import Workspace


class Phase15(Workspace):
    def test_interrupted(self):
        from examples.provider import deliver

        name = "oak.continuity.json"
        (self.hub / name).write_text("replacement")
        (self.other / name).write_text("original")
        self.assertEqual(deliver(self.hub, self.other, "oak", True), "interrupted")
        self.assertEqual((self.other / name).read_text(), "original")
        self.assertFalse(list(self.other.glob("tmp*")))

    def test_corruption(self):
        from examples.provider import damage_trial

        from support import issue_fixture

        self.reader["hub"] = self.other
        issue_fixture(self, notes=[dict(text="Open", project=None, role="user")])
        self.assertEqual(damage_trial(self.cfg, self.reader), ["invalid", "current"])

    def test_clock_matrix(self):
        from pathlib import Path

        from continuity.store import receipt
        from examples.provider import elapsed_states

        from support import issue_fixture

        issue_fixture(self)
        states = elapsed_states(self.reader, "oak", receipt(self.cfg)["issued"])
        actual = [
            state + (" visible" if visible else " hidden") for state, visible in states
        ]
        self.assertEqual(actual, Path("examples/expiry.txt").read_text().splitlines())

    def test_writer_race(self):
        from continuity.context import preview
        from examples.provider import competing_writer

        key = preview(self.cfg)["approval"]
        self.assertEqual(competing_writer(self.config, key), "deferred")
        self.assertFalse(list(self.hub.iterdir()))
        self.assertEqual(self.call("publish", "--approve", key)["published"], "oak")

    def test_accounts(self):
        import json

        from continuity.config import load
        from continuity.context import preview
        from examples.provider import split_accounts

        (self.other / "desk/Trails").mkdir()
        spec = dict(self.spec, peer="elm", bases={"desk": "desk"})
        self.right.write_text(json.dumps(spec))
        self.assertEqual(
            split_accounts(self.right, preview(load(self.right))["approval"]), "elm"
        )
        a = self.home / ".workspace-continuity/publish.lock"
        b = self.other / ".workspace-continuity/publish.lock"
        self.assertFalse(a.samefile(b))
        self.assertEqual([p.name for p in self.hub.iterdir()], ["elm.continuity.json"])

    def test_rollback(self):
        from unittest.mock import patch

        from examples.provider import deliver, out_of_order

        from support import issue_fixture

        old = self.root / "old"
        old.mkdir()
        self.reader["hub"] = self.other
        with patch("time.time", return_value=100):
            issue_fixture(self)
            deliver(self.hub, old, "oak")
            key = issue_fixture(
                self, notes=[dict(role="user", project=None, text="changed")]
            )
            result = out_of_order(self.reader, "oak", key, [self.hub, old, self.hub])
        self.assertEqual(result, ["matched", "different", "matched"])

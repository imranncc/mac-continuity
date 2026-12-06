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

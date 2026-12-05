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

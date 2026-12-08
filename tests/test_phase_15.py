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

from support import Workspace


class Phase07(Workspace):
    def test_nonempty(self):
        from examples.demo import exercise

        with self.assertRaises(ValueError):
            exercise(self.home)
        self.assertEqual(self.note.read_text(), "Trail open")
        self.assertFalse((self.home / "exchange").exists())

    def test_leak(self):
        from examples.demo import inspect_exchange

        (self.hub / "cedar.continuity.json").write_text("{}")
        (self.hub / "extra").write_text("private")
        with self.assertRaisesRegex(ValueError, "unexpected shared"):
            inspect_exchange(self.root)

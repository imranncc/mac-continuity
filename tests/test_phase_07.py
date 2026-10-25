from support import Workspace


class Phase07(Workspace):
    def test_nonempty(self):
        from examples.demo import exercise

        with self.assertRaises(ValueError):
            exercise(self.home)
        self.assertEqual(self.note.read_text(), "Trail open")
        self.assertFalse((self.home / "exchange").exists())

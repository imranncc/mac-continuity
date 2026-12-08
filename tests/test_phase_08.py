from support import Workspace


class Phase08(Workspace):
    def test_linked_setup(self):
        from continuity.setup import initialize

        (self.home / "work/Shortcut").symlink_to(self.other)
        path = self.home / "alias.json"
        with self.assertRaises(ValueError):
            initialize(path, "fir", self.hub, self.home / "work", "path", "Shortcut")
        self.assertFalse(path.exists())

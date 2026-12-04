from support import Workspace


class Phase14(Workspace):
    def test_late_link(self):
        from continuity.bookmarks import conflicts

        self.folder.rmdir()
        self.folder.symlink_to(self.other)
        with self.assertRaises(ValueError):
            conflicts([str(self.folder)], [])

    def test_occupied(self):
        from continuity.bookmarks import conflicts

        with self.assertRaises(ValueError):
            conflicts([str(self.folder)], [[str(self.note)]])
        self.assertFalse(conflicts([str(self.folder)], [[str(self.home / "absent")]]))

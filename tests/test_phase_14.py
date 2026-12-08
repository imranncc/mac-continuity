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

    def test_nesting(self):
        from continuity.bookmarks import overlaps
        from continuity.store import private_dir, replace

        replace(
            private_dir() / "bookmarks.json",
            {
                "oak/a": [str(self.home)],
                "oak/b": [str(self.folder)],
                "oak/c": [str(self.folder)],
            },
        )
        self.assertEqual([r[-1] for r in overlaps()], ["nested", "nested", "same"])

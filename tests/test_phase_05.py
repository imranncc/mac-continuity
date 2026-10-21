from support import Workspace


class Phase05(Workspace):
    def test_private(self):
        from continuity.bookmarks import bookmarks
        from continuity.store import private_dir

        p = private_dir() / "bookmarks.json"
        p.write_text("{}")
        p.chmod(0o640)
        with self.assertRaises(ValueError):
            bookmarks()
        p.chmod(0o600)
        self.assertEqual(bookmarks(), {})

    def test_malformed(self):
        from continuity.bookmarks import register
        from continuity.store import private_dir, replace

        from support import issue_fixture

        p = private_dir() / "bookmarks.json"
        replace(p, {"elm/bay": ["../work"]})
        before = p.read_bytes()
        (self.other / "desk/Trails").mkdir()
        with self.assertRaises(ValueError):
            register(self.reader, "oak", "map", issue_fixture(self))
        self.assertEqual(p.read_bytes(), before)

    def test_saved(self):
        from continuity.bookmarks import inventory_saved
        from continuity.store import private_dir, replace

        replace(private_dir() / "bookmarks.json", {"oak/map": [str(self.folder)]})
        result = inventory_saved()
        self.assertEqual(result["counts"], {"oak/map": 1})
        self.assertNotIn(str(self.folder), str(result))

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

    def test_forget(self):
        from continuity.bookmarks import bookmarks, forget, inventory_saved
        from continuity.store import private_dir, replace

        p = private_dir() / "bookmarks.json"
        old = inventory_saved()["revision"]
        replace(p, {"oak/map": [str(self.folder)], "elm/bay": [str(self.other)]})
        with self.assertRaises(ValueError):
            forget("oak", "map", old)
        forget("oak", "map", inventory_saved()["revision"])
        self.assertTrue(self.folder.exists())
        self.assertEqual(list(bookmarks()), ["elm/bay"])

    def test_compare(self):
        from continuity.bookmarks import bookmarks, compare, register

        from support import issue_fixture

        key = issue_fixture(self)
        (self.other / "desk/Trails").mkdir()
        register(self.reader, "oak", "map", key)
        old = bookmarks()
        self.reader["bases"] = self.cfg["bases"]
        self.assertEqual(compare(self.reader, "oak", "map")["state"], "moved")
        self.assertEqual(bookmarks(), old)

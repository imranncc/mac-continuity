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

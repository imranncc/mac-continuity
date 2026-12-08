from support import Workspace


class Phase13(Workspace):
    def test_local_status(self):
        from continuity.store import private_dir, replace

        replace(
            private_dir() / "bookmarks.json",
            {"oak/map": [str(self.home / "gone"), str(self.note), str(self.folder)]},
        )
        self.hub.rmdir()
        self.assertEqual(
            self.call("local-status"), {"oak/map": ["missing", "occupied", "present"]}
        )

    def test_one_root(self):
        from continuity.bookmarks import local_roots
        from continuity.store import private_dir, replace

        replace(
            private_dir() / "bookmarks.json",
            {"oak/map": [str(self.folder)], "oak/else": [str(self.other)]},
        )
        self.assertEqual(local_roots("oak", "map"), {"local": [str(self.folder)]})
        self.folder.rmdir()
        self.folder.symlink_to(self.other)
        with self.assertRaises(ValueError):
            local_roots("oak", "map")

    def test_backup(self):
        from continuity.bookmarks import checkpoint, inventory_saved
        from continuity.store import private_dir

        key = inventory_saved()["revision"]
        self.assertTrue(checkpoint(key)["created"])
        self.assertFalse(checkpoint(key)["created"])
        self.assertEqual(len(list(private_dir().glob("checkpoint-*"))), 1)
        self.assertFalse(list(self.hub.iterdir()))

    def test_restore(self):
        from continuity.bookmarks import (
            bookmarks,
            checkpoint,
            forget,
            inventory_saved,
            restore,
        )
        from continuity.store import private_dir, replace

        original = {"oak/map": [str(self.folder)]}
        replace(private_dir() / "bookmarks.json", original)
        key = inventory_saved()["revision"]
        checkpoint(key)
        forget("oak", "map", key)
        with self.assertRaises(ValueError):
            restore(key, key)
        restore(key, inventory_saved()["revision"])
        self.assertEqual(bookmarks(), original)

    def test_retention(self):
        from continuity.bookmarks import checkpoint, discard, inventory_saved
        from continuity.store import private_dir

        key = inventory_saved()["revision"]
        checkpoint(key)
        path = private_dir() / ("checkpoint-" + key + ".json")
        original = path.read_bytes()
        path.write_text("damaged")
        for arg in (key, "../invalid"):
            with self.assertRaises(ValueError):
                discard(arg)
        path.write_bytes(original)
        discard(key)
        self.assertFalse(path.exists())

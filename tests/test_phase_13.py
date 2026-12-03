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

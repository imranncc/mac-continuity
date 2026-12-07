from support import Workspace


class Phase16(Workspace):
    def test_dry_run(self):
        from continuity.bookmarks import bookmarks, reconcile

        from support import issue_fixture

        (self.other / "desk/Trails").mkdir()
        key = issue_fixture(self)
        result = reconcile(self.reader, "oak", key, dry_run=True)
        self.assertEqual(result["would_add"], ["map"])
        self.assertEqual(bookmarks(), {})
        self.assertEqual(
            reconcile(self.reader, "oak", key)["added"], result["would_add"]
        )

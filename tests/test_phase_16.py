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

    def test_subset(self):
        from continuity.bookmarks import bookmarks, reconcile

        from support import issue_fixture

        for folder in ["Trails", "Cove"]:
            (self.other / "desk" / folder).mkdir()
        key = issue_fixture(
            self,
            projects={
                "map": [self.item],
                "water": [dict(base="desk", relative="Cove")],
            },
        )
        with self.assertRaises(ValueError):
            reconcile(self.reader, "oak", key, only=["unknown"])
        reconcile(self.reader, "oak", key, only=["water"])
        self.assertEqual(list(bookmarks()), ["oak/water"])

    def test_midflight(self):
        from unittest.mock import patch

        from continuity.bookmarks import bookmarks, reconcile
        from continuity.receive import inspect_peer

        from support import issue_fixture

        (self.other / "desk/Trails").mkdir()
        key = issue_fixture(self)
        first = inspect_peer(self.reader, "oak")
        with (
            patch(
                "continuity.bookmarks.inspect_peer",
                side_effect=[first, dict(first, checksum="new")],
            ),
            self.assertRaises(ValueError),
        ):
            reconcile(self.reader, "oak", key)
        self.assertEqual(bookmarks(), {})

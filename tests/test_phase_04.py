from support import Workspace


class Phase04(Workspace):
    def test_schema(self):
        import json

        from continuity.receive import inspect_peer

        from support import issue_fixture

        issue_fixture(self)
        path = next(self.hub.iterdir())
        obj = json.loads(path.read_text())
        obj["extra"] = "outside"
        path.write_text(json.dumps(obj))
        with self.assertRaises(ValueError):
            inspect_peer(self.reader, "oak")

    def test_dangling(self):
        from continuity.receive import inspect_peer
        from continuity.store import target

        path = target(self.reader, "oak")
        path.symlink_to(self.home / "not-here")
        with self.assertRaises(ValueError):
            inspect_peer(self.reader, "oak")
        path.unlink()
        self.assertEqual(inspect_peer(self.reader, "oak")["state"], "missing")

    def test_remote_duplicates(self):
        from continuity.receive import inspect_peer

        from support import issue_fixture

        issue_fixture(self, projects={"map": [self.item, self.item]})
        with self.assertRaises(ValueError):
            inspect_peer(self.reader, "oak")

    def test_remote_filter(self):
        from continuity.receive import inspect_peer

        from support import issue_fixture

        issue_fixture(
            self, notes=[dict(role="user", project=None, text="secret marker")]
        )
        with self.assertRaises(ValueError):
            inspect_peer(self.reader, "oak")

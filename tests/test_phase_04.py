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

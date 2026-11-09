from support import Workspace


class Phase09(Workspace):
    def test_strict(self):
        from continuity.config import parse
        from continuity.store import receipt, target

        with self.assertRaises(ValueError):
            parse('{"age":NaN}')
        target(self.cfg, "oak").write_text('{"payload":{},"payload":{}}')
        with self.assertRaises(ValueError):
            receipt(self.cfg)

    def test_self(self):
        import os

        from continuity.store import private_dir

        os.link(self.note, self.home / "alias")
        for path in (
            self.config,
            private_dir() / "bookmarks.json",
            self.home / "alias",
        ):
            self.spec["inputs"] = [dict(self.input, file=str(path))]
            with self.assertRaises(ValueError):
                self.save()

    def test_format(self):
        from continuity.context import preview

        self.spec["inputs"] = [self.input]
        cfg = self.save()
        self.note.write_text('  {"channel":"analysis"}')
        with self.assertRaises(ValueError):
            preview(cfg)
        self.note.write_text("Open meadow")
        self.assertEqual(preview(cfg)["snapshot"]["notes"][0]["text"], "Open meadow")

    def test_select(self):
        from continuity.setup import select_note, settings

        r = settings(self.config)["revision"]
        with self.assertRaises(ValueError):
            select_note(self.config, r, "unknown", "draft.txt")
        result = select_note(self.config, r, "handoff", "draft.txt", "map")
        self.assertEqual(result["inputs"], 1)
        self.assertFalse(result["publish"])

    def test_clear(self):
        from continuity.setup import clear_inputs, settings

        self.spec["inputs"] = [self.input]
        self.save()
        old = self.hub / "prior"
        old.write_text("earlier")
        result = clear_inputs(self.config, settings(self.config)["revision"])
        self.assertEqual((result["inputs"], result["publish"]), (0, False))
        self.assertEqual(
            (old.read_text(), self.note.read_text()), ("earlier", "Trail open")
        )

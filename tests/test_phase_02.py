from support import Workspace


class Phase02(Workspace):
    def test_sidechain(self):
        import json

        from continuity.context import messages

        rows = [
            dict(type="user", message=dict(content="main")),
            dict(type="user", isSidechain=True, message=dict(content="other")),
            dict(type="user", message=dict(content="other", isSidechain=True)),
        ]
        self.assertEqual(
            list(messages("\n".join(map(json.dumps, rows)), "claude")),
            [("user", "main")],
        )

    def test_conflict(self):
        from continuity.context import messages

        row = '{"type":"user","uuid":"a","message":{"content":"open"}}'
        self.assertEqual(len(list(messages(row + "\n" + row, "claude"))), 1)
        with self.assertRaises(ValueError):
            list(messages(row + "\n" + row.replace("open", "closed"), "claude"))

    def test_unicode(self):
        from continuity.context import OMIT, clean

        self.assertEqual(clean("ｐａｓｓｗｏｒｄ example"), OMIT)
        self.assertEqual(clean("pass\u200bword example"), OMIT)
        self.assertEqual(clean("café"), "café")

    def test_control(self):
        from continuity.context import OMIT, clean

        for sample in ("Cookie: sample\ncontinued", "before\x1b[2Jafter", "OTP=abc"):
            self.assertEqual(clean(sample), OMIT)
        self.assertEqual(clean("one\ntwo"), "one\ntwo")

    def test_budget(self):
        from continuity.context import preview

        second = self.home / "other"
        for path in (second, self.note):
            path.write_text("secret" + "x" * 530000)
        self.spec["inputs"] = [self.input, dict(self.input, file="other")]
        with self.assertRaises(ValueError):
            preview(self.save())

    def test_summary(self):
        self.note.write_text("secret example")
        self.spec["inputs"] = [dict(self.input, project=None)]
        self.save()
        result = self.call("summary")
        self.assertEqual((result["withheld"], result["unassigned"]), (1, 1))
        self.assertEqual(
            set(result), {"projects", "messages", "withheld", "unassigned", "bytes"}
        )

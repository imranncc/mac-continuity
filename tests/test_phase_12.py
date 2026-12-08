from support import Workspace


class Phase12(Workspace):
    def test_accent(self):
        from continuity.receive import find

        from support import issue_fixture

        issue_fixture(self, notes=[dict(role="user", project=None, text="Café")])
        result = find(self.reader, "oak", "CAFE\u0301")
        self.assertEqual(result["reference_only"][0]["text"], "Café")

    def test_role(self):
        from continuity.receive import find

        from support import issue_fixture

        issue_fixture(
            self,
            notes=[
                dict(role=r, project=None, text="Review") for r in ["assistant", "user"]
            ],
        )
        rows = find(self.reader, "oak", "review", role="user")["reference_only"]
        self.assertEqual([r["position"] for r in rows], [2])

    def test_positions(self):
        from support import issue_fixture

        issue_fixture(
            self, notes=[dict(role="memory", project="map", text="Fictional draft")]
        )
        result = self.call("find", "oak", "draft", "--positions", right=True)
        self.assertEqual(result["reference_only"], [dict(position=1, role="memory")])

    def test_turn(self):
        from continuity.receive import read_turn

        from support import issue_fixture

        old = issue_fixture(self, notes=[dict(role="user", project=None, text="first")])
        new = issue_fixture(
            self, notes=[dict(role="user", project=None, text="second")]
        )
        for key, pos in [(old, 1), (new, 0)]:
            with self.assertRaises(ValueError):
                read_turn(self.reader, "oak", key, pos)
        self.assertEqual(
            read_turn(self.reader, "oak", new, 1)["reference_only"]["text"], "second"
        )

    def test_stdin(self):
        import json
        import subprocess
        import sys

        from support import issue_fixture

        issue_fixture(self, notes=[dict(role="user", project=None, text="bluebell")])
        result = subprocess.check_output(
            [
                sys.executable,
                "-B",
                "-m",
                "continuity",
                str(self.right),
                "find",
                "oak",
                "--stdin",
                "--positions",
            ],
            input=b"bluebell\n",
            timeout=10,
        )
        self.assertNotIn(b"bluebell", result)
        self.assertEqual(json.loads(result)["reference_only"][0]["position"], 1)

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

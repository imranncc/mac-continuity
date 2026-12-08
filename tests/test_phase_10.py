from support import Workspace


class Phase10(Workspace):
    def test_prior_schema(self):
        from continuity.store import prior_checksum

        from support import issue_fixture

        issue_fixture(self, future="additional")
        with self.assertRaises(ValueError):
            prior_checksum(self.cfg)

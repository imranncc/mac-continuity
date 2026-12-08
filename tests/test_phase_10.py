from support import Workspace


class Phase10(Workspace):
    def test_prior_schema(self):
        from continuity.store import prior_checksum

        from support import issue_fixture

        issue_fixture(self, future="additional")
        with self.assertRaises(ValueError):
            prior_checksum(self.cfg)

    def test_receipt_race(self):
        from unittest.mock import patch

        from continuity.store import receipt

        from support import issue_fixture

        issue_fixture(self)
        with (
            patch("continuity.store.prior_checksum", return_value="different"),
            self.assertRaises(ValueError),
        ):
            receipt(self.cfg)

    def test_diff(self):
        from continuity.context import preview
        from continuity.store import compare_outgoing, publish, target

        self.spec["inputs"] = [self.input]
        cfg = self.save()
        self.assertEqual(compare_outgoing(cfg)["state"], "first")
        publish(cfg, preview(cfg)["approval"])
        old = target(cfg, "oak").read_bytes()
        self.assertEqual(compare_outgoing(cfg)["state"], "same")
        self.note.write_text("Changed")
        self.assertTrue(compare_outgoing(cfg)["notes_changed"])
        self.assertEqual(old, target(cfg, "oak").read_bytes())

    def test_changed_only(self):
        from unittest.mock import patch

        from continuity.context import preview
        from continuity.store import publish, target

        key = preview(self.cfg)["approval"]
        first = publish(self.cfg, key)
        old = target(self.cfg, "oak").read_bytes()
        with patch("time.time", return_value=300):
            result = publish(self.cfg, key, first["checksum"], True)
        self.assertTrue(result["unchanged"])
        self.assertEqual(target(self.cfg, "oak").read_bytes(), old)

    def test_clock(self):
        from unittest.mock import patch

        from continuity.context import preview
        from continuity.store import prior_checksum, publish

        key = preview(self.cfg)["approval"]
        with patch("time.time", return_value=100):
            prior = publish(self.cfg, key)["checksum"]
        with patch("time.time", return_value=99), self.assertRaises(ValueError):
            publish(self.cfg, key, prior)
        self.assertEqual(prior_checksum(self.cfg), prior)

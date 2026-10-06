from support import Workspace


class Phase01(Workspace):
    def test_maps(self):
        for field in ("projects", "bases"):
            self.spec[field] = []
            with self.assertRaises(ValueError):
                self.save()
            self.spec[field] = {}
        self.assertEqual(self.save()["projects"], {})

    def test_exchange(self):
        for path in (self.hub, self.hub / "incoming"):
            self.spec["bases"]["desk"] = str(path)
            with self.assertRaises(ValueError):
                self.save()

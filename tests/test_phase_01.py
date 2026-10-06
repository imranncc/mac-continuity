from support import Workspace


class Phase01(Workspace):
    def test_maps(self):
        for field in ("projects", "bases"):
            self.spec[field] = []
            with self.assertRaises(ValueError):
                self.save()
            self.spec[field] = {}
        self.assertEqual(self.save()["projects"], {})

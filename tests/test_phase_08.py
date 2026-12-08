from support import Workspace


class Phase08(Workspace):
    def test_linked_setup(self):
        from continuity.setup import initialize

        (self.home / "work/Shortcut").symlink_to(self.other)
        path = self.home / "alias.json"
        with self.assertRaises(ValueError):
            initialize(path, "fir", self.hub, self.home / "work", "path", "Shortcut")
        self.assertFalse(path.exists())

    def test_ttl(self):
        from continuity.config import load
        from continuity.setup import initialize

        path = self.home / "fast.json"
        with self.assertRaises(ValueError):
            initialize(path, "fir", self.hub, self.home, ttl=0)
        self.assertFalse(path.exists())
        initialize(path, "fir", self.hub, self.home, ttl=2592000)
        self.assertEqual(load(path)["ttl"], 2592000)

    def test_settings(self):
        from continuity.setup import settings

        one = settings(self.config)
        self.spec["ttl"] = 80
        self.save()
        two = settings(self.config)
        self.assertNotEqual(one["revision"], two["revision"])
        self.assertNotIn(str(self.home), str(two))

    def test_switch(self):
        from continuity.setup import settings, sharing

        key = settings(self.config)["revision"]
        self.assertFalse(sharing(self.config, key, "off")["publish"])
        with self.assertRaises(ValueError):
            sharing(self.config, key, "on")
        self.assertFalse(list(self.hub.iterdir()))

    def test_attach(self):
        from continuity.setup import attach, settings

        (self.home / "work/Lake").mkdir()
        r = attach(
            self.config, settings(self.config)["revision"], "lake", "desk", "Lake"
        )
        self.assertEqual(r["projects"], ["lake", "map"])
        self.assertFalse(r["publish"])
        with self.assertRaises(ValueError):
            attach(self.config, r["revision"], "lake", "desk", "Lake")

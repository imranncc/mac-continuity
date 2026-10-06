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

    def test_nested(self):
        from continuity.config import inventory

        inside = self.folder / "exchange"
        inside.mkdir()
        self.spec["hub"] = str(inside)
        with self.assertRaises(ValueError):
            inventory(self.save())

    def test_file_collision(self):
        from continuity.config import inventory

        self.folder.rmdir()
        self.assertEqual(inventory(self.cfg)["map"], ["waiting"])
        self.folder.write_text("occupied")
        with self.assertRaises(ValueError):
            inventory(self.cfg)

    def test_duplicate(self):
        self.spec["projects"]["map"].append(dict(self.item))
        with self.assertRaises(ValueError):
            self.save()
        self.spec["projects"]["map"][1]["base"] = "archive"
        self.assertEqual(len(self.save()["projects"]["map"]), 2)

    def test_diagnosis(self):
        self.spec["projects"]["map"] += [
            dict(base="extra", relative="Lake"),
            dict(base="desk", relative="Lake"),
            dict(base="usb", relative="Bay"),
        ]
        self.spec["bases"]["usb"] = "offline"
        self.save()
        self.assertEqual(
            self.call("diagnose")["map"],
            ["ready", "unmapped", "folder-missing", "base-missing"],
        )

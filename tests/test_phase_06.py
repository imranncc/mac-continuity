from support import Workspace


class Phase06(Workspace):
    def test_stale_device(self):
        from continuity.guard import admit

        def read(command, *args):
            return {"sysctl": "1", "ps": "", "xcrun": '{"devices":{}}'}[command]

        admit(read)
        with self.assertRaises(ValueError):
            admit(read, "fixture")

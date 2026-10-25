from support import Workspace


class Phase06(Workspace):
    def test_stale_device(self):
        from continuity.guard import admit

        def read(command, *args):
            return {"sysctl": "1", "ps": "", "xcrun": '{"devices":{}}'}[command]

        admit(read)
        with self.assertRaises(ValueError):
            admit(read, "fixture")

    def test_transition(self):
        from continuity.guard import admit

        rows = iter(["1", "", '{"devices":{"x":[{"state":"Booting","udid":"a"}]}}'])
        with self.assertRaises(ValueError):
            admit(lambda *a: next(rows), "a")

    def test_report(self):
        from continuity.guard import probe_state

        self.assertEqual(probe_state(lambda *args: "2")["reason"], "memory")
        values = iter(["1", "xcodebuild"])
        self.assertEqual(probe_state(lambda *args: next(values))["reason"], "build")

        def fail(*args):
            raise OSError("private detail")

        self.assertEqual(probe_state(fail), dict(eligible=False, reason="unverified"))

    def test_contender(self):
        from continuity.store import lock

        with lock("foreground.lock"):
            self.assertTrue(self.call("busy")["busy"])
        self.assertFalse(self.call("busy")["busy"])

    def test_nested(self):
        import os
        from unittest.mock import patch

        from continuity.guard import run

        with (
            patch.dict(os.environ, WORKSPACE_CONTINUITY_ACTIVE="1"),
            self.assertRaises(ValueError),
        ):
            run(["unused"])
        with self.assertRaises(FileNotFoundError):
            run([str(self.home / "absent")])
        self.assertNotIn("WORKSPACE_CONTINUITY_ACTIVE", os.environ)

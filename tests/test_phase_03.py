from support import Workspace


class Phase03(Workspace):
    def test_linked_lock(self):
        import os

        from continuity.store import lock, private_dir

        os.link(self.note, private_dir() / "job.lock")
        with self.assertRaises(ValueError), lock("job.lock"):
            self.fail()
        self.assertEqual(self.note.read_text(), "Trail open")

from support import Workspace


class Phase09(Workspace):
    def test_strict(self):
        from continuity.config import parse
        from continuity.store import receipt, target

        with self.assertRaises(ValueError):
            parse('{"age":NaN}')
        target(self.cfg, "oak").write_text('{"payload":{},"payload":{}}')
        with self.assertRaises(ValueError):
            receipt(self.cfg)

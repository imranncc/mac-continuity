import json
import unittest
from unittest.mock import patch

from continuity.context import digest, encode
from continuity.receive import inspect_peer
from continuity.store import publish
from test_store import Local


class Pair(Local):
    def setUp(self):
        super().setUp()
        self.reader = dict(
            self.cfg,
            peer="birch",
            projects={},
            ttl=30,
            bases={"desk": self.home / "archive"},
        )
        clock = patch("time.time", return_value=100)
        self.time = clock.start()
        self.addCleanup(clock.stop)
        publish(dict(self.cfg, publish=True), self.key)

    def view(self):
        return inspect_peer(self.reader, "cedar")


class Receive(Pair, unittest.TestCase):
    def test_clock(self):
        for moment, state in [(99, "future"), (130, "current"), (131, "stale")]:
            self.time.return_value = moment
            data = self.view()
            self.assertEqual(data["state"], state)
            self.assertEqual("reference_only" in data, state == "current")

    def test_other_base(self):
        self.assertEqual(self.view()["availability"]["atlas"], "waiting")
        (self.home / "archive/Field Notes").mkdir(parents=True)
        self.assertEqual(self.view()["availability"]["atlas"], "ready")
        self.path.unlink()
        self.assertEqual(self.view(), {"state": "missing"})

    def test_corruption(self):
        obj = json.loads(self.path.read_bytes())
        obj["payload"]["issued"] = 99
        self.path.write_bytes(encode(obj))
        with self.assertRaises(ValueError):
            self.view()

    def test_untrusted(self):
        for field, value in [
            ("peer", "elm"),
            ("version", 2),
            ("projects", {"a": [dict(base="desk", relative="..")]}),
        ]:
            obj = json.loads(self.path.read_bytes())
            obj["payload"]["snapshot"][field] = value
            obj["checksum"] = digest(encode(obj["payload"]))
            self.path.write_bytes(encode(obj))
            with self.assertRaises(ValueError):
                self.view()

    def test_partial_mapping(self):
        (self.home / "archive/Field Notes").mkdir(parents=True)
        obj = json.loads(self.path.read_bytes())
        roots = obj["payload"]["snapshot"]["projects"]["atlas"]
        roots.append(dict(base="desk", relative="Other"))
        obj["checksum"] = digest(encode(obj["payload"]))
        self.path.write_bytes(encode(obj))
        self.assertEqual(self.view()["availability"]["atlas"], "waiting")

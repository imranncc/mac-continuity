import json
import unittest
from unittest.mock import patch

from continuity.receive import status
from continuity.store import target
from test_receive import Pair


class Summary(Pair, unittest.TestCase):
    def test_mixed(self):
        target(self.reader, "oak").write_text("damaged")
        result = status(self.reader, ["oak", "cedar", "sky"])
        self.assertEqual(result["oak"]["state"], "invalid")
        self.assertEqual(result["sky"]["state"], "missing")
        self.assertEqual(result["cedar"]["waiting"], 1)
        for marker in ("atlas", "Field Notes", str(self.home), "reference_only"):
            self.assertNotIn(marker, json.dumps(result))

    def test_permission(self):
        with patch("continuity.receive.read", side_effect=PermissionError("private")):
            self.assertEqual(
                status(self.reader, ["cedar"]), {"cedar": {"state": "unavailable"}}
            )

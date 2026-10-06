import json
import unittest

import test_config
from continuity.context import messages, preview


class Extract(test_config.Fixture, unittest.TestCase):
    def test_channels(self):
        def turn(channel):
            return json.dumps(
                dict(
                    type="response_item",
                    payload=dict(
                        type="message",
                        channel=channel,
                        role="assistant",
                        content="answer",
                    ),
                )
            )

        rows = [turn(c) for c in ("analysis", "summary", "commentary", "final")]
        self.assertEqual(
            list(messages("\n".join(rows), "codex")), [("assistant", "answer")]
        )

    def test_blocks(self):
        line = json.dumps(
            dict(
                type="user",
                uuid="a",
                message=dict(
                    content=[
                        dict(type="text", text="hello"),
                        dict(type="tool_result", text="discard"),
                    ]
                ),
            )
        )
        for kind in ("claude", "cowork"):
            self.assertEqual(
                list(messages(line + "\n" + line, kind)), [("user", "hello")]
            )

    def test_private(self):
        for text in [
            "verification code here",
            "visit https://example.invalid",
            "see ~/notes",
        ]:
            self.assertEqual(
                list(messages(text, "memory")), [("memory", "[message withheld]")]
            )

    def test_explicit(self):
        (self.home / "ignored").write_text("unselected")
        self.assertEqual(preview(self.cfg)["snapshot"]["notes"], [])
        self.cfg["inputs"] = [dict(format="handoff", file=self.file, project=None)]
        self.file.write_text("fiction")
        snap = preview(self.cfg)["snapshot"]
        self.assertEqual(snap["notes"][0]["text"], "fiction")
        self.assertNotIn(str(self.home), json.dumps(snap))

    def test_torn(self):
        with self.assertRaises(ValueError):
            list(messages("{", "codex"))

    def test_limit(self):
        from continuity.config import LIMIT

        self.file.write_bytes(b"x" * (LIMIT + 1))
        self.cfg["inputs"] = [dict(format="memory", file=self.file, project=None)]
        with self.assertRaises(ValueError):
            preview(self.cfg)

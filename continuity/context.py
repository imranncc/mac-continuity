"""Extract only selected, visible messages. Always review the result."""

import hashlib
import json
import re

from .config import LIMIT, inventory, parse, read

PRIVATE = re.compile(
    r"(?i)pass(?:word|code|wd)|pswrd|bearer|secret|verification code|one.time code|"
    r"(?:api|private)[ _-]?key|token|sk-|gh[pousr]_|://|@|(?:^|\s)[/~]|/|"
    r"\b(?:\d{1,3}\.){3}\d{1,3}\b|\b\d{4,8}\b|\.local\b"
)
OMIT = "[message withheld]"


def clean(body):
    import unicodedata

    normalized = unicodedata.normalize("NFKC", body)
    if any(unicodedata.category(ch) == "Cf" for ch in normalized):
        return OMIT
    if re.search(
        r"(?i)\b(?:authorization|cookie|pin|otp)\s*[:=]|\\|[\x00-\x08\x0b-\x1f\x7f]",
        normalized,
    ):
        return OMIT
    return OMIT if PRIVATE.search(normalized) else body


def messages(text, kind):
    if kind in ("handoff", "memory"):
        if text.strip():
            yield kind, clean(text.strip())
        return
    if kind not in ("codex", "claude", "cowork"):
        raise ValueError("unknown format")
    seen = {}
    for line in text.splitlines():
        if not line.strip():
            continue
        record = parse(line)
        event = record.get("type")
        if kind == "codex":
            msg = record.get("payload", {})
            if event != "response_item" or msg.get("type") != "message":
                continue
        else:
            if event not in ("user", "assistant"):
                continue
            msg = record.get("message", {})
        if record.get("isSidechain") or msg.get("isSidechain"):
            continue
        role = msg.get("role", event)
        if role not in ("user", "assistant") or msg.get("channel") not in (
            None,
            "final",
        ):
            continue
        content = msg.get("content", [])
        if isinstance(content, list):
            content = "\n".join(
                b["text"]
                for b in content
                if isinstance(b, dict)
                and b.get("type") in ("text", "input_text", "output_text")
            )
        if not isinstance(content, str):
            raise ValueError("message text expected")
        body = content.strip()
        if not body or body.startswith(
            (
                "<environment_context>",
                "<permissions instructions>",
                "<system-reminder>",
                "# AGENTS.md",
            )
        ):
            continue
        key = record.get("uuid") or msg.get("id")
        signature = (role, body)
        if key and key in seen and seen[key] != signature:
            raise ValueError("conflicting message id")
        if key and key in seen:
            continue
        if key:
            seen[key] = signature
        yield role, clean(body)


def encode(obj):
    return json.dumps(
        obj, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def preview(cfg):
    if any("waiting" in states for states in inventory(cfg).values()):
        raise ValueError("missing local directory")
    notes = []
    remaining = LIMIT
    for item in cfg["inputs"]:
        before = len(notes)
        if item["file"].stat().st_nlink != 1:
            raise ValueError("input changed")
        selected = read(item["file"])
        if item["format"] in ("handoff", "memory") and selected.lstrip().startswith(
            ("{", "[")
        ):
            raise ValueError("review structured input with its provider parser")
        remaining -= len(selected.encode())
        if remaining < 0:
            raise ValueError("combined input budget exceeded")
        for role, body in messages(selected, item["format"]):
            notes.append(dict(project=item["project"], role=role, text=body))
        if len(notes) == before:
            raise ValueError("selected input yielded no visible text")
    data = dict(version=1, peer=cfg["peer"], projects=cfg["projects"], notes=notes)
    if len(encode(data)) > LIMIT - 512:
        raise ValueError("too much context")
    # Bind consent to the resolved local destination without sharing its path.
    return dict(snapshot=data, approval=digest(encode([str(cfg["hub"]), data])))


def summary(cfg):
    snapshot = preview(cfg)["snapshot"]
    rows = snapshot["notes"]
    return dict(
        projects=len(snapshot["projects"]),
        messages=len(rows),
        withheld=sum(row["text"] == OMIT for row in rows),
        unassigned=sum(row["project"] is None for row in rows),
        bytes=len(encode(snapshot)),
    )

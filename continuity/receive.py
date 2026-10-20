"""Read a single peer snapshot without executing its contents."""

import json
import time

from .config import label, locate, read
from .context import digest, encode
from .store import target


def inspect_peer(cfg, peer):
    if cfg["peer"] == peer:
        raise ValueError("expected another peer")
    path = target(cfg, peer)
    if path.is_symlink():
        raise ValueError("linked peer file")
    if not path.exists():
        return dict(state="missing")
    envelope = json.loads(read(path))
    if set(envelope) != {"payload", "checksum"}:
        raise ValueError("unexpected envelope fields")
    payload = envelope["payload"]
    if set(payload) != {"snapshot", "issued"}:
        raise ValueError("unexpected payload fields")
    if digest(encode(payload)) != envelope["checksum"]:
        raise ValueError("checksum")
    snap = payload["snapshot"]
    if (
        set(snap) != {"version", "peer", "projects", "notes"}
        or snap["peer"] != peer
        or type(snap["version"]) is not int
        or snap["version"] != 1
        or type(payload["issued"]) is not int
    ):
        raise ValueError("wrong schema")
    age = int(time.time()) - payload["issued"]
    if age < 0 or age > cfg["ttl"]:
        return dict(state="future" if age < 0 else "stale", age=age)
    available = {}
    for key, roots in snap["projects"].items():
        if not isinstance(roots, list) or not roots:
            raise ValueError("missing roots")
        from .config import validate_roots

        validate_roots(roots)
        resolved = [locate(cfg, r) for r in roots]
        available[label(key)] = "waiting" if None in resolved else "ready"
    if not isinstance(snap["notes"], list):
        raise ValueError("expected notes")
    from .context import clean

    for row in snap["notes"]:
        if (
            set(row) != {"project", "role", "text"}
            or row["role"] not in ("user", "assistant", "memory", "handoff")
            or not isinstance(row["text"], str)
            or row["project"] is not None
            and row["project"] not in available
        ):
            raise ValueError("invalid note")
        if not row["text"].strip() or clean(row["text"]) != row["text"]:
            raise ValueError("unexpected note text")
    return dict(
        state="current",
        age=age,
        availability=available,
        checksum=envelope["checksum"],
        reference_only=snap,
    )


def verify(cfg, peer, expected):
    import re

    if not re.fullmatch("[a-f0-9]{64}", expected):
        raise ValueError("invalid receipt")
    view = inspect_peer(cfg, peer)
    if view["state"] != "current":
        return view
    return dict(
        state="matched" if view["checksum"] == expected else "different",
        age=view["age"],
    )

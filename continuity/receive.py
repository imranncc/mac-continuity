"""Read a single peer snapshot without executing its contents."""

import time

from .config import label, locate, parse, read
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
    envelope = parse(read(path))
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


def status(cfg, peers):
    """Explicit aliases only. A failing peer cannot hide another's state."""
    results = {}
    for peer in peers:
        label(peer)
        if peer == cfg["peer"] or peer in results:
            raise ValueError("expected distinct remote peers")
        try:
            view = inspect_peer(cfg, peer)
            result = {k: view[k] for k in ("state", "age", "checksum") if k in view}
            if "availability" in view:
                flags = list(view["availability"].values())
                result.update(
                    ready=flags.count("ready"),
                    waiting=flags.count("waiting"),
                    notes=len(view["reference_only"]["notes"]),
                )
        except OSError:
            result = dict(state="unavailable")
        except (ValueError, KeyError, TypeError, AttributeError, RecursionError):
            result = dict(state="invalid")
        results[peer] = result
    return results


def find(cfg, peer, query, project=None, unassigned=False, role=None, positions=False):
    """Search one current snapshot. Never save a second transcript."""
    if not query.strip() or (project is not None and unassigned):
        raise ValueError("invalid scope")
    view = inspect_peer(cfg, peer)
    if view["state"] != "current":
        return view
    data = view["reference_only"]
    if project is not None and project not in data["projects"]:
        raise ValueError("unknown project")
    from unicodedata import normalize

    def fold(value):
        return normalize("NFC", value.casefold())

    normalized = fold(query)
    matches = []
    for index, note in enumerate(data["notes"], 1):
        if role is not None and note["role"] != role:
            continue
        if (project is not None or unassigned) and note["project"] != project:
            continue
        if normalized in fold(note["text"]):
            if positions:
                matches.append(dict(position=index, role=note["role"]))
            else:
                matches.append(dict(position=index, **note))
    return dict(state="current", checksum=view["checksum"], reference_only=matches)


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


def rollup(cfg, peers):
    from collections import Counter

    states = status(cfg, peers)
    counts = Counter(row["state"] for row in states.values())
    return dict(
        peers=len(states),
        states=dict(counts),
        waiting=sum(row.get("waiting", 0) for row in states.values()),
    )


def report(cfg, peers):
    counts = rollup(cfg, peers)
    lines = ["Local delivery observation", "Peers checked: " + str(counts["peers"])]
    for state, value in sorted(counts["states"].items()):
        lines.append(state + ": " + str(value))
    lines.append("Waiting projects: " + str(counts["waiting"]))
    return chr(10).join(lines)


def gate(cfg, peers):
    results = status(cfg, peers)
    return all(
        row["state"] == "current" and row["waiting"] == 0 for row in results.values()
    )


def deadlines(cfg, peers):
    result = {}
    for peer, row in status(cfg, peers).items():
        if row["state"] == "current":
            result[peer] = dict(valid_for_seconds=cfg["ttl"] - row["age"])
        elif row["state"] == "stale":
            result[peer] = dict(overdue_seconds=row["age"] - cfg["ttl"])
        elif row["state"] == "future":
            result[peer] = dict(clock_lead_seconds=-row["age"])
        else:
            result[peer] = dict(state=row["state"])
    return result


def read_turn(cfg, peer, expected, position):
    view = inspect_peer(cfg, peer)
    if view["state"] != "current" or view["checksum"] != expected:
        raise ValueError("search result changed")
    notes = view["reference_only"]["notes"]
    if not 1 <= position <= len(notes):
        raise ValueError("missing position")
    return dict(position=position, reference_only=notes[position - 1])

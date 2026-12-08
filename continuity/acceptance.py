"""Local acceptance checks. No background work or synchronization."""

from .bookmarks import bookmarks
from .config import locate
from .receive import inspect_peer


def acceptance(cfg, peer, checksum):
    view = inspect_peer(cfg, peer)
    if view["state"] != "current":
        return dict(state=view["state"])
    if checksum != view["checksum"]:
        return dict(state="different")
    counts = {}
    saved = bookmarks()
    for name, state in view["availability"].items():
        key = state
        if state == "ready":
            roots = view["reference_only"]["projects"][name]
            paths = [str(locate(cfg, root)) for root in roots]
            old = saved.get(peer + "/" + name)
            key = "new" if old is None else "same" if old == paths else "moved"
        counts[key] = counts.get(key, 0) + 1
    final = inspect_peer(cfg, peer)
    if (
        final.get("checksum") != checksum
        or bookmarks() != saved
        or final.get("availability") != view["availability"]
    ):
        return dict(state="changed")
    return dict(state="matched", registration=counts)


def check_scope(cfg, peer, checksum, names):
    view = inspect_peer(cfg, peer)
    if view.get("checksum") != checksum:
        return dict(state="unverified")
    expected = set(names)
    if not expected or len(expected) != len(names):
        raise ValueError("supply distinct expected projects")
    actual = set(view["availability"])
    return dict(
        state="exact" if expected == actual else "different",
        missing=len(expected - actual),
        unexpected=len(actual - expected),
    )


def completion(cfg, peer, checksum):
    result = acceptance(cfg, peer, checksum)
    if result["state"] != "matched":
        return False
    counts = result["registration"]
    return bool(counts) and set(counts) == {"same"}


def next_action(cfg, peer, checksum):
    result = acceptance(cfg, peer, checksum)
    if result["state"] != "matched":
        return {
            "future": "check clock",
            "stale": "request fresh review",
            "missing": "check provider",
            "changed": "inspect again",
            "different": "verify receipt",
        }[result["state"]]
    counts = result["registration"]
    if not counts:
        return "read unassigned notes"
    for state, action in [
        ("moved", "review local mapping"),
        ("waiting", "check folders"),
        ("new", "review registration"),
    ]:
        if counts.get(state):
            return action
    return "confirm project contents"

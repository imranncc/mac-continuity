"""Local acceptance checks. No background work or synchronization."""

from .bookmarks import compare
from .receive import inspect_peer


def acceptance(cfg, peer, checksum):
    view = inspect_peer(cfg, peer)
    if view["state"] != "current":
        return dict(state=view["state"])
    if checksum != view["checksum"]:
        return dict(state="different")
    counts = {}
    for name in view["availability"]:
        state = compare(cfg, peer, name)
        key = state["state"]
        counts[key] = counts.get(key, 0) + 1
    final = inspect_peer(cfg, peer)
    if final.get("checksum") != checksum:
        return dict(state="changed")
    return dict(state="matched", registration=counts)

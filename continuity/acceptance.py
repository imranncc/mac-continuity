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

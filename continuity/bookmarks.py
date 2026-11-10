"""Keep local project references separate from application databases."""

import json

from .config import LIMIT, label, locate, read
from .context import encode
from .receive import inspect_peer
from .store import lock, private_dir, replace


def register(cfg, peer, project, checksum):
    with lock("bookmarks.lock"):
        view = inspect_peer(cfg, peer)
        if (
            view["state"] != "current"
            or view["checksum"] != checksum
            or view["availability"][label(project)] != "ready"
        ):
            raise ValueError("review again")
        roots = view["reference_only"]["projects"][project]
        path = private_dir() / "bookmarks.json"
        saved = json.loads(read(path)) if path.exists() else {}
        key = peer + "/" + project
        resolved = [locate(cfg, r) for r in roots]
        if None in resolved or len(set(resolved)) != len(resolved):
            raise ValueError("unresolved or duplicate roots")
        paths = [str(path) for path in resolved]
        if saved.get(key) == paths:
            return dict(state="unchanged")
        if key in saved or any(set(paths).intersection(old) for old in saved.values()):
            raise ValueError("conflicting registration")
        saved[key] = paths
        if len(encode(saved)) > LIMIT:
            raise ValueError("bookmark limit")
        replace(path, saved)
        return dict(state="registered")


def bookmarks():
    path = private_dir() / "bookmarks.json"
    return json.loads(read(path)) if path.exists() else {}

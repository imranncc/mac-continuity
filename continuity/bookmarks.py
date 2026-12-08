"""Keep local project references separate from application databases."""

from pathlib import Path

from .config import LIMIT, label, locate, read
from .context import encode
from .receive import inspect_peer
from .store import lock, private_dir, replace


def conflicts(paths, groups):
    """Compare directory identities even on case-insensitive volumes."""
    seen = set()
    for group in groups:
        for entry in group:
            if Path(entry).is_symlink():
                raise ValueError("existing bookmark redirected")
            try:
                info = Path(entry).stat()
            except FileNotFoundError:
                continue
            if not Path(entry).is_dir():
                raise ValueError("review occupied bookmark")
            seen.add((info.st_dev, info.st_ino))
    for entry in paths:
        if not Path(entry).is_dir():
            raise ValueError("directory vanished")
        if Path(entry).resolve() != Path(entry):
            raise ValueError("changed directory")
        info = Path(entry).stat()
        identity = (info.st_dev, info.st_ino)
        if identity in seen:
            return True
        seen.add(identity)
    return False


def register(cfg, peer, project, checksum):
    result = reconcile(cfg, peer, checksum, project)
    return dict(state="registered" if result["added"] else "unchanged")


def reconcile(cfg, peer, checksum, project=None, dry_run=False, only=None):
    """Commit all ready roots together after validating the entire batch."""
    with lock("bookmarks.lock"):
        view = inspect_peer(cfg, peer)
        if view["state"] != "current" or view["checksum"] != checksum:
            raise ValueError("review again")
        states = view["availability"]
        if project is not None and states.get(label(project)) != "ready":
            raise ValueError("project unavailable")
        names = [project] if project is not None else sorted(states)
        if only is not None:
            if not only or len(set(only)) != len(only) or not set(only) <= set(names):
                raise ValueError("invalid project subset")
            names = sorted(only)
        saved = bookmarks()
        original = encode(saved)
        result = dict(added=[], unchanged=[], waiting=[])
        for name in names:
            if states[name] != "ready":
                result["waiting"].append(name)
                continue
            roots = view["reference_only"]["projects"][name]
            resolved = [locate(cfg, r) for r in roots]
            if None in resolved:
                raise ValueError("project changed")
            paths = [str(path) for path in resolved]
            key = peer + "/" + name
            if saved.get(key) == paths:
                result["unchanged"].append(name)
                continue
            if key in saved or conflicts(paths, saved.values()):
                raise ValueError("conflicting registration")
            saved[key] = paths
            result["added"].append(name)
        if dry_run:
            return dict(
                would_add=result["added"],
                unchanged=result["unchanged"],
                waiting=result["waiting"],
            )
        if result["added"]:
            latest = inspect_peer(cfg, peer)
            if latest["state"] != "current" or latest["checksum"] != checksum:
                raise ValueError("peer changed during registration")
            for name in result["added"]:
                roots = latest["reference_only"]["projects"][name]
                if [str(locate(cfg, r)) for r in roots] != saved[peer + "/" + name]:
                    raise ValueError("local folders changed")
            if len(encode(saved)) > LIMIT:
                raise ValueError("bookmark limit")
            if encode(bookmarks()) != original:
                raise ValueError("bookmark file changed")
            replace(private_dir() / "bookmarks.json", saved)
            if bookmarks() != saved:
                raise OSError("registration outcome uncertain")
        return result


def bookmarks():
    path = private_dir() / "bookmarks.json"
    if path.is_symlink():
        raise ValueError("linked state")
    if not path.exists():
        return {}
    import os

    info = path.stat()
    if info.st_uid != os.getuid() or info.st_mode & 0o077 or info.st_nlink != 1:
        raise ValueError("insecure bookmarks")
    from pathlib import Path

    from .config import parse

    saved = parse(read(path))
    if not isinstance(saved, dict):
        raise ValueError("invalid state")
    for key, paths in saved.items():
        owner, name = key.split("/")
        label(owner)
        label(name)
        if not isinstance(paths, list) or not paths:
            raise ValueError("missing directories")
        for value in paths:
            if not isinstance(value, str):
                raise ValueError("invalid bookmark value")
            item = Path(value)
            if not item.is_absolute() or ".." in item.parts:
                raise ValueError("unsafe directory")
    return saved


def inventory_saved():
    from .context import digest

    saved = bookmarks()
    return dict(
        revision=digest(encode(saved)),
        counts={name: len(paths) for name, paths in saved.items()},
    )


def forget(peer, project, revision):
    from .context import digest

    with lock("bookmarks.lock"):
        saved = bookmarks()
        key = label(peer) + "/" + label(project)
        if digest(encode(saved)) != revision or key not in saved:
            raise ValueError("review bookmarks again")
        del saved[key]
        replace(private_dir() / "bookmarks.json", saved)
        return dict(removed=key, remaining=len(saved))


def compare(cfg, peer, project):
    key = label(peer) + "/" + label(project)
    view = inspect_peer(cfg, peer)
    if view["state"] != "current":
        return dict(state=view["state"])
    if project not in view["availability"]:
        return dict(state="unlisted")
    if view["availability"][project] != "ready":
        return dict(state="waiting")
    paths = [str(locate(cfg, r)) for r in view["reference_only"]["projects"][project]]
    old = bookmarks().get(key)
    return dict(state="new" if old is None else "same" if old == paths else "moved")


def health():
    from pathlib import Path

    result = {}
    for name, paths in bookmarks().items():
        states = []
        for value in paths:
            path = Path(value)
            try:
                if path.is_symlink() or path.resolve() != path:
                    states.append("redirected")
                elif path.is_dir():
                    states.append("present")
                elif path.exists():
                    states.append("occupied")
                else:
                    states.append("missing")
            except (RuntimeError, OSError):
                states.append("unavailable")
        result[name] = states
    return result


def local_roots(peer, project):
    key = label(peer) + "/" + label(project)
    with lock("bookmarks.lock"):
        if any(state != "present" for state in health()[key]):
            raise ValueError("local root unavailable")
        return dict(local=bookmarks()[key])


def checkpoint(revision):
    from .context import digest

    with lock("bookmarks.lock"):
        current = bookmarks()
        if digest(encode(current)) != revision:
            raise ValueError("stale revision")
        path = private_dir() / ("checkpoint-" + revision + ".json")
        if path.exists() or path.is_symlink():
            if read(path).encode() != encode(current):
                raise ValueError("checkpoint conflict")
            return dict(created=False)
        replace(path, current)
        return dict(created=True)


def restore(checkpoint_id, revision):
    import re
    from pathlib import Path

    from .config import parse
    from .context import digest

    if not re.fullmatch("[0-9a-f]{64}", checkpoint_id):
        raise ValueError("invalid checkpoint name")
    with lock("bookmarks.lock"):
        current = bookmarks()
        if digest(encode(current)) != revision:
            raise ValueError("changed local state")
        path = private_dir() / ("checkpoint-" + checkpoint_id + ".json")
        content = read(path)
        if digest(content.encode()) != checkpoint_id:
            raise ValueError("checkpoint mismatch")
        previous = parse(content)
        for key, paths in previous.items():
            owner, project = key.split("/")
            label(owner)
            label(project)
            if not isinstance(paths, list) or not paths:
                raise ValueError("bad checkpoint")
            for value in paths:
                directory = Path(value)
                if directory.resolve() != directory or not directory.is_dir():
                    raise ValueError("review directory")
        paths = [value for group in previous.values() for value in group]
        if conflicts(paths, []):
            raise ValueError("checkpoint aliases")
        replace(private_dir() / "bookmarks.json", previous)
        return dict(restored=len(previous))


def discard(checkpoint_id):
    import re

    from .context import digest

    if not re.fullmatch("[0-9a-f]{64}", checkpoint_id):
        raise ValueError("invalid checkpoint name")
    with lock("bookmarks.lock"):
        path = private_dir() / ("checkpoint-" + checkpoint_id + ".json")
        if digest(read(path).encode()) != checkpoint_id:
            raise ValueError("preserve damaged checkpoint")
        path.unlink()
        return dict(discarded=True)


def overlaps():
    entries = [
        (name, Path(value)) for name, paths in bookmarks().items() for value in paths
    ]
    result = []
    for i, (first, left) in enumerate(entries):
        for second, right in entries[i + 1 :]:
            if left.is_symlink() or right.is_symlink():
                continue
            if left.is_dir() and right.is_dir() and left.samefile(right):
                result.append([first, second, "same"])
            elif left in right.parents or right in left.parents:
                result.append([first, second, "nested"])
    return result

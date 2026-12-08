"""One writer per peer. Replacement is local to a filesystem."""

import fcntl
import os
import tempfile
import time
from contextlib import contextmanager
from pathlib import Path

from .config import label, parse, read
from .context import digest, encode, preview


def private_dir():
    folder = Path.home() / ".workspace-continuity"
    if folder.is_symlink():
        raise ValueError("linked state")
    folder.mkdir(mode=0o700, exist_ok=True)
    if folder.stat().st_mode & 0o077 or folder.stat().st_uid != os.getuid():
        raise ValueError("insecure state")
    return folder


@contextmanager
def lock(name):
    if Path(name).name != name or not name.endswith(".lock"):
        raise ValueError("invalid lock name")
    fd = os.open(private_dir() / name, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    try:
        import stat

        info = os.fstat(fd)
        if (
            not stat.S_ISREG(info.st_mode)
            or info.st_nlink != 1
            or info.st_uid != os.getuid()
        ):
            raise ValueError("unsafe lock")
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield fd
    finally:
        os.close(fd)


def replace(path, data):
    if path.is_symlink() or (path.exists() and path.stat().st_nlink != 1):
        raise ValueError("linked target")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        tmp = Path(stream.name)
        try:
            raw = encode(data)
            if stream.write(raw) != len(raw):
                raise OSError("incomplete snapshot")
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except OSError as exc:
                raise OSError("staging flush failed") from exc
            stream.close()
            os.replace(tmp, path)
        finally:
            tmp.unlink(missing_ok=True)


def target(cfg, peer):
    return cfg["hub"] / (label(peer) + ".continuity.json")


def prior_checksum(cfg):
    path = target(cfg, cfg["peer"])
    if path.is_symlink():
        raise ValueError("linked destination")
    if not path.exists():
        return None
    old = parse(read(path))
    payload = old["payload"]
    if set(old) != {"payload", "checksum"} or set(payload) != {"snapshot", "issued"}:
        raise ValueError("unexpected existing envelope")
    snapshot = payload["snapshot"]
    if (
        set(snapshot) != {"peer", "version", "projects", "notes"}
        or type(snapshot["version"]) is not int
        or type(payload["issued"]) is not int
    ):
        raise ValueError("unexpected existing schema")
    if (
        snapshot["peer"] != cfg["peer"]
        or snapshot["version"] != 1
        or digest(encode(payload)) != old["checksum"]
    ):
        raise ValueError("conflicting file")
    return old["checksum"]


def publish(cfg, approval, previous=None, changed_only=False):
    if not cfg["projects"] and not cfg["inputs"]:
        raise ValueError("empty selection")
    if cfg.get("publish") is not True:
        raise ValueError("disabled")
    with lock("publish.lock"):
        reviewed = preview(cfg)
        if reviewed["approval"] != approval:
            raise ValueError("changed")
        payload = dict(snapshot=reviewed["snapshot"], issued=int(time.time()))
        checksum = digest(encode(payload))
        if prior_checksum(cfg) != previous:
            raise ValueError("previous snapshot changed")
        if changed_only and previous is not None:
            from .config import parse, read

            old = parse(read(target(cfg, cfg["peer"])))["payload"]
            if digest(encode(old)) != previous:
                raise ValueError("changed while comparing")
            if old["snapshot"] == reviewed["snapshot"]:
                return dict(unchanged=True, checksum=previous)
        if previous is not None:
            from .config import parse, read

            prior = parse(read(target(cfg, cfg["peer"])))["payload"]
            if digest(encode(prior)) != previous or prior["issued"] > payload["issued"]:
                raise ValueError("writer clock moved backwards")
        replace(target(cfg, cfg["peer"]), dict(payload=payload, checksum=checksum))
        from .config import read

        written = target(cfg, cfg["peer"])
        if read(written).encode() != encode(dict(payload=payload, checksum=checksum)):
            raise OSError("publication outcome uncertain")
        return dict(published=cfg["peer"], checksum=checksum)


def receipt(cfg):
    path = target(cfg, cfg["peer"])
    if path.is_symlink():
        raise ValueError("linked receipt")
    if not path.exists():
        return dict(state="absent")
    from .config import parse, read

    obj = parse(read(path))
    payload = obj["payload"]
    if (
        prior_checksum(cfg) != obj["checksum"]
        or digest(encode(payload)) != obj["checksum"]
    ):
        raise ValueError("invalid publication")
    return dict(state="present", checksum=obj["checksum"], issued=payload["issued"])


def compare_outgoing(cfg):
    from .config import parse, read

    previous = prior_checksum(cfg)
    if previous is None:
        return dict(state="first")
    envelope = parse(read(target(cfg, cfg["peer"])))
    if digest(encode(envelope["payload"])) != previous:
        raise ValueError("exchange changed")
    old = envelope["payload"]["snapshot"]
    new = preview(cfg)["snapshot"]
    return dict(
        state="same" if old == new else "changed",
        projects_added=len(new["projects"].keys() - old["projects"].keys()),
        projects_removed=len(old["projects"].keys() - new["projects"].keys()),
        notes_changed=old["notes"] != new["notes"],
    )

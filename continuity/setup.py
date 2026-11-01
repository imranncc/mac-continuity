"""Create a receiver or a single-project sender with sharing disabled."""

import json
import os
from pathlib import Path

from .config import check_root, label, load


def initialize(config, peer, hub, base, project=None, folder=None, ttl=86400):
    if type(ttl) is not int or not 1 <= ttl <= 2592000:
        raise ValueError("choose a valid lifetime")
    path = Path(config).expanduser().absolute()
    hub = Path(hub).expanduser().resolve(strict=True)
    base = Path(base).expanduser().resolve(strict=True)
    if not hub.is_dir() or not base.is_dir() or path.resolve().is_relative_to(hub):
        raise ValueError("use separate local config and existing directories")
    cfg = dict(
        peer=label(peer),
        hub=str(hub),
        bases={"work": str(base)},
        projects={},
        inputs=[],
        publish=False,
        ttl=ttl,
    )
    if (project is None) != (folder is None):
        raise ValueError("supply both a project and a folder")
    if project is not None:
        root = dict(base="work", relative=folder)
        check_root(root)
        from .config import locate

        locate(dict(cfg, hub=hub, bases={"work": base}), root)
        cfg["projects"][label(project)] = [root]
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        with os.fdopen(fd, "w") as stream:
            json.dump(cfg, stream, indent=2)
            stream.write("\n")
        load(path)
    except Exception:
        path.unlink(missing_ok=True)
        raise
    return dict(peer=peer, publish=False, projects=list(cfg["projects"]))


def settings(path):
    from .config import read
    from .context import digest

    text = read(Path(path))
    cfg = load(path)
    return dict(
        revision=digest(text.encode()),
        peer=cfg["peer"],
        publish=cfg.get("publish") is True,
        ttl=cfg["ttl"],
        bases=sorted(cfg["bases"]),
        projects=sorted(cfg["projects"]),
        inputs=len(cfg["inputs"]),
    )

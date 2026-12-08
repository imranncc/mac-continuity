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


def configure(path, revision, edit):
    from .config import read
    from .context import digest
    from .store import lock, replace

    path = Path(path).absolute()
    with lock("config.lock"):
        original = read(path)
        if digest(original.encode()) != revision:
            raise ValueError("configuration changed")
        cfg = load(path)
        obj = json.loads(original)
        edit(obj, cfg)
        if read(path) != original:
            raise ValueError("configuration changed")
        replace(path, obj)
    return settings(path)


def sharing(path, revision, state):
    if state not in ("on", "off"):
        raise ValueError("choose a sharing state")

    def update(obj, cfg):
        obj["publish"] = state == "on"

    return configure(path, revision, update)


def attach(path, revision, project, base, relative):
    from .config import locate, validate_roots

    def update(obj, cfg):
        root = dict(base=label(base), relative=relative)
        if locate(cfg, root) is None:
            raise ValueError("folder not ready")
        roots = obj["projects"].setdefault(label(project), [])
        roots.append(root)
        validate_roots(roots)
        obj["publish"] = False

    return configure(path, revision, update)


def select_note(path, revision, kind, source, project=None):
    from tempfile import NamedTemporaryFile

    from .context import preview

    path = Path(path).absolute()

    def update(obj, cfg):
        obj.setdefault("inputs", []).append(
            dict(format=kind, file=source, project=project)
        )
        obj["publish"] = False
        with NamedTemporaryFile(dir=path.parent, mode="w") as trial:
            json.dump(obj, trial)
            trial.flush()
            preview(load(trial.name))

    if (path.parent / source).resolve() == path.resolve():
        raise ValueError("config selected")
    return configure(path, revision, update)


def clear_inputs(path, revision):
    def update(obj, cfg):
        obj["inputs"] = []
        obj["publish"] = False

    return configure(path, revision, update)

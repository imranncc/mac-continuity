"""Only the local operator config supplies paths. A peer supplies labels."""

import json
import re
from pathlib import Path

LIMIT = 2**20


def label(value):
    if not isinstance(value, str) or not re.fullmatch("[a-z][a-z0-9_-]{0,47}", value):
        raise ValueError("invalid alias")
    return value


def check_root(root):
    if set(root) != {"base", "relative"}:
        raise ValueError("invalid root")
    label(root["base"])
    parts = root["relative"].split("/")
    if len(parts) > 16:
        raise ValueError("deep path")
    for part in parts:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9 _.-]{0,79}", part):
            raise ValueError("invalid path")


def locate(cfg, root):
    check_root(root)
    if root["base"] not in cfg["bases"]:
        return None
    base = cfg["bases"][root["base"]]
    candidate = base / root["relative"]
    if candidate == cfg["hub"] or cfg["hub"].is_relative_to(candidate):
        raise ValueError("project contains exchange")
    if candidate.resolve() != candidate:
        raise ValueError("linked root")
    if candidate.exists() and not candidate.is_dir():
        raise ValueError("project path occupied by a file")
    return candidate if candidate.is_dir() else None


def read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError("expected regular file")
    with path.open("rb") as stream:
        data = stream.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError("too large")
    return data.decode("utf8")


def load(path):
    path = Path(path).absolute()
    cfg = parse(read(path))
    required = {"peer", "hub", "bases", "projects"}
    if not required <= cfg.keys() <= required | {"publish", "inputs", "ttl"}:
        raise ValueError("config keys")
    if not isinstance(cfg["bases"], dict) or not isinstance(cfg["projects"], dict):
        raise ValueError("expected named mappings")
    label(cfg["peer"])
    ttl = cfg.setdefault("ttl", 86400)
    if type(ttl) is not int or not 1 <= ttl <= 2592000:
        raise ValueError("bad lifetime")

    def local(value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("missing path")
        return (path.parent / Path(value).expanduser()).resolve()

    cfg["hub"] = local(cfg["hub"])
    if not cfg["hub"].is_dir():
        raise ValueError("create hub first")
    if (Path.home() / ".workspace-continuity").resolve().is_relative_to(cfg["hub"]):
        raise ValueError("local state must stay private")
    if path.resolve().is_relative_to(cfg["hub"]):
        raise ValueError("keep config outside hub")
    cfg["bases"] = {label(k): local(v) for k, v in cfg["bases"].items()}
    if any(base.is_relative_to(cfg["hub"]) for base in cfg["bases"].values()):
        raise ValueError("project base inside exchange")
    for name, roots in cfg["projects"].items():
        label(name)
        if not isinstance(roots, list) or not roots:
            raise ValueError("missing roots")
        validate_roots(roots)
    cfg.setdefault("inputs", [])
    if not isinstance(cfg["inputs"], list):
        raise ValueError("expected inputs")
    if type(cfg.get("publish", False)) is not bool:
        raise ValueError("publish must be boolean")
    selected = set()
    for item in cfg["inputs"]:
        if set(item) != {"format", "file", "project"}:
            raise ValueError("input keys")
        if item["format"] not in ("handoff", "memory", "codex", "claude", "cowork"):
            raise ValueError("unknown input format")
        if item["project"] is not None and item["project"] not in cfg["projects"]:
            raise ValueError("unknown project")
        source = path.parent / Path(item["file"]).expanduser()
        if source.is_symlink() or source.resolve().is_relative_to(cfg["hub"]):
            raise ValueError("unsafe input")
        if source.exists() and source.stat().st_nlink != 1:
            raise ValueError("multiply linked selection")
        if source.resolve() == path.resolve() or source.resolve().is_relative_to(
            (Path.home() / ".workspace-continuity").resolve()
        ):
            raise ValueError("private state selected")
        item["file"] = source.resolve()
        if item["file"] in selected:
            raise ValueError("duplicate selection")
        selected.add(item["file"])
    return cfg


def inventory(cfg):
    return {
        key: ["ready" if locate(cfg, r) else "waiting" for r in roots]
        for key, roots in cfg["projects"].items()
    }


def parse(text):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("duplicate field")
            result[key] = value
        return result

    def reject(value):
        raise ValueError("non-finite number")

    return json.loads(text, object_pairs_hook=unique, parse_constant=reject)


def validate_roots(roots):
    seen = set()
    for root in roots:
        check_root(root)
        identity = root["base"], root["relative"]
        if identity in seen:
            raise ValueError("duplicate root in project")
        seen.add(identity)


def diagnose(cfg):
    result = {}
    for name, roots in cfg["projects"].items():
        states = []
        for root in roots:
            if root["base"] not in cfg["bases"]:
                states.append("unmapped")
            elif not cfg["bases"][root["base"]].is_dir():
                states.append("base-missing")
            else:
                states.append("ready" if locate(cfg, root) else "folder-missing")
        result[name] = states
    return result

"""Carry reviewed context between trusted workspaces."""

import argparse
import json
import subprocess
import sys

from .acceptance import acceptance, check_scope, next_action
from .bookmarks import (
    bookmarks,
    checkpoint,
    compare,
    discard,
    forget,
    inventory_saved,
    local_roots,
    overlaps,
    reconcile,
    register,
    restore,
)
from .bookmarks import health as local_health
from .config import diagnose, inventory, load
from .context import preview, summary
from .guard import busy, probe_state, run
from .receive import deadlines, find, inspect_peer, read_turn, rollup, status, verify
from .setup import attach, clear_inputs, initialize, select_note, settings, sharing
from .store import compare_outgoing, prior_checksum, publish, receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="inspect local project availability")
    commands.add_parser("preview", help="show exactly what would be shared")
    send = commands.add_parser("publish", help="replace this peer snapshot")
    send.add_argument("--approve", required=True)
    send.add_argument("--changed-only", action="store_true")
    send.add_argument("--previous", help="expected existing checksum for replacement")
    view = commands.add_parser("inspect", help="read reference context from a peer")
    view.add_argument("peer")
    commands.add_parser("bookmarks", help="list local paths privately")
    add = commands.add_parser("register", help="save a reviewed project locally")
    add.add_argument("peer")
    add.add_argument("project")
    add.add_argument("--checksum", required=True)
    job = commands.add_parser("run", help="serialize a local foreground command")
    job.add_argument("--mac-checks", action="store_true")
    job.add_argument("--reuse")
    job.add_argument("argv", nargs=argparse.REMAINDER)
    init = commands.add_parser("init", help="create a private config with sharing off")
    for field in ("peer", "hub", "base"):
        init.add_argument("--" + field, required=True)
    init.add_argument("--project")
    init.add_argument("--folder")
    init.add_argument("--ttl", type=int, default=86400)
    report_parser = commands.add_parser("report", help="print a path-free text report")
    report_parser.add_argument("peers", nargs="+")
    done = commands.add_parser(
        "complete", help="exit 4 unless a nonempty catalog matches local bookmarks"
    )
    done.add_argument("peer")
    done.add_argument("--checksum", required=True)
    gate_parser = commands.add_parser(
        "ready", help="exit 3 unless every selected peer is usable"
    )
    gate_parser.add_argument("peers", nargs="+")
    health = commands.add_parser("status", help="summarize peer delivery without text")
    health.add_argument("peers", nargs="+")
    search = commands.add_parser("find", help="search a current peer snapshot")
    search.add_argument("peer")
    search.add_argument("query", nargs="?")
    search.add_argument(
        "--stdin", action="store_true", help="read a query from private standard input"
    )
    search.add_argument("--positions", action="store_true")
    search.add_argument("--role", choices=["user", "assistant", "memory", "handoff"])
    scope = search.add_mutually_exclusive_group()
    scope.add_argument("--project")
    scope.add_argument("--unassigned", action="store_true")
    batch = commands.add_parser(
        "reconcile", help="register ready projects from one reviewed snapshot"
    )
    batch.add_argument("peer")
    batch.add_argument("--only", action="append")
    batch.add_argument("--dry-run", action="store_true")
    batch.add_argument("--checksum", required=True)
    commands.add_parser(
        "diagnose", help="explain unresolved roots without printing paths"
    )
    commands.add_parser("summary", help="count outgoing notes without printing text")
    commands.add_parser("receipt", help="recover a local publication receipt")
    v = commands.add_parser("verify", help="compare an expected receipt privately")
    v.add_argument("peer")
    v.add_argument("expected")
    commands.add_parser("saved", help="list bookmark counts without local paths")
    drop = commands.add_parser("forget", help="remove one local bookmark after review")
    drop.add_argument("peer")
    drop.add_argument("project")
    drop.add_argument("--revision", required=True)
    diff = commands.add_parser(
        "compare", help="compare a project with its local mapping"
    )
    diff.add_argument("peer")
    diff.add_argument("project")
    commands.add_parser("preflight", help="check macOS resources without starting work")
    commands.add_parser("busy", help="sample the local foreground lock")
    commands.add_parser("settings", help="review config metadata without paths")
    toggle = commands.add_parser(
        "sharing", help="change permission without sending anything"
    )
    toggle.add_argument("state", choices=["on", "off"])
    toggle.add_argument("--revision", required=True)
    link = commands.add_parser(
        "attach", help="add a local project folder and turn sharing off"
    )
    for field in ("project", "base", "relative"):
        link.add_argument(field)
    link.add_argument("--revision", required=True)
    pick = commands.add_parser(
        "select", help="validate and select a note relative to the config"
    )
    pick.add_argument("kind")
    pick.add_argument("source")
    pick.add_argument("--project")
    pick.add_argument("--revision", required=True)
    clear = commands.add_parser(
        "clear-inputs", help="deselect all files without deleting their contents"
    )
    clear.add_argument("--revision", required=True)
    commands.add_parser(
        "diff", help="compare the next selection to the local publication"
    )
    summary_cmd = commands.add_parser(
        "rollup", help="aggregate delivery health without peer names"
    )
    summary_cmd.add_argument("peers", nargs="+")
    clock = commands.add_parser(
        "deadlines", help="separate expiry from clock skew in seconds"
    )
    clock.add_argument("peers", nargs="+")
    turn = commands.add_parser(
        "turn", help="open a numbered search match from the same snapshot"
    )
    turn.add_argument("peer")
    turn.add_argument("position", type=int)
    turn.add_argument("--checksum", required=True)
    commands.add_parser("local-status", help="check bookmark availability offline")
    local = commands.add_parser("local", help="privately print one verified bookmark")
    local.add_argument("peer")
    local.add_argument("project")
    snap = commands.add_parser(
        "checkpoint", help="save a private copy of the reviewed bookmarks"
    )
    snap.add_argument("revision")
    recover = commands.add_parser(
        "restore", help="restore reviewed local bookmark metadata"
    )
    recover.add_argument("checkpoint")
    recover.add_argument("--revision", required=True)
    discard_cmd = commands.add_parser(
        "discard", help="delete one verified private backup"
    )
    discard_cmd.add_argument("checkpoint")
    commands.add_parser("overlaps", help="list shared and nested bookmark identities")
    accept = commands.add_parser(
        "acceptance", help="compare delivery and local registration counts"
    )
    accept.add_argument("peer")
    accept.add_argument("--checksum", required=True)
    scope_check = commands.add_parser(
        "scope", help="compare expected project names without printing them"
    )
    scope_check.add_argument("peer")
    scope_check.add_argument("names", nargs="+")
    scope_check.add_argument("--checksum", required=True)
    action = commands.add_parser(
        "next", help="suggest one local recovery check without performing it"
    )
    action.add_argument("peer")
    action.add_argument("--checksum", required=True)
    args = parser.parse_args()
    if args.command == "run":
        run(args.argv, args.mac_checks, args.reuse)
    if args.command == "init":
        return initialize(
            args.config,
            args.peer,
            args.hub,
            args.base,
            args.project,
            args.folder,
            args.ttl,
        )
    if args.command == "bookmarks":
        return bookmarks()
    if args.command == "saved":
        return inventory_saved()
    if args.command == "forget":
        return forget(args.peer, args.project, args.revision)
    if args.command == "preflight":
        return probe_state()
    if args.command == "busy":
        return busy()
    if args.command == "local-status":
        return local_health()
    if args.command == "local":
        return local_roots(args.peer, args.project)
    if args.command == "checkpoint":
        return checkpoint(args.revision)
    if args.command == "restore":
        return restore(args.checkpoint, args.revision)
    if args.command == "discard":
        return discard(args.checkpoint)
    if args.command == "overlaps":
        return overlaps()
    cfg = load(args.config)
    if args.command == "reconcile":
        try:
            return reconcile(
                cfg, args.peer, args.checksum, dry_run=args.dry_run, only=args.only
            )
        except ValueError:
            sys.exit(
                "Catalog not applied. Check the receipt, folder availability and conflicting bookmarks."
            )
    if args.command == "report":
        from .receive import report

        print(report(cfg, args.peers))
        raise SystemExit(0)
    if args.command == "complete":
        from .acceptance import completion

        raise SystemExit(0 if completion(cfg, args.peer, args.checksum) else 4)
    if args.command == "ready":
        from .receive import gate

        raise SystemExit(0 if gate(cfg, args.peers) else 3)
    if args.command == "status":
        return status(cfg, args.peers)
    if args.command == "find":
        if args.stdin == (args.query is not None):
            raise ValueError("provide exactly one query source")
        query = sys.stdin.readline(1025).rstrip("\n") if args.stdin else args.query
        if len(query) > 1024:
            raise ValueError("query too long")
        return find(
            cfg,
            args.peer,
            query,
            args.project,
            args.unassigned,
            args.role,
            args.positions,
        )
    if args.command == "register":
        return register(cfg, args.peer, args.project, args.checksum)
    if args.command == "inspect":
        return inspect_peer(cfg, args.peer)
    if args.command == "publish":
        if cfg.get("publish") is not True:
            sys.exit("Publishing is disabled in this configuration.")
        try:
            return publish(cfg, args.approve, args.previous, args.changed_only)
        except ValueError:
            sys.exit("Publication refused. Check inputs and review a fresh preview.")
    if args.command == "preview":
        return dict(preview(cfg), previous=prior_checksum(cfg))
    if args.command == "diagnose":
        return diagnose(cfg)
    if args.command == "summary":
        return summary(cfg)
    if args.command == "receipt":
        return receipt(cfg)
    if args.command == "verify":
        return verify(cfg, args.peer, args.expected)
    if args.command == "compare":
        return compare(cfg, args.peer, args.project)
    if args.command == "settings":
        return settings(args.config)
    if args.command == "sharing":
        return sharing(args.config, args.revision, args.state)
    if args.command == "attach":
        return attach(
            args.config, args.revision, args.project, args.base, args.relative
        )
    if args.command == "select":
        return select_note(
            args.config, args.revision, args.kind, args.source, args.project
        )
    if args.command == "clear-inputs":
        return clear_inputs(args.config, args.revision)
    if args.command == "diff":
        return compare_outgoing(cfg)
    if args.command == "rollup":
        return rollup(cfg, args.peers)
    if args.command == "deadlines":
        return deadlines(cfg, args.peers)
    if args.command == "turn":
        return read_turn(cfg, args.peer, args.checksum, args.position)
    if args.command == "acceptance":
        return acceptance(cfg, args.peer, args.checksum)
    if args.command == "scope":
        return check_scope(cfg, args.peer, args.checksum, args.names)
    if args.command == "next":
        return next_action(cfg, args.peer, args.checksum)
    if args.command == "check":
        return inventory(cfg)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2, allow_nan=False))
    except PermissionError:
        sys.exit("Access denied. Check the folder grant before continuing.")
    except BlockingIOError:
        sys.exit("Local lock busy. Defer this operation.")
    except subprocess.SubprocessError:
        sys.exit("Could not check Mac resources. Job deferred.")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError):
        sys.exit(
            "Check configuration, file shape, permissions and size. Details withheld."
        )

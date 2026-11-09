"""Carry reviewed context between trusted workspaces."""

import argparse
import json
import sys

from .config import diagnose, inventory, load
from .context import preview, summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="inspect local project availability")
    commands.add_parser("preview", help="show exactly what would be shared")
    commands.add_parser(
        "diagnose", help="explain unresolved roots without printing paths"
    )
    commands.add_parser("summary", help="count outgoing notes without printing text")
    args = parser.parse_args()
    cfg = load(args.config)
    if args.command == "preview":
        return preview(cfg)
    if args.command == "diagnose":
        return diagnose(cfg)
    if args.command == "summary":
        return summary(cfg)
    if args.command == "check":
        return inventory(cfg)


if __name__ == "__main__":
    try:
        print(json.dumps(main(), ensure_ascii=True, indent=2, allow_nan=False))
    except BlockingIOError:
        sys.exit("Local lock busy. Defer this operation.")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RecursionError):
        sys.exit(
            "Check configuration, file shape, permissions and size. Details withheld."
        )

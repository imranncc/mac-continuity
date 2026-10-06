"""Carry reviewed context between trusted workspaces."""

import argparse
import json
import sys

from .config import inventory, load


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="inspect local project availability")
    args = parser.parse_args()
    cfg = load(args.config)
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

"""CLI: ``python -m playbook_checks <paths>``."""

from __future__ import annotations

import argparse
import sys
import tomllib

from playbook_checks import ScanError, scan


def main(argv: list[str] | None = None) -> int:
    """Print violations and return 1 when any were found."""
    parsed = _parse_args(argv)
    try:
        found = scan(parsed.paths, config=parsed.config)
    except (ScanError, ValueError, tomllib.TOMLDecodeError) as exc:
        print(exc, file=sys.stderr)
        return 2
    for item in found:
        print(item.render())
    return 1 if found else 0


def _parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(prog="playbook_checks")
    parser.add_argument("paths", nargs="+", help="Python files or directories to scan")
    parser.add_argument(
        "--config",
        default=None,
        help="pyproject.toml or playbook.toml (default: discover from the working directory)",
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    raise SystemExit(main())

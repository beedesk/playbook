"""One-test helper for repos that install playbook-checks."""

from __future__ import annotations

from pathlib import Path
from typing import Mapping, Sequence

from playbook_checks import scan


def assert_clean(
    paths: str | Path | Sequence[str | Path],
    config: Mapping[str, object] | str | Path | None = None,
) -> None:
    """Fail the calling test when ``scan`` finds a violation.

    With ``config=None``, the scan reads ``[tool.playbook]`` from the
    working directory's ``pyproject.toml`` or ``playbook.toml``.
    """
    found = scan(paths, config=config)
    if not found:
        return
    rendered = "\n".join(item.render() for item in found)
    raise AssertionError(f"playbook check failed:\n{rendered}")

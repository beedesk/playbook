"""Shared assertions for playbook check fixtures."""

from __future__ import annotations

from pathlib import Path

from playbook_checks import Violation, scan

FIXTURES = Path(__file__).resolve().parents[1] / "testdata"


def flagged(path: Path, rule_id: str, config=None) -> list[Violation]:
    return [item for item in scan(path, config=config) if item.rule_id == rule_id]


def assert_flagged(path: Path, rule_id: str, snippets: list[str], config=None) -> None:
    """Fail when any snippet line is no longer reported for rule_id."""
    lines = path.read_text(encoding="utf-8").splitlines()
    found = {item.line for item in flagged(path, rule_id, config)}
    missed: list[str] = []
    for snippet in snippets:
        hits = [number for number, line in enumerate(lines, 1) if snippet in line]
        assert hits, f"{path.name} is missing {snippet!r}"
        if any(number not in found for number in hits):
            missed.append(snippet)
    assert missed == [], missed

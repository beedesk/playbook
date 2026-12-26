"""Public entry points for the playbook AST checks."""

from __future__ import annotations

import ast
import tokenize
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping, Sequence

from playbook_checks.config import PlaybookConfig, config_from_mapping, load_config


@dataclass(frozen=True)
class Violation:
    path: str
    line: int
    rule_id: str
    message: str

    def render(self) -> str:
        return f"{self.path}:{self.line} {self.rule_id} {self.message}"


class ScanError(Exception):
    def __init__(self, path: str, line: int, message: str) -> None:
        self.path = path
        self.line = line
        self.message = message
        super().__init__(f"{path}:{line} {message}")


from playbook_checks.rules import check_source


def scan(
    paths: str | Path | Sequence[str | Path],
    config: Mapping[str, object] | str | Path | None = None,
) -> list[Violation]:
    """Return playbook violations for the Python files under ``paths``.

    ``config`` is a ``[tool.playbook]`` table, a path to a TOML file, or
    ``None`` to read the nearest ``pyproject.toml`` / ``playbook.toml``.
    """
    loaded = _resolve_config(config)
    found: list[Violation] = []
    for file in _python_files(paths):
        display = _display_path(file)
        source = _read_source(file, display)
        try:
            tree = ast.parse(source, filename=display)
        except SyntaxError as exc:
            line = exc.lineno or 1
            raise ScanError(display, line, f"could not parse: {exc.msg}") from exc
        for line, rule_id, message in check_source(display, source, tree, loaded):
            found.append(Violation(display, line, rule_id, message))
    found.sort(key=lambda item: (item.path, item.line, item.rule_id, item.message))
    return _unique(found)


def _resolve_config(
    config: Mapping[str, object] | str | Path | None,
) -> PlaybookConfig:
    if config is None:
        return load_config(Path.cwd())
    if isinstance(config, (str, Path)):
        return load_config(Path(config))
    return config_from_mapping(config)


def _python_files(paths: str | Path | Sequence[str | Path]) -> list[Path]:
    raw_paths = [paths] if isinstance(paths, (str, Path)) else list(paths)
    if not raw_paths:
        raise ScanError(".", 1, "pass at least one path")
    files: list[Path] = []
    for raw in raw_paths:
        path = Path(raw)
        if path.is_dir():
            files.extend(file for file in sorted(path.rglob("*.py")) if not _skipped(file))
        elif path.is_file() and path.suffix == ".py":
            files.append(path)
        elif path.is_file():
            continue
        else:
            raise ScanError(str(raw), 1, "path does not exist")
    return files


def _read_source(path: Path, display: str) -> str:
    try:
        with tokenize.open(path) as handle:
            return handle.read()
    except OSError as exc:
        raise ScanError(display, 1, f"could not read: {exc.strerror or exc}") from exc


def _display_path(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return resolved.as_posix()


def _skipped(path: Path) -> bool:
    return any(part in _SKIP_DIRS or part.endswith(".egg-info") for part in path.parts)


def _unique(found: list[Violation]) -> list[Violation]:
    unique: list[Violation] = []
    seen: set[tuple[str, int, str, str]] = set()
    for item in found:
        key = (item.path, item.line, item.rule_id, item.message)
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    return unique


_SKIP_DIRS = {
    ".git",
    ".hg",
    ".mypy_cache",
    ".pytest_cache",
    ".tox",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "venv",
}

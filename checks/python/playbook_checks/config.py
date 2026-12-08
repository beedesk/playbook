"""Load a ``[tool.playbook]`` table from TOML."""

from __future__ import annotations

import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping


@dataclass(frozen=True)
class RuleSettings:
    enabled: bool
    allowed: tuple[str, ...] = ()
    sdks: tuple[str, ...] = ()


@dataclass(frozen=True)
class PlaybookConfig:
    rules: Mapping[str, RuleSettings]

    def rule(self, rule_id: str) -> RuleSettings:
        return self.rules[rule_id]


def load_config(start: str | Path | None = None) -> PlaybookConfig:
    """Load playbook settings from ``start`` or the nearest config file."""
    if start is None:
        return _discover(Path.cwd().resolve())
    path = Path(start)
    if path.is_file():
        return _load_file(path)
    if path.is_dir():
        return _discover(path.resolve())
    raise ValueError(f"config path does not exist: {path}")


def config_from_mapping(table: Mapping[str, object]) -> PlaybookConfig:
    """Build settings from a ``[tool.playbook]`` table."""
    raw_rules = table.get("rules", {})
    if not isinstance(raw_rules, Mapping):
        raise ValueError("[tool.playbook].rules must be a table")
    rules = {
        rule_id: _settings(rule_id, _rule_table(raw_rules, rule_id))
        for rule_id in _RULE_IDS
    }
    return PlaybookConfig(rules=rules)


def _discover(start: Path) -> PlaybookConfig:
    current = start if start.is_dir() else start.parent
    for directory in (current, *current.parents):
        pyproject = directory / "pyproject.toml"
        if pyproject.is_file():
            table = _playbook_table(_read_toml(pyproject))
            if table is not None:
                return config_from_mapping(table)
        playbook = directory / "playbook.toml"
        if playbook.is_file():
            return _load_file(playbook)
    return config_from_mapping({})


def _load_file(path: Path) -> PlaybookConfig:
    data = _read_toml(path)
    if path.name == "pyproject.toml":
        table = _playbook_table(data) or {}
    else:
        nested = _playbook_table(data)
        table = data if nested is None else nested
    if not isinstance(table, Mapping):
        raise ValueError(f"{path} has no playbook table")
    return config_from_mapping(table)


def _playbook_table(data: Mapping[str, object]) -> Mapping[str, object] | None:
    tool = data.get("tool")
    if not isinstance(tool, Mapping) or "playbook" not in tool:
        return None
    table = tool.get("playbook")
    if not isinstance(table, Mapping):
        raise ValueError("[tool.playbook] must be a table")
    return table


def _read_toml(path: Path) -> Mapping[str, object]:
    with path.open("rb") as handle:
        loaded = tomllib.load(handle)
    if not isinstance(loaded, dict):
        raise ValueError(f"{path} must be a TOML table")
    return loaded


def _rule_table(raw_rules: Mapping[str, object], rule_id: str) -> Mapping[str, object]:
    raw = raw_rules.get(rule_id, {})
    if raw is None:
        return {}
    if not isinstance(raw, Mapping):
        raise ValueError(f"{rule_id} must be a table")
    return raw


def _settings(rule_id: str, raw: Mapping[str, object]) -> RuleSettings:
    enabled = _bool_field(rule_id, raw, "enabled", _DEFAULT_ENABLED[rule_id])
    if "allowed" in raw:
        allowed = _string_list(rule_id, raw["allowed"], "allowed")
    elif rule_id == _ENV:
        allowed = _DEFAULT_ENV_ALLOWED
    else:
        allowed = ()
    if "sdks" in raw:
        sdks = _string_list(rule_id, raw["sdks"], "sdks")
    elif rule_id == _LLM:
        sdks = _DEFAULT_SDKS
    else:
        sdks = ()
    return RuleSettings(enabled=enabled, allowed=allowed, sdks=sdks)


def _bool_field(rule_id: str, raw: Mapping[str, object], key: str, default: bool) -> bool:
    if key not in raw:
        return default
    value = raw[key]
    if not isinstance(value, bool):
        raise ValueError(f"{rule_id}.{key} must be a boolean")
    return value


def _string_list(rule_id: str, value: object, key: str) -> tuple[str, ...]:
    if not isinstance(value, list) or not all(isinstance(item, str) for item in value):
        raise ValueError(f"{rule_id}.{key} must be a list of strings")
    return tuple(value)


_ENV = "PY-ENV-IN-CONFIG-ONLY"
_LLM = "PY-LLM-GATEWAY-ONLY"
_MODEL = "PY-MODEL-NAME-REGISTRY"
_RULE_IDS = (
    "PY-SQL-NO-INTERPOLATION",
    "PY-NO-SILENT-EXCEPT",
    "PY-SUPPRESSION-NEEDS-REASON",
    "PY-NO-EVAL",
    _ENV,
    _LLM,
    _MODEL,
)
_DEFAULT_ENABLED = {
    "PY-SQL-NO-INTERPOLATION": True,
    "PY-NO-SILENT-EXCEPT": True,
    "PY-SUPPRESSION-NEEDS-REASON": True,
    "PY-NO-EVAL": True,
    _ENV: True,
    _LLM: False,
    _MODEL: False,
}
_DEFAULT_ENV_ALLOWED = ("settings.py", "settings/", "config.py", "conftest.py")
_DEFAULT_SDKS = (
    "openai",
    "anthropic",
    "xai",
    "xai_sdk",
    "groq",
    "cohere",
    "mistralai",
    "together",
    "fireworks",
    "google.generativeai",
    "google.genai",
)

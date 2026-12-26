from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-MODEL-NAME-REGISTRY"
CALLER = FIXTURES / "models" / "caller.py"
REGISTRY = FIXTURES / "models" / "registry.py"
NOT_IDS = FIXTURES / "models" / "not_ids.py"


def _enabled(allowed):
    return {"rules": {RULE: {"enabled": True, "allowed": allowed}}}


def test_model_ids_off_by_default():
    assert flagged(CALLER, RULE) == []


def test_model_ids_flag_literals_outside_registry():
    assert_flagged(
        CALLER,
        RULE,
        [
            '"gpt-4o"',
            '"claude-3-opus-20240229"',
            '"grok-4"',
            '"gemini-2.0-flash"',
            '"o1"',
            '"o3-mini"',
            '"o4-mini"',
            '"use gpt-4o-mini for the short path"',
        ],
        _enabled([]),
    )
    assert "registry module" in flagged(CALLER, RULE, _enabled([]))[0].message


def test_model_ids_ignore_non_ids():
    assert flagged(NOT_IDS, RULE, _enabled([])) == []


def test_model_ids_allow_registry_module():
    assert flagged(REGISTRY, RULE, _enabled(["registry.py"])) == []
    assert flagged(CALLER, RULE, _enabled(["registry.py"]))


def test_model_allowlist_rejects_suffix_lookalike(tmp_path):
    source = 'PRIMARY = "gpt-4o"\n'
    allowed = tmp_path / "app" / "gateway.py"
    lookalike = tmp_path / "notapp" / "gateway.py"
    for path in (allowed, lookalike):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
    file_rule = _enabled(["app/gateway.py"])
    assert flagged(allowed, RULE, file_rule) == []
    assert flagged(lookalike, RULE, file_rule)


def test_model_allowlist_matches_multipart_directory(tmp_path):
    nested = tmp_path / "app" / "gateway" / "client.py"
    nested.parent.mkdir(parents=True, exist_ok=True)
    nested.write_text('PRIMARY = "gpt-4o"\n', encoding="utf-8")
    assert flagged(nested, RULE, _enabled(["app/gateway/"])) == []

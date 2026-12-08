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

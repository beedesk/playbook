from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-ENV-IN-CONFIG-ONLY"
ENV = FIXTURES / "env"


def test_env_flags_outside_configured_modules():
    assert_flagged(
        ENV / "app.py",
        RULE,
        [
            'os.environ["TOKEN"]',
            'os.getenv("TOKEN")',
            'third = environ["TOKEN"]',
            'fourth = getenv("TOKEN")',
        ],
    )
    assert "settings.py" in flagged(ENV / "app.py", RULE)[0].message


def test_env_allows_configured_modules():
    for path in (
        ENV / "settings.py",
        ENV / "settings" / "local.py",
        ENV / "config.py",
        ENV / "conftest.py",
    ):
        assert flagged(path, RULE) == [], path.name


def test_env_allowed_list_is_configurable():
    config = {"rules": {RULE: {"enabled": True, "allowed": ["special.py"]}}}
    assert flagged(ENV / "settings.py", RULE, config)
    assert flagged(ENV / "app.py", RULE, config)


def test_env_allowlist_rejects_suffix_lookalike(tmp_path):
    source = 'import os\n\nTOKEN = os.environ["TOKEN"]\n'
    allowed = tmp_path / "app" / "gateway.py"
    lookalike = tmp_path / "notapp" / "gateway.py"
    for path in (allowed, lookalike):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
    file_rule = {"rules": {RULE: {"enabled": True, "allowed": ["app/gateway.py"]}}}
    assert flagged(allowed, RULE, file_rule) == []
    assert flagged(lookalike, RULE, file_rule)


def test_env_allowlist_matches_multipart_directory(tmp_path):
    nested = tmp_path / "app" / "gateway" / "client.py"
    nested.parent.mkdir(parents=True, exist_ok=True)
    nested.write_text('import os\n\nTOKEN = os.environ["TOKEN"]\n', encoding="utf-8")
    config = {"rules": {RULE: {"enabled": True, "allowed": ["app/gateway/"]}}}
    assert flagged(nested, RULE, config) == []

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

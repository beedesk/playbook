from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-NO-SILENT-EXCEPT"


def test_silent_except_flags_bare_and_swallowed():
    assert_flagged(
        FIXTURES / "silent_bad.py",
        RULE,
        [
            "except:",
            "except Exception:",
            "except BaseException:",
            "except (Exception, ValueError):",
        ],
    )
    messages = {item.message for item in flagged(FIXTURES / "silent_bad.py", RULE)}
    assert any("bare except" in message for message in messages)
    assert any("pass" in message for message in messages)


def test_silent_except_allows_specific_and_handled():
    assert flagged(FIXTURES / "silent_good.py", RULE) == []

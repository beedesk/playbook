from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-SUPPRESSION-NEEDS-REASON"


def test_suppression_flags_missing_code_or_reason():
    assert_flagged(
        FIXTURES / "suppression_bad.py",
        RULE,
        [
            "# noqa",
            "# noqa: E501",
            "# type: ignore",
            "# type: ignore[attr-defined]",
            "# pragma: no cover",
            "@pytest.mark.skip",
            "@pytest.mark.skipif(True)",
            "@pytest.mark.xfail",
            "@unittest.skip",
            "@unittest.skipIf(True)",
        ],
    )
    messages = {item.message for item in flagged(FIXTURES / "suppression_bad.py", RULE)}
    assert any("noqa: E501" in message for message in messages)
    assert any("reason=" in message for message in messages)


def test_suppression_allows_code_and_reason():
    assert flagged(FIXTURES / "suppression_good.py", RULE) == []

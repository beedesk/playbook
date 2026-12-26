from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-NO-EVAL"


def test_eval_flags_non_literal():
    assert_flagged(
        FIXTURES / "eval_bad.py",
        RULE,
        [
            "eval(source)",
            "exec(source)",
            'compile(source, filename, "exec")',
            'eval("1 + " + source)',
            'exec("value = {}".format(source))',
            'compile(f"value = {source}", filename, "exec")',
            "builtins.eval(source)",
            "builtins.exec(source)",
            'builtins.compile(source, filename, "exec")',
        ],
    )
    assert "string literal" in flagged(FIXTURES / "eval_bad.py", RULE)[0].message


def test_eval_allows_literal():
    assert flagged(FIXTURES / "eval_good.py", RULE) == []

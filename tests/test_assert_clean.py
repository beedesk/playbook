import pytest

from playbook_checks.pytest import assert_clean


def test_assert_clean_reads_pyproject(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "pyproject.toml").write_text(
        '[tool.playbook.rules."PY-NO-EVAL"]\nenabled = false\n',
        encoding="utf-8",
    )
    module = tmp_path / "pkg.py"
    module.write_text("def run(source):\n    eval(source)\n", encoding="utf-8")
    assert_clean(module)


def test_assert_clean_raises_on_violation(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "pyproject.toml").write_text("[tool.playbook]\n", encoding="utf-8")
    module = tmp_path / "pkg.py"
    module.write_text("def run(source):\n    eval(source)\n", encoding="utf-8")
    with pytest.raises(AssertionError, match="PY-NO-EVAL"):
        assert_clean("pkg.py")


def test_playbook_toml_overrides_defaults(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "playbook.toml").write_text(
        '[rules."PY-NO-EVAL"]\nenabled = false\n',
        encoding="utf-8",
    )
    module = tmp_path / "pkg.py"
    module.write_text("def run(source):\n    eval(source)\n", encoding="utf-8")
    assert_clean(module)

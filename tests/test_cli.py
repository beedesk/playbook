import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "checks" / "python"


def _run(*args: str):
    env = os.environ.copy()
    env["PYTHONPATH"] = str(PACKAGE)
    return subprocess.run(
        [sys.executable, "-m", "playbook_checks", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )


def test_cli_prints_rule_and_exits_nonzero(tmp_path):
    target = tmp_path / "mod.py"
    target.write_text("def run(source):\n    eval(source)\n", encoding="utf-8")
    result = _run(str(target))
    assert result.returncode == 1
    assert result.stderr == ""
    rendered = f"{target.resolve().as_posix()}:2 PY-NO-EVAL "
    assert rendered in result.stdout
    assert "string literal" in result.stdout


def test_cli_clean_exits_zero(tmp_path):
    target = tmp_path / "mod.py"
    target.write_text("def run():\n    return 1\n", encoding="utf-8")
    result = _run(str(target))
    assert result.returncode == 0
    assert result.stdout == ""


def test_cli_reports_a_missing_path(tmp_path):
    missing = tmp_path / "missing.py"
    result = _run(str(missing))
    assert result.returncode == 2
    assert "does not exist" in result.stderr

from pathlib import Path

import pytest

from playbook_checks import ScanError, scan

PACKAGE = Path(__file__).resolve().parents[1] / "checks" / "python" / "playbook_checks"


def test_package_source_is_clean():
    assert scan(PACKAGE) == []


def test_syntax_error_raises(tmp_path):
    target = tmp_path / "broken.py"
    target.write_text("def broken(:\n", encoding="utf-8")
    with pytest.raises(ScanError, match="could not parse"):
        scan(target)

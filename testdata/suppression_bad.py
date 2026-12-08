import pytest
import unittest

value = 1  # noqa
value = 2  # noqa: E501
value = 3  # type: ignore
value = 4  # type: ignore[attr-defined]
value = 5  # pragma: no cover


@pytest.mark.skip
def test_skipped():
    return value


@pytest.mark.skipif(True)
def test_skipped_if():
    return value


@pytest.mark.xfail
def test_expected_fail():
    return value


@unittest.skip
def test_unit_skipped():
    return value


@unittest.skipIf(True)
def test_unit_skipped_if():
    return value

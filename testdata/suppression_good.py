import pytest
import unittest
from unittest import skipIf

value = 1  # noqa: E501 -- the sample url does not wrap
value = 2  # noqa: E501, W503 -- the sample keeps both codes
value = 3  # type: ignore[attr-defined] -- the stub omits this field
value = 4  # type: ignore[attr-defined, union-attr] -- the stub omits both
value = 5  # pragma: no cover -- this branch only runs in production
note = 6  # see the noqa discussion in the style guide


@pytest.mark.skip(reason="needs the database")
def test_skipped():
    return value


@pytest.mark.skipif(True, reason="needs the database")
def test_skipped_if():
    return value


@pytest.mark.xfail(reason="known parser limit")
def test_expected_fail():
    return value


@unittest.skip("needs the database")
def test_unit_skipped():
    return value


@unittest.skipIf(True, "needs the database")
def test_unit_skipped_if():
    return value


@unittest.skipUnless(False, "needs the database")
def test_unit_unless():
    return value


@skipIf(False, "needs the database")
def test_imported_skip_if():
    return note

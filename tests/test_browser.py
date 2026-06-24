import pytest


def test_initial_browser():
    actual="chrome"
    expected="chrome"
    assert actual != expected

@pytest.mark.xfail
def test_initial_driver():
    actual="chrome"
    expected="chrome"
    assert actual == expected
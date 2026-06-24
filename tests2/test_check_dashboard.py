import pytest


def test_dashboard_title(session_scope):
    print("I am printed from the test_check_dashboard.py file.")
    assert True

@pytest.mark.skip
def test_check_logout(session_scope):
    print("I am printed from the test_check_dashboard_2.py file.")
    assert True



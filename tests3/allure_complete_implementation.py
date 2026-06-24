import allure
from allure_commons.types import Severity

@allure.title("Login Test")
@allure.description("Verify login functionality")
@allure.severity(Severity.CRITICAL)
@allure.feature("Login")
@allure.story("Valid Login")

def test_login():
    with allure.step("Open login page"):
        print("Opening")

    with allure.step("Enter credentials"):
        print("Entering data")

    with allure.step("Click login"):
        print("Click")

    assert True
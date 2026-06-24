import pytest
import allure
from allure_commons.types import Severity
from pages.login_page import LoginPage

@allure.feature("Login Module")
@allure.story("Valid Login")
@allure.title("Verify user can login with valid credentials")
@allure.severity(Severity.CRITICAL)
@pytest.mark.parametrize("uname,pwd",[("Admin"," "),("","admin123"),(" "," "),("Admin","admin123")])
def test_login(setup, uname, pwd):
    driver = setup
    login = LoginPage(driver)
    with allure.step("Open application"):
        driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    login.enter_username(uname)
    login.enter_password(pwd)
    login.click_login()

    with allure.step("Verify login success"):
        assert "dashboard" in driver.current_url


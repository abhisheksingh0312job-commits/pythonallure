import allure

allure.title("Verify the Login Functionality")
def test_login():
    assert True

@allure.description("Verify the Login page have the correct title")
def test_login_page_description():
    assert True

@allure.severity(allure.severity_level.BLOCKER)
def test_login_button():
    assert True

@allure.severity(allure.severity_level.NORMAL)
def test_user_pass_input():
    assert True

@allure.severity(allure.severity_level.TRIVIAL)
def test_user_pass_input():
    assert True


@allure.severity(allure.severity_level.CRITICAL)
def test_logout_button():
    assert True

@allure.story("Verify the Login page have the correct story")
def test_page_stroye():
    assert True


@allure.feature("Verify the Login page have the correct feature")
def test_login_feture():
    assert True

#while writing the steps
@allure.step("user enter the Username")
def test_user_enter_username():
    print("Uername is entered")


def test_user_enter_password():
    with allure.step("User enter the Password"):
        print("Password is entered")

def test_user_click_login():
    with allure.step("Click Login page"):
        print("Click Login button")

import pytest
from selenium import webdriver
import allure
from allure_commons.types import AttachmentType


# ---------------------------
# Driver Fixture
# ---------------------------
@pytest.fixture
def setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


# ---------------------------
# Additional Fixtures
# ---------------------------
@pytest.fixture(scope="function")
def functional_scope():
    print("Functional scope before each test")
    yield
    print("Functional scope after each test")


@pytest.fixture(scope="session")
def session_scope():
    print("Session scope before all tests")
    yield
    print("Session scope after all tests")


# ---------------------------
# Hook for Screenshot on Failure
# ---------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("setup")
        if driver:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"{item.name}_failure_screenshot",
                    attachment_type=AttachmentType.PNG
                )
                # Optional: Attach page source
                allure.attach(
                    driver.page_source,
                    name=f"{item.name}_page_source",
                    attachment_type=AttachmentType.HTML
                )
            except Exception as e:
                print("Screenshot capture failed:", e)
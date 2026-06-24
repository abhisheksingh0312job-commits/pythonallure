
import pytest

def test_login_page(setup):
    driver = setup
    driver.get('https://www.geeksforgeeks.org/python/selenium-python-tutorial/')
    assert "selenium-python-tutorial" in driver.current_url

def test_login_title(setup):
    driver = setup
    driver.get('https://www.geeksforgeeks.org/selenium-python-tutorial/')
    driver.save_screenshot('./screenshots/geeksforgeeks.png')


@pytest.mark.parametrize("username,password",[("admin","admin123"),("user","user123"),("guest","guest123")])
def test_perimetrized_data(username,password):
    print("Username:",username,"Password:",password)




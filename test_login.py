from utils.browser import get_driver
from pages.login_page import LoginPage
from pages.home_page import HomePage

def test_valid_login():
    driver = get_driver()

    login = LoginPage(driver)
    login.load()
    login.login("standard_user", "secret_sauce")

    home = HomePage(driver)
    assert home.get_title() == "Products"

    driver.quit()

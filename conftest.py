import allure
import pytest

from api.stellar_api import StellarApi
from data.urls import Urls
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from pages.recovery_page import RecoveryPage
from utils.driver_factory import WebDriverFactory


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser name: chrome or firefox",
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    with allure.step(f"Запуск браузера {browser}"):
        driver = WebDriverFactory.create_driver(browser)
    driver.set_window_size(1920, 1080)
    main_page = MainPage(driver)
    main_page.open_main()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def login_page(driver):
    return LoginPage(driver)

@pytest.fixture
def recovery_page(driver):
    return RecoveryPage(driver)

@pytest.fixture
def profile_page(driver):
    return ProfilePage(driver)

@pytest.fixture
def feed_page(driver):
    return FeedPage(driver)

@pytest.fixture
def user():
    api = StellarApi()
    created_user = api.register_user()
    yield created_user
    api.delete_user(created_user["access_token"])

@pytest.fixture
def logged_in_main(main_page, login_page, user):
    main_page.open_login_via_button()
    login_page.login(user["email"], user["password"])
    return main_page

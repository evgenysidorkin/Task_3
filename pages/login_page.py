import allure
from data.urls import Urls
from locators.auth_locators import AuthLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class LoginPage(BasePage):
    def open_login(self):
        self.open(Urls.LOGIN)

    @allure.step("Авторизация пользователя")
    def login(self, email, password):
        self.wait_visible(AuthLocators.LOGIN_HEADING)
        self.fill(AuthLocators.EMAIL_INPUT, email)
        self.fill(AuthLocators.PASSWORD_INPUT, password)
        self.click(AuthLocators.LOGIN_BUTTON)
        self.wait_visible(MainPageLocators.PLACE_ORDER_BUTTON)

    @allure.step("Перейти на восстановление пароля")
    def go_to_forgot_password(self):
        self.click(AuthLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Проверить открытие страницы входа")
    def is_login_page_opened(self):
        self.wait_visible(AuthLocators.LOGIN_HEADING)
        return self.get_current_url().startswith(Urls.LOGIN)

import allure
from data.urls import Urls
from locators.profile_locators import ProfileLocators
from pages.base_page import BasePage

class ProfilePage(BasePage):
    @allure.step("Дождаться страницы профиля")
    def wait_profile_page(self):
        self.wait_visible(ProfileLocators.PROFILE_HINT)

    @allure.step("Перейти в Историю заказов")
    def go_to_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
        self.wait_visible(ProfileLocators.ACTIVE_ORDER_HISTORY_LINK)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT_BUTTON)

    def get_profile_url(self):
        self.wait_profile_page()
        return self.get_current_url()

    def get_order_history_url(self):
        self.wait_visible(ProfileLocators.ACTIVE_ORDER_HISTORY_LINK)
        return self.get_current_url()

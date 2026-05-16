import allure
from locators.recovery_locators import RecoveryLocators
from pages.base_page import BasePage

class RecoveryPage(BasePage):
    @allure.step("Ввести email для восстановления")
    def enter_email(self, email):
        self.fill(RecoveryLocators.EMAIL_INPUT, email)

    @allure.step("Нажать Восстановить")
    def click_restore(self):
        self.click(RecoveryLocators.RESTORE_BUTTON)

    @allure.step("Дождаться страницы сброса пароля")
    def wait_reset_page(self):
        self.wait_visible(RecoveryLocators.SAVE_BUTTON)

    @allure.step("Переключить видимость пароля")
    def toggle_password_visibility(self):
        self.click(RecoveryLocators.PASSWORD_VISIBILITY_TOGGLE)

    @allure.step("Проверить активное поле пароля")
    def is_password_field_active(self):
        return self.wait_visible(RecoveryLocators.ACTIVE_PASSWORD_INPUT).is_displayed()

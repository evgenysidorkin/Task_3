import allure
from data.urls import Urls

@allure.feature("Восстановление пароля")
class TestRecoveryPassword:
    @allure.title("Переход на страницу восстановления пароля по ссылке с формы входа")
    def test_go_to_forgot_password_page(self, main_page, login_page):
        main_page.go_to_account()
        login_page.go_to_forgot_password()
        assert main_page.get_current_url() == Urls.FORGOT_PASSWORD

    @allure.title("Ввод email и переход на страницу сброса пароля")
    def test_restore_password_by_email(self, recovery_page, user):
        recovery_page.open(Urls.FORGOT_PASSWORD)
        recovery_page.enter_email(user["email"])
        recovery_page.click_restore()
        recovery_page.wait_reset_page()
        assert recovery_page.get_current_url() == Urls.RESET_PASSWORD

    @allure.title("Кнопка показать/скрыть пароль активирует поле")
    def test_password_visibility_toggle(self, recovery_page, user):
        recovery_page.open(Urls.FORGOT_PASSWORD)
        recovery_page.enter_email(user["email"])
        recovery_page.click_restore()
        recovery_page.wait_reset_page()
        recovery_page.toggle_password_visibility()
        assert recovery_page.is_password_field_active()

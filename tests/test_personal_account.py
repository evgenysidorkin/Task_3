import allure
from data.urls import Urls

@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход в личный кабинет по клику на кнопку")
    def test_open_personal_account(self, logged_in_main, profile_page):
        logged_in_main.go_to_account()
        assert profile_page.get_profile_url() == Urls.PROFILE

    @allure.title("Переход в раздел История заказов")
    def test_open_order_history(self, logged_in_main, profile_page):
        logged_in_main.go_to_account()
        profile_page.go_to_order_history()
        assert profile_page.get_order_history_url() == Urls.ORDER_HISTORY

    @allure.title("Выход из аккаунта")
    def test_logout(self, logged_in_main, profile_page, login_page):
        logged_in_main.go_to_account()
        profile_page.logout()
        assert login_page.is_login_page_opened()

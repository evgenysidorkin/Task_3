import allure
from data.urls import Urls
from locators.main_page_locators import MainPageLocators

@allure.feature("Основной функционал")
class TestConstructor:
    @allure.title("Переход в Конструктор по клику в шапке")
    def test_go_to_constructor(self, main_page, feed_page):
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        main_page.go_to_constructor()
        assert main_page.get_current_url() == Urls.MAIN

    @allure.title("Переход в Ленту заказов по клику в шапке")
    def test_go_to_feed(self, main_page, feed_page):
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        assert main_page.get_current_url() == Urls.FEED

    @allure.title("Клик по ингредиенту открывает модальное окно с деталями")
    def test_ingredient_modal_opens(self, main_page):
        main_page.click_ingredient()
        assert main_page.get_ingredient_modal_title() == "Детали ингредиента"

    @allure.title("Модальное окно ингредиента закрывается по крестику")
    def test_ingredient_modal_closes(self, main_page):
        main_page.click_ingredient()
        main_page.close_modal()
        main_page.wait_invisible(MainPageLocators.INGREDIENT_MODAL_TITLE)
        assert main_page.is_ingredient_modal_visible() is False

    @allure.title("Счетчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases(self, main_page):
        counter_before = main_page.get_ingredient_counter()
        main_page.add_bun_to_order()
        counter_after = main_page.get_ingredient_counter()
        assert counter_after > counter_before

    @allure.title("Авторизованный пользователь может оформить заказ")
    def test_place_order_logged_in(self, logged_in_main):
        logged_in_main.add_bun_to_order()
        logged_in_main.place_order()
        assert logged_in_main.is_order_success_visible()

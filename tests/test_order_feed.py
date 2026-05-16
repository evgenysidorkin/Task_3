import allure
import pytest
from locators.feed_locators import FeedLocators

@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Клик по заказу открывает модальное окно с деталями")
    def test_order_modal_opens(self, main_page, feed_page):
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        feed_page.open_first_order()
        assert feed_page.is_order_modal_opened()

    @allure.title("Заказ из истории отображается в ленте заказов")
    def test_order_visible_in_feed_and_history(self, logged_in_main, profile_page, feed_page):
        logged_in_main.add_bun_to_order()
        logged_in_main.place_order()
        order_number = logged_in_main.get_order_number()
        logged_in_main.close_order_modal()
        logged_in_main.go_to_account()
        profile_page.go_to_order_history()
        assert feed_page.is_order_in_history(order_number)
        logged_in_main.go_to_feed()
        feed_page.wait_feed_loaded()
        assert feed_page.is_order_in_feed(order_number)

    @allure.title("Счетчик выполненных заказов увеличивается")
    @pytest.mark.parametrize(
        "counter_locator",
        [FeedLocators.TOTAL_COUNTER, FeedLocators.TODAY_COUNTER],
    )
    def test_completed_counters_increase(self, logged_in_main, main_page, feed_page, counter_locator):
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        counter_before = feed_page.get_counter_value(counter_locator)
        main_page.go_to_constructor()
        logged_in_main.add_bun_to_order()
        logged_in_main.place_order()
        logged_in_main.close_order_modal()
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        feed_page.wait_counter_increased(counter_locator, counter_before)
        counter_after = feed_page.get_counter_value(counter_locator)
        assert counter_after > counter_before

    @allure.title("Номер заказа появляется в разделе В работе")
    def test_order_appears_in_progress(self, logged_in_main, main_page, feed_page):
        logged_in_main.add_bun_to_order()
        logged_in_main.place_order()
        order_number = logged_in_main.get_order_number()
        logged_in_main.close_order_modal()
        main_page.go_to_feed()
        feed_page.wait_feed_loaded()
        assert feed_page.is_order_in_progress(order_number)

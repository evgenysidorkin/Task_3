import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.feed_locators import FeedLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class FeedPage(BasePage):
    @allure.step("Дождаться загрузки ленты заказов")
    def wait_feed_loaded(self):
        self.wait_visible(FeedLocators.FEED_TITLE)

    @allure.step("Открыть первый заказ в ленте")
    def open_first_order(self):
        orders = self.find_all(FeedLocators.ORDER_CARD_LINK)
        orders[0].click()

    @allure.step("Проверить модальное окно заказа")
    def is_order_modal_opened(self):
        return self.wait_visible(FeedLocators.ORDER_MODAL_COMPOSITION).is_displayed()

    @allure.step("Получить значение счетчика")
    def get_counter_value(self, locator):
        return int(self.get_text(locator))

    @allure.step("Дождаться обновления счетчика")
    def wait_counter_increased(self, locator, previous_value, timeout=60):
        def _predicate(_driver):
            element = _driver.find_element(*locator)
            return int(element.text) > previous_value

        WebDriverWait(self.driver, timeout).until(_predicate)

    @allure.step("Проверить номер заказа в разделе В работе")
    def is_order_in_progress(self, order_number):
        formatted = order_number if order_number.startswith("0") else f"0{order_number}"
        return self.wait_order_in_list(FeedLocators.IN_PROGRESS_LIST, formatted)

    def is_order_in_history(self, order_number):
        return self.wait_order_in_list(
            FeedLocators.ORDER_NUMBERS_IN_HISTORY, order_number
        )

    def is_order_in_feed(self, order_number):
        return self.wait_order_in_list(FeedLocators.ORDER_NUMBERS_IN_FEED, order_number)

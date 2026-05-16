import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data.urls import Urls
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage

class MainPage(BasePage):
    def open_main(self):
        self.open(Urls.MAIN)
        self.wait_loader_gone()

    @allure.step("Дождаться исчезновения загрузки")
    def wait_loader_gone(self):
        try:
            self.wait_invisible(MainPageLocators.LOADER)
        except Exception:
            pass

    @allure.step("Перейти в Конструктор")
    def go_to_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_LINK)
        self.wait_visible(MainPageLocators.MAIN_TITLE)

    @allure.step("Перейти в Ленту заказов")
    def go_to_feed(self):
        self.click(MainPageLocators.FEED_LINK)

    @allure.step("Перейти в Личный кабинет")
    def go_to_account(self):
        self.click(MainPageLocators.ACCOUNT_LINK)

    @allure.step("Открыть страницу входа")
    def open_login_via_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON)

    @allure.step("Кликнуть на ингредиент")
    def click_ingredient(self):
        self.click(MainPageLocators.BUN_INGREDIENT)

    @allure.step("Получить заголовок модального окна ингредиента")
    def get_ingredient_modal_title(self):
        return self.get_text(MainPageLocators.INGREDIENT_MODAL_TITLE)

    @allure.step("Закрыть модальное окно крестиком")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)

    def is_ingredient_modal_visible(self):
        try:
            self.wait_visible(MainPageLocators.INGREDIENT_MODAL_TITLE)
            return True
        except Exception:
            return False

    @allure.step("Получить счетчик ингредиента")
    def get_ingredient_counter(self):
        counters = self.driver.find_elements(*MainPageLocators.INGREDIENT_COUNTER)
        if not counters:
            return 0
        return int(counters[0].text)

    @allure.step("Добавить булку в заказ")
    def add_bun_to_order(self):
        self.drag_and_drop(MainPageLocators.BUN_INGREDIENT, MainPageLocators.BUN_BOTTOM_SLOT)
        WebDriverWait(self.driver, 10).until(
            lambda d: self.get_ingredient_counter() > 0
        )

    @allure.step("Оформить заказ")
    def place_order(self):
        self.click(MainPageLocators.PLACE_ORDER_BUTTON)
        self.wait_visible(MainPageLocators.LOADER)  
        self.wait_invisible(MainPageLocators.LOADER)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number(self):
        self.wait_visible(MainPageLocators.ORDER_MODAL_SUBTITLE)

        def _order_ready(driver):
            number = driver.find_element(*MainPageLocators.ORDER_MODAL_NUMBER).text.strip()
            if number and number != "9999":
                return number
            return False

        return WebDriverWait(self.driver, 40).until(_order_ready)

    @allure.step("Проверить успешное оформление заказа")
    def is_order_success_visible(self):
        self.wait_visible(MainPageLocators.ORDER_MODAL_SUBTITLE)
        return self.wait_visible(MainPageLocators.ORDER_MODAL_STATUS).is_displayed()

    @allure.step("Закрыть модальное окно заказа")
    def close_order_modal(self):
        self.wait_visible(MainPageLocators.ORDER_MODAL_CLOSE)
        self.click(MainPageLocators.ORDER_MODAL_CLOSE)
        self.wait_invisible(MainPageLocators.ORDER_MODAL_SUBTITLE)

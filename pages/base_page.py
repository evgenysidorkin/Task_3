import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

_DRAG_DROP_SCRIPT = '''
const source = arguments[0];
const target = arguments[1];
const dataTransfer = new DataTransfer();
source.dispatchEvent(new DragEvent('dragstart', { bubbles: true, dataTransfer }));
target.dispatchEvent(new DragEvent('dragenter', { bubbles: true, dataTransfer }));
target.dispatchEvent(new DragEvent('dragover', { bubbles: true, dataTransfer }));
target.dispatchEvent(new DragEvent('drop', { bubbles: true, dataTransfer }));
source.dispatchEvent(new DragEvent('dragend', { bubbles: true, dataTransfer }));
'''

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    @allure.step("Открыть URL: {url}")
    def open(self, url):
        self.driver.get(url)

    @allure.step("Клик по элементу")
    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )
        try:
            element.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Ввести текст")
    def fill(self, locator, text):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(text)

    @allure.step("Получить текст элемента")
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    @allure.step("Дождаться видимости элемента")
    def wait_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Дождаться невидимости элемента")
    def wait_invisible(self, locator):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Перетащить элемент")
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait.until(EC.presence_of_element_located(source_locator))
        target = self.wait.until(EC.presence_of_element_located(target_locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", source
        )
        if self.driver.name == "firefox":
            self.driver.execute_script(_DRAG_DROP_SCRIPT, source, target)
        else:
            actions = ActionChains(self.driver)
            actions.click_and_hold(source).pause(0.3).move_to_element(target).pause(0.3).release().perform()

    @allure.step("Текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Найти все элементы")
    def find_all(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    def wait_order_in_list(self, locator, order_number, timeout=30):
        def _predicate(_driver):
            for element in _driver.find_elements(*locator):
                if order_number in element.text:
                    return True
            return False

        return WebDriverWait(self.driver, timeout).until(_predicate)

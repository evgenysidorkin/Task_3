from selenium.webdriver.common.by import By

class FeedLocators:
    FEED_TITLE = (By.XPATH, '//h1[text()="Лента заказов"]')
    ORDER_CARD_LINK = (By.XPATH, "//main//a[contains(@href, '/feed/') and .//p[starts-with(text(),'#')]]")
    ORDER_MODAL_COMPOSITION = (By.XPATH, '//p[text()="Cостав"]')
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    IN_PROGRESS_LIST = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul[1]//li")
    ORDER_NUMBERS_IN_HISTORY = (
        By.XPATH,
        "//div[contains(@class,'OrderHistory')]//p[contains(@class,'text_type_digits-default') and starts-with(text(),'#')]",
    )
    ORDER_NUMBERS_IN_FEED = (
        By.XPATH,
        "//main//a[contains(@href,'/feed/')]//p[contains(@class,'text_type_digits-default') and starts-with(text(),'#')]",
    )

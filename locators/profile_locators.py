from selenium.webdriver.common.by import By

class ProfileLocators:
    PROFILE_LINK = (By.LINK_TEXT, "Профиль")
    ORDER_HISTORY_LINK = (By.LINK_TEXT, "История заказов")
    ACTIVE_ORDER_HISTORY_LINK = (By.XPATH, '//a[contains(@href, "order-history") and contains(@class, "Account_link_active")]')
    LOGOUT_BUTTON = (By.XPATH, ".//button[text()='Выход']")
    PROFILE_HINT = (By.XPATH, ".//p[contains(text(),'персональные данные')]")

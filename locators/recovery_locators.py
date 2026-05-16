from selenium.webdriver.common.by import By

class RecoveryLocators:
    FORGOT_HEADING = (By.XPATH, '//h2[text()="Восстановление пароля"]')
    EMAIL_INPUT = (By.XPATH, '//label[text()="Email"]/following-sibling::input')
    RESTORE_BUTTON = (By.XPATH, '//button[text()="Восстановить"]')
    SAVE_BUTTON = (By.XPATH, '//button[text()="Сохранить"]')
    PASSWORD_VISIBILITY_TOGGLE = (By.XPATH, "//div[contains(@class,'icon-action')]")
    ACTIVE_PASSWORD_INPUT = (By.CSS_SELECTOR, ".input.input_status_active")

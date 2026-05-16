from selenium.webdriver.common.by import By

class AuthLocators:
    LOGIN_HEADING = (By.XPATH, ".//h2[text()='Вход']")
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, ".//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, ".//button[text()='Войти']")
    FORGOT_PASSWORD_LINK = (By.XPATH, '//a[@href="/forgot-password" and text()="Восстановить пароль"]')

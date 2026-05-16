from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR_LINK = (By.XPATH, '//p[text()="Конструктор"]/parent::a')
    FEED_LINK = (By.XPATH, '//p[text()="Лента Заказов"]/parent::a')
    ACCOUNT_LINK = (By.XPATH, './/p[text()="Личный Кабинет"]')
    LOGIN_BUTTON = (By.XPATH, './/button[text()="Войти в аккаунт"]')
    MAIN_TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")
    BUN_INGREDIENT = (By.XPATH, '//p[text()="Флюоресцентная булка R2-D3"]/ancestor::a')
    INGREDIENT_MODAL_TITLE = (By.XPATH, '//h2[contains(text(), "Детали ингредиента")]')
    MODAL_CLOSE_BUTTON = (By.XPATH, '//button[contains(@class, "close")]')
    INGREDIENT_COUNTER = (By.XPATH, '//p[text()="Флюоресцентная булка R2-D3"]/ancestor::a//p[contains(@class, "num")]')
    BUN_BOTTOM_SLOT = (By.XPATH, "//span[contains(@class,'constructor-element__text') and contains(text(),'(низ)')]")
    PLACE_ORDER_BUTTON = (By.XPATH, '//button[text()="Оформить заказ"]')
    ORDER_MODAL_SUBTITLE = (By.XPATH, '//p[text()="идентификатор заказа"]')
    ORDER_MODAL_NUMBER = (By.XPATH, '//h2[contains(@class, "Modal_modal__title_shadow")]')
    ORDER_MODAL_STATUS = (By.XPATH, '//p[contains(text(), "Ваш заказ начали готовить")]')
    ORDER_MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    LOADER = (By.XPATH, ".//img[@alt='loading animation']")

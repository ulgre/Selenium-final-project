from selenium.webdriver.common.by import By


class BasePageLocators:
    LOGIN = (By.ID, "login_link")
    BASKET = (By.CSS_SELECTOR, ".basket-mini a.btn")
    USER = (By.CSS_SELECTOR, ".icon-user")


class LoginPageLocators:
    LOGIN_FORM = (By.ID, "login_form")
    REGISTER_FORM = (By.ID, "register_form")
    EMAIL = (By.ID, "id_registration-email")
    PASSWORD = (By.ID, "id_registration-password1")
    CONFIRM = (By.ID, "id_registration-password2")
    REGISTER = (By.NAME, "registration_submit")


class BasketPageLocators:
    ITEMS = (By.CSS_SELECTOR, "#content_inner .basket-items")
    EMPTY = (By.CSS_SELECTOR, "#content_inner > p")


class ProductPageLocators:
    NAME = (By.CSS_SELECTOR, ".product_main h1")
    PRICE = (By.CSS_SELECTOR, ".product_main .price_color")
    ADD = (By.CSS_SELECTOR, "#add_to_basket_form button.btn-add-to-basket")
    ADDED_NAME = (By.CSS_SELECTOR, "#messages .alert-success .alertinner strong")
    TOTAL = (By.CSS_SELECTOR, "#messages .alert-info .alertinner strong")

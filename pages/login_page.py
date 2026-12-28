from selenium.webdriver.support import expected_conditions as EC

from .base_page import BasePage
from .locators import LoginPageLocators as Login


class LoginPage(BasePage):
    def should_be_login_page(self):
        self.wait.until(EC.url_contains("/login/"), "Не открылась страница входа")
        self.visible(Login.LOGIN_FORM)
        self.visible(Login.REGISTER_FORM)

    def register_new_user(self, email, password):
        self.visible(Login.EMAIL).send_keys(email)
        self.visible(Login.PASSWORD).send_keys(password)
        self.visible(Login.CONFIRM).send_keys(password)
        self.click(Login.REGISTER)
        self.should_be_authorized_user()

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .locators import BasePageLocators as Base


class BasePage:
    def __init__(self, browser, url):
        self.browser = browser
        self.url = url
        self.wait = WebDriverWait(browser, 15)

    def open(self):
        self.browser.get(self.url)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator), str(locator))

    def text(self, locator):
        return self.visible(locator).text.strip()

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator), str(locator)).click()

    def should_be_login_link(self):
        assert self.visible(Base.LOGIN).get_attribute("href"), "Нет адреса ссылки входа"

    def should_be_authorized_user(self):
        self.visible(Base.USER)

    def go_to_login_page(self):
        from .login_page import LoginPage

        self.click(Base.LOGIN)
        return LoginPage(self.browser, self.browser.current_url)

    def go_to_basket(self):
        from .basket_page import BasketPage

        self.click(Base.BASKET)
        return BasketPage(self.browser, self.browser.current_url)

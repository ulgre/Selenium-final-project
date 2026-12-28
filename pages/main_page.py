from .base_page import BasePage


class MainPage(BasePage):
    def should_be_main_page(self):
        self.should_be_login_link()

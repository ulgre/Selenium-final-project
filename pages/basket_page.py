from .base_page import BasePage
from .locators import BasketPageLocators as Basket


class BasketPage(BasePage):
    def should_be_empty(self):
        message = self.text(Basket.EMPTY)
        assert "/basket/" in self.browser.current_url, "Не открылась корзина"
        assert not self.browser.find_elements(*Basket.ITEMS), "В корзине есть товары"
        assert message, "Нет сообщения о пустой корзине"
        if "/en-gb/" in self.browser.current_url:
            assert "Your basket is empty" in message, message
        elif "/ru/" in self.browser.current_url:
            assert "Ваша корзина пуста" in message, message

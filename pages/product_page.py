from .base_page import BasePage
from .locators import ProductPageLocators as Product


class ProductPage(BasePage):
    def product_name(self):
        return self.text(Product.NAME)

    def product_price(self):
        return self.text(Product.PRICE)

    def add_to_basket(self):
        self.click(Product.ADD)

    def should_have_added_product(self, expected):
        actual = self.text(Product.ADDED_NAME)
        assert actual == expected, f"Товар в сообщении: {actual!r}, ожидался {expected!r}"

    def should_have_basket_total(self, expected):
        actual = self.text(Product.TOTAL)
        assert actual == expected, f"Сумма корзины: {actual!r}, ожидалась {expected!r}"

    def add_and_check_product(self):
        name = self.product_name()
        price = self.product_price()
        self.add_to_basket()
        self.should_have_added_product(name)
        self.should_have_basket_total(price)

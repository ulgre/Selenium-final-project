from uuid import uuid4

import pytest

from pages.login_page import LoginPage
from pages.product_page import ProductPage


BOOK = "catalogue/coders-at-work_207/"


@pytest.fixture
def product(browser, shop_url):
    return ProductPage(browser, shop_url + BOOK)


@pytest.mark.need_review
def test_guest_can_add_product_to_basket(product):
    product.open()
    product.add_and_check_product()


@pytest.mark.need_review
def test_guest_cant_see_product_in_basket_opened_from_product_page(product):
    product.open()
    product.go_to_basket().should_be_empty()


@pytest.mark.need_review
def test_guest_can_go_to_login_page_from_product_page(product):
    product.open()
    product.go_to_login_page().should_be_login_page()


class TestUserAddToBasketFromProductPage:
    @pytest.fixture(autouse=True)
    def setup(self, browser, shop_url):
        login = LoginPage(browser, shop_url + "accounts/login/")
        login.open()
        login.register_new_user(f"qa-{uuid4().hex}@example.com", uuid4().hex + "Az!")

    @pytest.mark.need_review
    def test_user_can_add_product_to_basket(self, product):
        product.open()
        product.should_be_authorized_user()
        product.add_and_check_product()

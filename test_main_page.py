from pages.main_page import MainPage


def test_guest_should_see_login_link(browser, shop_url):
    page = MainPage(browser, shop_url)
    page.open()
    page.should_be_main_page()
    page.go_to_login_page().should_be_login_page()

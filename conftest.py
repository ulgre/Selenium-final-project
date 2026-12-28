import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption("--language", default="en", help="Язык магазина, например en или ru")
    parser.addoption("--headless", action="store_true", help="Запустить Chrome без окна")


@pytest.fixture
def language(request):
    return request.config.getoption("--language").lower()


@pytest.fixture
def shop_url(language):
    locale = "en-gb" if language == "en" else language
    return f"https://selenium1py.pythonanywhere.com/{locale}/"


@pytest.fixture
def browser(request, language):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("prefs", {"intl.accept_languages": language})
    options.add_argument("--window-size=1440,1000")
    if request.config.getoption("--headless"):
        options.add_argument("--headless=new")
    with webdriver.Chrome(options=options) as driver:
        yield driver

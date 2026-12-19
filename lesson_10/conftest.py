import pytest
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

from checkout_page import CheckoutPage


@pytest.fixture
def driver() -> WebDriver:
    """Создаёт и закрывает WebDriver для теста."""
    options = webdriver.ChromeOptions()
    options.add_experimental_option(
        "prefs",
        {
            "profile.password_manager_leak_detection": False,
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
        },
    )
    options.add_argument("--disable-features=PasswordLeakDetection")

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()


@pytest.fixture
def checkout_page(driver: WebDriver) -> CheckoutPage:
    """Фикстура PageObject CheckoutPage."""
    return CheckoutPage(driver)

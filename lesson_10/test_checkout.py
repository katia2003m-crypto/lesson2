import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from checkout_page import CheckoutPage


@allure.feature("Оформление заказа")
class TestCheckout:
    """Тесты страницы оформления заказа."""

    @allure.title("Успешное оформление заказа")
    @allure.description(
        "Авторизация, добавление товара, заполнение формы и "
        "завершение заказа"
    )
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_checkout(
        self, driver: WebDriver, checkout_page: CheckoutPage
    ) -> None:
        """Позитивный сценарий оформления заказа."""
        with allure.step("Открыть страницу логина"):
            checkout_page.open_login()

        with allure.step("Авторизоваться"):
            checkout_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить товар в корзину"):
            checkout_page.add_backpack_to_cart()

        with allure.step("Перейти в корзину"):
            checkout_page.go_to_cart()

        with allure.step("Нажать Checkout"):
            checkout_page.click_checkout()

        with allure.step("Заполнить форму покупателя"):
            checkout_page.fill_form("Ivan", "Ivanov", "123456")

        with allure.step("Нажать Continue"):
            checkout_page.click_continue()

        with allure.step("Нажать Finish"):
            checkout_page.click_finish()

        with allure.step("Проверить сообщение об успехе"):
            message = checkout_page.get_complete_message()
            assert message == "Thank you for your order!"

    @allure.title("Проверка открытия страницы checkout")
    @allure.description(
        "Проверяет, что URL содержит checkout после перехода "
        "в корзину"
    )
    @allure.severity(allure.severity_level.NORMAL)
    def test_checkout_page_opened(
        self, driver: WebDriver, checkout_page: CheckoutPage
    ) -> None:
        """Проверяет переход на страницу checkout."""
        with allure.step("Открыть страницу логина"):
            checkout_page.open_login()

        with allure.step("Авторизоваться"):
            checkout_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить товар в корзину"):
            checkout_page.add_backpack_to_cart()

        with allure.step("Перейти в корзину"):
            checkout_page.go_to_cart()

        with allure.step("Нажать Checkout"):
            checkout_page.click_checkout()

        with allure.step("Проверить URL страницы"):
            WebDriverWait(driver, 10).until(
                EC.url_contains("checkout-step-one")
            )
            assert "checkout-step-one" in driver.current_url

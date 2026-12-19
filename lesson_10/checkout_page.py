from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    """PageObject страницы оформления заказа SauceDemo."""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализирует страницу с драйвером браузера.

        :param driver: экземпляр Selenium WebDriver
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.add_to_cart_backpack = (
            By.ID, "add-to-cart-sauce-labs-backpack"
        )
        self.cart_link = (By.CLASS_NAME, "shopping_cart_link")
        self.checkout_button = (By.ID, "checkout")
        self.first_name_input = (By.ID, "first-name")
        self.last_name_input = (By.ID, "last-name")
        self.postal_code_input = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.finish_button = (By.ID, "finish")
        self.complete_header = (By.CLASS_NAME, "complete-header")

    def open_login(self) -> None:
        """Открывает главную страницу SauceDemo."""
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username: str, password: str) -> None:
        """Авторизует пользователя.

        :param username: логин
        :param password: пароль
        """
        self.wait.until(
            EC.visibility_of_element_located(self.username_input)
        ).send_keys(username)
        self.wait.until(
            EC.visibility_of_element_located(self.password_input)
        ).send_keys(password)
        self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        ).click()

    def add_backpack_to_cart(self) -> None:
        """Добавляет рюкзак в корзину."""
        self.wait.until(
            EC.element_to_be_clickable(self.add_to_cart_backpack)
        ).click()

    def go_to_cart(self) -> None:
        """Переходит в корзину."""
        self.wait.until(
            EC.element_to_be_clickable(self.cart_link)
        ).click()

    def click_checkout(self) -> None:
        """Нажимает кнопку Checkout в корзине."""
        self.wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        ).click()

    def fill_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Заполняет форму покупателя.

        :param first_name: имя
        :param last_name: фамилия
        :param postal_code: почтовый индекс
        """
        self.wait.until(
            EC.visibility_of_element_located(self.first_name_input)
        ).send_keys(first_name)
        self.wait.until(
            EC.visibility_of_element_located(self.last_name_input)
        ).send_keys(last_name)
        self.wait.until(
            EC.visibility_of_element_located(self.postal_code_input)
        ).send_keys(postal_code)

    def click_continue(self) -> None:
        """Нажимает кнопку Continue."""
        self.wait.until(
            EC.element_to_be_clickable(self.continue_button)
        ).click()

    def click_finish(self) -> None:
        """Нажимает кнопку Finish."""
        self.wait.until(
            EC.element_to_be_clickable(self.finish_button)
        ).click()

    def get_complete_message(self) -> str:
        """Возвращает текст сообщения об успешном заказе.

        :return: текст заголовка завершения заказа
        """
        return self.wait.until(
            EC.visibility_of_element_located(self.complete_header)
        ).text

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")

    def add_item_to_cart(self, item_name):
        """Добавляет товар по названию (например, 'Sauce Labs Backpack')."""
        formatted_name = item_name.lower().replace(" ", "-")
        locator = (
            By.ID, f"add-to-cart-{formatted_name}")
        self.driver.find_element(*locator).click()

    def go_to_cart(self):
        """Нажимает на иконку корзины."""
        self.driver.find_element(*self.cart_icon).click()

        WebDriverWait(self.driver, 10).until(
            EC.url_contains("cart.html")
        )

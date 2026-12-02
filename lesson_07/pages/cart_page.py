from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.checkout_btn = (By.ID, "checkout")
        self.cart_item_names = (
            By.CSS_SELECTOR,
            ".cart_list .inventory_item_name")

    def click_checkout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self.checkout_btn)
        ).click()

    def get_cart_items(self):
        """Возвращает список названий товаров."""
        elements = WebDriverWait(
            self.driver, 10).until(
            EC.visibility_of_all_elements_located(
                self.cart_item_names)
        )
        return [item.text for item in elements]

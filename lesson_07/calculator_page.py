from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = ("https://bonigarcia.dev/selenium-webdriver-java/"
                    "slow-calculator.html")

        self.delay_input = (By.ID, "delay")
        self.result_screen = (By.CSS_SELECTOR, ".screen")

    def open(self):
        """Открывает страницу калькулятора."""
        self.driver.get(self.url)

    def set_delay(self, seconds: int):
        """Устанавливает значение задержки в поле #delay."""
        delay_field = self.driver.find_element(*self.delay_input)
        delay_field.clear()
        delay_field.send_keys(str(seconds))

    def click_button(self, button_text: str):
        """Нажимает на кнопку калькулятора по ее тексту."""
        locator = (
            By.XPATH, f"//span[text()='{button_text}']")
        self.driver.find_element(*locator).click()

    def wait_for_result(self, expected_result: str, timeout: int = 45):
        """Ожидает появления нужного результата на экране."""
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(
                self.result_screen, expected_result)
        )

    def get_result_text(self) -> str:
        """Возвращает текущий текст с экрана калькулятора."""
        return self.driver.find_element(*self.result_screen).text

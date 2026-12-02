from calculator_page import CalculatorPage


def test_slow_calculator(driver):
    calculator_page = CalculatorPage(driver)
    calculator_page.open()
    calculator_page.set_delay(45)
    calculator_page.click_button("7")
    calculator_page.click_button("+")
    calculator_page.click_button("8")
    calculator_page.click_button("=")

    calculator_page.wait_for_result("15", timeout=46)

    assert calculator_page.get_result_text() == "15"

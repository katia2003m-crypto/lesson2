from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_saucedemo_checkout(driver):
    login_page = LoginPage(driver)
    main_page = MainPage(driver)
    cart_page = CartPage(driver)
    checkout_page = CheckoutPage(driver)

    login_page.open()

    login_page.login("standard_user", "secret_sauce")

    items_to_add = [
        "Sauce Labs Backpack",
        "Sauce Labs Bolt T-Shirt",
        "Sauce Labs Onesie"
    ]
    for item in items_to_add:
        main_page.add_item_to_cart(item)

    main_page.go_to_cart()

    assert set(
        cart_page.get_cart_items()) == set(
            items_to_add), "Товары в корзине не совпадают"

    cart_page.click_checkout()

    checkout_page.fill_form("Иван", "Иванов", "123456")

    total_text = checkout_page.get_total_amount()

    assert "$58.29" in total_text, (
        f"Ожидалась сумма $58.29, но получено: {total_text}"
    )

import pytest

from config.config import CREDENTIALS, TEST_DATA
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utilities.screenshot import Screenshot


@pytest.mark.e2e
def test_complete_order(driver):

    home = HomePage(driver)
    login = LoginPage(driver)
    products = ProductsPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    try:

        # -------------------------------
        # Home
        # -------------------------------
        home.open()

        assert home.is_loaded(), "Home page failed to load."

        # -------------------------------
        # Login
        # -------------------------------
        home.go_to_login()

        login.login(
            CREDENTIALS["email"],
            CREDENTIALS["password"]
        )

        assert login.login_successful(), "Login failed."

        # -------------------------------
        # Products
        # -------------------------------
        home.go_to_products()

        products.search_product(
            TEST_DATA["search_product"]
        )

        assert products.search_successful(), "Search failed."

        products.add_first_product_to_cart()

        products.view_cart()

        # -------------------------------
        # Cart
        # -------------------------------
        assert cart.cart_loaded(), "Cart not loaded."

        cart.proceed_to_checkout()

        # -------------------------------
        # Checkout
        # -------------------------------
        assert checkout.checkout_loaded(), "Checkout page not loaded."

        checkout.add_comment(
            TEST_DATA["comment"]
        )

        checkout.place_order()

        checkout.enter_payment_details(
            name="Automation Tester",
            card="4111111111111111",
            cvc="123",
            month="12",
            year="2030"
        )

        checkout.confirm_payment()

        assert checkout.order_successful(), "Order was not placed successfully."

    except Exception:

        Screenshot.capture(driver, "test_complete_order")

        raise
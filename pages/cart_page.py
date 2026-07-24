from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.logger import Logger
from utilities.retry import retry


logger = Logger.get_logger()


class CartPage(BasePage):

    # =====================================
    # Locators
    # =====================================

    CART_TABLE = (
        By.ID,
        "cart_info"
    )

    PROCEED_TO_CHECKOUT = (
        By.XPATH,
        "//a[contains(text(),'Proceed To Checkout')]"
    )

    REGISTER_LOGIN = (
        By.XPATH,
        "//u[text()='Register / Login']"
    )

    PRODUCT_NAME = (
        By.CSS_SELECTOR,
        "#product-1 td.cart_description a"
    )

    PRODUCT_PRICE = (
        By.CSS_SELECTOR,
        "#product-1 td.cart_price p"
    )

    PRODUCT_QUANTITY = (
        By.CSS_SELECTOR,
        "#product-1 td.cart_quantity button"
    )

    PRODUCT_TOTAL = (
        By.CSS_SELECTOR,
        "#product-1 td.cart_total p"
    )

    DELETE_PRODUCT = (
        By.CSS_SELECTOR,
        ".cart_quantity_delete"
    )

    # =====================================
    # Business Actions
    # =====================================

    @retry()
    def proceed_to_checkout(self):

        logger.info("Proceeding to Checkout")

        self.click(self.PROCEED_TO_CHECKOUT)

    def open_login_popup(self):

        logger.info("Opening Register/Login")

        self.click(self.REGISTER_LOGIN)

    def remove_product(self):

        logger.info("Removing Product")

        self.click(self.DELETE_PRODUCT)

    # =====================================
    # Verification
    # =====================================

    def cart_loaded(self):

        return self.visible(self.CART_TABLE)

    def product_name(self):

        return self.text(self.PRODUCT_NAME)

    def product_price(self):

        return self.text(self.PRODUCT_PRICE)

    def product_quantity(self):

        return self.text(self.PRODUCT_QUANTITY)

    def product_total(self):

        return self.text(self.PRODUCT_TOTAL)
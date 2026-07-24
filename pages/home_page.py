from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from config.config import APPLICATION
from utilities.logger import Logger
from utilities.retry import retry


logger = Logger.get_logger()


class HomePage(BasePage):

    # ========= Locators =========

    HOME_LOGO = (
        By.CSS_SELECTOR,
        "img[alt='Website for automation practice']"
    )

    SIGNUP_LOGIN = (
        By.LINK_TEXT,
        "Signup / Login"
    )

    PRODUCTS = (
        By.LINK_TEXT,
        "Products"
    )

    CART = (
        By.LINK_TEXT,
        "Cart"
    )

    CONTACT_US = (
        By.LINK_TEXT,
        "Contact us"
    )

    TEST_CASES = (
        By.LINK_TEXT,
        "Test Cases"
    )

    # ========= Actions =========

    @retry()
    def open(self):

        logger.info("Opening application")

        super().open(
            APPLICATION["base_url"]
        )

        self.wait_page_loaded()

    # ========= Navigation =========

    def go_to_login(self):

        logger.info("Navigating to Login Page")

        self.click(self.SIGNUP_LOGIN)

    def go_to_products(self):

        logger.info("Navigating to Products Page")

        self.click(self.PRODUCTS)

    def go_to_cart(self):

        logger.info("Navigating to Cart")

        self.click(self.CART)

    def go_to_contact(self):

        logger.info("Navigating to Contact Us")

        self.click(self.CONTACT_US)

    # ========= Verification =========

    def is_loaded(self):

        logger.info("Checking Home Page")

        return self.visible(
            self.HOME_LOGO
        )
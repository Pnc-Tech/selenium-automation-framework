from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.logger import Logger
from utilities.retry import retry


logger = Logger.get_logger()


class CheckoutPage(BasePage):

    # =====================================
    # Locators
    # =====================================

    ADDRESS_DETAILS = (
        By.XPATH,
        "//h2[contains(text(),'Address Details')]"
    )

    REVIEW_ORDER = (
        By.XPATH,
        "//h2[contains(text(),'Review Your Order')]"
    )

    COMMENT_BOX = (
        By.NAME,
        "message"
    )

    PLACE_ORDER = (
        By.LINK_TEXT,
        "Place Order"
    )

    PAYMENT_PAGE = (
        By.XPATH,
        "//h2[contains(text(),'Payment')]"
    )

    NAME_ON_CARD = (
        By.NAME,
        "name_on_card"
    )

    CARD_NUMBER = (
        By.NAME,
        "card_number"
    )

    CVC = (
        By.NAME,
        "cvc"
    )

    EXPIRY_MONTH = (
        By.NAME,
        "expiry_month"
    )

    EXPIRY_YEAR = (
        By.NAME,
        "expiry_year"
    )

    PAY_BUTTON = (
        By.ID,
        "submit"
    )

    ORDER_SUCCESS = (
        By.XPATH,
        "//b[contains(text(),'Order Placed!')]"
    )

    # =====================================
    # Verification
    # =====================================

    def checkout_loaded(self):

        logger.info("Verifying Checkout Page")

        return (
            self.visible(self.ADDRESS_DETAILS)
            and
            self.visible(self.REVIEW_ORDER)
        )

    # =====================================
    # Business Actions
    # =====================================

    def add_comment(self, comment):

        logger.info("Adding order comment")

        self.type(
            self.COMMENT_BOX,
            comment
        )

    @retry()
    def place_order(self):

        logger.info("Clicking Place Order")

        self.click(
            self.PLACE_ORDER
        )

    @retry()
    def enter_payment_details(
            self,
            name,
            card,
            cvc,
            month,
            year):

        logger.info("Entering payment details")

        self.type(self.NAME_ON_CARD, name)
        self.type(self.CARD_NUMBER, card)
        self.type(self.CVC, cvc)
        self.type(self.EXPIRY_MONTH, month)
        self.type(self.EXPIRY_YEAR, year)

    def confirm_payment(self):

        logger.info("Confirming Payment")

        self.click(
            self.PAY_BUTTON
        )

    def order_successful(self):

        return self.visible(
            self.ORDER_SUCCESS
        )
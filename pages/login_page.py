from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.logger import Logger
from utilities.retry import retry


logger = Logger.get_logger()


class LoginPage(BasePage):

    # =====================================
    # Locators
    # =====================================

    LOGIN_EMAIL = (
        By.CSS_SELECTOR,
        "input[data-qa='login-email']"
    )

    LOGIN_PASSWORD = (
        By.CSS_SELECTOR,
        "input[data-qa='login-password']"
    )

    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "button[data-qa='login-button']"
    )

    LOGOUT_BUTTON = (
        By.LINK_TEXT,
        "Logout"
    )

    LOGGED_IN_USER = (
        By.XPATH,
        "//a[contains(text(),'Logged in as')]"
    )

    LOGIN_ERROR = (
        By.XPATH,
        "//p[contains(text(),'Your email or password is incorrect!')]"
    )

    # =====================================
    # Business Actions
    # =====================================

    @retry()
    def login(self, email, password):

        logger.info("Performing Login")

        self.type(self.LOGIN_EMAIL, email)
        self.type(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

        self.wait_page_loaded()

    @retry()
    def logout(self):

        logger.info("Performing Logout")

        self.click(self.LOGOUT_BUTTON)

    # =====================================
    # Verification
    # =====================================

    def login_successful(self):

        return self.visible(
            self.LOGGED_IN_USER
        )

    def login_failed(self):

        return self.visible(
            self.LOGIN_ERROR
        )

    def logout_successful(self):

        return self.visible(
            self.LOGIN_BUTTON
        )
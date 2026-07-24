from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utilities.logger import Logger
from utilities.retry import retry


logger = Logger.get_logger()


class ProductsPage(BasePage):

    # ==========================================
    # Locators
    # ==========================================

    SEARCH_BOX = (
        By.ID,
        "search_product"
    )

    SEARCH_BUTTON = (
        By.ID,
        "submit_search"
    )

    SEARCHED_PRODUCTS = (
        By.XPATH,
        "//h2[text()='Searched Products']"
    )

    FIRST_PRODUCT = (
        By.CSS_SELECTOR,
        ".features_items .product-image-wrapper"
    )

    FIRST_ADD_TO_CART = (
        By.XPATH,
        "(//a[contains(text(),'Add to cart')])[1]"
    )

    VIEW_CART = (
        By.XPATH,
        "//u[text()='View Cart']"
    )

    CONTINUE_SHOPPING = (
        By.XPATH,
        "//button[text()='Continue Shopping']"
    )

    # ============================
    # Category Filters
    # ============================

    WOMEN_CATEGORY = (
        By.XPATH,
        "//a[@href='#Women']"
    )

    MEN_CATEGORY = (
        By.XPATH,
        "//a[@href='#Men']"
    )

    KIDS_CATEGORY = (
        By.XPATH,
        "//a[@href='#Kids']"
    )

    # ============================
    # Brand Filter
    # ============================

    POLO_BRAND = (
        By.XPATH,
        "//a[contains(text(),'Polo')]"
    )

    # ==========================================
    # Business Actions
    # ==========================================

    @retry()
    def search_product(self, product):

        logger.info(f"Searching product : {product}")

        self.type(
            self.SEARCH_BOX,
            product
        )

        self.click(
            self.SEARCH_BUTTON
        )

        self.wait_page_loaded()

    @retry()
    def add_first_product_to_cart(self):

        logger.info("Adding first product to cart")

        self.scroll_into_view(
            self.FIRST_PRODUCT
        )

        self.js_click(
            self.FIRST_ADD_TO_CART
        )

    def view_cart(self):

        logger.info("Opening cart")

        self.click(
            self.VIEW_CART
        )

    def continue_shopping(self):

        logger.info("Continue shopping")

        self.click(
            self.CONTINUE_SHOPPING
        )

    # ==========================================
    # Filters
    # ==========================================

    def select_women(self):

        self.click(
            self.WOMEN_CATEGORY
        )

    def select_men(self):

        self.click(
            self.MEN_CATEGORY
        )

    def select_kids(self):

        self.click(
            self.KIDS_CATEGORY
        )

    def select_polo_brand(self):

        self.scroll_into_view(
            self.POLO_BRAND
        )

        self.click(
            self.POLO_BRAND
        )

    # ==========================================
    # Verification
    # ==========================================

    def search_successful(self):

        return self.visible(
            self.SEARCHED_PRODUCTS
        )
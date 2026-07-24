from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.config import APPLICATION


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(
            driver,
            APPLICATION["explicit_wait"]
        )

    # -----------------------
    # Browser
    # -----------------------

    def open(self, url):
        self.driver.get(url)

    def title(self):
        return self.driver.title

    def current_url(self):
        return self.driver.current_url

    # -----------------------
    # Elements
    # -----------------------

    def find(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def type(self, locator, value):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        element.clear()
        element.send_keys(value)

    def text(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).text

    def visible(self, locator):
        try:
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True

        except TimeoutException:
            return False

    def exists(self, locator):
        return len(
            self.driver.find_elements(*locator)
        ) > 0

    # -----------------------
    # Scroll
    # -----------------------

    def scroll_into_view(self, locator):

        element = self.find(locator)

        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});",
            element
        )

    # -----------------------
    # JavaScript Click
    # -----------------------

    def js_click(self, locator):

        element = self.find(locator)

        self.driver.execute_script(
            "arguments[0].click();",
            element
        )

    # -----------------------
    # Page Ready
    # -----------------------

    def wait_page_loaded(self):

        self.wait.until(
            lambda d:
            d.execute_script(
                "return document.readyState"
            ) == "complete"
        )
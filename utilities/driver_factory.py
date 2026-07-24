from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from config.config import APPLICATION


class DriverFactory:

    @staticmethod
    def get_driver():

        browser = APPLICATION["browser"].lower()
        headless = APPLICATION["headless"]
        maximize = APPLICATION["maximize"]

        if browser == "chrome":

            options = ChromeOptions()

            if headless:
                options.add_argument("--headless=new")

            options.add_argument("--disable-notifications")
            options.add_argument("--disable-popup-blocking")
            options.add_argument("--disable-infobars")

            driver = webdriver.Chrome(options=options)

        elif browser == "firefox":

            options = FirefoxOptions()

            if headless:
                options.add_argument("--headless")

            driver = webdriver.Firefox(options=options)

        elif browser == "edge":

            options = EdgeOptions()

            if headless:
                options.add_argument("--headless=new")

            driver = webdriver.Edge(options=options)

        else:

            raise Exception(
                f"Unsupported browser : {browser}"
            )

        driver.implicitly_wait(
            APPLICATION["implicit_wait"]
        )

        if maximize:
            driver.maximize_window()

        return driver
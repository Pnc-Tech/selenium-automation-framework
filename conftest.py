import pytest

from utilities.driver_factory import DriverFactory
from utilities.logger import Logger
from utilities.screenshot import Screenshot


logger = Logger.get_logger()


@pytest.fixture(scope="function")
def driver():

    logger.info("=" * 60)
    logger.info("Starting Test")
    logger.info("=" * 60)

    driver = DriverFactory.get_driver()

    yield driver

    logger.info("Closing Browser")

    driver.quit()

    logger.info("=" * 60)
    logger.info("Test Finished")
    logger.info("=" * 60)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:

            Screenshot.capture(
                driver,
                item.name
            )
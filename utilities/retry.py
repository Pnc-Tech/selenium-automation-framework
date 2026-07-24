import time
from functools import wraps

from selenium.common.exceptions import (
    TimeoutException,
    StaleElementReferenceException,
    ElementClickInterceptedException
)

from utilities.logger import Logger

logger = Logger.get_logger()


def retry(max_attempts=3, delay=2):

    retry_exceptions = (
        TimeoutException,
        StaleElementReferenceException,
        ElementClickInterceptedException
    )

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):

                try:
                    return function(*args, **kwargs)

                except retry_exceptions as error:

                    logger.warning(
                        f"{function.__name__} failed "
                        f"(Attempt {attempt}/{max_attempts}) : {error}"
                    )

                    if attempt == max_attempts:
                        logger.error(
                            f"{function.__name__} failed after "
                            f"{max_attempts} attempts."
                        )
                        raise

                    time.sleep(delay)

        return wrapper

    return decorator
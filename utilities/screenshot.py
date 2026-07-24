from pathlib import Path
from datetime import datetime

from utilities.logger import Logger

logger = Logger.get_logger()


class Screenshot:

    SCREENSHOT_DIR = Path("screenshots")

    @classmethod
    def capture(cls, driver, name="Screenshot"):

        cls.SCREENSHOT_DIR.mkdir(exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_name = f"{name}_{timestamp}.png"

        file_path = cls.SCREENSHOT_DIR / file_name

        driver.save_screenshot(str(file_path))

        logger.info(f"Screenshot saved : {file_path}")

        return str(file_path)
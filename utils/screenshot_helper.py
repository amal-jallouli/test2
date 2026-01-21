"""
Helper pour les captures d'écran
"""
import os
from datetime import datetime
from config import Config
from utils.logger import get_logger

logger = get_logger()

class ScreenshotHelper:

    @staticmethod
    def take_screenshot(driver, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{test_name}_{timestamp}.png"
        filepath = os.path.join(Config.SCREENSHOT_DIR, filename)

        os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
        driver.save_screenshot(filepath)

        logger.info(f"Screenshot pris: {filepath}")
        return filepath

    @staticmethod
    def take_screenshot_on_failure(driver, test_name):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"FAIL_{test_name}_{timestamp}.png"
        filepath = os.path.join(Config.SCREENSHOT_DIR, filename)

        os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)
        driver.save_screenshot(filepath)

        logger.error(f"Screenshot échec: {filepath}")
        return filepath

    @staticmethod
    def cleanup_old_screenshots(days=7):
        import glob
        from datetime import timedelta

        if not os.path.exists(Config.SCREENSHOT_DIR):
            return

        cutoff_date = datetime.now() - timedelta(days=days)

        for filepath in glob.glob(
            os.path.join(Config.SCREENSHOT_DIR, "*.png")
        ):
            file_time = datetime.fromtimestamp(
                os.path.getctime(filepath)
            )

            if file_time < cutoff_date:
                os.remove(filepath)
                logger.info(f"Screenshot supprimé: {filepath}")

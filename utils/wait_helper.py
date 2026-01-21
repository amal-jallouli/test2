"""
Helper pour les attentes Selenium
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.logger import get_logger

logger = get_logger()

class WaitHelper:

    @staticmethod
    def wait_for_element(driver, locator, timeout=10):
        try:
            return WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            logger.error(
                f"Timeout élément non trouvé: {locator}"
            )
            return None

    @staticmethod
    def wait_for_clickable(driver, locator, timeout=10):
        try:
            return WebDriverWait(driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
        except TimeoutException:
            logger.error(
                f"Timeout élément non cliquable: {locator}"
            )
            return None

    @staticmethod
    def wait_for_text(driver, locator, text, timeout=10):
        try:
            WebDriverWait(driver, timeout).until(
                EC.text_to_be_present_in_element(locator, text)
            )
            return True
        except TimeoutException:
            logger.error(
                f"Timeout texte '{text}' non trouvé"
            )
            return False

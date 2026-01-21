from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from utils.screenshot_helper import ScreenshotHelper

logger = get_logger()

class BasePage:
    """Classe de base pour tous les Page Objects"""
    
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self, locator, timeout=10):
        """Attendre qu’un élément soit visible (locator = tuple By, value)"""
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )
    
    def take_screenshot(self, name, level="INFO"):
        """Screenshot standard"""
        return ScreenshotHelper.take_screenshot(self.driver, name, level)
    
    def take_screenshot_on_failure(self, name):
        """Screenshot en cas d’erreur"""
        return ScreenshotHelper.take_screenshot_on_failure(self.driver, name)

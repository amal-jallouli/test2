from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage

logger = get_logger()

class DashboardPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.user_menu = (By.ID, "user-menu")
        self.logout_button = (By.ID, "logout-btn")
        self.notifications_bell = (By.ID, "notifications-bell")
        self.notifications_list = (By.ID, "notifications-list")
        self.notification_count = (By.CLASS_NAME, "notification-count")
        self.sidebar_menu = (By.ID, "sidebar-menu")
        self.success_message = (By.CLASS_NAME, "alert-success")
        self.error_message = (By.CLASS_NAME, "alert-danger")
        self.warning_message = (By.CLASS_NAME, "alert-warning")

    def logout(self, test_name="logout"):
        logger.info("Action: Logout")
        
        try:
            self.driver.find_element(*self.user_menu).click()
            self.wait_for_element_clickable(self.logout_button)
            self.driver.find_element(*self.logout_button).click()
            
            self.wait.until(EC.url_contains("login") | EC.url_contains("Login"))
            
            # Screenshot après logout
            self.take_screenshot(test_name, "SUCCESS")
            
            logger.info("Logout réussi")
            return True

        except Exception as e:
            logger.error(f"Erreur logout: {e}")
            self.take_screenshot(test_name, "ERROR")
            return False

    def get_notification_count(self):
        try:
            count = int(self.driver.find_element(*self.notification_count).text)
            logger.info(f"Nombre notifications: {count}")
            return count
        except:
            logger.warning("Impossible lire notifications")
            return 0

    def open_notifications(self):
        logger.info("Ouverture notifications")
        try:
            self.driver.find_element(*self.notifications_bell).click()
            self.wait_for_element(self.notifications_list)
            return True
        except:
            logger.error("Erreur ouverture notifications")
            return False

    def get_success_message(self):
        try:
            msg = self.wait_for_element(self.success_message).text
            logger.info(f"Message succès: {msg}")
            return msg
        except:
            return None

    def get_error_message(self):
        try:
            msg = self.wait_for_element(self.error_message).text
            logger.warning(f"Message erreur: {msg}")
            return msg
        except:
            return None

    def navigate_to_section(self, section_name):
        logger.info(f"Navigation vers section: {section_name}")
        try:
            menu = self.driver.find_elements(
                By.XPATH, f"//a[contains(text(), '{section_name}')]"
            )
            if menu:
                menu[0].click()
                self.take_screenshot(f"nav_{section_name}", "INFO")
                return True
        except:
            logger.error("Navigation échouée")
            return False
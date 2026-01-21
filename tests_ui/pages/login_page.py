from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from config import Config
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage

logger = get_logger()

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Prend FRONTEND_URL si défini, sinon BASE_URL
        self.base_url = getattr(Config, "FRONTEND_URL", None) or getattr(Config, "BASE_URL", "")
        self.email_field = (By.ID, "Input_Email")
        self.password_field = (By.ID, "Input_Password")
        self.login_button = (By.ID, "login-submit")

    def load(self):
        """Ouvre la page de login"""
        url = f"{self.base_url}/Account/Login"
        logger.info(f"Ouverture page login: {url}")
        self.driver.get(url)
        self.wait_for_page()

    def wait_for_page(self, timeout=10):
        """Attendre que la page login soit prête"""
        self.wait_for_element(self.email_field, timeout)
        self.take_screenshot("login_page_loaded", "INFO")

    def login(self, email, password, test_name="login"):
        """Effectue la connexion"""
        logger.info(f"Tentative login: {email}")
        try:
            self.enter_email(email)
            self.enter_password(password)

            # Screenshot avant connexion
            self.take_screenshot(f"{test_name}_before", "INFO")

            self.click_login()
            return True
        except Exception as e:
            self.take_screenshot(test_name, "ERROR")
            logger.error(f"Erreur login: {e}")
            return False

    def enter_email(self, email):
        el = self.wait_for_element(self.email_field, 10)
        el.clear()
        el.send_keys(email)

    def enter_password(self, password):
        el = self.wait_for_element(self.password_field, 10)
        el.clear()
        el.send_keys(password)

    def click_login(self):
        el = self.wait_for_element(self.login_button, 10)
        el.click()

    def get_error_message(self):
        """Récupère un message d'erreur affiché sur le formulaire"""
        candidates = [
            (By.CSS_SELECTOR, "div.validation-summary-errors"),
            (By.CSS_SELECTOR, "div.text-danger"),
            (By.CSS_SELECTOR, ".alert-danger"),
            (By.CSS_SELECTOR, "#Input_Email-error"),
            (By.CSS_SELECTOR, "#Input_Password-error"),
        ]

        for locator in candidates:
            try:
                el = WebDriverWait(self.driver, 4).until(
                    EC.visibility_of_element_located(locator)
                )
                text = (el.text or "").strip()
                if text:
                    logger.info(f"Message d'erreur trouvé: {text}")
                    return text
            except Exception:
                continue

        logger.warning("Aucun message d'erreur trouvé")
        return None

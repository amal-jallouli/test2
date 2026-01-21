from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage  # ← AJOUTÉ

logger = get_logger()

class PatientBookingPage(BasePage):  # ← HÉRITE de BasePage
    def __init__(self, driver):
        super().__init__(driver)  # ← APPEL constructeur parent
        self.wait = WebDriverWait(driver, 12)

        # À adapter selon le HTML réel de votre page
        self.doctor_select      = (By.ID, "doctor-select")
        self.date_input         = (By.ID, "appointment-date")
        self.time_input         = (By.ID, "appointment-time")
        self.reason_textarea    = (By.ID, "reason")
        self.book_button        = (By.ID, "book-appointment-btn")
        self.success_alert      = (By.CLASS_NAME, "alert-success")
        self.error_alert        = (By.CLASS_NAME, "alert-danger")

    def select_doctor(self, doctor_name: str):
        select = Select(self.driver.find_element(*self.doctor_select))
        select.select_by_visible_text(doctor_name)
        logger.info(f"Docteur sélectionné : {doctor_name}")

    def set_date(self, date_str: str):  # YYYY-MM-DD
        field = self.driver.find_element(*self.date_input)
        field.clear()
        field.send_keys(date_str)

    def set_time(self, time_str: str):  # HH:MM
        field = self.driver.find_element(*self.time_input)
        field.clear()
        field.send_keys(time_str)

    def set_reason(self, text: str):
        self.driver.find_element(*self.reason_textarea).send_keys(text)

    def submit(self):
        self.driver.find_element(*self.book_button).click()
        logger.info("Bouton réserver cliqué")

    def is_success_message_displayed(self) -> bool:
        try:
            msg = self.wait.until(EC.visibility_of_element_located(self.success_alert))
            text = msg.text.lower()
            success = any(kw in text for kw in ["réservé", "confirmé", "booked", "success", "pris"])
            if success:
                logger.info(f"Message de succès détecté: {text}")
            return success
        except Exception as e:
            logger.warning(f"Pas de message de succès: {e}")
            return False

    def get_error_message(self) -> str | None:
        try:
            msg = self.wait.until(EC.visibility_of_element_located(self.error_alert)).text.strip()
            logger.warning(f"Message d'erreur: {msg}")
            return msg
        except:
            return None
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage  # ← AJOUTÉ

logger = get_logger()

class PatientPage(BasePage):  # ← HÉRITE de BasePage
    def __init__(self, driver):
        super().__init__(driver)  # ← APPEL constructeur parent

        self.appointments_link = (
            By.LINK_TEXT, "My Appointments"
        )
        self.prescriptions_link = (
            By.LINK_TEXT, "My Prescriptions"
        )

    def navigate_to_appointments(self):
        logger.info("Navigation rendez-vous patient")

        self.driver.find_element(
            *self.appointments_link
        ).click()

        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                (By.ID, "appointments-list")
            )
        )

    def navigate_to_prescriptions(self):
        logger.info("Navigation ordonnances patient")

        self.driver.find_element(
            *self.prescriptions_link
        ).click()
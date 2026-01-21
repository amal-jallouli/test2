from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage

logger = get_logger()

class DoctorPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.welcome_message = (By.ID, "doctor-welcome")
        self.appointment_list = (By.CLASS_NAME, "appointment-item")
        self.accept_button = (By.CLASS_NAME, "btn-accept")
        self.create_prescription_btn = (By.ID, "create-prescription-btn")
        self.patient_select = (By.ID, "patient-select")
        self.medication_name = (By.ID, "medication-name")
        self.medication_dosage = (By.ID, "medication-dosage")
        self.medication_quantity = (By.ID, "medication-quantity")
        self.medication_frequency = (By.ID, "medication-frequency")
        self.prescription_notes = (By.ID, "prescription-notes")
        self.submit_prescription = (By.ID, "submit-prescription")

    def is_doctor_dashboard_loaded(self, test_name="doctor_dashboard"):
        try:
            self.wait_for_element(self.welcome_message)
            self.take_screenshot(test_name, "SUCCESS")
            logger.info("Dashboard docteur chargé")
            return True
        except Exception as e:
            self.take_screenshot(test_name, "ERROR")
            logger.error(f"Dashboard docteur non chargé: {e}")
            return False

    def get_pending_appointments_count(self, test_name="appointments"):
        try:
            appointments = self.driver.find_elements(*self.appointment_list)
            count = len(appointments)
            logger.info(f"Rendez-vous trouvés: {count}")
            
            if count > 0:
                self.take_screenshot(f"{test_name}_{count}", "INFO")
            
            return count
        except Exception as e:
            logger.error(f"Erreur comptage rendez-vous: {e}")
            return 0

    def navigate_to_create_prescription(self, test_name="create_prescription"):
        try:
            btn = self.wait_for_element_clickable(self.create_prescription_btn)
            btn.click()
            self.wait_for_element(self.patient_select)
            
            self.take_screenshot(test_name, "SUCCESS")
            logger.info("Navigation vers création ordonnance réussie")
            return True
        except Exception as e:
            self.take_screenshot(test_name, "ERROR")
            logger.error(f"Impossible d'ouvrir le formulaire ordonnance: {e}")
            return False

    def accept_appointment(self, index=0, test_name="accept_appointment"):
        logger.info("Action: accepter rendez-vous")
        try:
            appointments = self.driver.find_elements(*self.appointment_list)
            
            if index < len(appointments):
                btn = appointments[index].find_element(*self.accept_button)
                btn.click()
                
                WebDriverWait(self.driver, 5).until(EC.alert_is_present())
                self.driver.switch_to.alert.accept()
                
                self.take_screenshot(test_name, "SUCCESS")
                logger.info("Rendez-vous accepté")
                return True
            else:
                logger.warning(f"Index {index} hors limites ({len(appointments)} rendez-vous)")
                return False
                
        except Exception as e:
            self.take_screenshot(test_name, "ERROR")
            logger.error(f"Erreur acceptation: {e}")
            return False

    def create_prescription(self, patient, data, test_name="create_prescription"):
        logger.info("Création ordonnance")
        try:
            select = Select(self.driver.find_element(*self.patient_select))
            select.select_by_visible_text(patient)
            
            self.driver.find_element(*self.medication_name).send_keys(data["name"])
            self.driver.find_element(*self.medication_dosage).send_keys(data["dosage"])
            self.driver.find_element(*self.medication_quantity).send_keys(str(data["quantity"]))
            self.driver.find_element(*self.medication_frequency).send_keys(data["frequency"])
            
            # Screenshot avant soumission
            self.take_screenshot(f"{test_name}_before", "INFO")
            
            self.driver.find_element(*self.submit_prescription).click()
            
            self.wait_for_element((By.CLASS_NAME, "alert-success"))
            
            self.take_screenshot(test_name, "SUCCESS")
            logger.info("Ordonnance créée")
            return True
        except Exception as e:
            self.take_screenshot(test_name, "ERROR")
            logger.error(f"Erreur ordonnance: {e}")
            return False
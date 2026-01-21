from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger
from tests_ui.pages.base_page import BasePage  # ← AJOUTÉ

logger = get_logger()

class PharmacistPage(BasePage):  # ← HÉRITE de BasePage
    def __init__(self, driver):
        super().__init__(driver)  # ← APPEL constructeur parent

        self.welcome_message = (By.ID, "pharmacist-welcome")
        self.prescription_list = (
            By.CLASS_NAME, "prescription-item"
        )
        self.validate_button = (
            By.CLASS_NAME, "btn-validate"
        )
        self.reject_btn = (
            By.CLASS_NAME, "btn-reject-prescription"
        )
        self.rejection_reason = (
            By.ID, "rejection-reason"
        )

        self.add_medication_btn = (
            By.ID, "add-medication-btn"
        )
        self.medication_name = (
            By.ID, "medication-name"
        )
        self.medication_price = (
            By.ID, "medication-price"
        )
        self.medication_quantity = (
            By.ID, "medication-quantity"
        )
        self.medication_category = (
            By.ID, "medication-category"
        )
        self.submit_medication = (
            By.ID, "submit-medication"
        )

        self.low_stock_items = (
            By.CLASS_NAME, "low-stock"
        )
        self.stock_search = (By.ID, "stock-search")

    def wait_for_page(self):
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(
                self.welcome_message
            )
        )

    def get_pending_prescriptions_count(self):
        """Nombre d'ordonnances en attente visibles."""
        try:
            pres = self.driver.find_elements(*self.prescription_list)
            count = len(pres)
            logger.info(f"Ordonnances en attente: {count}")
            return count
        except Exception as e:
            logger.error(f"Erreur comptage ordonnances: {e}")
            return 0

    def navigate_to_add_medication(self):
        """Ouvre le formulaire d'ajout de médicament."""
        try:
            btn = WebDriverWait(self.driver, 8).until(
                EC.element_to_be_clickable(self.add_medication_btn)
            )
            btn.click()
            
            # Attendre que le formulaire soit visible
            WebDriverWait(self.driver, 8).until(
                EC.presence_of_element_located(self.medication_name)
            )
            
            logger.info("Formulaire ajout médicament ouvert")
            return True
        except Exception as e:
            logger.error(f"Impossible d'ouvrir ajout médicament: {e}")
            return False

    def search_medication(self, query: str):
        """Recherche dans le stock."""
        try:
            box = WebDriverWait(self.driver, 6).until(
                EC.presence_of_element_located(self.stock_search)
            )
            box.clear()
            box.send_keys(query)
            
            logger.info(f"Recherche effectuée: '{query}'")
            return True
        except Exception as e:
            logger.error(f"Recherche stock indisponible: {e}")
            return False

    def validate_prescription(self, index=0):
        logger.info("Validation ordonnance")

        try:
            pres = self.driver.find_elements(
                *self.prescription_list
            )

            if index < len(pres):
                pres[index].find_element(
                    *self.validate_button
                ).click()

                WebDriverWait(self.driver, 5).until(
                    EC.alert_is_present()
                )
                self.driver.switch_to.alert.accept()

                logger.info("Ordonnance validée")
                return True

        except Exception as e:
            logger.error(f"Erreur validation: {e}")
            return False

    def add_new_medication(self, data):
        logger.info("Ajout médicament")

        try:
            self.driver.find_element(
                *self.medication_name
            ).send_keys(data["name"])

            self.driver.find_element(
                *self.medication_price
            ).send_keys(str(data["price"]))

            self.driver.find_element(
                *self.medication_quantity
            ).send_keys(str(data["quantity"]))

            if "category" in data:
                select = Select(
                    self.driver.find_element(
                        *self.medication_category
                    )
                )
                select.select_by_visible_text(
                    data["category"]
                )

            self.driver.find_element(
                *self.submit_medication
            ).click()

            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located(
                    (By.CLASS_NAME, "alert-success")
                )
            )

            logger.info("Médicament ajouté")
            return True

        except Exception as e:
            logger.error(f"Erreur ajout: {e}")
            return False
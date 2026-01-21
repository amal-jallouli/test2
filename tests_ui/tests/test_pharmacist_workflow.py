import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from tests_ui.pages.login_page import LoginPage
from tests_ui.pages.pharmacist_page import PharmacistPage
from utils.logger import get_logger

logger = get_logger()

class TestPharmacistWorkflow:

    @pytest.fixture
    def pharmacist_driver(self):
        options = Options()
        options.add_argument("--headless")

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)

        login = LoginPage(driver)
        login.load()
        login.login("pharmacist@test.com", "Pharmacist123!")

        time.sleep(2)
        assert "Login" not in driver.current_url

        logger.info("Pharmacien connecté")

        yield driver
        driver.quit()

    def test_pharmacist_dashboard(self, pharmacist_driver):
        page = PharmacistPage(pharmacist_driver)
        page.wait_for_page()

        logger.info("Dashboard pharmacien chargé")

    def test_view_pending_prescriptions(self, pharmacist_driver):
        page = PharmacistPage(pharmacist_driver)

        count = page.get_pending_prescriptions_count()
        logger.info(f"Ordonnances en attente: {count}")

    def test_validate_prescription(self, pharmacist_driver):
        page = PharmacistPage(pharmacist_driver)

        count = page.get_pending_prescriptions_count()

        if count > 0:
            assert page.validate_prescription(0)
            logger.info("Ordonnance validée")
        else:
            logger.warning("Aucune ordonnance")

    def test_add_medication(self, pharmacist_driver):
        page = PharmacistPage(pharmacist_driver)

        success = page.navigate_to_add_medication()
        assert success

        logger.info("Formulaire ajout médicament OK")

    def test_search_medication(self, pharmacist_driver):
        page = PharmacistPage(pharmacist_driver)

        assert page.search_medication("para")
        logger.info("Recherche médicament OK")

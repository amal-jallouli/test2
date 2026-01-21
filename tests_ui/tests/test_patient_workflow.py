import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from tests_ui.pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from utils.logger import get_logger

logger = get_logger()

class TestPatientFlow:

    @pytest.fixture
    def driver(self):
        options = Options()
        options.add_argument("--headless")

        driver = webdriver.Chrome(options=options)
        driver.implicitly_wait(10)

        yield driver
        driver.quit()

    def test_patient_login(self, driver):
        login = LoginPage(driver)
        login.load()
        login.login("patient@test.com", "Patient123!")

        time.sleep(2)
        assert "Login" not in driver.current_url

        logger.info("Patient connecté")

    def test_access_appointments(self, driver):
        login = LoginPage(driver)
        login.load()
        login.login("patient@test.com", "Patient123!")

        time.sleep(2)

        link = driver.find_elements(
            By.LINK_TEXT, "My Appointments"
        )

        assert link
        link[0].click()

        logger.info("Accès rendez-vous OK")

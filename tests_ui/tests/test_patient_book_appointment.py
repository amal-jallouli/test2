import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from tests_ui.pages.login_page import LoginPage
from tests_ui.pages.patient_booking_page import PatientBookingPage
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.e2e
@pytest.mark.patient
class TestPatientBookAppointment:

    def test_patient_book_appointment_success(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login("patient@test.com", "Patient123!")

        wait = WebDriverWait(driver, 12)
        wait.until(EC.url_contains("/dashboard") or EC.url_contains("/patient"))

        driver.find_element(By.LINK_TEXT, "Book Appointment").click()
        wait.until(EC.presence_of_element_located((By.ID, "doctor-select")))

        booking_page = PatientBookingPage(driver)

        booking_page.select_doctor("Dr. Jean Dupont")
        booking_page.set_date("2026-02-15")
        booking_page.set_time("15:30")
        booking_page.set_reason("Contrôle de routine annuel")

        booking_page.submit()

        success = wait.until(
            lambda d: booking_page.is_success_message_displayed()
        )
        assert success, "Message de succès non affiché après réservation"

        logger.info("Réservation rendez-vous patient → succès")

    def test_patient_book_appointment_missing_date(self, driver):
        login_page = LoginPage(driver)
        login_page.load()
        login_page.login("patient@test.com", "Patient123!")

        wait = WebDriverWait(driver, 10)
        driver.find_element(By.LINK_TEXT, "Book Appointment").click()
        wait.until(EC.presence_of_element_located((By.ID, "doctor-select")))

        booking_page = PatientBookingPage(driver)

        booking_page.select_doctor("Dr. Jean Dupont")
        booking_page.set_time("14:00")
        booking_page.set_reason("Test négatif")

        booking_page.submit()

        error = booking_page.get_error_message()
        assert error is not None
        assert any(word in error.lower() for word in ["date", "obligatoire", "required", "missing"])

        logger.info("Test négatif : date manquante → erreur détectée")
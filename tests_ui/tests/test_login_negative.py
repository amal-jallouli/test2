import pytest
from tests_ui.pages.login_page import LoginPage
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.login
@pytest.mark.negative
class TestLoginNegative:

    @pytest.mark.parametrize("email, pwd, expected_substring", [
        ("wrong@user.com",       "Patient123!",   "invalide"),
        ("patient@test.com",     "badpass123",    "incorrect"),
        ("patient@test.com",     "",              "obligatoire"),
        ("",                     "Patient123!",   "obligatoire"),
        ("invalid-email-format", "Patient123!",   "valide"),
    ])
    def test_login_invalid_cases(self, driver, email, pwd, expected_substring):
        login = LoginPage(driver)
        login.load()

        login.enter_email(email)
        login.enter_password(pwd)
        login.click_login()

        error_msg = login.get_error_message()   # suppose que cette méthode existe dans LoginPage
        assert error_msg is not None, "Aucun message d'erreur affiché"
        assert expected_substring.lower() in error_msg.lower() or "échec" in error_msg.lower()

        logger.info(f"Login négatif OK → {email} / {pwd} → {expected_substring}")
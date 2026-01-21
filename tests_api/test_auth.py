import pytest
import requests
from datetime import datetime
from config import Config
from utils.logger import get_logger
from utils.excel_reader import read_excel

logger = get_logger()


class TestAuthentication:
    BASE_URL = Config.BACKEND_URL

    def setup_method(self):
        self.session = requests.Session()
        self.session.verify = False
        logger.info("Nouvelle session AUTH")

    def test_register_patient(self):
        logger.info("TEST: Register patient")

        timestamp = datetime.now().strftime("%H%M%S")
        data = {
            "email": f"patient_{timestamp}@test.com",
            "password": "Patient123!",
            "firstName": "John",
            "lastName": "Doe",
            "role": "Patient"
        }

        response = self.session.post(
            f"{self.BASE_URL}/api/auth/register",
            json=data
        )

        logger.info(f"Status: {response.status_code}")
        assert response.status_code in [200, 201]

    # 🔥 DATA DRIVEN
    data_excel = read_excel("testData/auth_data.xlsx")

    @pytest.mark.parametrize("row", data_excel)
    def test_login_from_excel(self, row):

        logger.info(f"TEST LOGIN: {row}")

        response = self.session.post(
            f"{self.BASE_URL}/api/auth/login",
            json={
                "email": row["email"],
                "password": row["password"]
            }
        )

        logger.info(f"Status: {response.status_code}")

        if row["expected"] == "success":
            assert response.status_code == 200
            assert "token" in response.json()
        else:
            assert response.status_code == 401

import pytest
import requests
from datetime import datetime
from config import Config
from utils.logger import get_logger

logger = get_logger()

class TestMedications:
    BASE_URL = Config.BACKEND_URL

    @pytest.fixture(autouse=True)
    def setup(self):
        logger.info("Initialisation session PHARMACIST")

        self.session = requests.Session()
        self.session.verify = False

        response = self.session.post(
            f"{self.BASE_URL}/api/auth/login",
            json={
                "email": "pharmacist@test.com",
                "password": "Pharmacist123!"
            }
        )

        logger.info(f"Login pharmacist status: {response.status_code}")

        if response.status_code == 200:
            token = response.json()["token"]
            self.session.headersupdate = self.session.headers.update(
                {"Authorization": f"Bearer {token}"}
            )
            logger.info("Token pharmacist ajouté")
        else:
            logger.error("Échec login pharmacist")
            pytest.skip("Impossible de se connecter")

    def test_create_medication(self):
        logger.info("TEST: Création médicament")

        timestamp = datetime.now().strftime("%H%M%S")

        data = {
            "name": f"Médicament Test {timestamp}",
            "price": 5.99,
            "quantity": 100
        }

        response = self.session.post(
            f"{self.BASE_URL}/api/medications",
            json=data
        )

        logger.info(f"Status: {response.status_code}")

        assert response.status_code in [200, 201]

    def test_get_medications(self):
        logger.info("TEST: Liste médicaments")

        response = self.session.get(
            f"{self.BASE_URL}/api/medications")
        
        logger.info(f"Status: {response.status_code}")

        assert response.status_code == 200

import pytest
import requests
from config import Config
from utils.logger import get_logger

logger = get_logger()

class TestPrescriptions:
    BASE_URL = Config.BACKEND_URL

    @pytest.fixture(autouse=True)
    def setup(self):
        logger.info("Initialisation session DOCTOR")

        self.session = requests.Session()
        self.session.verify = False

        response = self.session.post(
            f"{self.BASE_URL}/api/auth/login",
            json={
                "email": "doctor@test.com",
                "password": "Doctor123!"
            }
        )

        logger.info(f"Login doctor status: {response.status_code}")

        if response.status_code == 200:
            token = response.json()["token"]
            self.session.headers.update(
                {"Authorization": f"Bearer {token}"}
            )
            logger.info("Token doctor ajouté")
        else:
            logger.error("Échec login doctor")
            pytest.skip("Impossible de se connecter")

    def test_create_prescription(self):
        logger.info("TEST: Création prescription")

        data = {
            "patientId": "patient-123",
            "doctorId": "doctor-456",
            "medications": [
                {
                    "medicationId": 1,
                    "name": "Paracetamol",
                    "quantity": 2,
                    "dosage": "500mg"
                }
            ]
        }

        response = self.session.post(
            f"{self.BASE_URL}/api/prescriptions",
            json=data
        )

        logger.info(f"Status: {response.status_code}")

        assert response.status_code in [200, 201]

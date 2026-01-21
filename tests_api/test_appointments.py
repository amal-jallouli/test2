import pytest
import requests
from datetime import datetime, timedelta
from config import Config
from utils.logger import get_logger

logger = get_logger()
BASE_URL = Config.BACKEND_URL


class TestAppointments:

    @pytest.fixture(autouse=True)
    def setup(self):
        logger.info("Initialisation session APPOINTMENTS")

        self.session = requests.Session()
        self.session.verify = False

        try:
            response = self.session.post(
                f"{BASE_URL}/api/auth/login",
                json={"email": "admin@sahtycare.com", "password": "Admin123!"},
                timeout=10
            )

            logger.info(f"Login status: {response.status_code}")

            if response.status_code != 200:
                pytest.skip("Échec authentification")

            token = response.json().get("token")

            if not token:
                pytest.skip("Token manquant")

            self.session.headers.update(
                {"Authorization": f"Bearer {token}"}
            )

            logger.info("Token ajouté avec succès")

        except Exception as e:
            logger.error(f"Erreur setup: {str(e)}")
            pytest.skip("Erreur connexion API")

    def test_create_appointment(self):
        logger.info("TEST: Création rendez-vous")

        appointment_date = (
            datetime.now() + timedelta(days=1)
        ).isoformat()

        data = {
            "patientId": "patient-123",
            "doctorId": "doctor-456",
            "appointmentDate": appointment_date,
            "reason": "Consultation générale"
        }

        response = self.session.post(
            f"{BASE_URL}/api/appointments",
            json=data,
            timeout=10
        )

        logger.info(f"Status: {response.status_code}")

        assert response.status_code in [200, 201]

        appointment = response.json()
        logger.info(f"Réponse: {appointment}")

        for field in ["id", "patientId", "doctorId", "appointmentDate"]:
            assert field in appointment

    def test_get_appointments(self):
        logger.info("TEST: Liste rendez-vous")

        response = self.session.get(
            f"{BASE_URL}/api/appointments",
            timeout=10
        )

        logger.info(f"Status: {response.status_code}")

        assert response.status_code == 200

        appointments = response.json()
        assert isinstance(appointments, list)

        if appointments:
            sample = appointments[0]
            logger.info(f"Sample: {sample}")

            for field in ["id", "patientId", "doctorId", "appointmentDate"]:
                assert field in sample

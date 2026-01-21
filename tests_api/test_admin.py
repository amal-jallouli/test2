import pytest
import requests
from config import Config
from utils.logger import get_logger

logger = get_logger()

class TestAdminAPI:
    BASE_URL = Config.BACKEND_URL

    @pytest.fixture(autouse=True)
    def setup(self):
        logger.info("Initialisation session admin")

        self.session = requests.Session()
        self.session.verify = False

        response = self.session.post(
            f"{self.BASE_URL}/api/auth/login",
            json={
                "email": "admin@sahtycare.com",
                "password": "Admin123!"
            }
        )

        logger.info(f"Login admin status: {response.status_code}")

        if response.status_code == 200:
            token = response.json()["token"]
            self.session.headers.update(
                {"Authorization": f"Bearer {token}"}
            )
            logger.info("Token admin ajouté au header")
        else:
            logger.error("Échec login admin")
            pytest.fail("Impossible de se connecter en admin")

    def test_get_users(self):
        logger.info("TEST: Récupération liste users")

        response = self.session.get(
            f"{self.BASE_URL}/api/admin/users"
        )

        logger.info(f"Status code: {response.status_code}")

        assert response.status_code == 200

        users = response.json()
        logger.info(f"Nombre users: {len(users)}")

        assert isinstance(users, list)

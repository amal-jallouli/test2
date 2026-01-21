"""Configuration globale pour les tests SahtyCare.

Les valeurs peuvent etre surchargees via un fichier .env (optionnel)
ou via des variables d'environnement.
"""

import os
from datetime import datetime
from dataclasses import dataclass, field
from typing import Dict, Any

try:
    # Optionnel : permet de configurer FRONTEND_URL / BACKEND_URL, etc.
    from dotenv import load_dotenv

    load_dotenv()  # charge .env si present a la racine du projet
except Exception:
    # python-dotenv n'est pas critique pour l'execution
    pass


@dataclass
class TestConfig:

    # Environnement
    ENVIRONMENT: str = "TEST"

    # URLs (surchargeables via env)
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "https://localhost:7010")
    BACKEND_URL: str = os.getenv("BACKEND_URL", "https://localhost:7020")
    SWAGGER_URL: str = os.getenv("SWAGGER_URL", "")

    # Timeouts
    API_TIMEOUT: int = 10
    UI_TIMEOUT: int = 10
    WAIT_TIMEOUT: int = 30

    # Chemins
    PROJECT_ROOT: str = os.path.dirname(os.path.abspath(__file__))
    SCREENSHOT_DIR: str = os.path.join(PROJECT_ROOT, "screenshots")
    REPORT_DIR: str = os.path.join(PROJECT_ROOT, "reports")
    LOG_DIR: str = os.path.join(PROJECT_ROOT, "logs")
    # Dossier present dans le ZIP : testData
    TEST_DATA_DIR: str = os.path.join(PROJECT_ROOT, "testData")
    # Compatibilite (ancien nom, peut etre absent)
    LEGACY_TEST_DATA_DIR: str = os.path.join(PROJECT_ROOT, "test_data")

    # Utilisateurs
    TEST_USERS: Dict[str, Dict[str, str]] = field(default_factory=lambda: {
        "admin": {
            "email": "admin@sahtycare.com",
            "password": "Admin123$",
            "role": "Admin",
            "name": "Administrateur Système"
        },
        "doctor": {
            "email": "doctor@test.com",
            "password": "Doctor123!",
            "role": "Doctor",
            "name": "Dr. Jean Dupont",
            "specialty": "Cardiologie"
        },
        "pharmacist": {
            "email": "pharmacist@test.com",
            "password": "Pharmacist123!",
            "role": "Pharmacist",
            "name": "Pharmacien Martin"
        },
        "patient": {
            "email": "patient@test.com",
            "password": "Patient123!",
            "role": "Patient",
            "name": "Patient Test",
            "phone": "+33612345678"
        }
    })

    # Performance
    PERFORMANCE_THRESHOLDS: Dict[str, float] = field(default_factory=lambda: {
        "api_response_time": 2.0,
        "page_load_time": 5.0,
        "db_query_time": 1.0,
        "concurrent_users": 50
    })

    # Sécurité
    SECURITY: Dict[str, Any] = field(default_factory=lambda: {
        "jwt_expiry": 3600,
        "password_min_length": 8,
        "password_require_special": True,
        "max_login_attempts": 5
    })

    # Rapports
    REPORT_CONFIG: Dict[str, Any] = field(default_factory=lambda: {
        "include_screenshots": True,
        "log_level": "INFO",
        "retain_reports_days": 30
    })

    # Base de données
    DATABASE: Dict[str, str] = field(default_factory=lambda: {
        "host": "localhost",
        "port": "3306",
        "name": "sahtycare_test",
        "user": "test_user",
        "password": "test_password"
    })

    # ---------- Méthodes ----------

    def __post_init__(self):
        # Par defaut, calcule l'URL swagger a partir du backend si non definie.
        if not self.SWAGGER_URL:
            self.SWAGGER_URL = f"{self.BACKEND_URL}/swagger/v1/swagger.json"

    def setup_directories(self):
        # Cree les dossiers utilises par les tests
        for directory in [
            self.SCREENSHOT_DIR,
            self.REPORT_DIR,
            self.LOG_DIR,
            self.TEST_DATA_DIR,
            self.LEGACY_TEST_DATA_DIR,
        ]:
            os.makedirs(directory, exist_ok=True)

    # Alias utilise par plusieurs scripts du projet
    def setup_dirs(self):
        self.setup_directories()

    def get_timestamp(self):
        return datetime.now().strftime("%Y%m%d_%H%M%S")

    def get_user_credentials(self, role: str):
        return self.TEST_USERS.get(role)

    def get_auth_header(self, token: str):
        return {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        }


# Instance globale
config = TestConfig()
Config = config  # alias compatibilité

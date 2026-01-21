# tests_api/test_security.py

import pytest
import requests
from datetime import datetime, timedelta
from config import Config
from utils.logger import get_logger

logger = get_logger()

BASE_URL = Config.BACKEND_URL


class TestSecurityBasics:

    def test_sql_injection_login_attempt(self):
        payloads = [
            {"email": "admin@sahtycare.com' OR '1'='1", "password": "anything"},
            {"email": "admin@sahtycare.com", "password": "' OR '1'='1 --"},
            {"email": "admin@sahtycare.com'; DROP TABLE users; --", "password": "test"},
            {"email": "admin@sahtycare.com' --", "password": "test"},
            {"email": "admin@sahtycare.com", "password": "admin' OR '1'='1"},
        ]

        for i, payload in enumerate(payloads, 1):
            resp = requests.post(
                f"{BASE_URL}/api/auth/login",
                json=payload,
                verify=False,
                timeout=6
            )

            logger.info(f"SQLi test {i:02d} | payload = {payload} | status = {resp.status_code}")

            # Les 3 cas acceptables :
            # 401 Unauthorized (le plus courant avec bonne protection)
            # 400 Bad Request (si validation stricte)
            # 403 Forbidden (parfois)
            assert resp.status_code in (400, 401, 403), \
                f"SQL injection possible ? Status {resp.status_code} avec payload {payload}"

            if resp.status_code == 200:
                pytest.fail(f"CRITICAL - SQL injection réussie ! Payload: {payload}")


    def test_jwt_invalid_token(self):
        s = requests.Session()
        s.verify = False

        # Token invalide (format JWT cassé)
        s.headers["Authorization"] = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.invalid.signature"

        protected_endpoints = [
            f"{BASE_URL}/api/appointments",
            f"{BASE_URL}/api/admin/users",
            f"{BASE_URL}/api/prescriptions",
            f"{BASE_URL}/api/medications",
        ]

        for url in protected_endpoints:
            resp = s.get(url, timeout=5)
            assert resp.status_code in (401, 403), \
                f"Endpoint {url} devrait rejeter token invalide → {resp.status_code}"


    def test_jwt_expired_token(self):
        # On simule un token expiré (en pratique : générer un vrai token puis attendre)
        # Ici on utilise juste un header invalide pour simuler l'idée
        s = requests.Session()
        s.verify = False

        # Token avec exp déjà passé (valeur bidon mais format correct)
        fake_expired_token = (
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
            "eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiZXhwIjoxNTE2MjM5MDIyfQ."
            "SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"
        )

        s.headers["Authorization"] = f"Bearer {fake_expired_token}"

        resp = s.get(f"{BASE_URL}/api/appointments", timeout=5)
        assert resp.status_code in (401, 403), \
            f"Token expiré devrait être rejeté → status {resp.status_code}"


    @pytest.mark.xfail(reason="Dépend si rate limiting est implémenté")
    def test_brute_force_login_attempt(self):
        email = "patient@test.com"
        attempts = 12  # plus que le seuil habituel (souvent 5–10)

        for i in range(attempts):
            payload = {"email": email, "password": f"wrongpass-{i}"}
            resp = requests.post(
                f"{BASE_URL}/api/auth/login",
                json=payload,
                verify=False,
                timeout=4
            )
            if i < 5:
                assert resp.status_code == 401
            else:
                # Après X tentatives → on attend 429 Too Many Requests ou blocage temporaire
                if resp.status_code not in (401, 429):
                    logger.warning(f"Rate limit non détecté après {i} tentatives")
                break

        # Au moins on vérifie que ça ne passe jamais
        assert resp.status_code != 200, "Login réussi après multiples échecs → problème sécurité"
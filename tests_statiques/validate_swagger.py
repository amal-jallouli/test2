import os
import requests
import json
from datetime import datetime
from config import Config
from utils.logger import get_logger

logger = get_logger()

class SwaggerValidator:
    def __init__(self):
        self.base_url = Config.BACKEND_URL
        self.results = []

        self.endpoints = [
            {"method": "POST", "path": "/api/auth/register"},
            {"method": "POST", "path": "/api/auth/login"},
            {"method": "GET", "path": "/api/appointments"},
            {"method": "POST", "path": "/api/appointments"},
            {"method": "PUT", "path": "/api/appointments/1"},
            {"method": "DELETE", "path": "/api/appointments/1"},
            {"method": "GET", "path": "/api/prescriptions"},
            {"method": "POST", "path": "/api/prescriptions"},
            {"method": "PUT", "path": "/api/prescriptions/1"},
            {"method": "PUT", "path": "/api/prescriptions/accept/1"},
            {"method": "DELETE", "path": "/api/prescriptions/1"},
            {"method": "GET", "path": "/api/medications"},
            {"method": "POST", "path": "/api/medications"},
            {"method": "PUT", "path": "/api/medications/1"},
            {"method": "DELETE", "path": "/api/medications/1"},
            {"method": "GET", "path": "/api/notifications"},
            {"method": "PUT", "path": "/api/notifications/1/read"},
            {"method": "GET", "path": "/api/admin/users"},
            {"method": "POST", "path": "/api/admin/users"},
            {"method": "PUT", "path": "/api/admin/users/1"},
            {"method": "DELETE", "path": "/api/admin/users/1"},
        ]

    def get_token(self):
        try:
            response = requests.post(
                f"{self.base_url}/api/auth/login",
                json={
                    "email": "admin@sahtycare.com",
                    "password": "Admin123!"
                },
                verify=False,
                timeout=5
            )

            logger.info(f"Auth token status: {response.status_code}")

            if response.status_code == 200:
                return response.json().get("token")

        except Exception as e:
            logger.error(f"Erreur récupération token: {str(e)}")

        return None

    def test_endpoint(self, method, path):
        url = f"{self.base_url}{path}"
        headers = {}

        if "/auth/" not in path:
            token = self.get_token()
            if token:
                headers["Authorization"] = f"Bearer {token}"

        try:
            start_time = datetime.now()

            if method == "GET":
                response = requests.get(url, headers=headers, verify=False, timeout=10)
            elif method == "POST":
                response = requests.post(
                    url,
                    json=self.get_test_data(method, path),
                    headers=headers,
                    verify=False,
                    timeout=10
                )
            elif method == "PUT":
                response = requests.put(
                    url,
                    json=self.get_test_data(method, path),
                    headers=headers,
                    verify=False,
                    timeout=10
                )
            elif method == "DELETE":
                response = requests.delete(
                    url,
                    headers=headers,
                    verify=False,
                    timeout=10
                )

            response_time = (
                datetime.now() - start_time
            ).total_seconds()

            logger.info(
                f"{method} {path} | "
                f"Status: {response.status_code} | "
                f"Time: {response_time:.2f}s"
            )

            return {
                "endpoint": f"{method} {path}",
                "status_code": response.status_code,
                "response_time": f"{response_time:.2f}s",
                "success": response.status_code in [200, 201, 204],
                "timestamp": datetime.now().isoformat()
            }

        except Exception as e:
            logger.error(f"Erreur {method} {path}: {str(e)}")

            return {
                "endpoint": f"{method} {path}",
                "status_code": "ERROR",
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }

    def get_test_data(self, method, path):
        timestamp = datetime.now().strftime("%H%M%S")

        if "/auth/register" in path:
            return {
                "email": f"test_{timestamp}@test.com",
                "password": "Test123!",
                "firstName": "Test",
                "lastName": "User",
                "role": "Patient"
            }

        if "/auth/login" in path:
            return {
                "email": "admin@sahtycare.com",
                "password": "Admin123!"
            }

        if "/appointments" in path and method == "POST":
            return {
                "patientId": "patient-123",
                "doctorId": "doctor-456",
                "appointmentDate": "2024-01-20T10:00:00"
            }

        if "/prescriptions" in path and method == "POST":
            return {
                "patientId": "patient-123",
                "doctorId": "doctor-456",
                "medications": [
                    {"medicationId": 1, "quantity": 2}
                ]
            }

        if "/medications" in path and method == "POST":
            return {
                "name": f"Médicament Test {timestamp}",
                "price": 9.99,
                "quantity": 50
            }

        if "/admin/users" in path and method == "POST":
            return {
                "email": f"admin_test_{timestamp}@test.com",
                "password": "Admin123!",
                "role": "Admin"
            }

        return {}

    def run_validation(self):
        logger.info(
            f"Lancement validation {len(self.endpoints)} endpoints"
        )

        for ep in self.endpoints:
            logger.info(f"TEST: {ep['method']} {ep['path']}")

            result = self.test_endpoint(
                ep["method"], ep["path"]
            )
            self.results.append(result)

        self.save_results()
        return self.results

    def save_results(self):
        os.makedirs(Config.REPORT_DIR, exist_ok=True)
        out_path = os.path.join(Config.REPORT_DIR, "swagger_results.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(self.results, f, indent=2)

        logger.info(
            f"Résultats sauvegardés: {out_path}"
        )


if __name__ == "__main__":
    Config.setup_dirs()
    validator = SwaggerValidator()
    validator.run_validation()

import os
import requests
from config import Config
from utils.logger import get_logger

logger = get_logger()

class SecurityTester:
    def __init__(self):
        self.base_url = Config.BACKEND_URL

    def test_sql_injection(self):
        logger.info("DÉBUT tests SQL injection")

        injections = [
            {"email": "admin@sahtycare.com' OR '1'='1", "password": "anything"},
            {"email": "admin@sahtycare.com", "password": "' OR '1'='1"},
            {"email": "admin@sahtycare.com'; --", "password": "test"}
        ]

        results = []

        for i, injection in enumerate(injections, 1):
            try:
                response = requests.post(
                    f"{self.base_url}/api/auth/login",
                    json=injection,
                    verify=False,
                    timeout=5
                )

                logger.info(
                    f"Test {i} | Payload: {injection} | "
                    f"Status: {response.status_code}"
                )

                if response.status_code == 401:
                    results.append(f"Test {i}: Rejeté proprement")
                elif response.status_code == 500:
                    results.append(f"Test {i}: API crash")
                elif response.status_code == 200:
                    results.append(f"Test {i}: Injection réussie!")
                else:
                    results.append(f"Test {i}: Code {response.status_code}")

            except Exception as e:
                logger.error(f"Erreur test {i}: {str(e)}")
                results.append(f"Test {i}: Erreur: {str(e)}")

        return results

    def run_tests(self):
        logger.info("DÉBUT tests de sécurité")

        sql_results = self.test_sql_injection()

        os.makedirs(Config.REPORT_DIR, exist_ok=True)
        out_path = os.path.join(Config.REPORT_DIR, "security_results.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write("Rapport de sécurité\n")
            f.write("="*60 + "\n")
            for result in sql_results:
                f.write(result + "\n")

        logger.info(f"Rapport généré: {out_path}")


if __name__ == "__main__":
    Config.setup_dirs()
    tester = SecurityTester()
    tester.run_tests()

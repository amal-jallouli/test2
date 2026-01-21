import pytest
import time
import statistics
import requests
from config import Config
from utils.logger import get_logger

logger = get_logger()

@pytest.mark.performance
class TestApiPerformance:

    def test_login_response_time(self):
        url = f"{Config.BACKEND_URL}/api/auth/login"
        times = []

        for _ in range(12):
            start = time.perf_counter()
            r = requests.post(
                url,
                json={"email": "patient@test.com", "password": "Patient123!"},
                verify=False,
                timeout=7
            )
            elapsed_ms = (time.perf_counter() - start) * 1000
            times.append(elapsed_ms)
            assert r.status_code == 200

        avg = statistics.mean(times)
        p90 = statistics.quantiles(times, n=10)[8]   # ~p90
        p95 = statistics.quantiles(times, n=20)[18]  # ~p95

        logger.info(f"Login perf → avg: {avg:5.1f} ms | p90: {p90:5.1f} ms | p95: {p95:5.1f} ms")

        assert avg < 1200, f"Temps moyen login trop élevé : {avg:.0f} ms"
        assert p95 < 2200, f"p95 login trop élevé : {p95:.0f} ms"

    def test_get_appointments_response_time(self):
        s = requests.Session()
        s.verify = False
        token_resp = s.post(
            f"{Config.BACKEND_URL}/api/auth/login",
            json={"email": "patient@test.com", "password": "Patient123!"},
            timeout=6
        )
        assert token_resp.status_code == 200
        s.headers["Authorization"] = f"Bearer {token_resp.json()['token']}"

        times = []
        url = f"{Config.BACKEND_URL}/api/appointments"

        for _ in range(10):
            start = time.perf_counter()
            r = s.get(url, timeout=7)
            elapsed_ms = (time.perf_counter() - start) * 1000
            times.append(elapsed_ms)
            assert r.status_code == 200

        avg = statistics.mean(times)
        logger.info(f"GET appointments → avg: {avg:5.1f} ms")

        assert avg < 1500, f"Temps moyen appointments trop élevé : {avg:.0f} ms"
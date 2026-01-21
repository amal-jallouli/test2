import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.screenshot_helper import ScreenshotHelper

# =========================
# CONFIG TEST UI
# =========================
class TestConfig:
    """Configuration pour les tests UI"""
    FRONT_URL = "https://localhost:7010/"
    BACK_URL = "https://localhost:7020/"
    BASE_URL = FRONT_URL  # URL par défaut pour Selenium
    SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "screenshots")
    UI_TIMEOUT = 10

# Alias pour compatibilité tests existants
Config = TestConfig()

# =========================
# OPTIONS PYTEST
# =========================
def pytest_addoption(parser):
    parser.addoption(
        "--headed",
        action="store_true",
        default=False,
        help="Lancer le navigateur en mode visible (non-headless)",
    )
    parser.addoption(
        "--slow",
        action="store_true",
        default=False,
        help="Ralentir l'exécution des tests (debug visuel)",
    )

# =========================
# HOOK REPORT DES TESTS
# =========================
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
    return rep

# =========================
# FIXTURE WEBDRIVER
# =========================
def find_chrome_binary():
    possible_paths = [
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
        os.path.expanduser("~/AppData/Local/Google/Chrome/Application/chrome.exe"),
    ]
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ Chrome trouvé: {path}")
            return path
    print("⚠️ Chrome non trouvé automatiquement (PATH utilisé)")
    return None

@pytest.fixture(scope="function")
def driver(request):
    print("\n🚀 INITIALISATION DU WEBDRIVER SELENIUM")
    os.makedirs(Config.SCREENSHOT_DIR, exist_ok=True)

    chrome_options = Options()
    headed_mode = request.config.getoption("--headed")
    if not headed_mode:
        chrome_options.add_argument("--headless")
        print("📱 Mode: Headless")
    else:
        print("👁️ Mode: Headed")

    chrome_binary = find_chrome_binary()
    if chrome_binary:
        chrome_options.binary_location = chrome_binary

    chrome_options.add_argument("--window-size=1920,1080")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--remote-allow-origins=*")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
    chrome_options.add_experimental_option("useAutomationExtension", False)

    driver_path = os.path.join(os.path.dirname(__file__), "..", "drivers", "chromedriver.exe")
    if not os.path.exists(driver_path):
        raise RuntimeError(f"❌ ChromeDriver introuvable: {driver_path}")

    service = Service(driver_path)
    driver_instance = webdriver.Chrome(service=service, options=chrome_options)
    driver_instance.implicitly_wait(Config.UI_TIMEOUT)
    driver_instance.set_page_load_timeout(30)
    driver_instance.set_script_timeout(30)

    print(f"🆔 Session ID: {driver_instance.session_id}")

    yield driver_instance

    # Cleanup + screenshot si test échoue
    try:
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            print("📸 Test échoué → screenshot")
            ScreenshotHelper.take_screenshot_on_failure(driver_instance, request.node.name)
    except Exception as e:
        print(f"⚠️ Screenshot erreur: {e}")

    driver_instance.quit()
    print("✅ WebDriver fermé")

# =========================
# MODE LENT (DEBUG)
# =========================
@pytest.fixture(autouse=True)
def slow_down_tests(request):
    if request.config.getoption("--slow"):
        import time
        time.sleep(1)

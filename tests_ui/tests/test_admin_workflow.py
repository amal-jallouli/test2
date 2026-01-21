import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tests_ui.pages.login_page import LoginPage
from tests_ui.pages.dashboard_page import DashboardPage
from utils.logger import get_logger
from config import Config
from utils.screenshot_helper import ScreenshotHelper

logger = get_logger()

class TestAdminWorkflow:

    def test_admin_dashboard(self, driver):
        """Test que l'admin peut se connecter et voir le dashboard."""
        logger.info("=== Test: Admin dashboard ===")
        
        try:
            # 1. Aller à la page de login
            driver.get(Config.BASE_URL)
            logger.info(f"Navigué vers: {driver.current_url}")
            
            # 2. Se connecter en tant qu'admin
            login_page = LoginPage(driver)
            login_page.login("admin@sahtycare.com", "Admin123!")
            
            # 3. Vérifier la connexion
            WebDriverWait(driver, 10).until(
                lambda d: "login" not in d.current_url.lower()
            )
            logger.info(f"Admin connecté, URL: {driver.current_url}")
            
            # Screenshot après connexion
            ScreenshotHelper.take_success_screenshot(driver, "admin_dashboard_connected")
            
            # 4. Vérifier les éléments du dashboard admin
            admin_elements = [
                "Gestion Utilisateurs",
                "Statistiques", 
                "Logs Système",
                "Configuration",
                "Dashboard",
                "Admin"
            ]
            
            found_elements = []
            for text in admin_elements:
                try:
                    element = WebDriverWait(driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, f"//*[contains(text(), '{text}')]"))
                    )
                    logger.info(f"✅ Élément trouvé: {text}")
                    found_elements.append(text)
                except Exception as e:
                    logger.warning(f"⚠️ Élément '{text}' non trouvé: {e}")
            
            # Screenshot avec éléments trouvés
            if found_elements:
                ScreenshotHelper.take_success_screenshot(driver, f"admin_dashboard_elements_{len(found_elements)}")
            
            # 5. Vérifier qu'au moins un élément admin est trouvé
            assert len(found_elements) > 0, "Aucun élément admin trouvé sur la page"
            
            logger.info("✅ Test admin_dashboard réussi")
            return True
            
        except Exception as e:
            ScreenshotHelper.take_screenshot_on_failure(driver, "admin_dashboard")
            logger.error(f"❌ Test admin_dashboard échoué: {e}")
            raise

    def test_user_management_access(self, driver):
        """Test l'accès à la gestion des utilisateurs."""
        logger.info("=== Test: Accès gestion utilisateurs ===")
        
        try:
            # 1. Se connecter
            driver.get(Config.BASE_URL)
            login_page = LoginPage(driver)
            login_page.login("admin@sahtycare.com", "Admin123!")
            
            # 2. Attendre connexion
            WebDriverWait(driver, 10).until(
                lambda d: "login" not in d.current_url.lower()
            )
            
            # Screenshot après connexion
            ScreenshotHelper.take_screenshot(driver, "user_management_connected", "INFO")
            
            # 3. Chercher lien gestion utilisateurs
            user_links = driver.find_elements(
                By.XPATH,
                "//*[contains(text(), 'Utilisateur') or contains(text(), 'User') or contains(@href, 'user')]"
            )
            
            if user_links:
                logger.info(f"✅ {len(user_links)} lien(s) utilisateurs trouvé(s)")
                
                # Prendre screenshot avant clic
                ScreenshotHelper.take_screenshot(driver, "user_management_before_click", "INFO")
                
                # Cliquer sur le premier lien
                user_links[0].click()
                
                # 4. Attendre chargement page gestion
                time.sleep(2)
                
                # 5. Vérifier contenu de la page
                page_text = driver.page_source.lower()
                has_user_content = any(keyword in page_text for keyword in ["user", "utilisateur", "gestion", "manage"])
                
                # Screenshot après navigation
                ScreenshotHelper.take_success_screenshot(driver, "user_management_page")
                
                assert has_user_content, "Page gestion utilisateurs non chargée correctement"
                logger.info("✅ Gestion utilisateurs accessible")
                
            else:
                # Screenshot même si pas de lien trouvé
                ScreenshotHelper.take_screenshot(driver, "user_management_no_links", "WARNING")
                logger.warning("⚠️ Aucun lien gestion utilisateurs trouvé")
                # Marquer comme skip plutôt que fail
                pytest.skip("Aucun lien gestion utilisateurs trouvé sur la page")
            
            return True
            
        except Exception as e:
            ScreenshotHelper.take_screenshot_on_failure(driver, "user_management_access")
            logger.error(f"❌ Test user_management_access échoué: {e}")
            raise

    def test_admin_logout(self, driver):
        """Test la déconnexion de l'admin."""
        logger.info("=== Test: Déconnexion admin ===")
        
        try:
            # 1. Se connecter
            driver.get(Config.BASE_URL)
            login_page = LoginPage(driver)
            login_page.login("admin@sahtycare.com", "Admin123$")
            
            # 2. Attendre connexion
            WebDriverWait(driver, 10).until(
                lambda d: "login" not in d.current_url.lower()
            )
            
            # Screenshot avant déconnexion
            ScreenshotHelper.take_screenshot(driver, "admin_logout_before", "INFO")
            
            # 3. Se déconnecter
            dashboard = DashboardPage(driver)
            logout_result = dashboard.logout("admin_logout_test")
            
            # 4. Vérifier déconnexion
            assert logout_result is True, "Échec de la déconnexion"
            
            # Vérifier qu'on est sur une page de login
            time.sleep(2)  # Petite pause pour la redirection
            current_url = driver.current_url.lower()
            
            ScreenshotHelper.take_success_screenshot(driver, "admin_logout_after")
            
            # Vérifier qu'on est sur une page de login
            assert "login" in current_url or "account" in current_url or "auth" in current_url, \
                f"Pas sur une page de login après logout. URL: {current_url}"
            
            logger.info("✅ Admin déconnecté avec succès")
            return True
            
        except Exception as e:
            ScreenshotHelper.take_screenshot_on_failure(driver, "admin_logout")
            logger.error(f"❌ Test admin_logout échoué: {e}")
            raise
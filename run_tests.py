import sys
import os
import argparse
from datetime import datetime
from config import Config

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def run_static_tests():
    print("\n" + "="*60)
    print("EXÉCUTION DES TESTS STATIQUES")
    print("="*60)
    
    try:
        from tests_statiques.validate_swagger import SwaggerValidator
        validator = SwaggerValidator()
        swagger_results = validator.run_validation()
        return swagger_results
    except Exception as e:
        print(f"Erreur: {e}")
        return []

def run_api_tests():
    print("\n" + "="*60)
    print("EXÉCUTION DES TESTS API")
    print("="*60)
    
    import subprocess
    results = []
    test_files = [
        "tests_api/test_auth.py",
        "tests_api/test_appointments.py",
        "tests_api/test_prescriptions.py",
        "tests_api/test_medications.py",
        "tests_api/test_admin.py"
    ]
    
    for test_file in test_files:
        print(f"\nTest: {test_file}")
        try:
            result = subprocess.run(
                ["pytest", test_file, "-v"],
                capture_output=True,
                text=True,
                timeout=300
            )
            
            results.append({
                "file": test_file,
                "status": "PASS" if result.returncode == 0 else "FAIL",
                "output": result.stdout[-500:]
            })
            
            print(f"  Status: {'PASS' if result.returncode == 0 else 'FAIL'}")
        except Exception as e:
            print(f"  Erreur: {e}")
            results.append({"file": test_file, "status": "ERROR", "error": str(e)})
    
    return results

def run_ui_tests():
    print("\n" + "="*60)
    print("EXÉCUTION DES TESTS UI")
    print("="*60)
    
    results = []
    try:
        import subprocess
        result = subprocess.run(
            ["pytest", "tests_ui/tests/", "-v"],
            capture_output=True,
            text=True,
            timeout=600
        )
        
        results.append({
            "status": "PASS" if result.returncode == 0 else "FAIL",
            "output": result.stdout[-500:]
        })
        
        print(f"Status: {'PASS' if result.returncode == 0 else 'FAIL'}")
    except Exception as e:
        print(f"Erreur: {e}")
        results.append({"status": "ERROR", "error": str(e)})
    
    return results

def main():
    parser = argparse.ArgumentParser(description="Exécuteur des tests SahtyCare")
    parser.add_argument("--static", action="store_true", help="Tests statiques")
    parser.add_argument("--api", action="store_true", help="Tests API")
    parser.add_argument("--ui", action="store_true", help="Tests UI")
    parser.add_argument("--all", action="store_true", help="Tous les tests")
    
    args = parser.parse_args()
    
    Config.setup_dirs()
    
    print("\n" + "="*60)
    print("SAHTYCARE TESTS")
    print("="*60)
    print(f"Début: {datetime.now().strftime('%H:%M:%S')}")
    
    results = {"static": [], "api": [], "ui": []}
    
    if args.all or (not args.static and not args.api and not args.ui):
        results["static"] = run_static_tests()
        results["api"] = run_api_tests()
        results["ui"] = run_ui_tests()
    else:
        if args.static:
            results["static"] = run_static_tests()
        if args.api:
            results["api"] = run_api_tests()
        if args.ui:
            results["ui"] = run_ui_tests()
    
    print("\n" + "="*60)
    print("RÉSUMÉ")
    print("="*60)
    
    api_passed = sum(1 for r in results["api"] if r.get("status") == "PASS")
    ui_passed = sum(1 for r in results["ui"] if r.get("status") == "PASS")
    
    print(f"Tests API: {api_passed}/{len(results['api'])}")
    print(f"Tests UI: {ui_passed}/{len(results['ui'])}")
    print(f"Fin: {datetime.now().strftime('%H:%M:%S')}")

if __name__ == "__main__":
    main()
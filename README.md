# Projet_Test_SahtyCare – Suite de tests

Cette suite de tests couvre :

- **Tests statiques** : validation Swagger + checks securite basiques
- **Tests fonctionnels API** (integration)
- **Tests UI Selenium** (systeme/E2E)
- **Tests non fonctionnels** : performance + securite
- **Tests unitaires** (ex: utils)

## 1) Pre-requis

1. Python 3.10+ (recommande)
2. Google Chrome installe
3. L'application SahtyCare lancee localement :
   - Frontend : `https://localhost:7010`
   - Backend : `https://localhost:7020`

> Si vos ports diffèrent, creez un fichier `.env` (voir `.env.example`).

## 2) Installation

### Windows (PowerShell)
```powershell
cd Projet_Test_SahtyCare
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Linux/Mac
```bash
cd Projet_Test_SahtyCare
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## 3) Execution des tests

### A. Tous les tests (statiques + API + UI)
```bash
python run_tests.py --all
```

### B. Tests unitaires
```bash
pytest tests_unit -v
```

### C. Tests API (integration)
```bash
pytest tests_api -v
```

### D. Tests UI Selenium (systeme / E2E)
Headless (par defaut) :
```bash
pytest tests_ui/tests -v
```

Mode visible :
```bash
pytest tests_ui/tests -v --headed
```

### E. Tests non fonctionnels

Performance :
```bash
pytest tests_api/test_performance.py -v
```

Securite :
```bash
pytest tests_api/test_security.py -v
python -m tests_statiques.security_checks
```

## 4) Sorties et rapports

- Logs : `logs/execution.log`
- Screenshots (UI) : `screenshots/`
- Rapports (statiques) : `reports/swagger_results.json` et `reports/security_results.txt`

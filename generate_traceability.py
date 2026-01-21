import os
import pandas as pd

BASE_DIR = "Projet_Test_SahtyCare"

def detect_module(folder):
    f = folder.lower()
    if "api" in f: return "API"
    if "ui" in f: return "UI"
    if "unit" in f: return "UNITAIRE"
    if "security" in f: return "SECURITE"
    if "performance" in f: return "PERFORMANCE"
    if "static" in f: return "STATIQUE"
    return "GENERAL"


def detect_exigence(filename):
    f = filename.lower()

    if "auth" in f: return "REQ-AUTH"
    if "admin" in f: return "REQ-ADMIN"
    if "patient" in f: return "REQ-PATIENT"
    if "doctor" in f: return "REQ-DOCTOR"
    if "pharma" in f: return "REQ-PHARMACY"
    if "appoint" in f: return "REQ-APPOINTMENT"
    if "prescription" in f: return "REQ-PRESCRIPTION"
    if "excel" in f: return "REQ-UTILS-EXCEL"
    if "security" in f: return "REQ-SECURITY"
    return "REQ-GENERAL"


rows = []

for folder in os.listdir(BASE_DIR):
    if folder.startswith("tests"):
        folder_path = os.path.join(BASE_DIR, folder)

        if not os.path.isdir(folder_path):
            continue

        module = detect_module(folder)

        for root, _, files in os.walk(folder_path):
            for f in files:
                if f.startswith("test_") and f.endswith(".py"):

                    rows.append({
                        "Exigence_ID": detect_exigence(f),
                        "Module": module,
                        "Dossier": folder,
                        "Script_Test": f,
                        "Scénario": f.replace(".py",""),
                        "Cas_Test_ID": f"TC-{module}-{f.replace('.py','').upper()}",
                        "Type_Test": "Fonctionnel",
                        "Niveau_Test": "Unitaire" if module=="UNITAIRE" else "Système",
                        "Statique/Dynamique": "Dynamique",
                        "Résultat": "NON EXECUTE",
                        "Bug_ID": "",
                        "Commentaire": ""
                    })


df = pd.DataFrame(rows)

file_name = "MATRICE_TRACABILITE_COMPLETE.xlsx"
df.to_excel(file_name, index=False)

print("✔ Fichier généré :", file_name)

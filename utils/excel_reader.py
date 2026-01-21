import os
import pandas as pd
from config import Config


def read_excel(file_path: str, sheet_name: str | None = None):
    """
    Lit un fichier Excel et retourne une liste de dictionnaires.

    - Accepte un chemin relatif (ex: testData/auth_data.xlsx)
    - Supporte les fichiers multi-feuilles
    - Lecture robuste avec openpyxl
    """

    candidates = [
        file_path,
        os.path.join(Config.PROJECT_ROOT, file_path),
        os.path.join(Config.TEST_DATA_DIR, os.path.basename(file_path)),
        os.path.join(Config.LEGACY_TEST_DATA_DIR, os.path.basename(file_path)),
    ]

    real_path = None
    for path in candidates:
        if path and os.path.isfile(path):
            real_path = path
            break

    if not real_path:
        raise FileNotFoundError(
            f"Fichier Excel introuvable : {file_path}. "
            f"Chemins testés : {candidates}"
        )

    # Lecture Excel
    df = pd.read_excel(
        real_path,
        sheet_name=sheet_name,
        engine="openpyxl"
    )

    # Si plusieurs feuilles → erreur explicite
    if isinstance(df, dict):
        raise ValueError(
            "Le fichier Excel contient plusieurs feuilles. "
            "Veuillez préciser 'sheet_name'."
        )

    # Nettoyage des données
    df = df.dropna(how="all")
    df.columns = df.columns.str.strip()  # supprime espaces colonnes
    df = df.fillna("")  # évite les NaN dans les tests

    return df.to_dict(orient="records")

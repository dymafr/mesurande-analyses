"""Vérifie que le poste est prêt : Python, paquets, fichiers et bases. À lancer par : uv run verifier.py"""
import importlib
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent
PAQUETS = ["pandas", "numpy", "matplotlib", "duckdb", "scipy", "statsmodels", "openpyxl", "pyarrow", "jupyterlab"]
FICHIERS = [
    "trousse/note-de-cadrage.docx",
    "trousse/fiche-d-indicateur.docx",
    "trousse/journal-de-controle.xlsx",
    "faire-le-point/corriger.py",
    "exemple-reliandre/1-demande.md",
    "aurevoise/donnees/agenda-janvier-septembre-2026.xlsx",
    "aurevoise/donnees/recette-par-examen.xlsx",
    "aurevoise/donnees/total-du-logiciel.xlsx",
    "sauvelande/donnees/rapport-finance-septembre-2026.xlsx",
    "sauvelande/donnees/rapport-logistique-septembre-2026.xlsx",
    "sauvelande/donnees/rapport-marketing-septembre-2026.xlsx",
    "sauvelande/donnees/sauvelande.sql",
]
BASES = {
    "sauvelande": {"commandes": 20980, "lignes_commande": 46813},
    "tarnelis": {"abonnes": 7927, "abonnements": 8771, "echeances": 64622},
}

erreurs = 0


def dire(reussi, texte, aide=""):
    global erreurs
    erreurs += not reussi
    print(("  OK      " if reussi else "  ERREUR  ") + texte + (f"  ->  {aide}" if aide and not reussi else ""))


print("Python et paquets")
dire(sys.version_info[:2] == (3, 15), f"Python {sys.version.split()[0]}", "lancez uv sync")
for nom in PAQUETS:
    try:
        module = importlib.import_module(nom)
        dire(True, f"{nom} {module.__version__}")
    except Exception as erreur:
        dire(False, nom, f"lancez uv sync ({type(erreur).__name__})")

print("Fichiers")
for fichier in FICHIERS:
    dire((RACINE / fichier).exists(), fichier, "téléchargez de nouveau le dépôt")

print("Bases MySQL")
for base, tables in BASES.items():
    try:
        from trousse.base import lire

        for table, attendu in tables.items():
            trouve = int(lire(base, f"SELECT COUNT(*) AS n FROM {table}")["n"][0])
            dire(trouve == attendu, f"{base}.{table} : {trouve} lignes", f"{attendu} lignes attendues, rechargez {base}.sql")
    except Exception as erreur:
        dire(False, base, f"{type(erreur).__name__} : vérifiez .env, puis chargez {base}/donnees/{base}.sql")

print("\nTout est prêt." if erreurs == 0 else f"\n{erreurs} point(s) à corriger.")
sys.exit(erreurs > 0)

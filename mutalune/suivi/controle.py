"""Contrôle de suivi.py, sur des salariés inventés dont on connaît les réponses. À lancer par : uv run controle.py"""
import sys

sys.dont_write_bytecode = True      # Python ne laisse pas de dossier __pycache__
import pandas as pd
import suivi

resultats = []


def verifier(nom, calcul, attendu):
    try:
        obtenu = calcul()
    except Exception as erreur:
        obtenu = f"{type(erreur).__name__}, {erreur}"
    resultats.append(obtenu == attendu)
    print("JUSTE" if obtenu == attendu else "FAUX ", nom, "" if obtenu == attendu else f": {obtenu}, attendu : {attendu}")


def entreprise_inventee():
    """200 salariés : dans chaque métier, on part autant avec ou sans télétravail."""
    groupes = [("Standard", 2, 80, 24), ("Standard", 0, 20, 6), ("Comptabilité", 2, 20, 1), ("Comptabilité", 0, 80, 4)]
    lignes = [(metier, jours, "2020-01-06", "2026-06-01" if k < departs else None, "démission" if k < departs else None)
              for metier, jours, effectif, departs in groupes for k in range(effectif)]
    salaries = pd.DataFrame(lignes, columns=["metier", "jours_teletravail", "entree", "sortie", "motif"])
    salaries[["entree", "sortie"]] = salaries[["entree", "sortie"]].apply(pd.to_datetime)
    return salaries


def comparer():
    """Les mêmes salariés, dans l’ancienne présentation et dans la nouvelle : les deux tableaux doivent être identiques."""
    attendu, obtenu = suivi.lire("exemple.csv"), suivi.lire_2027("exemple-2027.csv")
    if list(obtenu.columns) != list(attendu.columns):
        return f"colonnes {list(obtenu.columns)}"
    if len(obtenu) != len(attendu):
        return f"{len(obtenu)} lignes au lieu de {len(attendu)}"
    differentes = [c for c in attendu if attendu[c].astype(str).tolist() != obtenu[c].astype(str).tolist()]
    return f"valeurs différentes dans {differentes}" if differentes else "tableaux identiques"


verifier("taux, dix salariés", lambda: suivi.taux(suivi.lire("exemple.csv"), "2026-01-01", "2026-12-31"), {"sur site": 50.0, "télétravail": 25.0})
verifier("taux à métier égal, entreprise inventée", lambda: suivi.taux_a_metier_egal(entreprise_inventee(), "2026-01-01", "2026-12-31"), {"sur site": 17.5, "télétravail": 17.5})
verifier("lecture du fichier de 2027", comparer, "tableaux identiques")
print(sum(resultats), "contrôles justes sur", len(resultats))
sys.exit(0 if all(resultats) else 1)

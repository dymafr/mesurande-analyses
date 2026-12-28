"""Le rapport mensuel d'Aurevoise. À lancer par : uv run rapport.py 2027-04"""
import sys
from pathlib import Path

import pandas as pd
import sqlalchemy as sa

ICI = Path(__file__).resolve().parent
sys.path.append(str(ICI.parent))
from classeur import ecrire_classeur
from controles import controler
from trousse.base import moteur


def lire_export(mois, dossier="exports"):
    """Lit l'export du mois, tout en texte."""
    fichier = ICI / dossier / f"agenda-{mois}.csv"
    if not fichier.exists():
        sys.exit(f"ARRÊT : {fichier.name} n'est pas dans le dossier {dossier}.")
    export = pd.read_csv(fichier, dtype=str, keep_default_na=False)
    export.insert(0, "mois_export", mois)
    return export


def habitude(mois):
    """Le nombre moyen de lignes par centre, sur les autres mois du brut."""
    requete = sa.text("SELECT mois_export, centre FROM agenda"
                      " WHERE mois_export <> :mois AND centre <> 'TEST'")
    with moteur("aurevoise_brut").connect() as connexion:
        lignes = pd.read_sql(requete, connexion, params={"mois": mois})
    return pd.crosstab(lignes["mois_export"], lignes["centre"]).mean()


def charger(mois, export):
    """Remplace le mois dans le brut, et rend son nombre de lignes."""
    efface = sa.text("DELETE FROM agenda WHERE mois_export = :mois")
    compte = sa.text("SELECT COUNT(*) FROM agenda WHERE mois_export = :mois")
    with moteur("aurevoise_brut").begin() as connexion:
        connexion.execute(efface, {"mois": mois})
        export.to_sql("agenda", connexion, if_exists="append", index=False)
        return connexion.scalar(compte, {"mois": mois})


def indicateurs(mois):
    """Lit la ligne du mois dans la vue par_mois."""
    requete = sa.text("SELECT * FROM par_mois WHERE mois = :mois")
    with moteur("aurevoise_indicateurs").connect() as connexion:
        lignes = pd.read_sql(requete, connexion, params={"mois": mois})
    return None if lignes.empty else lignes.iloc[0]


def rediger(mois, m):
    """Le rapport : les attendus, et les deux chiffres d'Hélène."""
    texte = f"""Aurevoise, {mois}
Patients attendus : {m.attendus:.0f}
Absents : {m.absents:.0f}, soit {m.pct_absents:.1f} %
Annulations tardives : {m.annules_tard:.0f}, soit {m.pct_annules_tard:.1f} %
"""
    return texte.replace(".", ",")


# Le programme, une étape par ligne
if len(sys.argv) not in (2, 3):
    sys.exit("Donnez le mois, comme ceci : uv run rapport.py 2027-04")
mois = sys.argv[1]
if mois == "dernier":
    mois = str(pd.Period.now("M") - 1)
dossier = sys.argv[2] if len(sys.argv) == 3 else "exports"
export = lire_export(mois, dossier)
alertes = controler(export, mois, habitude(mois))
if alertes:
    sys.exit("\n".join([f"ARRÊT : le rapport {mois} n'est pas écrit.", *alertes,
                        "Demandez un nouvel export à Damien."]))
print("Contrôles passés : volume, fraîcheur, total")
print(mois, ":", charger(mois, export), "lignes dans le brut")
m = indicateurs(mois)
print(rediger(mois, m))

precedent = str(pd.Period(mois) - 1)
sortie = ICI / "rapports" / f"aurevoise-{mois}.xlsx"
sortie.parent.mkdir(exist_ok=True)
ecrire_classeur(sortie, mois, m, precedent, indicateurs(precedent))
print("Écrit : rapports/" + sortie.name)

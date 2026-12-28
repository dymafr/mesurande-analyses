"""Le rapport mensuel d'Aurevoise. À lancer par : uv run rapport.py 2027-04"""
import sys
from pathlib import Path

import pandas as pd
import sqlalchemy as sa

ICI = Path(__file__).resolve().parent
sys.path.append(str(ICI.parent))
from trousse.base import moteur


def lire_export(mois):
    """Lit l'export du mois, tout en texte."""
    fichier = ICI / "exports" / f"agenda-{mois}.csv"
    if not fichier.exists():
        sys.exit(f"ARRÊT : {fichier.name} n'est pas dans le dossier exports.")
    export = pd.read_csv(fichier, dtype=str, keep_default_na=False)
    export.insert(0, "mois_export", mois)
    return export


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
        return pd.read_sql(requete, connexion, params={"mois": mois}).iloc[0]


def rediger(mois, m):
    """Le rapport : les attendus, et les deux chiffres d'Hélène."""
    texte = f"""Aurevoise, {mois}
Patients attendus : {m.attendus:.0f}
Absents : {m.absents:.0f}, soit {m.pct_absents:.1f} %
Annulations tardives : {m.annules_tard:.0f}, soit {m.pct_annules_tard:.1f} %
"""
    return texte.replace(".", ",")


# Le programme, une étape par ligne
if len(sys.argv) != 2:
    sys.exit("Donnez le mois, comme ceci : uv run rapport.py 2027-04")
mois = sys.argv[1]
export = lire_export(mois)
print(mois, ":", charger(mois, export), "lignes dans le brut")
texte = rediger(mois, indicateurs(mois))
print(texte)

sortie = ICI / "rapports" / f"rapport-{mois}.txt"
sortie.parent.mkdir(exist_ok=True)
sortie.write_text(texte, encoding="utf-8")
print("Écrit : rapports/" + sortie.name)

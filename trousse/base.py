"""Se connecter aux bases des clients, sans écrire le mot de passe dans un carnet.

    from trousse.base import lire
    lire("sauvelande", "SELECT COUNT(*) AS commandes FROM commandes")
"""
import os
from pathlib import Path

import pandas as pd
import sqlalchemy as sa

RACINE = Path(__file__).resolve().parent.parent


def reglages():
    """Lit le fichier .env, à la racine du dépôt."""
    fichier = RACINE / ".env"
    if not fichier.exists():
        raise FileNotFoundError("Fichier .env absent : copiez .env.exemple sous le nom .env.")
    valeurs = {}
    for ligne in fichier.read_text(encoding="utf-8").splitlines():
        if ligne.strip() and not ligne.startswith("#"):
            cle, _, valeur = ligne.partition("=")
            valeurs[cle.strip()] = valeur.strip()
    return {**valeurs, **{c: v for c, v in os.environ.items() if c.startswith("MYSQL_")}}


def moteur(base=None):
    r = reglages()
    adresse = sa.URL.create(
        "mysql+pymysql", username=r["MYSQL_UTILISATEUR"], password=r["MYSQL_MOT_DE_PASSE"],
        host=r["MYSQL_HOTE"], port=int(r["MYSQL_PORT"]), database=base,
    )
    return sa.create_engine(adresse)


def lire(base, requete):
    """Rend le résultat d'une requête dans un tableau pandas."""
    with moteur(base).connect() as connexion:
        return pd.read_sql(sa.text(requete), connexion)

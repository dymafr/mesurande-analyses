"""Réduit les fichiers publics aux accidents qui impliquent au moins un vélo, et retire ce qui permettrait de situer précisément un accident.

Usage : python reduire.py <dossier des fichiers téléchargés> <dossier de sortie>
Les noms des fichiers, les noms des colonnes gardées, les séparateurs et les valeurs restent ceux d'origine.
Adresses de téléchargement : voir SOURCE.md.
"""
import csv
import re
import sys
from pathlib import Path

VELOS = {1, 80}  # catv : 1 = bicyclette, 80 = vélo à assistance électrique (code créé en 2019)
RETIREES = {
    "caracteristiques": {"jour", "hrmn", "com", "adr", "gps", "lat", "long"},
    "lieux": {"voie", "v1", "v2", "pr", "pr1"},
    "vehicules": set(),
    "usagers": set(),
    "comptages": {"geo_point_2d", "Commune", "Code INSEE", "EPT", "Code EPT"},
}


def lire(chemin):
    """Rend l'en-tête, les lignes et le séparateur d'un fichier, sans rien convertir."""
    octets = chemin.read_bytes()
    try:
        texte = octets.decode("utf-8-sig")
    except UnicodeDecodeError:  # les caractéristiques de 2005 à 2018 (sauf 2009) ne sont pas en UTF-8
        texte = octets.decode("cp1252", errors="replace")
    entete = texte.split("\n", 1)[0]
    separateur = max(";,\t", key=entete.count)
    lignes = [ligne for ligne in csv.reader(texte.splitlines(), delimiter=separateur) if ligne]
    return lignes[0], lignes[1:], separateur, entete.startswith('"')


def ecrire(chemin, entete, lignes, separateur, guillemets, retirees):
    garder = [i for i, nom in enumerate(entete) if nom not in retirees]
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8", newline="") as sortie:
        style = csv.QUOTE_ALL if guillemets else csv.QUOTE_MINIMAL
        stylo = csv.writer(sortie, delimiter=separateur, quoting=style, lineterminator="\n")
        stylo.writerow([entete[i] for i in garder])
        stylo.writerows([ligne[i] for i in garder] for ligne in lignes)


def reduire_annee(annee, bruts, sortie):
    """Garde toutes les lignes (véhicules, usagers, lieux) des accidents où figure au moins un vélo."""
    fichiers = {}
    for chemin in sorted(bruts.glob(f"*{annee}.csv")):
        debut = re.split(r"[-_]", chemin.name)[0]
        fichiers["caracteristiques" if debut.startswith("car") else debut] = chemin
    entete, lignes, _, _ = lire(fichiers["vehicules"])
    acc, cat = entete.index("Num_Acc"), entete.index("catv")
    avec_velo = {ligne[acc] for ligne in lignes if int(ligne[cat] or 0) in VELOS}
    for table, chemin in fichiers.items():
        entete, lignes, separateur, guillemets = lire(chemin)
        gardees = [ligne for ligne in lignes if ligne[0] in avec_velo]
        ecrire(sortie / chemin.name, entete, gardees, separateur, guillemets, RETIREES[table])
        print(f"{chemin.name:32} {len(lignes):7} lignes lues, {len(gardees):6} gardées")


if __name__ == "__main__":
    bruts, sortie = Path(sys.argv[1]), Path(sys.argv[2])
    for annee in range(2005, 2026):
        reduire_annee(annee, bruts / "accidents", sortie / "accidents")
    for chemin in (bruts / "velos").glob("*.csv"):
        entete, lignes, separateur, guillemets = lire(chemin)
        ecrire(sortie / "comptages" / chemin.name, entete, lignes, separateur, guillemets, RETIREES["comptages"])
        print(f"{chemin.name:32} {len(lignes):7} lignes")

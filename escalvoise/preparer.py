"""Prépare les données d'un département : uv run escalvoise/preparer.py 36

Lit l'archive 2025 du contrôle sanitaire de l'eau (290 Mo) sans la télécharger en entier : seuls les fichiers
du département demandé, et la liste des communes desservies par chaque réseau, sont rapatriés.
Écrit trois fichiers dans escalvoise/donnees/. Aucune valeur n'est corrigée ; quatre colonnes sont retirées (SOURCE.md).
"""
import csv
import io
import pathlib
import sys
import urllib.request
import zipfile

ARCHIVE = "https://www.data.gouv.fr/api/1/datasets/r/6994a9f1-3f4b-4e15-a4dc-0e358a6aac13"
ANNEE = "2025"
DONNEES = pathlib.Path(__file__).parent / "donnees"
RETIREES = {"cddept", "ugelib", "distrlib", "moalib"}


class Distant(io.RawIOBase):
    """Un fichier en ligne, lu par morceaux."""

    def __init__(self, adresse):
        with urllib.request.urlopen(urllib.request.Request(adresse, method="HEAD")) as r:
            self.adresse, self.taille = r.url, int(r.headers["Content-Length"])
        self.place = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.place

    def seek(self, pas, depuis=0):
        self.place = {0: 0, 1: self.place, 2: self.taille}[depuis] + pas
        return self.place

    def readinto(self, tampon):
        fin = min(self.place + len(tampon), self.taille) - 1
        if fin < self.place:
            return 0
        demande = urllib.request.Request(self.adresse, headers={"Range": f"bytes={self.place}-{fin}"})
        with urllib.request.urlopen(demande) as r:
            if r.status != 206:
                raise SystemExit("Le site n'accepte plus la lecture par morceaux : téléchargez l'archive à la main.")
            lu = r.read()
        tampon[: len(lu)] = lu
        self.place += len(lu)
        return len(lu)


def copier(archive, source, cible, garder=lambda ligne: True):
    reseaux, lignes = set(), 0
    with archive.open(source) as f, open(DONNEES / cible, "w", encoding="utf-8", newline="") as sortie:
        lecteur = csv.DictReader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))
        colonnes = [c for c in lecteur.fieldnames if c not in RETIREES]
        ecrivain = csv.DictWriter(sortie, colonnes, extrasaction="ignore")
        ecrivain.writeheader()
        for ligne in lecteur:
            if garder(ligne):
                ecrivain.writerow(ligne)
                lignes += 1
                reseaux.add(ligne.get("cdreseau"))
    print(f"{cible} : {lignes} lignes")
    return reseaux


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Donnez le numéro d'un département : uv run escalvoise/preparer.py 36")
    departement = sys.argv[1].upper().zfill(3)
    with zipfile.ZipFile(io.BufferedReader(Distant(ARCHIVE), 1 << 20)) as archive:
        noms = set(archive.namelist())
        prelevements = f"DIS_PLV_{ANNEE}_{departement}.txt"
        if prelevements not in noms:
            raise SystemExit(f"Pas de fichier pour le département {sys.argv[1]}.")
        DONNEES.mkdir(exist_ok=True)
        reseaux = copier(archive, prelevements, "prelevements.csv")
        copier(archive, f"DIS_RESULT_{ANNEE}_{departement}.txt", "resultats.csv")
        copier(archive, f"DIS_COM_UDI_{ANNEE}.txt", "reseaux-communes.csv", lambda l: l["cdreseau"] in reseaux)


if __name__ == "__main__":
    main()

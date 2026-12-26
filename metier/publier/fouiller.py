"""Cherche dans un dossier ce qui ne se publie pas. Depuis la racine du dépôt :
uv run metier/publier/fouiller.py <dossier>

Il lit le texte, le code, et les carnets cellule par cellule, résultats compris. Il ne trouve que les mots de la liste
ci-dessous : ajoutez les vôtres, par exemple le nom d'un client."""
from pathlib import Path
import json
import re
import sys

MOTS = re.compile(r"mot_de_passe|mot de passe|mdp|password|passwd|pwd|secret(?![a-zé])|token|api[_-]?key|://[^/\s:]+:[^/\s@]+@", re.IGNORECASE)
IGNORES = {".git", ".venv", "__pycache__"}
SANS_TEXTE = {".png", ".jpg", ".jpeg", ".pdf", ".docx", ".xlsx", ".pptx", ".pbix", ".zip"}


def lire(fichier):
    octets = fichier.read_bytes()
    try:
        return octets.decode("utf-8")
    except UnicodeDecodeError:
        return octets.decode("cp1252", errors="replace")


def lignes(fichier):
    """Donne chaque ligne avec l'endroit où elle se trouve."""
    if fichier.suffix != ".ipynb":
        for n, ligne in enumerate(lire(fichier).splitlines(), 1):
            yield f"ligne {n}", ligne
        return
    for n, cellule in enumerate(json.loads(lire(fichier))["cells"], 1):
        for ligne in "".join(cellule["source"]).splitlines():
            yield f"cellule {n}, texte ou code", ligne
        for resultat in cellule.get("outputs", []):
            textes = [resultat.get("text", ""), *resultat.get("data", {}).values(), resultat.get("traceback", "")]
            for texte in textes[:1] + [t for t in textes[1:] if isinstance(t, (str, list))]:
                for ligne in "".join(texte).splitlines():
                    yield f"cellule {n}, résultat", ligne


def main(dossier):
    fichiers = sorted(f for f in dossier.rglob("*") if f.is_file() and not IGNORES & set(f.relative_to(dossier).parts))
    if not fichiers:
        sys.exit(f"Aucun fichier dans {dossier}")
    trouves, fermes = [], []
    for f in fichiers:
        nom = f.relative_to(dossier).as_posix()
        if f.name.startswith(".env"):
            trouves.append(f"{nom} : fichier de réglages, il ne se publie jamais")
        elif f.suffix.lower() in SANS_TEXTE:
            fermes.append(nom)
        else:
            trouves += [f"{nom}, {ou} :\n    {ligne.strip()[:90]}" for ou, ligne in lignes(f) if MOTS.search(ligne)]
    for t in trouves:
        print(t)
    if fermes:
        print("À ouvrir vous-même :", ", ".join(fermes))
    print(f"À regarder : {len(trouves)}" if trouves else f"Rien trouvé dans {len(fichiers) - len(fermes)} fichiers.")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))

"""Corrige les douze exercices et affiche le bilan par domaine.

    uv run faire-le-point/corriger.py        tout corriger
    uv run faire-le-point/corriger.py S2     un seul exercice
"""
import importlib.util
import json
import re
import sys
import tempfile
from pathlib import Path

import duckdb

ICI = Path(__file__).resolve().parent
REPONSES = ICI / "reponses"
CORRIGES = ICI / "corriges"
DONNEES = ICI / "donnees"

# Domaine : la façon de le dire dans le bilan, puis ses exercices : titre, et notion à revoir en cas d'échec.
DOMAINES = {
    "Excel": ("dans Excel", {"E1": ("ramener un prix", "RECHERCHEX"), "E2": ("totaliser par mois et par agence", "tableau croisé dynamique"),
                  "E3": ("calculer une évolution et une part", "pourcentages")}),
    "SQL": ("en SQL", {"S1": ("clients sans commande", "jointure externe"), "S2": ("agences au-dessus de 10 000 €", "HAVING"),
                "S3": ("total de chaque client", "jointure et GROUP BY")}),
    "Python": ("en Python", {"P1": ("nettoyer un montant", "fonctions et textes"), "P2": ("compter des mots", "dictionnaires"),
                   "P3": ("lire un fichier sans ses lignes vides", "fichiers")}),
    "Power BI": ("en Power BI", {"B1": ("relier les ventes et les produits", "relations"), "B2": ("écrire une mesure", "DIVIDE"),
                      "B3": ("filtrer une page", "segments")}),
}
REUSSI, A_REVOIR, PAS_FAIT = "OK", "À REVOIR", "PAS FAIT"


# ---- Excel et Power BI : des valeurs lues à l'écran -------------------------------------------------

def nombre(texte):
    """« 1 250,90 € » ou « 12,5 % » devient un nombre."""
    propre = re.sub(r"[\s€%]", "", texte).replace(",", ".")
    return float(propre)


def corriger_valeurs(exercice):
    attendues = json.loads((CORRIGES / "valeurs.json").read_text(encoding="utf-8"))
    ecrites = {}
    for ligne in (REPONSES / "valeurs.txt").read_text(encoding="utf-8-sig").splitlines():
        if "=" in ligne and not ligne.startswith("#"):
            nom, _, valeur = ligne.partition("=")
            ecrites[nom.strip()] = valeur.strip()
    noms = [nom for nom in attendues if nom.startswith(exercice)]
    if not any(ecrites.get(nom) for nom in noms):
        return PAS_FAIT, "aucune valeur dans reponses/valeurs.txt"
    faux = []
    for nom in noms:
        # Un montant à l'euro près, un pourcentage au dixième près, un compte exact.
        marge = 0.06 if "taux" in nom or nom.startswith("E3") else 0 if nom.endswith("absents") else 1
        try:
            juste = abs(nombre(ecrites.get(nom, "")) - attendues[nom]) <= marge
        except ValueError:
            juste = False
        if not juste:
            faux.append(f"{nom} = {ecrites.get(nom) or 'rien'}")
    return (A_REVOIR, "valeur fausse : " + ", ".join(faux)) if faux else (REUSSI, "")


# ---- SQL : la requête est exécutée, puis son résultat comparé à celui du corrigé --------------------

def executer(fichier):
    base = duckdb.connect()
    for table in ("clients", "commandes"):
        base.execute(f"CREATE TABLE {table} AS SELECT * FROM read_csv(?, header = true)", [str(DONNEES / f"{table}.csv")])
    lignes = base.execute(fichier.read_text(encoding="utf-8-sig")).fetchall()
    return sorted((tuple(round(float(v), 2) if isinstance(v, (int, float)) else v for v in ligne) for ligne in lignes), key=str)


def corriger_sql(exercice):
    fichier = REPONSES / f"{exercice.lower()}.sql"
    if not re.sub(r"--.*", "", fichier.read_text(encoding="utf-8-sig")).strip():
        return PAS_FAIT, f"reponses/{fichier.name} est vide"
    attendues = executer(CORRIGES / fichier.name)
    try:
        trouvees = executer(fichier)
    except duckdb.Error as erreur:
        return A_REVOIR, "la requête s’arrête : " + str(erreur).splitlines()[0]
    if trouvees == attendues:
        return REUSSI, f"{len(trouvees)} lignes, toutes justes"
    if len(trouvees) != len(attendues):
        return A_REVOIR, f"lignes trouvées : {len(trouvees)}, attendues : {len(attendues)}"
    if len(trouvees[0]) != len(attendues[0]):
        return A_REVOIR, f"colonnes trouvées : {len(trouvees[0])}, attendues : {len(attendues[0])}"
    return A_REVOIR, f"bon nombre de lignes, mais {trouvees[0]} ne correspond pas"


# ---- Python : la fonction est appelée avec plusieurs valeurs ----------------------------------------

def essais_python(exercice):
    if exercice == "P1":
        return [("12,50 €", 12.5), ("8 €", 8.0), ("1 250,90 €", 1250.9), ("0,99 €", 0.99), ("12 000 €", 12000.0)]
    if exercice == "P2":
        avis = "lampe jolie lampe solide livraison rapide lampe".split()
        return [(["lampe", "abîmée", "lampe"], {"lampe": 2, "abîmée": 1}),
                (avis, {"lampe": 3, "jolie": 1, "solide": 1, "livraison": 1, "rapide": 1}), ([], {})]
    autre = Path(tempfile.gettempdir()) / "autre-fichier.txt"
    autre.write_text("\nun\n   \ndeux trois\n\n", encoding="utf-8")
    avis = [ligne.strip() for ligne in (DONNEES / "avis.txt").read_text(encoding="utf-8").splitlines() if ligne.strip()]
    return [(DONNEES / "avis.txt", avis), (autre, ["un", "deux trois"])]


def corriger_python(exercice):
    fichier = REPONSES / f"{exercice.lower()}.py"
    nom = {"P1": "nettoyer_montant", "P2": "compter_mots", "P3": "lire_lignes"}[exercice]
    essais = essais_python(exercice)
    try:
        plan = importlib.util.spec_from_file_location(exercice, fichier)
        module = importlib.util.module_from_spec(plan)
        plan.loader.exec_module(module)
        resultats = [getattr(module, nom)(entree) for entree, _ in essais]
    except KeyboardInterrupt:
        return A_REVOIR, "arrêté au clavier : votre boucle ne finit peut-être jamais"
    except Exception as erreur:
        return A_REVOIR, f"{nom} s’arrête : {type(erreur).__name__}, {erreur}"
    if all(resultat is None for resultat in resultats):
        return PAS_FAIT, f"{nom} rend None"
    for (entree, attendu), resultat in zip(essais, resultats):
        if resultat != attendu:
            if isinstance(entree, Path):
                if isinstance(resultat, list) and len(resultat) == len(attendu):
                    lu, voulu = next((r, a) for r, a in zip(resultat, attendu) if r != a)
                    return A_REVOIR, f"{nom}, sur {entree.name} : {lu!r}, attendu : {voulu!r}"
                nombre_rendu = f"{len(resultat)} lignes" if isinstance(resultat, list) else repr(resultat)
                return A_REVOIR, f"{nom}, sur {entree.name} : {nombre_rendu}, {len(attendu)} attendues"
            return A_REVOIR, f"{nom}({entree!r}) rend {resultat!r}, attendu : {attendu!r}"
    return REUSSI, f"{len(essais)} essais, tous justes"


# ---- Le bilan ---------------------------------------------------------------------------------------

def corriger(exercice):
    genre = {"S": corriger_sql, "P": corriger_python}.get(exercice[0], corriger_valeurs)
    return genre(exercice)


def principal(demandes):
    connus = [e for _, exercices in DOMAINES.values() for e in exercices]
    inconnus = [d for d in demandes if d not in connus]
    if inconnus:
        print(f"Exercice inconnu : {', '.join(inconnus)}. Choisissez parmi {', '.join(connus)}.")
        return
    if demandes:
        for exercice in demandes:
            etat, detail = corriger(exercice)
            print(f"{exercice}  {etat}" + (f"  {detail}" if detail else ""))
        return

    bilan = {}
    for domaine, (_, exercices) in DOMAINES.items():
        print(domaine)
        bilan[domaine] = {}
        for exercice, (titre, _) in exercices.items():
            etat, detail = corriger(exercice)
            bilan[domaine][exercice] = etat
            print(f"  {etat:<9} {exercice}  {titre}" + (f"  ->  {detail}" if etat == A_REVOIR else ""))

    print("\nVotre bilan")
    for domaine, etats in bilan.items():
        outil, exercices = DOMAINES[domaine]
        reussis = sum(etat == REUSSI for etat in etats.values())
        notions = ", ".join(exercices[e][1] for e, etat in etats.items() if etat != REUSSI)
        conseil = "prêt" if reussis >= 2 else f"à revoir avant votre premier dossier {outil} : {notions}"
        print(f"  {domaine:<9} {reussis} sur 3   {conseil}")


if __name__ == "__main__":
    principal([argument.upper() for argument in sys.argv[1:]])

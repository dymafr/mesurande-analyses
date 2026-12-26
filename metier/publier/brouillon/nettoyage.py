"""Donavive : des deux fichiers reçus au fichier unique. Dans ce dossier : uv run --with pandas nettoyage.py

Client fictif, projet de formation, données fabriquées. Le script lit les fichiers posés à côté de lui, contrôle, réunit les
fiches d'une même personne, et écrit dans resultats. Au premier contrôle qui échoue, il s'arrête et n'écrit rien."""
from difflib import SequenceMatcher
from pathlib import Path
import sys

import pandas as pd

ICI = Path(__file__).resolve().parent
FICHIERS = [  # le fichier reçu, l'association qui l'envoie, le dernier jour qu'il couvre, le nombre de fiches annoncé
    ("passelune-donateurs.csv", "passelune", "2026-10-31", 7273),
    ("vivelande-donateurs.csv", "vivelande", "2026-10-31", 5479),
]
COLONNES = ["numero", "civilite", "nom", "prenom", "adresse", "code_postal", "ville", "courriel",
            "naissance", "date_don", "montant", "canal", "refus"]
REFUS = {
    "passelune": {"oui": True},
    "vivelande": {"1": True, "0": False},
}
SUR, DOUTE = 0.90, 0.70  # à partir de SUR : la même personne ; entre DOUTE et SUR : Odile relit


def charger(association, nom=None):
    """Lit un fichier sans rien deviner : tout reste du texte."""
    fichier = ICI / (nom or f"{association}-donateurs.csv")
    if association == "passelune":
        t = pd.read_csv(fichier, sep=";", encoding="cp1252", dtype="str")
        t.columns = COLONNES
    else:
        t = pd.read_csv(fichier, dtype="str")
        t.columns = [c for c in COLONNES if c != "civilite"]
    t["association"] = association
    return t


def simplifier(texte):
    """« LEFÈVRE » et « Lefevre » deviennent « lefevre »."""
    sans_accent = texte.str.normalize("NFKD").str.encode("ascii", "ignore").str.decode("ascii")
    return sans_accent.str.lower().str.replace(r"[^a-z0-9]+", " ", regex=True).str.strip()


def lire_montant(texte):
    return pd.to_numeric(texte.str.replace(r"[\s€]", "", regex=True).str.replace(",", "."), errors="coerce")


def lire_date(texte):
    """Une date courte qui se lit de deux façons reste vide."""
    longue = pd.to_datetime(texte, format="%Y-%m-%d", errors="coerce")
    longue = longue.fillna(pd.to_datetime(texte, format="%d/%m/%Y", errors="coerce"))
    jour_mois = pd.to_datetime(texte, format="%d/%m/%y", errors="coerce")
    mois_jour = pd.to_datetime(texte, format="%m/%d/%y", errors="coerce")
    sure = jour_mois.isna() | mois_jour.isna() | (jour_mois == mois_jour)
    return longue.fillna(jour_mois.fillna(mois_jour).where(sure))


def nettoyer(t):
    """Une copie propre à côté de l'original : chaque colonne corrigée finit par « _net »."""
    t = t.copy()
    t["nom_net"], t["prenom_net"], t["adresse_net"] = simplifier(t["nom"]), simplifier(t["prenom"]), simplifier(t["adresse"])
    t["cp_net"] = t["code_postal"].str.zfill(5)
    t["naissance_net"] = pd.to_numeric(t["naissance"]).where(lambda a: a.between(1910, 2010))
    t["date_net"], t["montant_net"] = lire_date(t["date_don"]), lire_montant(t["montant"])
    t["refus_net"] = t["refus"].map(REFUS[t["association"].iloc[0]]).eq(True)
    return t


def controler(t, export, annonce):
    """Arrête tout si le fichier ne ressemble pas à ce que le nettoyage sait lire."""
    assert len(t) == annonce, f"{len(t)} fiches lues, {annonce} annoncées"
    connus = REFUS[t["association"].iloc[0]]
    inconnus = set(t["refus"].dropna()) - set(connus)
    assert not inconnus, f"colonne refus : valeurs jamais vues {sorted(inconnus)}"
    assert t["numero"].is_unique, "deux fiches ont le même numéro"
    assert t["cp_net"].str.fullmatch(r"\d{5}").all(), "un code postal n'a pas cinq chiffres"
    assert t.loc[t["montant"].notna(), "montant_net"].notna().all(), "un montant n'a pas été lu"
    assert t.loc[t["date_don"].notna(), "date_net"].isna().sum() <= 0.03 * len(t), "trop de dates illisibles"
    assert (t["date_net"] > export).sum() <= 0.01 * len(t), "trop de dons datés après la fin du fichier"


def cles_exactes(t):
    """Nom, prénom, code postal ; et l'année de naissance quand la clé en réunit deux."""
    cle = t["nom_net"] + "|" + t["prenom_net"] + "|" + t["cp_net"]
    deux_annees = cle.map(t.groupby(cle)["naissance_net"].nunique()) > 1
    annee = t["naissance_net"].astype("Int64").astype("string").fillna("?")
    return cle.where(~deux_annees, cle + "|" + annee)


def paires_a_comparer(t):
    """Même adresse, ou même courriel : on ne compare pas tout le monde avec tout le monde."""
    vues = ["cle", "nom_net", "prenom_net", "naissance_net", "numero"]
    paquets = []
    for commun in (["cp_net", "adresse_net"], ["courriel"]):
        f = t[vues + commun].dropna(subset=commun).drop_duplicates(["cle"] + commun)
        p = f.merge(f, on=commun, suffixes=("_a", "_b"))
        paquets.append(p[p["cle_a"] < p["cle_b"]])
    p = pd.concat(paquets).drop_duplicates(["cle_a", "cle_b"])
    deux_annees = p["naissance_net_a"].notna() & p["naissance_net_b"].notna() & (p["naissance_net_a"] != p["naissance_net_b"])
    p = p[~deux_annees].copy()
    noms = zip(p["nom_net_a"] + " " + p["prenom_net_a"], p["nom_net_b"] + " " + p["prenom_net_b"])
    p["ressemblance"] = [SequenceMatcher(None, a, b).ratio() for a, b in noms]
    return p.sort_values("ressemblance", ascending=False)


def reunir(cles, paires):
    """Donne la même personne aux deux clés de chaque paire."""
    personne = cles.copy()
    for a, b in zip(paires["cle_a"], paires["cle_b"]):
        garde, change = personne[cles == a].iloc[0], personne[cles == b].iloc[0]
        personne[personne == change] = garde
    return personne


def lire_reponses(paires):
    """Ajoute à chaque paire la réponse d'Odile, quand elle en a donné une."""
    relues = pd.read_csv(ICI / "paires-relues-par-odile.csv", dtype="str")
    return paires.merge(relues[["cle_a", "cle_b", "reponse"]], on=["cle_a", "cle_b"], how="left")


def initiale(p):
    """Un prénom réduit à son initiale (« F. » pour Françoise) : la ressemblance est basse, la paire se relit quand même."""
    a, b = p["prenom_net_a"], p["prenom_net_b"]
    return ((a.str.len() == 1) | (b.str.len() == 1)) & (a.str[:1] == b.str[:1]) & (p["nom_net_a"] == p["nom_net_b"])


def lire_et_controler():
    lus = []
    for nom, association, fin, annonce in FICHIERS:
        try:
            t = nettoyer(charger(association, nom))
            controler(t, fin, annonce)
        except (AssertionError, ValueError) as defaut:
            sys.exit(f"ARRÊT : {nom}\n{defaut}\nRien n'a été écrit.")
        lus.append(t)
    return lus


def nombre(n):
    return f"{n:,}".replace(",", " ")


def main():
    journal = []

    def noter(etape, entrees, sorties):
        """Une ligne par étape : ce qui sort de l'une doit entrer dans la suivante."""
        assert not journal or journal[-1]["sorties"] == entrees, f"{etape} : des lignes se sont perdues"
        journal.append({"etape": etape, "entrees": entrees, "sorties": sorties, "en_moins": entrees - sorties})

    fiches = pd.concat(lire_et_controler(), ignore_index=True)
    essai = fiches["code_postal"] == "00000"
    noter("Fiches d'essai retirées", len(fiches), int((~essai).sum()))
    ecartes = [fiches[essai].assign(motif="fiche d'essai")]
    fiches = fiches[~essai].reset_index(drop=True)

    fiches["cle"] = cles_exactes(fiches)
    paires = lire_reponses(paires_a_comparer(fiches))
    sures = paires[paires["ressemblance"] >= SUR]
    doute = paires[(paires["ressemblance"] < SUR) & (paires["ressemblance"] >= DOUTE)]
    oui = doute[doute["reponse"] == "oui"]
    initiales = paires[(paires["ressemblance"] < DOUTE) & initiale(paires)]
    deja = pd.concat([oui["cle_a"], oui["cle_b"]])  # Odile a déjà dit qui est « C. »
    initiales = initiales[~initiales["cle_a"].isin(deja) & ~initiales["cle_b"].isin(deja)]
    a_relire = pd.concat([doute[~doute["reponse"].isin(["oui", "non"])], initiales])
    par_ressemblance = reunir(fiches["cle"], sures)
    fiches["personne"] = reunir(fiches["cle"], pd.concat([sures, oui]))
    noter("Même nom, prénom et code postal", len(fiches), fiches["cle"].nunique())
    noter("Ressemblance sûre", fiches["cle"].nunique(), par_ressemblance.nunique())
    noter("Paires confirmées par Odile", par_ressemblance.nunique(), fiches["personne"].nunique())

    # Un refus vaut pour toutes les fiches de la personne. L'adresse vient de la fiche au don le plus récent.
    refus = fiches.groupby("personne")["refus_net"].transform("any")
    une_fiche = fiches.sort_values("date_net", ascending=False, kind="stable").drop_duplicates("personne")
    avec_adresse = fiches[fiches["adresse"].notna()].sort_values("date_net", ascending=False, kind="stable")
    enveloppes = avec_adresse[~refus.loc[avec_adresse.index]].drop_duplicates("personne")
    # Le nom vient de Passelune quand elle connaît la personne : Vivelande écrit tout en capitales.
    noms = fiches[fiches["association"] == "passelune"].sort_values("prenom", key=lambda p: -p.str.len(), kind="stable")
    noms = noms.drop_duplicates("personne").set_index("personne")
    enveloppes = enveloppes.assign(**{c: enveloppes["personne"].map(noms[c]).fillna(enveloppes[c]) for c in ("nom", "prenom")})
    ont_refuse = une_fiche[refus.loc[une_fiche.index]]
    sans_adresse = une_fiche[~une_fiche["personne"].isin(enveloppes["personne"]) & ~refus.loc[une_fiche.index]]
    noter("Personnes qui refusent le courrier", len(une_fiche), len(une_fiche) - len(ont_refuse))
    noter("Personnes sans adresse", len(une_fiche) - len(ont_refuse), len(enveloppes))
    ecartes += [ont_refuse.assign(motif="refus"), sans_adresse.assign(motif="sans adresse")]

    sortie = ICI / "resultats"
    sortie.mkdir(exist_ok=True)
    adresse = ["association", "numero", "nom", "prenom", "adresse", "cp_net", "ville"]
    enveloppes[adresse].to_csv(sortie / "enveloppes.csv", index=False)
    pd.concat(ecartes)[["motif"] + adresse + ["courriel"]].to_csv(sortie / "ecartes.csv", index=False)
    a_relire[["cle_a", "cle_b", "ressemblance", "reponse"]].round(2).to_csv(sortie / "paires-a-relire.csv", index=False)
    pd.DataFrame(journal).to_csv(sortie / "journal.csv", index=False)

    print(f"{'Étape':<38}{'Entrées':>10}{'Sorties':>10}{'En moins':>10}")
    for ligne in journal:
        print(f"{ligne['etape']:<38}{nombre(ligne['entrees']):>10}{nombre(ligne['sorties']):>10}{nombre(ligne['en_moins']):>10}")
    print(f"\nEnveloppes : {nombre(len(enveloppes))}. Paires encore à relire : {len(a_relire)}.")


if __name__ == "__main__":
    main()

"""Le suivi des démissions de Mutalune : lire un fichier, calculer les deux taux."""
import pandas as pd


def lire(chemin):
    """Le fichier des salariés, dans la présentation de 2026."""
    return pd.read_csv(chemin, parse_dates=["entree", "sortie"])


def lire_2027(chemin):
    """Le fichier de 2027, rendu dans la présentation de 2026."""
    noms = {"Matricule": "salarie", "Métier": "metier", "Télétravail (jours)": "jours_teletravail", "Arrivée": "entree",
            "Départ": "sortie", "Motif du départ": "motif", "Sexe": "sexe"}
    salaries = pd.read_csv(chemin, sep=";").rename(columns=noms)
    for colonne in ("entree", "sortie"):
        salaries[colonne] = pd.to_datetime(salaries[colonne], format="%d/%m/%Y")
    salaries["motif"] = salaries["motif"].str.lower()
    # Un changement de poste fait deux lignes : on garde la première, le poste d’avant
    return salaries.drop_duplicates("salarie", keep="first", ignore_index=True)


def preparer(salaries, debut, fin):
    """Les salariés présents le premier jour, avec leur groupe et leur démission dans la période."""
    presents = salaries[(salaries["entree"] < debut) & ~(salaries["sortie"] < debut)].copy()
    teletravail = presents["jours_teletravail"].fillna(0) > 0
    presents["groupe"] = teletravail.map({False: "sur site", True: "télétravail"})
    presents["demission"] = (presents["motif"] == "démission") & (presents["sortie"] <= fin)
    return presents


def taux(salaries, debut, fin):
    """Démissions de la période pour 100 salariés présents le premier jour, dans chaque groupe."""
    presents = preparer(salaries, debut, fin)
    return (100 * presents.groupby("groupe")["demission"].mean()).round(1).to_dict()


def taux_a_metier_egal(salaries, debut, fin):
    """Les mêmes taux, chaque métier pesant autant dans les deux groupes que dans l'entreprise."""
    presents = preparer(salaries, debut, fin)
    croise = 100 * presents.pivot_table(index="metier", columns="groupe", values="demission", aggfunc="mean")
    poids = presents["metier"].value_counts(normalize=True)
    return croise.mul(poids, axis=0).sum().round(1).to_dict()

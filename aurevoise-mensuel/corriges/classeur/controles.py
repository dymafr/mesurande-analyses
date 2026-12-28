"""Les contrôles de l'export d'Aurevoise, avant tout calcul"""
import pandas as pd

STATUTS = ["Honoré", "Absent", "Retard, non pris", "Annulé", "Déplacé", "À venir", ""]


def volume(export, habitude):
    """Chaque centre envoie-t-il autant de lignes que d'habitude, à 30 % près ?"""
    recu = export["centre"].value_counts()
    alertes = []
    for centre, attendu in habitude.items():
        n = recu.get(centre, 0)
        if abs(n / attendu - 1) > 0.30:
            alertes.append(f"Volume, {centre} : {n} reçues, {attendu:.0f} d'habitude.")
    return alertes


def fraicheur(export, mois):
    """Le dernier rendez-vous passé est-il à la fin du mois, à 3 jours près ?"""
    passes = export[export["statut"] != "À venir"]
    dernier = pd.to_datetime(passes["date_rdv"]).max()
    jours = (pd.Period(mois).end_time - dernier).days
    if abs(jours) > 3:
        return [f"Fraîcheur : dernier rendez-vous passé le {dernier:%d/%m/%Y}."]
    return []


def total(export):
    """Chaque ligne reçue a-t-elle un statut déjà connu ?"""
    inconnues = export[~export["statut"].isin(STATUTS)]
    if len(inconnues) > 0:
        noms = ", ".join(inconnues["statut"].unique())
        return [f"Total : {len(inconnues)} lignes non comptées, statut {noms}."]
    return []


def controler(export, mois, habitude):
    """Rend la liste des alertes. Une liste vide : tout va bien."""
    return volume(export, habitude) + fraicheur(export, mois) + total(export)

"""Le classeur du mois : le mois, le mois précédent, l'écart"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

NOMS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]


def en_lettres(mois):
    """2027-04 devient avril 2027."""
    annee, numero = mois.split("-")
    return f"{NOMS[int(numero) - 1]} {annee}"


def remplir(feuille, mois, m, precedent, p):
    """Les comptes sont des valeurs. Les taux et les écarts sont des formules."""
    lignes = [
        [f"Aurevoise, {en_lettres(mois)}"],
        [],
        ["", en_lettres(mois), en_lettres(precedent), "écart"],
        ["Patients attendus", int(m.attendus), int(p.attendus), "=B4-C4"],
        ["Absents", int(m.absents), int(p.absents), "=B5-C5"],
        ["Taux d'absents", "=B5/B4", "=C5/C4", "=(B6-C6)*100"],
        ["Annulations tardives", int(m.annules_tard), int(p.annules_tard), "=B7-C7"],
        ["Taux d'annulations", "=B7/B4", "=C7/C4", "=(B8-C8)*100"],
        [],
        ["Attendus : honorés, absents, arrivés trop tard, annulés ou déplacés tard."],
        ["Tard : la veille ou le jour même."],
    ]
    for ligne in lignes:
        feuille.append(ligne)


def mettre_en_forme(feuille):
    """Ce que l'on voit change ; ce que contiennent les cases ne change pas."""
    for ligne in feuille["A3:D8"]:
        for case in ligne:
            case.font = Font(size=14)
    feuille["A1"].font = Font(size=20, bold=True)
    for case in feuille[3]:
        case.font = Font(size=14, bold=True)
        case.fill = PatternFill("solid", fgColor="DDE7FA")
        case.alignment = Alignment(horizontal="right")
    for n in (4, 5, 7):
        feuille[f"B{n}"].number_format = feuille[f"C{n}"].number_format = "#,##0"
        feuille[f"D{n}"].number_format = "+#,##0;-#,##0;0"
    for n in (6, 8):
        feuille[f"B{n}"].number_format = feuille[f"C{n}"].number_format = "0.0%"
        feuille[f"D{n}"].number_format = '+0.0" pt";-0.0" pt";0.0" pt"'
        for case in feuille[n]:
            case.font = Font(size=14, bold=True)
    for colonne, largeur in {"A": 30, "B": 18, "C": 18, "D": 14}.items():
        feuille.column_dimensions[colonne].width = largeur
    for n in range(1, 9):
        feuille.row_dimensions[n].height = 30 if n == 1 else 22


def ecrire_classeur(sortie, mois, m, precedent, p):
    """Écrit le classeur, à la place de l'ancien s'il existe."""
    classeur = Workbook()
    feuille = classeur.active
    feuille.title = "Rapport"
    remplir(feuille, mois, m, precedent, m if p is None else p)
    mettre_en_forme(feuille)
    if p is None:
        feuille.delete_cols(3, 2)
    classeur.save(sortie)

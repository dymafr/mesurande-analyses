def lire_lignes(chemin):
    lignes = []
    with open(chemin, encoding="utf-8") as fichier:
        for ligne in fichier:
            ligne = ligne.strip()  # retire les espaces et le retour à la ligne
            if ligne:              # un texte vide compte pour faux
                lignes.append(ligne)
    return lignes

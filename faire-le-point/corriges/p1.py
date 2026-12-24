def nettoyer_montant(texte):
    # On retire ce qui n'est pas un chiffre, puis la virgule devient un point.
    return float(texte.replace("€", "").replace(" ", "").replace(",", "."))

def compter_mots(mots):
    compte = {}
    for mot in mots:
        compte[mot] = compte.get(mot, 0) + 1  # 0 la première fois qu'on voit le mot
    return compte

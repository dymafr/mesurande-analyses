# Billevoise : visites, achats et remboursements

Une billetterie de spectacles en ligne, de février à mars 2027. On ne compte que les visiteurs entrés dans le parcours d’achat, c’est-à-dire ceux qui ont mis un billet dans leur panier.

| Fichier | Ce qu’il contient |
| --- | --- |
| `donnees/visites-fevrier.csv` | l’essai à blanc, du 1er au 28 février : deux groupes tirés au sort, mais le même parcours pour tous |
| `donnees/visites-8-au-10-mars.csv` | le premier lancement, arrêté au bout de trois jours |
| `donnees/visites-12-au-25-mars.csv` | le test, sur quatorze jours |
| `donnees/achats.csv` | une ligne par achat : visiteur, date, nombre de billets, montant en euros |
| `donnees/remboursements.csv` | une ligne par achat remboursé dans les quatorze jours : date et motif |
| `donnees/trafic-des-pages.csv` | visiteurs par jour et part qui achète, pour trois pages du site |

Dans les trois fichiers de visites, une ligne par visite :

- **groupe** : `A` voit l’ancien parcours, `B` le nouveau. En février, `A` et `B` voient l’ancien.
- **visiteur_id** : un visiteur peut venir plusieurs fois. Il achète une fois au plus sur la période.
- **appareil** : `ordinateur`, `mobile récent`, `mobile ancien` ou `tablette`.
- **habitue** : `oui` si le visiteur avait déjà un compte.
- **genre** : le genre du spectacle mis dans le panier. **provenance** : comment le visiteur est arrivé.
- **debut** : l’heure à laquelle la page du parcours s’est affichée. Une page qui ne s’affiche pas n’enregistre rien.

**Le nouveau parcours** : une page au lieu de quatre, sans création de compte. La première date disponible y est cochée d’avance ; dans l’ancien, le client choisissait la date lui-même.

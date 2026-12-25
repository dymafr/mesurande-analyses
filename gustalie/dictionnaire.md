# Gustalie : les repas de quarante écoles

Du mardi 2 septembre 2025 au vendredi 4 juin 2027. Les cantines servent le lundi, le mardi, le jeudi et le vendredi.

| Fichier | Ce qu’il contient |
| --- | --- |
| `donnees/ecoles.csv` | une ligne par école : nom, élèves inscrits à la cantine en septembre 2025 |
| `donnees/repas.csv` | une ligne par école et par jour de service : repas préparés, appel de 9 h 30, repas servis |
| `donnees/evenements.csv` | les grèves et les sorties scolaires : jour, école, type, date de l’annonce |
| `donnees/jours-fermes.csv` | les jours sans cantine : vacances, jours fériés, pont |

- **prepares** : les repas cuisinés pour l’école ce jour-là, commandés la veille avant 10 heures.
- **appel_9h30** : les enfants qui déclarent manger, comptés dans les classes à 9 h 30, le jour même.
- **servis** : tous les enfants qui ont mangé, y compris avec un repas de secours. Le nombre est connu l’après-midi.
- **Repas jeté** : un repas préparé et pas servi. Il coûte 3 €. On ne le garde pas pour le lendemain.
- **Repas de secours** : quand il en manque, un traiteur livre dans l’heure, à 12 € le repas. Aucun enfant ne reste sans manger.
- **Un zéro** est une cantine ouverte aux comptes, fermée aux enfants : une grève. **Une ligne absente** est un nombre que l’on n’a pas : les bornes de comptage de deux écoles sont tombées en panne.
- Le calendrier est public et réel (académie d’Orléans-Tours) : voir `SOURCE.md`.

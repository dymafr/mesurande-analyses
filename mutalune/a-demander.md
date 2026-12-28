# Trois demandes à un assistant

À coller dans l’assistant de votre choix, l’une après l’autre, chacune dans une conversation neuve.
Aucune ne contient une ligne du fichier des salariés : les colonnes et leur sens suffisent.

## 1. Un plan, sans code

```text
J'ai un tableau pandas, une ligne par salarié. Voici ses colonnes :
- metier : le métier, en texte
- jours_teletravail : un nombre par semaine ; vide veut dire zéro jour
- entree : une date
- sortie : une date ; vide si la personne est toujours là
- motif : « démission », ou un autre motif de départ
But : comparer chaque trimestre le taux de démission sur site et en télétravail.
N'écris pas de code. Donne un plan en cinq étapes au plus.
Termine par la liste des choix que tu as faits à ma place.
```

## 2. La première étape

```text
J'ai un tableau pandas nommé salaries, une ligne par salarié. Voici ses colonnes :
- metier : le métier, en texte
- jours_teletravail : un nombre par semaine ; vide veut dire zéro jour
- entree : une date
- sortie : une date ; vide si la personne est toujours là
- motif : « démission », ou un autre motif de départ
Mes décisions :
- présents : entrés avant la date debut, et pas encore sortis ce jour-là
- groupe : « télétravail » dès un jour par semaine, « sur site » sinon
- démissions : motif « démission », jusqu'à la date fin comprise
- taux : démissions pour 100 présents, arrondi à une décimale
Écris deux fonctions courtes, sans rien d'autre, en lignes de 100 signes au plus :
1. preparer(salaries, debut, fin) rend les présents, avec deux colonnes de plus : groupe et demission (vrai ou faux)
2. taux(salaries, debut, fin) rend un dictionnaire de nombres Python (float) : {"sur site": ..., "télétravail": ...}
```

## 3. La deuxième étape

```text
J'ai déjà une fonction pandas, preparer(salaries, debut, fin).
Elle rend un tableau, une ligne par salarié présent, avec les colonnes metier, groupe (« sur site » ou « télétravail ») et demission (vrai ou faux).
Écris une seule fonction, taux_a_metier_egal(salaries, debut, fin), qui appelle preparer, en lignes de 100 signes au plus :
- le taux de démission de chaque métier, dans chaque groupe
- puis la moyenne de ces taux, où chaque métier pèse sa part de l'effectif total, la même pour les deux groupes
Elle rend un dictionnaire de nombres Python (float), en pour cent, arrondi à une décimale : {"sur site": ..., "télétravail": ...}
```

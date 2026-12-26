# Donavive : à combien de personnes écrire ?

*Client fictif, projet de formation. Données fabriquées pour l’exercice.*

**La question.** Deux associations fusionnent, chacune avec son fichier de donateurs. Combien d’enveloppes commander pour l’appel de fin d’année, sans écrire deux fois à la même personne ?

**Ma réponse.** En commander 10 789, et non 12 002.

**Le résultat.** Les deux fichiers comptent 12 752 fiches, mais 11 462 personnes. Une fois retirés les refus et les adresses manquantes, il reste 10 789 enveloppes. Sans réunir les fiches d’une même personne, on en aurait commandé 12 002. Il en faut donc 1 213 de moins, soit 1 431 € d’impression et de timbres.

**La limite.** 18 paires de fiches restent à relire avec l’association. Et une personne qui a déménagé sans le dire peut encore recevoir deux lettres.

Le détail : [le script](nettoyage.py) et [le journal, étape par étape](journal.csv).

## Refaire le calcul

Dans ce dossier, avec [uv](https://docs.astral.sh/uv/) installé :

```bash
uv run --with pandas nettoyage.py
```

La dernière ligne affiche le nombre d’enveloppes.

## Ce que j’ai ajouté

Le corrigé de la formation ne voyait pas un fichier coupé en deux : il annonçait 7 949 enveloppes, sans alerte. Mon contrôle compare le nombre de fiches lues au nombre annoncé par l’association, et arrête tout s’ils diffèrent.

*Outils : Python, pandas.*

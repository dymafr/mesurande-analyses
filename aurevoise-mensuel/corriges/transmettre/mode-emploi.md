# Le rapport mensuel d'Aurevoise

Un classeur pour Hélène Vasseur, le 4 de chaque mois.
Une question ? Appelez : [votre nom, votre numéro].
Un mot du classeur vous échappe ? Cherchez-le dans dictionnaire.md.
Sur un autre ordinateur, il faut d'abord : MySQL, les trois fichiers du dossier couches, et .env.

## Chaque mois

1. Regardez dans le dossier exports. Pour avril, le fichier s'appelle agenda-2027-04.csv.
   Damien le dépose le 3.
2. Ouvrez un terminal dans le dossier aurevoise-mensuel.
3. Pour avril, tapez : uv run rapport.py 2027-04
   C'est le mois de l'export, pas le mois en cours.
   Vous devez lire « Contrôles passés », puis « Écrit : rapports/aurevoise-2027-04.xlsx ».
4. Ouvrez ce classeur dans Excel. Ses deux taux doivent être ceux du terminal, ou du journal.
   Enregistrez-le dans Excel.
5. Envoyez-le à Hélène.

## Pannes connues

Cherchez ici un mot des dernières lignes affichées.
Vous ne trouvez pas ? N'envoyez rien, et appelez le numéro écrit en haut.

« n'est pas dans le dossier » : le mois est faux, ou l'export n'est pas arrivé.
   Relisez le mois, puis demandez l'export à Damien.
« n'est pas écrit » : l'export est incomplet, ou ce n'est pas le bon.
   Envoyez les lignes affichées à Damien. Rien à Hélène.
« 2003 » : MySQL est arrêté.
   Démarrez-le, puis relancez le script.
   Pour le démarrer, tapez : sudo systemctl start mysql
« 1045 » : le mot de passe du fichier .env est refusé.
   Corrigez-le dans ce fichier, et nulle part ailleurs.
« Permission denied » : le classeur est resté ouvert dans Excel.
   Fermez-le, puis relancez le script.

## Ce qui se lance tout seul

Le 4 du mois, à 7 h, l'ordinateur lance le script. Il n'envoie rien.
Ce matin-là, ou le lundi si le 4 tombe un week-end, ouvrez journal.txt et allez à la fin.
- La date du 4, « Contrôles passés », puis « Écrit » : passez à l'étape 4.
- La date du 4, et un autre message : cherchez-le dans les pannes connues.
- Pas de ligne datée du 4 : l'ordinateur était éteint. Reprenez à l'étape 1.

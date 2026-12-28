# mesurande-analyses

Les dossiers d’analyse de Mesurande, un cabinet d’études de données imaginaire. Un dossier par client, et un dossier `trousse` pour les modèles qui servent à toutes les missions.

| Dossier | Client | Question |
| --- | --- | --- |
| `faire-le-point` | exercices | Êtes-vous prêt à commencer ? |
| `exemple-reliandre` | atelier de reliure | Un dossier terminé, à lire à l’envers |
| `aurevoise` | centres de radiologie | Combien nous coûtent les rendez-vous manqués ? |
| `aurevoise-mensuel` | les mêmes centres, chaque mois | Un tableau de bord et une analyse qui se refait chaque mois |
| `sauvelande` | jardinerie en ligne | Trois chiffres d’affaires : lequel est le bon ? |
| `donavive` | association | Deux fichiers de donateurs à réunir : combien de personnes ? |
| `cyclovoise` | association d’usagers du vélo | Rouler est-il plus dangereux ? |
| `tarnelis` | école de musique par abonnement | Les abonnés partent-ils plus vite qu’avant ? |
| `rochevalde` | villages vacances | La satisfaction baisse-t-elle, et chez qui ? |
| `billevoise` | billetterie de spectacles | Le nouveau parcours d’achat est-il meilleur ? |
| `ormelande` | communauté de communes | Les travaux ont-ils fait baisser le gaz ? |
| `gustalie` | restauration scolaire | Combien de repas préparer demain ? |
| `trajelune` | livraison de colis | Où envoyer le chauffeur de renfort ce matin ? |
| `cormevane` | location de matériel | Quels clients nous coûtent plus qu’ils ne rapportent ? |
| `belvarenne` | magasins d’alimentation | Quels risques reviennent, et dans quels rayons ? |
| `mutalune` | ressources humaines | Le télétravail fait-il démissionner ? |
| `escalvoise` | association de consommateurs | Peut-on boire l’eau du robinet chez nous ? |
| `metier` | votre candidature | Quels projets montrer, et comment réussir un test technique ? |

Dans chaque dossier de client : `demande` (les messages du client, à lire dans l’ordre) et `donnees` (les fichiers reçus).

Les corrigés de chaque mission sont sur une branche à part du dépôt, dans un dossier `corriges`. Ouvrez-les après avoir essayé. Escalvoise n’en a pas : c’est votre projet, sur votre département.

## Préparer votre poste

1. Installez [uv](https://docs.astral.sh/uv/), puis lancez `uv sync` dans ce dossier.
2. Copiez `.env.exemple` en `.env` et complétez-le avec les accès de votre serveur MySQL.
3. Chargez la base de Sauvelande dans MySQL : `mysql -u root -p --commands -e "source sauvelande/donnees/sauvelande.sql"`. Faites de même pour celle de Tarnelis, avec `tarnelis/donnees/tarnelis.sql`.
4. Lancez `uv run verifier.py` : chaque ligne doit afficher « OK ».

Vous pouvez publier votre travail sur ces missions, avec les données fabriquées qu’il utilise, si la page porte la mention « Client fictif, projet de formation ». Les données réelles (Cyclovoise, Belvarenne, Escalvoise, météo d’Ormelande, calendrier de Gustalie) gardent leur propre licence : voir le fichier `SOURCE.md` de chaque dossier.

Toutes les personnes et toutes les entreprises de ces dossiers sont imaginaires. Leurs données sont fabriquées pour l’exercice, sauf celles de Cyclovoise, de Belvarenne et d’Escalvoise, la météo d’Ormelande et le calendrier scolaire de Gustalie, publics et réels.

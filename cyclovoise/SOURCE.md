# D'où viennent ces données

Copie prise le 24 décembre 2026. Les chiffres publiés ensuite par les producteurs peuvent être différents.

| Données | Producteur | Mise à jour | Licence |
| --- | --- | --- | --- |
| [Bases de données annuelles des accidents corporels de la circulation routière, années de 2005 à 2025](https://www.data.gouv.fr/datasets/bases-de-donnees-annuelles-des-accidents-corporels-de-la-circulation-routiere-annees-de-2005-a-2025) | ministère de l'Intérieur, Observatoire national interministériel de la sécurité routière | 1er décembre 2026 | Licence Ouverte |
| [Comptages vélos (pas journalier)](https://www.data.gouv.fr/datasets/comptages-velos-pas-journalier) | département des Hauts-de-Seine | 23 décembre 2026 | Licence Ouverte |
| [Estimation de la population au 1er janvier 2026, séries par département, sexe et âge](https://www.insee.fr/fr/statistiques/8721456) | Insee | 13 janvier 2026 ; dernières années provisoires | Licence Ouverte 2.0 |

L'adresse, la date et la taille de chacun des 84 fichiers d'accidents sont dans `donnees/telechargements.csv`.

Total publié auquel comparer nos comptes : [La sécurité routière en France, bilan de l'année 2025](https://www.onisr.securite-routiere.gouv.fr/sites/default/files/2026-09/Bilan%20SR%202025_Publication_14.09.2026.pdf), Observatoire national interministériel de la sécurité routière, page 96 (page 98 du fichier).

## Ce que nous avons retiré

- **Accidents** : tous ceux où ne figure aucun vélo (`catv` 1 ou 80). Pour les autres, toutes les lignes sont là. On ne peut donc pas comparer ici le vélo à la voiture ou à la marche.
- **Ce qui situe précisément un accident** : le jour, l'heure, la commune, l'adresse, les coordonnées, le nom de la voie et la borne (`jour`, `hrmn`, `com`, `adr`, `gps`, `lat`, `long`, `voie`, `v1`, `v2`, `pr`, `pr1`). Nos questions n'en ont pas besoin, et une personne tuée ou blessée se reconnaît vite avec un lieu et une date.
- **Compteurs** : la position, la commune et le territoire (`geo_point_2d`, `Commune`, `Code INSEE`, `EPT`, `Code EPT`). Toutes les lignes sont là.
- **Population** : le classeur de l'Insee est réduit à deux territoires et aux années 2005 à 2026, hommes et femmes ensemble.

Aucune valeur n'est corrigée, aucun fichier ni aucune colonne n'est renommé. Le script est `reduire.py` ; il se relance sur les fichiers téléchargés.

Retirer ces colonnes ne rend pas les données anonymes : le numéro d'accident est celui du fichier public. N'essayez pas de reconnaître quelqu'un.

## Pour citer

Source : ministère de l'Intérieur (ONISR), accidents corporels de la circulation, mise à jour du 1er décembre 2026 ; département des Hauts-de-Seine, comptages vélos, 23 décembre 2026 ; Insee, estimations de population. Calculs Mesurande. Ces organismes n'ont ni relu ni approuvé ces calculs.

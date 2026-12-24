# Cyclovoise : les accidents, les compteurs et la population

Les noms des fichiers, les noms des colonnes et les codes sont ceux d'origine. La notice complète des accidents est dans `donnees/notice-des-accidents.pdf`. L'origine et la date de chaque fichier sont dans `SOURCE.md`.

## Les accidents : `donnees/accidents/`

Quatre fichiers par an, de 2005 à 2025. Le numéro de l'accident les relie. Nous n'avons gardé que les accidents où figure au moins un vélo.

| Fichier | Une ligne décrit | Colonnes utiles |
| --- | --- | --- |
| caractéristiques | les circonstances de l'accident | `an`, `mois`, `lum` (lumière), `agg` (en agglomération ou non), `dep` (département) |
| lieux | la route | `catr` (catégorie de route), `vosp` (voie réservée), `vma` (vitesse autorisée) |
| véhicules | un véhicule impliqué, vélo compris | `num_veh`, `id_vehicule`, `catv` (catégorie) |
| usagers | une personne impliquée, blessée ou non | `num_veh`, `id_vehicule`, `catu` (rôle), `grav` (gravité), `sexe`, `an_nais`, `trajet`, `secu` ou `secu1` à `secu3` (équipements) |

| Code | Valeurs |
| --- | --- |
| `catv` | 1 bicyclette, 80 vélo à assistance électrique, 50 trottinette et autres engins à moteur, 60 engins sans moteur, 7 voiture ; les autres sont dans la notice |
| `catu` | 1 conducteur, 2 passager, 3 piéton |
| `grav` | 1 indemne, 2 tué (dans les trente jours), 3 blessé hospitalisé (plus de vingt-quatre heures), 4 blessé léger |
| `agg` | 1 hors agglomération, 2 en agglomération |
| `lum` | 1 plein jour, 2 crépuscule ou aube, 3 nuit sans éclairage public, 4 nuit avec éclairage non allumé, 5 nuit avec éclairage allumé |
| `catr` | 1 autoroute, 2 route nationale, 3 route départementale, 4 voie communale, 7 route de métropole urbaine |
| `trajet` | 1 domicile et travail, 2 domicile et école, 3 courses, 4 usage professionnel, 5 promenade et loisirs, 9 autre, 0 ou -1 non renseigné |

## Les compteurs : `donnees/comptages/`

Une ligne donne le nombre de vélos vus par un compteur, un jour donné.

| Colonne | Ce qu'elle contient |
| --- | --- |
| `Identifiant`, `Compteur` | le numéro et le nom du compteur ; le nom commence par la commune, en trois lettres |
| `Date`, `Comptage` | le jour et le nombre de vélos |
| `Statut` | `raw` brut, `modified` modifié, `validated` validé, `deleted` supprimé |
| `Date d'installation` | la date d'installation du compteur |

## La population : `donnees/population.csv`

Une ligne donne la population au 1er janvier d'une année, pour un territoire (France métropolitaine ou Hauts-de-Seine) et une classe d'âge de cinq ans.

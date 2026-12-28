# Trajelune : les fichiers

| Fichier | Une ligne | Colonnes à connaître |
| --- | --- | --- |
| `agences.csv` | une agence | `agence` (le code), `ville` |
| `tournees.csv` | un camion, un jour | `jour`, `depart_prevu`, `depart_reel`, `colis_charges` |
| `colis.csv` | un colis dans une tournée | `heure_promise`, `heure_livraison` (vide si le colis n’a pas été remis), `statut` |
| `consultations.csv` | une ouverture de l’ancien tableau | `jour`, `heure`, `lecteur`, `secondes` |

`statut` vaut « livré », « absent » (destinataire absent, le colis revient) ou « refusé » (colis refusé). `trajelune.sql` contient les trois premières tables, pour MySQL.

# Cormevane : les exports de 2026

| Fichier | Une ligne | Colonnes à connaître |
| --- | --- | --- |
| `clients.csv` | un client | `activite`, `secteur`, `remise_pct` : la remise négociée |
| `factures.csv` | une facture | `prix_catalogue`, `montant_facture` : après remise, hors taxes |
| `livraisons.csv` | un arrêt du camion chez un client | `type` (livraison, reprise, échange), `urgence`, `km`, `volume_m3` |
| `incidents.csv` | un coût subi | `type` (casse non refacturée, relance, impayé), `cout` |
| `comptabilite-2026.csv` | un poste de l’année | `montant`, en euros |

Les fichiers sont séparés par des points-virgules, avec une virgule pour les décimales. Le matériel loué s’use : la comptabilité compte 41 % du prix catalogue pour l’usure et l’entretien.

Le coût des tournées s’estime au tarif du dépôt, sur chaque ligne de `livraisons.csv` : 1,05 € par kilomètre, 34 € par arrêt, et 45 € de plus pour une urgence.

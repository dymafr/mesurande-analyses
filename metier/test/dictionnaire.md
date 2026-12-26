# Locavelle : les tables

| Table | Une ligne | Colonnes à connaître |
| --- | --- | --- |
| `agences` | une agence | `ville` |
| `outils` | un modèle d’outil | `nom`, `categorie`, `prix_jour` |
| `clients` | un client | `type` (artisan ou particulier), `inscrit_le` |
| `locations` | une location | `debut`, `retour_prevu`, `retour`, `statut` (terminée, en cours, annulée), `montant` : le prix convenu |
| `paiements` | un paiement | `paye_le`, `montant` : la somme versée ce jour-là |

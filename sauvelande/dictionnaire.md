# Sauvelande : la base de la boutique

Fichier `donnees/sauvelande.sql`, à charger dans MySQL. Commandes du 1er octobre 2025 au 11 octobre 2026.

| Table | Ce qu’elle contient |
| --- | --- |
| `clients` | les comptes clients : date de création, type, département, note libre |
| `produits` | le catalogue : libellé, rayon, prix toutes taxes comprises, taux de TVA |
| `codes_promo` | les codes de réduction et leurs dates |
| `commandes` | les commandes : client, date et heure, statut (validée ou annulée), frais de port, code et remise |
| `lignes_commande` | les produits commandés : quantité, prix unitaire, colis |
| `livraisons` | les colis : date d’expédition, date de livraison, mode |
| `paiements` | les encaissements : date, moyen, montant |
| `retours` | les produits renvoyés : quantité, motif, montant et date du remboursement |

Tous les montants de la base sont en euros, toutes taxes comprises. La remise porte sur les produits, jamais sur le port. Le port et la remise suivent les taux de TVA des produits de la commande, en proportion de leur montant.

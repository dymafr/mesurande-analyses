# SQL : trois exercices

Écrivez chaque requête dans son fichier, `reponses/s1.sql`, `s2.sql` et `s3.sql`. Le correcteur l’exécute sur deux tables. Vous n’avez pas besoin de MySQL pour cet exercice.

| Table | Colonnes |
| --- | --- |
| `clients` | `client_id`, `type` (Hôtel, Restaurant, Boutique, Bureau) |
| `commandes` | `commande_id`, `client_id`, `agence`, `date_commande`, `montant` |

Écrivez les textes entre apostrophes simples : `'Dijon'`. L’ordre des lignes et le nom des colonnes ne comptent pas, mais l’ordre des colonnes compte.

## S1. Les clients sans commande

Affichez l’identifiant des clients qui n’ont passé aucune commande. Une colonne : `client_id`.

## S2. Les agences au-dessus de 10 000 €

Affichez les agences dont le total des commandes dépasse 10 000 €, avec ce total. Deux colonnes : l’agence, le total.

## S3. Le total de chaque client

Pour chaque client qui a commandé, affichez son identifiant, son type et le total de ses commandes. Trois colonnes, une seule ligne par client.

# Les corrigés, commentés

À lire après avoir essayé. Une autre façon de faire est bonne si elle donne le même résultat.

## Excel

**E1. Ramener un prix : 16 427 €, et 3 lignes sans prix.**

- En C2 de la feuille `Devis` : `=RECHERCHEX(A2:A32;Catalogue!A2:A13;Catalogue!C2:C13;"absent")`. La formule remplit toute la colonne.
- Votre Excel n’a pas RECHERCHEX ? Écrivez en C2 `=SIERREUR(RECHERCHEV(A2;Catalogue!$A$2:$C$13;3;FAUX);"absent")`, puis recopiez la formule jusqu’en C32.
- En F1 : `=SOMMEPROD(B2:B32;C2:C32)`. SOMMEPROD compte un texte pour zéro : les lignes marquées « absent » ne pèsent rien.
- En F2 : `=NB.SI(C2:C32;"absent")`.

Erreur fréquente : oublier le dernier argument de RECHERCHEX. Trois cellules affichent `#N/A`, et la somme aussi. Remplacer ces erreurs par un prix de zéro donne le bon total, mais cache les trois articles à signaler.

**E2. Totaliser par mois et par agence : 3 945 € pour Dijon en mars, 69 156 € en tout.**

Créez un tableau croisé dynamique à partir du tableau `Ventes` : les dates en lignes, groupées par mois, les agences en colonnes, la somme des montants en valeurs.

Erreur fréquente : le tableau croisé compte les lignes au lieu de les additionner. Vérifiez le titre, « Somme de Montant ».

**E3. Calculer une évolution et une part : 24,0 % et 19,7 %.**

- Évolution de Rouen : (13 594 − 10 963) ÷ 10 963. On divise par la valeur de départ, celle de 2025.
- Part de Rouen : 13 594 ÷ 69 156. On divise par le total de la même année.

Erreurs fréquentes : 19,4 % vient d’une division par la valeur de 2026 ; 16,5 % est la part de 2025.

## SQL

**S1. Les clients sans commande : C007, C016 et C021.** (`s1.sql`)

La jointure externe garde tous les clients. Ceux qui n’ont rien commandé ont un vide en face, que `IS NULL` retrouve. Avec une jointure simple, ils disparaissent avant même le filtre. `= NULL` ne trouve jamais rien.

**S2. Les agences au-dessus de 10 000 € : Angers, Dijon et Rouen.** (`s2.sql`)

`HAVING` filtre les totaux, une fois les lignes regroupées. `WHERE montant > 10000` cherche une seule commande de plus de 10 000 € : il n’y en a aucune, et la requête ne rend rien.

**S3. Le total de chaque client : 21 lignes.** (`s3.sql`)

On regroupe par client. Si l’on oublie `client_id` dans `GROUP BY`, on obtient le total des hôtels, pas celui de chaque hôtel.

Regrouper par `client_id` seul suffit dans MySQL quand cette colonne est la clé primaire de la table : elle ne correspond qu’à un seul type. Le correcteur utilise DuckDB, qui refuse cette écriture : citez les deux colonnes.

## Python

**P1. Nettoyer un montant.** (`p1.py`)

On retire le symbole et les espaces, puis la virgule devient un point, parce que `float` attend un point. Rendre le texte `"12.50"` ne suffit pas : on ne peut pas l’additionner.

**P2. Compter des mots.** (`p2.py`)

`compte.get(mot, 0)` rend zéro la première fois. Avec `compte[mot] += 1` tout seul, Python s’arrête sur `KeyError` au premier mot.

**P3. Lire un fichier sans ses lignes vides.** (`p3.py`)

Une ligne lue garde son retour à la ligne. Elle n’est donc jamais vide, tant qu’on ne l’a pas nettoyée avec `strip()`.

## Power BI

**B1. Relier les ventes et les produits : 18 040 € pour les suspensions.**

Un produit apparaît dans plusieurs ventes : la relation est de type un à plusieurs, de `Produits` (un) vers `Ventes` (plusieurs). Le filtre va dans le même sens. Sans relation, chaque famille affiche le total de toutes les ventes.

**B2. Écrire une mesure : 3,9 %.**

`Taux de retour = DIVIDE(SUM(Ventes[montant_retourne]); SUM(Ventes[montant]))`

On divise deux sommes. La moyenne des taux de chaque ligne donne 5,7 % : une petite vente y pèse autant qu’une grosse. Si votre Power BI est réglé en anglais, séparez les arguments par une virgule.

**B3. Filtrer une page : 13 172 €, et 4,2 % de retours en mars.**

Un seul segment sur `mois` agit sur tous les visuels de la page. Si l’un d’eux ne bouge pas, ouvrez Format, puis Modifier les interactions.

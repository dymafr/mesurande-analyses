# Power BI : trois exercices

Vous n’avez pas encore Power BI ? Laissez ces trois exercices de côté. Un seul projet s’en sert : vous pouvez commencer sans.

Importez les deux tableaux de `donnees/power-bi.xlsx` : `Ventes` et `Produits`. Écrivez vos réponses dans `reponses/valeurs.txt`.

## B1. Relier les ventes et les produits

Reliez les deux tables par `code_article`, puis affichez les ventes (`montant`) par famille de produits.

- Combien les suspensions ont-elles rapporté ? (`B1_suspensions`)

## B2. Écrire une mesure

`montant_retourne` donne la valeur des articles renvoyés par le client. Écrivez une mesure qui calcule le taux de retour : la valeur renvoyée, divisée par les ventes.

- Quel est le taux de retour des six mois, en pour cent ? (`B2_taux_retour`)

## B3. Filtrer une page

Sur une même page, placez les ventes, le taux de retour et un filtre (segment) sur la colonne `mois`. Choisissez `2026-03`.

- Combien valent les ventes de mars ? (`B3_montant_mars`)
- Quel est le taux de retour de mars, en pour cent ? (`B3_taux_mars`)

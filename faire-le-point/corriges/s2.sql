-- HAVING filtre les totaux, une fois les lignes regroupées. WHERE filtrerait chaque commande.
SELECT agence, SUM(montant) AS total
FROM commandes
GROUP BY agence
HAVING SUM(montant) > 10000;

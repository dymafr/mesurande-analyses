-- La requête reçue de l’assistant, à tester
SELECT r.rayon, SUM(l.quantite * l.prix_unitaire_ttc) AS montant
FROM commandes AS c
JOIN lignes_commande AS l ON l.commande_id = c.commande_id
JOIN produits AS r ON r.produit_id = l.produit_id
JOIN paiements AS p ON p.commande_id = c.commande_id
WHERE c.statut = 'validée'
  AND c.date_commande >= '2026-09-01' AND c.date_commande < '2026-10-01'
GROUP BY r.rayon
ORDER BY montant DESC;

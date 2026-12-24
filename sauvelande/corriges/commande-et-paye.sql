-- Commandes validées de septembre 2026 : produits commandés et argent reçu, TTC
WITH commandes_du_mois AS (
  SELECT commande_id
  FROM commandes
  WHERE statut = 'validée'
    AND date_commande >= '2026-09-01' AND date_commande < '2026-10-01'
),
produits_par_commande AS (
  SELECT commande_id, SUM(quantite * prix_unitaire_ttc) AS produits
  FROM lignes_commande
  GROUP BY commande_id
),
paye_par_commande AS (
  SELECT commande_id, SUM(montant) AS paye
  FROM paiements
  GROUP BY commande_id
)
SELECT COUNT(*) AS commandes, SUM(l.produits) AS produits, SUM(p.paye) AS paye
FROM commandes_du_mois AS c
JOIN produits_par_commande AS l ON l.commande_id = c.commande_id
LEFT JOIN paye_par_commande AS p ON p.commande_id = c.commande_id;

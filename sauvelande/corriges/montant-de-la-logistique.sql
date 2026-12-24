-- Chiffre d’affaires de la logistique, septembre 2026 : colis expédiés dans le mois, prix des produits TTC
WITH colis_de_septembre AS (
  SELECT livraison_id
  FROM livraisons
  WHERE date_expedition >= '2026-09-01' AND date_expedition < '2026-10-01'
),
montant_par_ligne AS (
  SELECT l.livraison_id, l.quantite * l.prix_unitaire_ttc AS montant_ligne
  FROM lignes_commande AS l
  JOIN colis_de_septembre AS c ON c.livraison_id = l.livraison_id
),
montant_par_colis AS (
  SELECT livraison_id, SUM(montant_ligne) AS montant_colis
  FROM montant_par_ligne
  GROUP BY livraison_id
)
SELECT COUNT(*) AS colis, SUM(montant_colis) AS total
FROM montant_par_colis;

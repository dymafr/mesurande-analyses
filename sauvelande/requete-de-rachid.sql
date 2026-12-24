-- La requête reçue, à réécrire
SELECT COUNT(*) AS colis, SUM(montant_colis) AS total
FROM (
  SELECT livraison_id, SUM(montant_ligne) AS montant_colis
  FROM (
    SELECT l.livraison_id, l.quantite * l.prix_unitaire_ttc AS montant_ligne
    FROM lignes_commande AS l
    JOIN (
      SELECT livraison_id
      FROM livraisons
      WHERE date_expedition >= '2026-09-01' AND date_expedition < '2026-10-01'
    ) AS a ON a.livraison_id = l.livraison_id
  ) AS b
  GROUP BY livraison_id
) AS c;

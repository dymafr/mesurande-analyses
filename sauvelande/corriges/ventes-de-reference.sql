-- Ventes de Sauvelande, une ligne par vente, hors taxes.
-- Définition validée par Bastien Orcel, en vigueur le 1er novembre 2026.
CREATE OR REPLACE VIEW ventes_de_reference AS
WITH produits_par_commande AS (
  SELECT l.commande_id,
    SUM(l.quantite * l.prix_unitaire_ttc) AS ttc,
    SUM(l.quantite * l.prix_unitaire_ttc / (1 + p.taux_tva / 100)) AS ht
  FROM lignes_commande AS l
  JOIN produits AS p ON p.produit_id = l.produit_id
  GROUP BY l.commande_id
)
SELECT c.commande_id, c.date_commande,
  ROUND((m.ttc + c.frais_port_ttc - c.remise_ttc) * m.ht / m.ttc, 2) AS vente_ht
FROM commandes AS c
JOIN produits_par_commande AS m ON m.commande_id = c.commande_id
JOIN clients AS k ON k.client_id = c.client_id
WHERE c.statut = 'validée'
  AND COALESCE(k.note, '') <> 'essai du site';

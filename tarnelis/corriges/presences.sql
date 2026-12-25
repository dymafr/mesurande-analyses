-- Tarnelis : une ligne par personne et par mois de présence.
-- Présente : l'échéance du mois est payée ou en pause. Règle validée par Nora Belkacem.
CREATE OR REPLACE VIEW presences AS
SELECT a.abonne_id, e.mois
FROM echeances AS e
JOIN abonnements AS a ON a.abonnement_id = e.abonnement_id
WHERE e.statut IN ('payée', 'en pause');

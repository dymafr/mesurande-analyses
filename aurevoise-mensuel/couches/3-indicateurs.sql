-- Aurevoise, couche 3 : indicateurs.
SET NAMES utf8mb4;
CREATE DATABASE IF NOT EXISTS aurevoise_indicateurs;

-- La définition : une ligne par patient attendu.
CREATE OR REPLACE VIEW aurevoise_indicateurs.attendus AS
SELECT mois, n_rdv, centre, date_rdv,
  statut = 'Absent' AS absent,
  statut = 'Annulé' AS annule_tard
FROM aurevoise_nettoye.rendez_vous
WHERE statut IN ('Honoré', 'Absent', 'Retard, non pris')
   OR (statut IN ('Annulé', 'Déplacé')
       AND DATEDIFF(date_rdv, date_statut) <= 1);

-- Le rapport : une ligne par mois.
CREATE OR REPLACE VIEW aurevoise_indicateurs.par_mois AS
SELECT mois, COUNT(*) AS attendus,
  SUM(absent) AS absents,
  ROUND(100 * SUM(absent) / COUNT(*), 1) AS pct_absents,
  SUM(annule_tard) AS annules_tard,
  ROUND(100 * SUM(annule_tard) / COUNT(*), 1) AS pct_annules_tard
FROM aurevoise_indicateurs.attendus
GROUP BY mois;

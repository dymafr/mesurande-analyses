-- Aurevoise, couche 2 : nettoyé. Une ligne par rendez-vous du mois.
SET NAMES utf8mb4;
CREATE DATABASE IF NOT EXISTS aurevoise_nettoye;

CREATE OR REPLACE VIEW aurevoise_nettoye.rendez_vous AS
SELECT DISTINCT
  mois_export AS mois, n_rdv, centre,
  CAST(date_rdv AS DATE) AS date_rdv,
  NULLIF(statut, '') AS statut,
  CASE WHEN date_statut <> '' THEN CAST(date_statut AS DATE) END AS date_statut
FROM aurevoise_brut.agenda
WHERE centre <> 'TEST'
  AND LEFT(date_rdv, 7) = mois_export;

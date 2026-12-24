CREATE OR REPLACE VIEW caracteristiques AS
SELECT coalesce(Num_Acc, Accident_Id) AS accident, filename[-8:-5]::INT AS annee,
       mois::INT AS mois, dep, agg::INT AS agg, lum::INT AS lum
FROM read_csv('donnees/accidents/car*.csv', union_by_name=true, all_varchar=true, filename=true);

CREATE OR REPLACE VIEW cyclistes AS
SELECT c.annee, c.accident, c.mois, c.dep, c.agg, c.lum, v.catv::INT AS catv, u.grav::INT AS grav,
       u.sexe::INT AS sexe, u.trajet::INT AS trajet, c.annee - nullif(trim(u.an_nais), '')::INT AS age
FROM read_csv('donnees/accidents/usagers*.csv', union_by_name=true, all_varchar=true) AS u
JOIN read_csv('donnees/accidents/vehicules*.csv', union_by_name=true, all_varchar=true) AS v
  ON v.Num_Acc = u.Num_Acc AND v.num_veh = u.num_veh
 AND v.id_vehicule IS NOT DISTINCT FROM u.id_vehicule
JOIN caracteristiques AS c ON c.accident = u.Num_Acc
WHERE v.catv::INT IN (1, 80) AND u.catu::INT IN (1, 2)
  AND c.dep NOT LIKE '97%' AND c.dep NOT LIKE '98%';

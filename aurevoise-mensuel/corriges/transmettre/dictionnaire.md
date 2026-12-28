# Aurevoise : les mots du rapport

## Dans le classeur

| Mot | Ce qu'il compte |
| --- | --- |
| Patients attendus | rendez-vous du mois honorés, absents, arrivés trop tard, annulés ou déplacés tard |
| Absents | patients attendus dont le statut est « Absent » |
| Annulations tardives | rendez-vous annulés la veille ou le jour même |
| Taux d'absents | absents divisés par patients attendus |
| Taux d'annulations | annulations tardives divisées par patients attendus |
| pt | point : la différence entre deux pourcentages |

La règle est écrite dans couches/3-indicateurs.sql, vue attendus. Nulle part ailleurs.

## Dans l'export

| Colonne | Ce qu'elle contient |
| --- | --- |
| n_rdv | numéro du rendez-vous |
| centre | Centre, Nord, Rives, Forêt ou Plateau |
| examen | Radiographie, Échographie, Mammographie, Scanner ou IRM |
| date_prise | jour où le rendez-vous a été pris |
| date_rdv, heure_rdv | jour et heure du rendez-vous |
| duree_min | durée prévue, en minutes |
| canal | Téléphone, Internet ou Accueil |
| statut | Honoré, Absent, Annulé, Déplacé, « Retard, non pris », À venir, ou vide |
| date_statut | jour où ce statut a été enregistré |

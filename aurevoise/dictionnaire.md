# Aurevoise : l’export de l’agenda

Fichier `donnees/agenda-janvier-septembre-2026.xlsx`, feuille « Agenda », une ligne par rendez-vous. Aucun nom de patient.

| Colonne | Ce qu’elle contient |
| --- | --- |
| `n_rdv` | numéro du rendez-vous dans le logiciel |
| `centre` | Centre, Nord, Rives, Forêt ou Plateau |
| `examen` | Radiographie, Échographie, Mammographie, Scanner ou IRM |
| `date_prise` | jour où le rendez-vous a été pris |
| `date_rdv`, `heure_rdv` | jour et heure du rendez-vous |
| `duree_min` | durée prévue, en minutes |
| `canal` | Téléphone, Internet ou Accueil |
| `statut` | Honoré, Absent, Annulé, Déplacé, « Retard, non pris », À venir |
| `date_statut` | jour où ce statut a été enregistré |

Un rendez-vous déplacé garde sa ligne ; le nouveau rendez-vous en a une autre.

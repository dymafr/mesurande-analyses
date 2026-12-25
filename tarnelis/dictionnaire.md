# Tarnelis : la base des abonnements

Fichier `donnees/tarnelis.sql`, à charger dans MySQL. Tout ce qui s’est passé depuis l’ouverture de l’école, le 1er janvier 2024, jusqu’au 31 décembre 2026.

| Table | Ce qu’elle contient |
| --- | --- |
| `abonnes` | une ligne par personne : date d’inscription, instrument, canal |
| `abonnements` | une ligne par contrat : formule, offre, début, date de la demande de résiliation, fin, motif |
| `echeances` | une ligne par contrat et par mois : statut (payée, en pause ou impayée) et montant en euros |
| `offres` | les offres commerciales et leur date de lancement |

- **Mois** : une échéance porte la date du premier jour de son mois. Le mois commencé est dû en entier.
- **Résiliation** : demandée jusqu’au 24, elle prend effet à la fin du mois ; à partir du 25, à la fin du mois suivant. La colonne `fin` peut donc tomber après le 31 décembre 2026.
- **Pause** : trois mois au plus, sans rien payer. Le contrat continue.
- **Impayé** : après deux échéances impayées, l’école ferme le contrat, avec le motif « Impayés ».
- **Changement de formule** : l’ancien contrat est fermé, un nouveau s’ouvre le mois suivant.
- **Offre TROIS9** : les trois premiers mois à 9 €, puis le prix de la formule.

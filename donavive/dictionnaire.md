# Donavive : les deux fichiers de donateurs

Une ligne est une fiche de donateur, au 31 octobre 2026. Chaque association avait son logiciel.

| Passelune | Vivelande | Ce que contient la colonne |
| --- | --- | --- |
| `Numéro` | `id` | le numéro de la fiche dans le logiciel d'origine |
| `Civilité` | (absente) | Mme ou M. |
| `Nom`, `Prénom` | `nom`, `prenom` | l'identité, telle qu'elle a été saisie |
| `Adresse`, `Code postal`, `Ville` | `adresse`, `cp`, `ville` | l'adresse postale |
| `Courriel` | `email` | l'adresse électronique, quand la personne l'a donnée |
| `Naissance` | `naissance` | l'année de naissance, facultative |
| `Dernier don` | `date_don` | la date du dernier don ; vide si la personne n'a jamais donné |
| `Montant` | `montant` | le montant du dernier don, en euros ; 0 pour un don en nature (vêtements, matériel) |
| `Canal` | `origine` | comment ce don est arrivé : courrier, site, collecte dans la rue |
| `Ne plus écrire` | `opposition` | oui, ou 1, quand la personne a demandé de ne plus recevoir de courrier |

Personnes, adresses et courriels sont fabriqués pour l'exercice.

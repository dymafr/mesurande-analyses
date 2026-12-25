# Rochevalde : séjours et enquête de satisfaction

Vingt-quatre villages vacances, deux saisons complètes, d’avril à octobre : 2025 et 2026.

| Fichier | Ce qu’il contient |
| --- | --- |
| `donnees/villages.csv` | une ligne par village : numéro, nom, milieu (mer, montagne ou campagne) |
| `donnees/sejours.csv` | une ligne par séjour, que le client ait répondu ou non : saison, village, type de séjour, date d’arrivée, nuits, personnes |
| `donnees/reponses.csv` | une ligne par réponse à l’enquête : séjour, date de la réponse, note |

- **Note** : une seule question, « Quelle note donnez-vous à votre séjour ? », de 1 à 5.
- **Type de séjour** : `famille`, `couple` ou `groupe` (association, club, comité d’entreprise). Un groupe compte pour un séjour, et son responsable répond pour tous.
- **Une réponse au plus par séjour.** Un séjour sans réponse n’a pas de ligne dans `reponses.csv`.
- **Comment on répond** : en 2025, un carton remis à l’accueil le jour du départ. En 2026, un lien envoyé par SMS dans les jours qui suivent. La question n’a pas changé.

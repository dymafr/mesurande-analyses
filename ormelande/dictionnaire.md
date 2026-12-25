# Ormelande : bâtiments, factures de gaz et météo

Soixante bâtiments publics chauffés au gaz. Trois saisons complètes, du 1er juillet au 30 juin : 2023-2024, 2024-2025 et 2025-2026. Les travaux ont eu lieu pendant l’été 2025.

| Fichier | Ce qu’il contient |
| --- | --- |
| `donnees/batiments.csv` | une ligne par bâtiment : nom, usage, surface en m², année de construction, heures d’ouverture par semaine, nombre d’extincteurs, rénové ou non pendant l’été 2025 |
| `donnees/factures.csv` | une ligne par facture : bâtiment, dates, consommation en kWh, montant en euros, taxes comprises |
| `donnees/meteo-orleans.csv` | une ligne par jour : températures la plus basse et la plus haute, en degrés |

- **date_debut et date_fin** : les dates des deux relevés du compteur. Le compteur est lu le matin : le jour de `date_debut` est compris dans la facture, celui de `date_fin` appartient à la suivante.
- **Relevés** : tous les compteurs sont lus le 1er juillet. Entre deux, les dates changent d’un bâtiment à l’autre.
- **Gymnase Acacias** : fermé depuis le lundi 12 janvier 2026, après un dégât des eaux. Son chauffage est resté en veille, contre le gel.
- **Prix** : le contrat change chaque 1er juillet. Le prix du kWh a baissé deux années de suite.
- **Surface** : elle n’a changé dans aucun bâtiment.
- La météo est celle, réelle, de la station d’Orléans : voir `SOURCE.md`.

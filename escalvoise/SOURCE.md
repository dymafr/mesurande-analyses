# D’où viennent ces données

| Données | Producteur | Mise à jour | Licence |
| --- | --- | --- | --- |
| [Résultats du contrôle sanitaire de l’eau distribuée commune par commune](https://www.data.gouv.fr/datasets/resultats-du-controle-sanitaire-de-leau-distribuee-commune-par-commune), fichier `dis-2025-dept.zip` | ministère chargé de la Santé, agences régionales de santé | 10 juillet 2026 | Licence Ouverte 2.0 |

`preparer.py` prend dans l’archive de l’année 2025, la dernière complète, les fichiers du département que vous choisissez. Si le producteur la remplace, vos nombres peuvent changer : notez la date de votre copie.

## Ce que le script retire

- Le département, qui est le même partout : `cddept`.
- Les organismes qui gèrent, exploitent ou possèdent les réseaux : `ugelib`, `distrlib`, `moalib`. La question porte sur l’eau, pas sur eux.

Aucune valeur n’est corrigée, aucune colonne n’est renommée. La liste des communes est réduite aux réseaux du département.

## Pour citer

Source : ministère chargé de la Santé, contrôle sanitaire de l’eau distribuée, année 2025, mise à jour du 10 juillet 2026. Calculs de l’auteur. Le ministère n’a ni relu ni approuvé ces calculs.

## Ce que ces données ne permettent pas

Elles ne remplacent pas un avis sanitaire. Pour savoir si l’eau d’une commune peut être bue aujourd’hui, on lit la conclusion officielle du dernier prélèvement et les consignes de la mairie ou de l’agence régionale de santé.

# Dictionnaire

Un **réseau** (« unité de distribution ») est un ensemble de tuyaux où l’eau est considérée comme la même partout. Ce n’est pas une commune : un réseau peut en servir plusieurs, une commune peut avoir plusieurs réseaux.

## `prelevements.csv` : une ligne par prélèvement et par réseau concerné

| Colonne | Sens |
| --- | --- |
| `cdreseau` | numéro du réseau |
| `inseecommuneprinc`, `nomcommuneprinc` | commune où l’eau a été prélevée |
| `cdreseauamont`, `nomreseauamont`, `pourcentdebit` | remplis si l’eau a été prélevée avant ce réseau (captage, station, ou autre réseau qui l’alimente) ; vides si elle a été prélevée sur ce réseau. Un même prélèvement peut avoir les deux sortes de lignes |
| `referenceprel` | numéro du prélèvement |
| `dateprel`, `heureprel` | date et heure |
| `conclusionprel` | conclusion officielle de l’agence régionale de santé |
| `plvconformitebacterio`, `plvconformitechimique` | respect des **limites** de qualité : `C` conforme, `N` non conforme, `D` conforme dans le cadre d’une dérogation, `S` sans objet (non mesuré), vide : non rempli |
| `plvconformitereferencebact`, `plvconformitereferencechim` | même chose pour les **références** de qualité |

Une **limite** protège la santé. Une **référence** signale un défaut de fonctionnement ou de confort : goût, couleur, dépôt, traitement à vérifier.

## `resultats.csv` : une ligne par mesure

| Colonne | Sens |
| --- | --- |
| `referenceprel` | numéro du prélèvement |
| `cdparametresiseeaux`, `libminparametre` | code et nom de ce qui est mesuré |
| `qualitparam` | `O` si le résultat est un mot (« Aspect normal »), `N` si c’est un nombre |
| `rqana` | résultat, tel que le laboratoire l’écrit : `12,4`, `<0,02`, `>300` |
| `valtraduite` | le même résultat en nombre |
| `cdunitereferencesiseeaux` | unité |
| `limitequal`, `refqual` | limite ou référence de qualité, si elle existe |

## `reseaux-communes.csv` : quelles communes, quel réseau

| Colonne | Sens |
| --- | --- |
| `inseecommune`, `nomcommune`, `quartier` | commune, et partie de la commune |
| `cdreseau`, `nomreseau` | réseau |
| `debutalim` | date de début |

# Python : trois exercices

Chaque fichier de `reponses` contient une fonction à compléter. Remplacez `return None` par votre code. Le correcteur appelle la fonction avec plusieurs valeurs, dont certaines ne sont pas dans l’énoncé.

## P1. Nettoyer un montant (`p1.py`)

`nettoyer_montant(texte)` reçoit un montant écrit à la française et rend un nombre à virgule (`float`).

| Texte reçu | Nombre rendu |
| --- | --- |
| `"12,50 €"` | `12.5` |
| `"8 €"` | `8.0` |
| `"1 250,90 €"` | `1250.9` |

## P2. Compter des mots (`p2.py`)

`compter_mots(mots)` reçoit une liste de mots et rend un dictionnaire : chaque mot, avec le nombre de fois où il apparaît.

`compter_mots(["lampe", "abîmée", "lampe"])` rend `{"lampe": 2, "abîmée": 1}`.

## P3. Lire un fichier sans ses lignes vides (`p3.py`)

`lire_lignes(chemin)` ouvre un fichier texte (encodage UTF-8) et rend la liste de ses lignes, sans les lignes vides et sans le retour à la ligne final. Une ligne qui ne contient que des espaces est vide.

Essayez avec `donnees/avis.txt`, qui contient huit avis de clients.

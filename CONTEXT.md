# IZOPROD - la chaîne de travail

En une ligne : une demande arrive, on la modifie à la source, on contrôle, on publie.

| Étape | Rôle |
|---|---|
| `01_modifier` | changer la source et régénérer le site |
| `02_controler` | vérifier les pages et regarder le rendu |
| `03_publier` | envoyer sur GitHub et vérifier en ligne |

Référence (stable) : `_shared/`. Produit (refait à chaque passage) : les pages HTML, `de/`, `sitemap.xml` et `robots.txt` à la racine.

L'état se lit dans git : des fichiers modifiés = changement en cours ; un dépôt propre et `_tools/live.py` en `pass` = tout est en ligne.

## Règle ICM volontairement non suivie

Les étapes n'ont pas de dossier `output/` : leur sortie est le site lui-même, à la racine, parce que GitHub Pages publie la racine de la branche `main`.

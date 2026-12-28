# IZOPROD - site portfolio

Le site public d'IZOPROD (photo et film, Allemagne) et tout ce qu'il faut pour le modifier. Il en sort : https://izoproduction.pages.dev/

## Where things live

| Dossier | Contenu |
|---|---|
| `stages/` | le travail, dans l'ordre : modifier, contrôler, publier |
| `_shared/` | la référence stable : contenu, marque, hébergement |
| `_tools/` | les scripts appelés par les étapes |
| `assets/` | style, interactions et icône du site (modifiés à la main) |
| `*.html`, `de/`, `sitemap.xml`, `robots.txt` | le site généré, anglais à la racine et allemand dans `de/` : ne jamais le modifier à la main |

## Route by what just happened

| Si | Aller à | S'arrêter à |
|---|---|---|
| on demande un changement (texte, photo, style) | [01_modifier](stages/01_modifier/CONTEXT.md) | le contrôle de l'étape |
| le changement est fait | [02_controler](stages/02_controler/CONTEXT.md) | le contrôle de l'étape |
| le contrôle est bon | [03_publier](stages/03_publier/CONTEXT.md) | le site en ligne vérifié |
| on demande l'état | `git status` puis `python -I _tools/live.py` | dire ce qui est en ligne |
| question sur l'adresse ou l'hébergement | [hebergement](_shared/hebergement.md) | la réponse |

## The one rule

Rien ne passe à l'étape suivante tant que le contrôle de la précédente n'est pas bon.

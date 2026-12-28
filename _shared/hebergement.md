# Hébergement - adresses et mise en ligne

| Adresse | Rôle |
|---|---|
| https://izoproduction.pages.dev/ | adresse principale (Cloudflare Pages, projet `izoproduction`) |
| https://bouhaddouerrdid-cpu.github.io/zackph-portfolio/ | copie (GitHub Pages, branche `main`, racine) |

- Un `git push` sur `main` met à jour la copie GitHub. Pour Cloudflare, c'est automatique une fois l'accès au dépôt donné (voir Dépannage).
- L'adresse principale est définie une seule fois pour les pages : `BASE` dans `_tools/build.py`. Pour un nom de domaine, la changer là et dans `_tools/check.py`, puis reconstruire.
- Google reçoit toujours l'adresse principale (lien canonique), même depuis la copie.
- Cloudflare ne publie que les pages, `sitemap.xml` et `assets/`, pas l'espace de travail.
- Photos et vidéos sont servies par `framerusercontent.com` : supprimer le site Framer pourrait les faire disparaître.

## Dépannage
- Cloudflare ne suit pas les push (constaté le 2026-12-28) : son application GitHub n'a pas accès à `zackph-portfolio`. Le propriétaire l'ajoute dans https://github.com/settings/installations, application Cloudflare, « Repository access ». En attendant, lancer la publication à la main : tableau de bord Cloudflare, ou API `POST /accounts/{id}/pages/projects/izoproduction/deployments` avec `branch=main`.
- Erreur 500 pendant la publication GitHub Pages : panne passagère. Relancer avec `git commit --allow-empty -m "Retry deploy"` puis `git push`.
- Ancienne version affichée : Ctrl + F5.

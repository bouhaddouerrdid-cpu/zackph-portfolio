# Hébergement - adresses et mise en ligne

| Adresse | Rôle |
|---|---|
| https://izoproduction.pages.dev/ | adresse principale (Cloudflare Pages, projet `izoproduction`) |
| https://bouhaddouerrdid-cpu.github.io/zackph-portfolio/ | copie (GitHub Pages, branche `main`, racine) |

- Un `git push` sur `main` met à jour les deux adresses automatiquement.
- L'adresse principale est définie une seule fois pour les pages : `BASE` dans `_tools/build.py`. Pour un nom de domaine, la changer là et dans `_tools/check.py`, puis reconstruire.
- Google reçoit toujours l'adresse principale (lien canonique), même depuis la copie.
- Cloudflare ne publie que les pages, `de/`, `sitemap.xml`, `robots.txt`, `_headers` (durée de cache et règles de sécurité : un nouveau service externe doit y être autorisé) et `assets/`, pas l'espace de travail. Un nouveau fichier public à la racine doit être ajouté à la commande de build du projet Cloudflare, sauf un `.html`.
- Les liens internes n'ont pas de `.html` (`film`, pas `film.html`) : Cloudflare redirige la forme `.html`.
- Photos et vidéos sont servies par `framerusercontent.com` : supprimer le site Framer pourrait les faire disparaître.

## Dépannage
- Cloudflare ne suit pas un push : vérifier que son application GitHub a accès à `zackph-portfolio` (https://github.com/settings/installations, « Repository access »). En attendant, lancer la publication à la main : tableau de bord Cloudflare, ou API `POST /accounts/{id}/pages/projects/izoproduction/deployments` avec `branch=main`.
- Erreur 500 pendant la publication GitHub Pages : panne passagère. Relancer avec `git commit --allow-empty -m "Retry deploy"` puis `git push`.
- Ancienne version affichée : Ctrl + F5.

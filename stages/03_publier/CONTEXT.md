# 03_publier - mettre en ligne et vérifier

One job: envoyer la version contrôlée et confirmer qu'elle est en ligne.

## Inputs
- Working (this run): le dépôt, une fois l'étape 02 validée
- Reference (every run): `../../_shared/hebergement.md`

Do NOT load: la source du site.

## Process
1. Run `git add -A`, puis `git commit -m "<ce qui change>"`, puis `git push`.
2. GitHub publie seul après le push. Si Cloudflare ne suit pas, lancer sa publication (Dépannage de la référence).
3. Run `python -I _tools/live.py`.

## Outputs
- le site en ligne

## Check
`live.py` affiche `pass` pour chaque adresse. En cas de `fail`, lire la section Dépannage de la référence.

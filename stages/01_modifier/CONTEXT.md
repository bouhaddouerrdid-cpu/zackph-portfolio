# 01_modifier - changer la source du site

One job: appliquer la demande à la source, puis régénérer les pages.

## Inputs
- Working (this run): la demande du client
- Reference (every run): `../../_shared/marque.md`
- Selon la demande, un seul de ces fichiers suffit en général :
  - photos, projets, vidéos, email, numéro WhatsApp, Instagram : `../../_shared/content.py`
  - textes de page, titres, SEO, structure : `../../_tools/build.py`
  - textes allemands : `../../_shared/de.py`
  - couleurs, tailles, mise en page : `../../assets/style.css`
  - animations et interactions : `../../assets/site.js`

Do NOT load: les fichiers `.html` de la racine, ils sont générés.

## Process
1. Si la demande peut se comprendre de deux façons, demander laquelle avant de modifier.
2. Modifier la source, sans rien ajouter qui n'a pas été demandé.
3. Si un texte anglais change, changer aussi sa ligne dans `_shared/de.py` : sans allemand, la construction s'arrête et nomme le texte.
4. Run `python -I _tools/build.py`.

## Outputs
- les pages `.html`, le dossier `de/`, `sitemap.xml` et `robots.txt` régénérés, à la racine

## Check
`git diff --stat` ne montre que des fichiers liés à la demande.

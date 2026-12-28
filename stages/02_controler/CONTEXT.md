# 02_controler - vérifier avant de publier

One job: prouver que les pages sont valides et que le rendu est bon.

## Inputs
- Working (this run): les pages `.html` à la racine
- Reference (every run): `../../_shared/marque.md`

Do NOT load: `../../_shared/content.py`, inutile pour contrôler.

## Process
1. Run `python -I _tools/check.py` : balises, liens, images, SEO, ancien nom.
2. Run `python -m http.server 8765` depuis la racine, dans un second terminal.
3. Run `powershell -File _tools/shoot.ps1 -Page index.html -Sel "#contact" -Out shot.png` pour la zone modifiée, puis avec `-W 390 -H 844` pour le téléphone.

## Outputs
- aucune : les captures sont temporaires et ignorées par git

## Check
`check.py` affiche `PROBLEMS: none`, et une personne ou un modèle regarde les deux captures : rien ne déborde, rien ne se chevauche.

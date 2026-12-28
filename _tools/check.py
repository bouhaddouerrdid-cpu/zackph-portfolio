"""Checks the built pages. Run from the repository root: python -I _tools/check.py"""
import sys, json, re, os
from html.parser import HTMLParser
from xml.dom import minidom
VOID = {"area","base","br","col","embed","hr","img","input","link","meta","source","track","wbr"}
site = sys.argv[1] if len(sys.argv) > 1 else "."; problems = []
BASE = "https://izoproduction.pages.dev/"
BANNED = re.compile(r"ZACK\.PH(?!_)")   # the old name; the Instagram handle @zack.ph_ stays
class P(HTMLParser):
    def __init__(s): super().__init__(); s.stack=[]; s.ids=[]; s.h1=0; s.imgs=[]; s.links=[]; s.title=None; s.intitle=False; s.desc=None; s.canon=None; s.ld=[]; s.inld=False; s.h1text=""; s.inh1=0; s.heads=[]; s.alts={}; s.lang=None
    def handle_starttag(s, t, a):
        a = dict(a)
        if "id" in a: s.ids.append(a["id"])
        if t == "h1": s.h1 += 1; s.inh1 = 1
        if re.fullmatch(r"h[1-6]", t): s.heads.append(int(t[1]))
        if t == "img": s.imgs.append(a)
        if t == "a" and "href" in a: s.links.append(a["href"])
        if t == "link" and a.get("rel") == "alternate" and "hreflang" in a: s.alts[a["hreflang"]] = a["href"]
        if t == "html": s.lang = a.get("lang")
        if t == "title": s.intitle = True
        if t == "meta" and a.get("name") == "description": s.desc = a.get("content")
        if t == "link" and a.get("rel") == "canonical": s.canon = a.get("href")
        if t == "script" and a.get("type") == "application/ld+json": s.inld = True
        if t not in VOID: s.stack.append(t)
    def handle_endtag(s, t):
        if t == "h1": s.inh1 = 0
        if t in VOID: return
        if not s.stack or s.stack[-1] != t: problems.append(f"{s.f}: unexpected </{t}> (open: {s.stack[-3:]})")
        else: s.stack.pop()
    def handle_data(s, d):
        if s.intitle: s.title = d; s.intitle = False
        if s.inld: s.ld.append(d); s.inld = False
        if s.inh1: s.h1text += d
files = [d + f for d in ("", "de/") for f in sorted(os.listdir(os.path.join(site, d))) if f.endswith(".html")]
alts = {}
titles = {}
for f in files:
    src = open(os.path.join(site, f), encoding="utf-8").read()
    if BANNED.search(src): problems.append(f"{f}: old name ZACK.PH still present")
    p = P(); p.f = f; p.feed(src)
    if p.stack: problems.append(f"{f}: unclosed {p.stack}")
    d = {i for i in p.ids if p.ids.count(i) > 1}
    if d: problems.append(f"{f}: duplicate ids {d}")
    if p.h1 != 1: problems.append(f"{f}: {p.h1} h1")
    for prev, cur in zip(p.heads, p.heads[1:]):
        if cur > prev + 1: problems.append(f"{f}: heading jumps h{prev}->h{cur}")
    for im in p.imgs:
        if "alt" not in im: problems.append(f"{f}: img without alt {im.get('src','')[-40:]}")
        if im.get("src") and ("width" not in im or "height" not in im): problems.append(f"{f}: img without size")
    for l in p.links:
        here = os.path.dirname(f)
        if l.startswith(BASE): l = l[len(BASE):]; here = ""
        if l.startswith(("http", "mailto:", "#")): continue
        path = l.split("#")[0]
        if path in ("", "./"): continue
        path = os.path.normpath(os.path.join(here, path)).replace(os.sep, "/")
        if path == ".": continue
        if os.path.isdir(os.path.join(site, path)): path += "/index"
        if path.endswith(".html"): problems.append(f"{f}: {l} redirects on Cloudflare, drop .html")
        if path and not os.path.splitext(path)[1]: path += ".html"
        if path and not os.path.exists(os.path.join(site, path)): problems.append(f"{f}: broken link {l}")
    if not f.endswith("404.html"):
        if not 30 <= len(p.title or "") <= 60: problems.append(f"{f}: title is {len(p.title or '')} characters, aim for 30-60")
        if not 110 <= len(p.desc or "") <= 160: problems.append(f"{f}: description is {len(p.desc or '')} characters, aim for 110-160")
        want = BASE + (f[:-10] if f.endswith("index.html") else f[:-5])
        if p.lang != ("de" if f.startswith("de/") else "en"): problems.append(f"{f}: lang is {p.lang}")
        if p.alts.get(p.lang) != want: problems.append(f"{f}: hreflang {p.lang} is {p.alts.get(p.lang)}, expected {want}")
        alts[want] = p.alts
        if p.canon != want: problems.append(f"{f}: canonical is {p.canon}, expected {want}")
        titles.setdefault(p.title, []).append(f); titles.setdefault(p.desc, []).append(f)
        videos = [d for d in map(json.loads, p.ld) if d.get("@type") == "VideoObject"]
        if src.count("<video") != len(videos): problems.append(f"{f}: {src.count('<video')} videos but {len(videos)} VideoObject")
        for v in videos:
            for k in ("name", "thumbnailUrl", "uploadDate"):
                if not v.get(k): problems.append(f"{f}: VideoObject without {k}")
    for blob in p.ld:
        try: json.loads(blob)
        except Exception as ex: problems.append(f"{f}: bad JSON-LD {ex}")
    print(f"{f:15} title={len(p.title or ''):3} desc={len(p.desc or ''):3} canon={p.canon} ld={len(p.ld)} h1='{p.h1text.strip()[:50]}'")
    print(f"{'':15} {p.title}")
try:
    doc = minidom.parse(os.path.join(site, "sitemap.xml")); print("sitemap urls", len(doc.getElementsByTagName("url")), "images", len(doc.getElementsByTagName("image:image")))
except Exception as ex: problems.append(f"sitemap: {ex}")
for page, langs in alts.items():
    if set(langs) != {"en", "de", "x-default"}: problems.append(f"{page}: hreflang {sorted(langs)}")
    for other in langs.values():
        if alts.get(other) != langs: problems.append(f"{page}: {other} does not link back")
problems += [f"same title or description on {v}" for v in titles.values() if len(v) > 1]
robots = os.path.join(site, "robots.txt")
if not os.path.exists(robots) or BASE + "sitemap.xml" not in open(robots, encoding="utf-8").read(): problems.append("robots.txt: missing, or without the sitemap")
print("PROBLEMS:", problems or "none")
sys.exit(1 if problems else 0)

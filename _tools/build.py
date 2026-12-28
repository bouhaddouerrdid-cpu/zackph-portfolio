"""Builds every page of the IZOPROD site. Run from the repository root: python _tools/build.py"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
sys.argv = [sys.argv[0], str(OUT)]
g = {"__file__": __file__}
exec((ROOT / "_shared" / "content.py").read_text(encoding="utf-8"), g)
exec((ROOT / "_shared" / "de.py").read_text(encoding="utf-8"), g)
globals().update({k: v for k, v in g.items() if not k.startswith("__")})
OUT = Path(sys.argv[1])

import hashlib
from datetime import date
from urllib.parse import quote

LANGS = ("en", "de")
LANG = "en"   # language of the page being built


def t(text):
    """The text in the language of the page. Stops the build when the German is missing."""
    if LANG == "en":
        return text
    if text not in DE:
        sys.exit(f"_shared/de.py has no German for: {text!r}")
    return DE[text]


g["tr"] = t


def address(slug="", lang=None):
    """Public path of a page: 'film' in English, 'de/film' in German."""
    return ("de/" if (lang or LANG) == "de" else "") + slug


WA_ICON = ('<svg class="wa-icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>')

# Per page: the button, and the first line of the message it prepares in WhatsApp.
ASK = {
    "home": ("Plan a shoot", "Hi Zakaria, I saw your portfolio and I'd like to plan a shoot."),
    "portrait": ("Plan a portrait shoot", "Hi Zakaria, I saw your portraits and I'd like to plan a portrait shoot."),
    "fashion": ("Plan a fashion shoot", "Hi Zakaria, I saw your fashion work and I'd like to plan a fashion shoot."),
    "cinematic": ("Plan a night shoot", "Hi Zakaria, I saw After Midnight and I'd like to plan a night shoot."),
    "brand": ("Plan a brand shoot", "Hi Zakaria, I saw your commercial work and I'd like to plan a shoot for my brand."),
    "film": ("Plan a film project", "Hi Zakaria, I saw your films and I'd like to plan a video project."),
}


def whatsapp(page):
    """WhatsApp link with a message ready to complete."""
    text = "\n".join([t(ASK[page][1]), "", t("Idea:"), t("Date:"), t("Place:")])
    return f"https://wa.me/{''.join(c for c in PHONE if c.isdigit())}?text={quote(text)}"


def ask_button(page):
    return (f'<a class="btn-wa" href="{whatsapp(page)}" target="_blank" rel="noopener">{WA_ICON}'
            f'<span>{t(ASK[page][0])}<span class="visually-hidden"> {t("on WhatsApp")}</span></span></a>')


def mailto():
    return f"mailto:{EMAIL}?subject={quote(t('Project enquiry'))}"


def asset_version(name):
    """Short content hash, appended to asset URLs so browsers fetch new versions after an update."""
    return hashlib.sha1((OUT / "assets" / name).read_bytes()).hexdigest()[:8]


CSS_V = asset_version("style.css")
JS_V = asset_version("site.js")

# Photos added on the Framer site since the first build (synced 2026-12-09).
NEW_HERO = ("9uP7JNfTYxFQbO3jyl6FgSuWa0.jpeg", 4000, 6000,
            "Woman with dark hair in a black coat and leather gloves leaning back in a car seat at night")
CARD_COVERS = {
    "portrait": ("8PKhQpruzPmkLIXiMoFa73WZThQ.jpg", 3821, 6795,
                 "Woman in a red jacket and long black skirt leaning back from a railing by the river"),
    "cinematic": ("Z3Q82CztZ5jKXcLd9J9uVPWnA.jpg", 4672, 7008,
                  "Woman in red strappy lingerie lying back on a red velvet sofa"),
    "film": ("8But5JYbeSg787jWfiesWlico0.jpeg", 4000, 6000,
             "Woman with dark hair in a black jacket in front of large illuminated letters"),
}
HERO_COVERS = {
    "brand": ("v5fy5jzzSCYEzYjNo6retsm5m64.jpg", 1869, 2802,
              "Man in white jeans and a white T-shirt jumping against a deep blue sky"),
    "film": ("zyCGz8JrlHtlajY5ekgpK8e3po.jpg", 1920, 1080, "Still from the film In Motion"),
}
FASHION += [
    ("1KxMC5UuqaNHFMOmgX2wWQJMOE.jpg", 2802, 4981,
     "Woman in patterned trousers and a cream jacket arching backwards on a wet city square"),
    ("exPoel2P8fCumxPboU83FdoTuvU.jpg", 3942, 7007,
     "Woman in denim shorts holding a white handbag, posing in front of a glass building"),
]

SLIDES = [NEW_HERO, HERO, PORTRAIT[0], FASHION[26], CINEMATIC[0], FASHION[0]]

FRAMES = [PORTRAIT[13], CINEMATIC[1], FASHION[4], PORTRAIT[9], CINEMATIC[7], FASHION[5],
          CINEMATIC[6], PORTRAIT[16], BRAND[13], FASHION[8], CINEMATIC[12], PORTRAIT[20]]


import json

# Main public address (Cloudflare Pages). Used for canonical URLs, social previews,
# structured data and the sitemap. The GitHub Pages copy points here too.
BASE = "https://izoproduction.pages.dev/"
STUDIO = "IZOPROD"
PERSON = {"@type": "Person", "@id": BASE + "#zakaria", "name": "Zakaria",
          "jobTitle": "Photographer and filmmaker",
          "url": BASE, "email": f"mailto:{EMAIL}", "telephone": PHONE.replace(" ", ""),
          "address": {"@type": "PostalAddress", "addressCountry": "DE"},
          "worksFor": {"@id": BASE + "#studio"},
          "knowsAbout": ["Portrait photography", "Fashion photography", "Cinematic photography",
                         "Commercial photography", "Product photography", "Music videos", "Short films"],
          "sameAs": [INSTAGRAM]}
ORG = {"@type": "Organization", "@id": BASE + "#studio", "name": STUDIO,
       "alternateName": "IZO Production", "url": BASE, "email": EMAIL, "telephone": PHONE.replace(" ", ""),
       "contactPoint": {"@type": "ContactPoint", "contactType": "bookings", "telephone": PHONE.replace(" ", ""),
                        "email": EMAIL},
       "logo": url("GSMKHMOrQF8o7cNlKEnWOIiOms.png", 1024), "sameAs": [INSTAGRAM]}


def main_src(p):
    """The address used in the img tag. Structured data and the sitemap must name the same one."""
    return url(p[0], 1024 if max(p[1], p[2]) > 1024 else None)


def image_ld(p):
    """Photo credit that Google Images can show under the picture."""
    return {"@type": "ImageObject", "contentUrl": main_src(p), "caption": t(p[3]),
            "creator": {"@type": "Person", "@id": PERSON["@id"], "name": "Zakaria"},
            "creditText": STUDIO, "copyrightNotice": f"\u00a9 {YEAR} {STUDIO}"}


def video_ld(v):
    src_, poster, name, dur, cap, day = v
    m, s = dur.split(":")
    return {"@context": "https://schema.org", "@type": "VideoObject", "name": f"{t(name)} | {STUDIO}",
            "description": t(cap), "inLanguage": LANG, "thumbnailUrl": [url(poster[0], 2048)], "contentUrl": src_,
            "uploadDate": f"{day}T12:00:00+02:00", "duration": f"PT{int(m)}M{int(s)}S",
            "creator": {"@type": "Person", "@id": PERSON["@id"], "name": "Zakaria", "url": BASE}}


def og_size(p):
    """Width and height of the 2048px version Framer serves for an image."""
    _, w, h, _ = p
    long = max(w, h)
    if long <= 2048:
        return w, h
    return round(w * 2048 / long), round(h * 2048 / long)


def alternates(slug):
    """Tells Google which pages are the same page in another language."""
    links = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{address(slug, l)}">\n' for l in LANGS)
    return links + f'<link rel="alternate" hreflang="x-default" href="{BASE}{slug}">\n'


def head(title, desc, og_img, page, slug="", ld=None, root=""):
    canonical = BASE + address(slug)
    root = root or ("../" if LANG == "de" else "")
    locale, other = ("de_DE", "en_US") if LANG == "de" else ("en_US", "de_DE")
    ow, oh = og_size(og_img)
    robots = '<meta name="robots" content="noindex">' if page == "404" else \
        '<meta name="robots" content="index, follow, max-image-preview:large">'
    canon = "" if page == "404" else f'<link rel="canonical" href="{canonical}">\n<meta property="og:url" content="{canonical}">\n{alternates(slug)}'
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n'
                  for x in (ld or []))
    return f"""<!DOCTYPE html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Zakaria, IZOPROD">
{robots}
{canon}<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta property="og:locale:alternate" content="{other}">
<meta property="og:site_name" content="IZOPROD">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{url(og_img[0], 2048)}">
<meta property="og:image:width" content="{ow}">
<meta property="og:image:height" content="{oh}">
<meta property="og:image:alt" content="{e(t(og_img[3]))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{url(og_img[0], 2048)}">
<meta name="theme-color" content="#000000">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="preconnect" href="https://framerusercontent.com">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;900&family=Instrument+Sans:wght@400;500;600&family=Instrument+Serif:ital@0;1&display=swap">
<link rel="stylesheet" href="{root}assets/style.css?v={CSS_V}">
{lds}</head>
<body class="page-{page}">
<a class="skip" href="#main">{t("Skip to content")}</a>
<div class="grain" aria-hidden="true"></div>
"""


def language_link(slug, root):
    """Link to the same page in the other language."""
    if LANG == "de":
        return f'<li><a href="{BASE if root else "../" + slug}" hreflang="en" lang="en" aria-label="English version">EN</a></li>'
    return f'<li><a href="{root or "./"}de/{slug}" hreflang="de" lang="de" aria-label="Deutsche Version">DE</a></li>'


def header(current, over=False, root="", slug=""):
    # "page" is the page itself; a project page only belongs to Work, so it gets "true".
    cur = f' aria-current="{"page" if current == "Film" else "true"}"'
    links = "".join(
        f'<li><a href="{root or "./"}{h}"{cur if lbl == current else ""}>{t(lbl)}</a></li>'
        for h, lbl in NAV) + language_link(slug, root)
    cls = " site-header--over" if over else ""
    return f"""<header class="site-header{cls}">
  <a class="logo" href="{root or './'}" aria-label="{t("IZOPROD, home")}">IZOPROD</a>
  <nav aria-label="{t("Main")}"><ul>{links}</ul></nav>
</header>
"""


def breadcrumbs(p):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": t("Home"), "item": BASE + address()},
        {"@type": "ListItem", "position": 2, "name": t(p["title"]), "item": BASE + address(p["slug"])}]}


def marquee(words, cls=""):
    item = "".join(f"<span>{e(t(w))}</span><i aria-hidden=\"true\">&#10022;</i>" for w in words)
    return f"""<div class="marquee {cls}" aria-hidden="true"><div class="marquee-track">{item}{item}{item}{item}</div></div>"""


def trail_urls():
    picks = [CARD_COVERS["portrait"], FASHION[26], CINEMATIC[1], BRAND[13], PORTRAIT[9],
             CARD_COVERS["cinematic"], FASHION[4], CINEMATIC[7], NEW_HERO, FASHION[8]]
    return "|".join(url(p[0], 512) for p in picks)


def contact_block(page):
    return f"""<section class="contact" id="contact" aria-labelledby="contact-title" data-trail="{trail_urls()}">
  {marquee(["Let's make something", "Available for commissions", "Germany and beyond"], "marquee--contact")}
  <div class="trail" aria-hidden="true"></div>
  <div class="contact-inner">
    <h2 class="contact-title" id="contact-title">{t("Let's bring your <em>vision</em> to life.")}</h2>
    <p class="contact-lead">{t("Tell me about the idea, the date and where you'd like to shoot.")}<br><a class="contact-phone" href="{whatsapp(page)}" target="_blank" rel="noopener">WhatsApp {PHONE.replace(" ", "&nbsp;")}</a></p>
    <span class="studio-logo"><img src="{url('GSMKHMOrQF8o7cNlKEnWOIiOms.png', 1024)}" width="1563" height="1563" alt="{t("IZO Production logo")}" loading="lazy"></span>
    <div class="contact-actions">
      <a class="btn-magnet" href="{whatsapp(page)}" target="_blank" rel="noopener"><span class="btn-fill" aria-hidden="true"></span><span class="btn-label">{WA_ICON}{t("Write on WhatsApp")}</span></a>
      <a class="btn-copy" href="{mailto()}">{t("Send an email")}</a>
      <button class="btn-copy js-copy" type="button" data-copy="{EMAIL}" data-done="{t("Email copied")}" data-status="{t("Email address copied to the clipboard.")}"><span class="btn-copy-label">{t("Copy email")}</span></button>
      <span class="copy-status visually-hidden" role="status"></span>
    </div>
  </div>
</section>
<a class="wa-float" href="{whatsapp(page)}" target="_blank" rel="noopener" aria-label="{t("Write on WhatsApp")}">{WA_ICON}</a>
"""


def footer(root=""):
    root = root or ("../" if LANG == "de" else "")
    return f"""<footer class="site-footer">
  <p>&copy; {YEAR}. {t("Photography and film, Germany.")}</p>
  <a class="footer-social" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram @zack.ph_</a>
  <a class="footer-mail" href="{mailto()}">{EMAIL}</a>
</footer>
<script src="{root}assets/site.js?v={JS_V}" defer></script>
</body>
</html>
"""


def write(name, body):
    target = OUT / (("de/" if LANG == "de" and name.endswith(".html") else "") + name)
    target.parent.mkdir(exist_ok=True)
    target.write_text(body, encoding="utf-8", newline="\n")


def cover(p):
    if p["slug"] in HERO_COVERS:
        return HERO_COVERS[p["slug"]]
    return p["photos"][p["strip"][0]] if p["photos"] else FILM_STILLS[1]


def card_cover(p):
    return CARD_COVERS.get(p["slug"]) or cover(p)


def count(p):
    """Number of photos actually shown on the project page (cover included)."""
    if p["photos"] is None:
        return f"{len(VIDEOS)} {t("films")}"
    c = cover(p)
    return f'{len([ph for ph in p["photos"] if ph[0] != c[0]]) + 1} {t("photos")}'


def home():
    slides = "".join(
        img(s, "100vw", cls="slide" + (" is-active" if k == 0 else ""), eager=(k == 0),
            extra=' aria-hidden="true"' if k else "")
        for k, s in enumerate(SLIDES))
    rows = ""
    for k, p in enumerate(PROJECTS):
        c = card_cover(p)
        rows += f"""<li class="index-row">
  <a href="{p["slug"]}" data-preview="{url(c[0], 1024)}">
    <span class="index-num">{k + 1:02d}</span>
    <span class="index-title">{e(t(p["title"]))}</span>
    <span class="index-meta">{e(t(p["category"]))}<br>{count(p)}</span>
    <span class="index-thumb">{img(c, "40vw")}</span>
  </a>
</li>"""
    frames = "".join(f'<li>{img(f, "(max-width: 760px) 70vw, 32vw")}</li>' for f in FRAMES)
    reels = "".join(
        f'<li><a href="{INSTAGRAM}" target="_blank" rel="noopener">{img(r, "(max-width: 760px) 60vw, 25vw")}<span>{t("Watch on Instagram")}</span></a></li>'
        for r in REELS)
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + "#website",
           "url": BASE, "name": "IZOPROD", "alternateName": ["IZO Production", "Izoprod"],
           "inLanguage": list(LANGS), "publisher": {"@id": ORG["@id"]}},
          {"@context": "https://schema.org", **ORG},
          {"@context": "https://schema.org", **PERSON,
           "image": url(NEW_HERO[0], 1024)}]
    og_home = (OG_HOME[0], OG_HOME[1], OG_HOME[2], "Photograph by IZOPROD")
    title, desc = seo("home")
    body = head(title, desc, og_home, "home", ld=ld)
    body += header("", over=True)
    body += f"""<main id="main">
<section class="hero" aria-labelledby="hero-title">
  <div class="slides">{slides}</div>
  <div class="hero-top">
    <p>{t("Photographer &amp; filmmaker")}</p>
    <p>{t("Based in Germany")}</p>
  </div>
  <p class="hero-line">{t("<em>Cinematic visuals.</em><br>Authentic stories.")}</p>
  <div class="hero-cta">{ask_button("home")}</div>
  <h1 class="hero-name" id="hero-title">
    <span class="visually-hidden">IZOPROD, {t("photographer and filmmaker in Germany")}</span>
    <span class="hn" aria-hidden="true"><span>I</span><span>Z</span><span>O</span><span>P</span><span>R</span><span>O</span><span>D</span></span>
  </h1>
</section>

{marquee(["Portrait", "Fashion", "Night stories", "Brand & product", "Music videos", "Reels"])}

<section class="index" id="work" aria-labelledby="work-title">
  <div class="index-head">
    <h2 id="work-title">{t("Selected work")}</h2>
    <p>{len(PROJECTS)} {t("projects")}</p>
  </div>
  <ul class="index-list">{rows}</ul>
  <div class="preview" aria-hidden="true"><img alt=""></div>
</section>

<section class="frames" aria-labelledby="frames-title">
  <div class="frames-sticky">
    <div class="frames-head">
      <h2 id="frames-title">{t("Frames")}</h2>
      <p>{t("Twelve stills from the archive.")}</p>
    </div>
    <ul class="frames-track" tabindex="0" aria-labelledby="frames-title">{frames}</ul>
  </div>
</section>

<section class="statement" id="about" aria-labelledby="about-title">
  <h2 class="visually-hidden" id="about-title">{t("About Zakaria")}</h2>
  <p class="statement-text">{t("I'm Zakaria, a photographer and filmmaker based in Germany. I make cinematic images and films that hold on to real moments: in fashion, in the street, after midnight.")}</p>
  <ul class="services">
    <li><a href="portrait">{t("Portraits")}</a></li><li><a href="fashion">{t("Fashion &amp; editorial")}</a></li><li><a href="cinematic">{t("Night &amp; cinematic stories")}</a></li>
    <li><a href="brand">{t("Brand, product &amp; food")}</a></li><li><a href="film">{t("Music videos &amp; short films")}</a></li><li><a href="#reels">{t("Reels for social media")}</a></li>
  </ul>
</section>

<section class="reels" id="reels" aria-labelledby="reels-title">
  <div class="reels-head">
    <h2 id="reels-title">{t("<em>Vertical</em> film")}</h2>
    <p>{t("Short-form edits made for the phone screen.")}</p>
  </div>
  <ul class="reel-list">{reels}</ul>
</section>
{contact_block("home")}
</main>
"""
    body += footer()
    write("index.html", body)


SEO = {
    "home": ("IZOPROD | Photographer & Filmmaker in Germany",
             "IZOPROD, photographer and filmmaker in Germany: cinematic portrait, "
             "fashion, night and commercial photography, music videos and reels. Book a shoot."),
    "portrait": ("Portrait Photographer in Germany | Soft Focus | IZOPROD",
                 "Natural-light portrait photography in Germany by IZOPROD: cinematic portraits "
                 "on location, shaped by soft light and quiet expression. Book a portrait shoot."),
    "fashion": ("Fashion Photographer in Germany | Velvet Theory | IZOPROD",
                "Fashion and editorial photography shot on location in German cities by IZOPROD. "
                "Styling stories, lookbooks and model portfolios with a cinematic finish."),
    "cinematic": ("Cinematic Night Photographer in Germany | IZOPROD",
                  "After Midnight: cinematic night photography by IZOPROD, lit by streetlights, neon, "
                  "bars and car interiors. Moody, film-like portraits made in Germany."),
    "brand": ("Commercial & Product Photographer in Germany | IZOPROD",
              "Commercial photography in Germany by IZOPROD: products, food, venues, events and "
              "trade fairs photographed for brands, with a cinematic, editorial look."),
    "film": ("Music Video Filmmaker in Germany | In Motion | IZOPROD",
             "In Motion: music videos, short films and reels by IZOPROD, a filmmaker based in "
             "Germany. Watch a night drive sequence and a music video excerpt."),
}


def seo(page):
    """Title and description of a page for Google."""
    return (DE_SEO if LANG == "de" else SEO)[page]


SUBJECT = {"portrait": "portrait photography", "fashion": "fashion photography",
           "cinematic": "cinematic night photography", "brand": "commercial and product photography",
           "film": "music videos and short films"}


def gallery_photos(p, c):
    """Every photo of the project except the one already shown as the cover."""
    return [ph for ph in p["photos"] if ph[0] != c[0]]


def project_page(i, p):
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    c = cover(p)
    title, desc = seo(p["slug"])
    page_ld = {"@context": "https://schema.org",
               "@type": "ImageGallery" if p["photos"] is not None else "CollectionPage",
               "name": f'{t(p["title"])}: {t(p["category"])} {t("by")} IZOPROD', "description": desc,
               "url": BASE + address(p["slug"]), "inLanguage": LANG,
               "isPartOf": {"@id": BASE + "#website"}, "author": {"@id": PERSON["@id"]},
               "primaryImageOfPage": image_ld(c)}
    lds = [page_ld, breadcrumbs(p)]
    if p["photos"] is not None:
        page_ld["image"] = [image_ld(ph) for ph in gallery_photos(p, c)]
        shots = "".join(
            f'<li class="{"wide" if ph[1] > ph[2] else ""}"><a class="shot" href="{url(ph[0], 2048)}">{img(ph, "(max-width: 760px) 50vw, 33vw")}</a></li>'
            for ph in gallery_photos(p, c))
        content = f'<ul class="gallery" aria-label="{e(t(p["title"]))}, {t("photos")}">{shots}</ul>'
    else:
        figs = ""
        lds += [video_ld(v) for v in VIDEOS]
        for src_, poster, name, dur, cap, _ in VIDEOS:
            figs += f"""<figure class="film">
  <div class="film-frame"><video controls preload="none" playsinline poster="{url(poster[0], 2048)}" aria-label="{e(t(name))}"><source src="{src_}" type="video/mp4"></video></div>
  <figcaption><span class="film-name">{e(t(name))}</span><span>{dur}</span><span>{e(t(cap))}</span></figcaption>
</figure>
"""
        content = f'<div class="films">{figs}</div><p class="film-more"><a href="{REEL}" target="_blank" rel="noopener">{t("Watch the latest reel on Instagram")}</a></p>'
    first = ""
    if p["photos"] is not None:
        first = f'<a class="shot cover-shot" href="{url(c[0], 2048)}">{img(c, "100vw", cls="cover-img", eager=True)}</a>'
    else:
        first = f'<div class="cover-shot">{img(c, "100vw", cls="cover-img", eager=True)}</div>'
    body = head(title, desc, c, p["slug"], slug=p["slug"],
                ld=lds)
    body += header("Film" if p["slug"] == "film" else "Work", over=True, slug=p["slug"])
    body += f"""<main id="main">
<section class="p-hero">
  {first}
  <div class="p-hero-text">
    <p class="p-cat">{e(t(p["category"]))} &mdash; {count(p)}</p>
    <h1 class="p-title">{e(t(p["title"]))}<span class="visually-hidden">: {e(t(SUBJECT[p["slug"]]))}</span></h1>
  </div>
</section>
<section class="p-body">
  <div class="p-intro">
    <a class="back" href="./#work">{t("All work")}</a>
    <div>
      <p class="p-lead">{e(t(p["intro"]))}</p>
      <p class="p-note">{t(p["note"])}</p>
      <p class="p-cta">{ask_button(p["slug"])}</p>
    </div>
  </div>
  {content}
</section>
<nav class="next" aria-label="{t("Next project")}">
  <a href="{nxt["slug"]}">
    <span class="next-label">{t("Next project")}</span>
    <span class="next-title">{e(t(nxt["title"]))}</span>
    {img(cover(nxt), "100vw", cls="next-img")}
  </a>
</nav>
{contact_block(p["slug"])}
</main>
"""
    if p["photos"] is not None:
        body += f"""<dialog class="lightbox" aria-label="{t("Photo viewer")}">
  <button class="lb-btn lb-close" type="button" aria-label="{t("Close photo viewer")}" autofocus>{t("Close")}</button>
  <figure><img alt=""><figcaption></figcaption></figure>
  <p class="lb-count" aria-live="polite"></p>
  <button class="lb-btn lb-prev" type="button" aria-label="{t("Previous photo")}">{t("Prev")}</button>
  <button class="lb-btn lb-next" type="button" aria-label="{t("Next photo")}">{t("Next")}</button>
</dialog>
"""
    body += footer()
    write(f'{p["slug"]}.html', body)


def not_found():
    # Hosts serve this file at any missing address, even nested ones, and the site has
    # two hosts, so every link and asset uses the full public address.
    r = BASE
    og = (OG_HOME[0], OG_HOME[1], OG_HOME[2], "Photograph by IZOPROD")
    home_url = BASE + address()
    body = head(f"{t('Page not found')} | IZOPROD", t("This page doesn't exist."), og, "404", root=r)
    body += header("", root=home_url)
    body += f"""<main id="main" class="nf">
  <p class="nf-code" aria-hidden="true">404</p>
  <h1>{t("This page doesn't exist.")}</h1>
  <p>{t("The link may be old or mistyped.")}</p>
  <a class="text-link" href="{home_url}#work">{t("Back to the work")}</a>
</main>
"""
    body += footer(root=r)
    write("404.html", body)


def sitemap():
    """Sitemap with image entries, so Google can index the photographs."""
    def images(photos):
        return "".join(f"\n    <image:image><image:loc>{e(main_src(ph))}</image:loc></image:image>"
                       for ph in photos)
    home_imgs = [NEW_HERO] + [card_cover(p) for p in PROJECTS]
    pages = [("", home_imgs)]
    for p in PROJECTS:
        c = cover(p)
        pages.append((p["slug"], [c] + (gallery_photos(p, c) if p["photos"] is not None else [v[1] for v in VIDEOS])))
    entries = [f"""  <url>
    <loc>{BASE}{address(slug, lang)}</loc>
    <lastmod>{BUILD_DATE}</lastmod>{images(photos)}
  </url>""" for lang in LANGS for slug, photos in pages]
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           + "\n".join(entries) + "\n</urlset>\n")
    write("sitemap.xml", xml)


def robots():
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")


BUILD_DATE = date.today().isoformat()

for LANG in LANGS:
    home()
    for i, p in enumerate(PROJECTS):
        project_page(i, p)
    not_found()
sitemap()
robots()
print("built", OUT)

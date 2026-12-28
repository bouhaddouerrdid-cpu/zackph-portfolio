"""Site content: contact details, photo lists, projects and videos. Read by _tools/build.py."""
import html
import json
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
CDN = "https://framerusercontent.com/images/"
INSTAGRAM = "https://www.instagram.com/zack.ph_/"
REEL = "https://www.instagram.com/reel/DFDs26cML-z/"
EMAIL = "zikofahmi98@gmail.com"
YEAR = 2026

e = html.escape


def tr(text):
    """Replaced by build.py, which returns the text in the language of the page."""
    return text


def ext(i):
    return i if "." in i else i + ".jpg"


def url(i, n=None):
    u = CDN + ext(i)
    return f"{u}?scale-down-to={n}" if n else u


def variants(w, h):
    long = max(w, h)
    out = []
    for n in (512, 1024, 2048):
        if n >= long:
            out.append((None, w))
            break
        out.append((n, round(w * n / long)))
    return out


def img(p, sizes, cls="", eager=False, extra=""):
    i, w, h, alt = p
    vs = variants(w, h)
    srcset = ", ".join(f"{url(i, n)} {vw}w" for n, vw in vs)
    src = url(i, 1024 if max(w, h) > 1024 else None)
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(tr(alt))}" {load}{extra}>')


# ---------- content ----------
HERO = ("cbyoJqcAacos0GWBup6V5Nb1ds", 2877, 5115,
        "Woman in white cat-eye sunglasses and a white faux-fur coat crouching in front of a green graffiti wall")
OG_HOME = ("Of0zgfsHLv2UR3w6zUNSX7IOoJM", 7008, 4672, "")

PORTRAIT = [
    ("9K4MK3fDV07DhH6NJ0g9dRaQo", 3930, 6988, "Woman with curly braided hair in a red jacket and olive vest leaning back on a riverside promenade at golden hour"),
    ("mPTvWIhasx0KYlTiJgANTrZA7U", 2915, 5183, "Woman with short blonde curls in a green sports top stretching her arms out in a concrete underpass"),
    ("7Ls8GxqIKPlTVb9kQKl8iAAvUTA", 2909, 5171, "Woman with short blonde curls in a green top and denim jacket leaning on a railing, eyes closed"),
    ("BsRof7Vp9qFxUEJhTp7rrgCB8m0", 3938, 7000, "Woman with dark curly hair holding a hand to her temple, a red jacket over her shoulders"),
    ("5o3o8DLyWI5Xekg8BCZtKIIYys", 3818, 6786, "Woman with curly braided hair looking back over her shoulder in a red jacket, city towers behind her"),
    ("oX6g8nfSRCIsR109e9YnPbhlec", 2885, 5129, "Young woman with long brown hair in a black strappy top standing by a slatted wooden wall"),
    ("wE4wwL6Sx9pQzm0X0K46qJTLUXY", 2887, 5131, "Woman in a black top and grey trousers sitting on a metal railing under a tree"),
    ("bjlXPvQp15737JdDi5gUm0jb5A", 3210, 5707, "Woman with a shaved head and sunglasses in a black shirt dress walking across cobblestones"),
    ("hY1unMGsIFHq2Ergz3Z0skm48PQ", 3928, 6984, "Woman with long auburn hair in a black top resting her arms on a yellow railing"),
    ("3uxu9rPfunwijjb5PypjtwuNQg", 3831, 6809, "Woman with dark hair and red lipstick resting her chin on her hand in warm evening light"),
    ("kxIFJGcqnxdZ50aVw3YZTjYe8", 3175, 5644, "Woman with dark hair and red lipstick raising both hands to her head, looking into the camera"),
    ("FKTTlCZF3tcAmLCoUXPeoH4fc", 2887, 5132, "Woman with short blonde curls and tattooed arms in a green top, arms crossed, looking to the side"),
    ("GCnUfl176l591SLR05meFbYSIdg", 2865, 5092, "Woman with short blonde curls in a green top laughing with her eyes closed"),
    ("zZFiDPqWZHhlkkByowFGK0ltR6w", 2895, 5148, "Woman with dark curly hair in a patterned silk headscarf and red top against a blue sky"),
    ("gH3TWhc3b0K4mV9pRDrc5CHnT8", 2611, 4640, "Young woman with long brown hair in a black strappy top looking straight at the camera beside a fence"),
    ("DuQvRpOkC26gCG0mthnpJfHD7c", 2876, 5113, "Woman in a black crop top and light jeans looking back over her shoulder against a beige wall"),
    ("0lXjRCOnKscMeoSO5jY8z0DHlJA", 3783, 6727, "Blonde woman in oversized black sunglasses and a ribbon choker holding a car door"),
    ("gBXbF6v3t7xbh3JuZnbMG27bvU", 3605, 6409, "Blonde woman adjusting her sunglasses inside a car, the frame streaked with motion blur"),
    ("xGA6GfQM4LqgBKMHyqruOg6Xco", 3457, 6147, "Blonde woman in black sunglasses and a ribbon choker tilting her head back beside a car"),
    ("BePZz9hQ7gTLORjctO4hnB7Mkk", 3942, 7008, "Woman with red hair in a black sleeveless dress leaning on a railing in a warmly lit hall"),
    ("Osmk28Q7EtrkpSVKTTbXfQ2MhI", 3782, 6724, "Close-up of a woman with long red hair looking into the camera in soft warm light"),
    ("dV7jmshS4fCavbxDp6Y40eZDaA", 3942, 7008, "Woman with dark hair and red lipstick in a black dress resting her chin on her hand outdoors"),
]

FASHION = [
    ("l0L4PdAw07i0RrTp6eF9rJNdzEc", 2462, 4377, "Man in a dark durag, chain necklace and black jacket over a cream T-shirt on a city street in low sun"),
    ("i3ybiBrpp36arar18RUSSIHr54", 3185, 5662, "Woman in a brocade corset and long black skirt sitting on outdoor steps"),
    ("1AEQaufDKHrRlp9CTjr6YnN840A", 2880, 5121, "Woman with curly hair in a beige jacket, red top and patterned trousers in a city square"),
    ("pc5GjxbjH941uorFaRm3laNiBXQ", 3942, 7008, "Blonde woman in sunglasses and a black suit sitting in front of a glass building reflecting the sky"),
    ("2SJp64dFdeekXLIayw6kKx8", 4672, 7008, "Blonde woman in white cat-eye sunglasses and a white faux-fur coat raising one arm against a stone wall"),
    ("ycs44NS4hBW67Vw1n51Z7VwkrI", 4197, 6296, "Woman in a black dress sitting at a small round table on an orange court, a red handbag beside her"),
    ("wmKAehqLuqKzqKgbHUMoTAphafU", 3815, 5722, "Woman with dark curly hair in a black dress holding a red handbag against a stone wall"),
    ("KdPv4hLmQ2QgtqnQM13wgWPeQR8", 2916, 5184, "Man in a black puffer jacket and light jeans crouching on a city street"),
    ("gOLE8KPpCmIGmnQ9Lr5sv5s6GY", 4393, 5491, "Red-bearded man in a beige shirt leaning against a stone pillar beside greenery"),
    ("JIE5CZojN4EZT9GCNkBLXjfPVU", 3521, 6258, "Black-and-white photo of a woman in a black dress sitting on concrete stairs"),
    ("h640YWIhevsLjf9CzGVzYWuy8I", 3942, 7008, "Blonde woman in a black dress and sneakers sitting on stone steps between modern buildings"),
    ("tHGuZhvKnaushEj9iI7MKrMg", 3810, 6774, "Woman with red hair in sunglasses and a black outfit, lit warmly against a dark background"),
    ("lqP6nIeQ6GIDOGtY3Hm1ykVSC0", 3869, 6878, "Blonde woman in sunglasses and a black outfit posing in a doorway"),
    ("UUvSFwgr813FmOqwJ9H71ZDOxM", 3942, 7008, "Blonde woman in sunglasses and a black jacket with her hands on her hips in a parking garage"),
    ("NkbVyxWmt1wN5r3hJ2SaosTYpGQ", 3669, 6523, "Woman in a beige top and long black skirt on outdoor steps beside a metal railing"),
    ("DKvo0xIAFbGNhJdN4XpQaUgtvg", 4672, 7008, "Blonde woman in a white faux-fur coat standing on a cobblestone street"),
    ("LccgVnNgjZ6JhUo70My5C2CBuu4", 3797, 6751, "Woman with a blonde ponytail in dark sunglasses and a black shirt, a glass facade reflecting blue sky behind her"),
    ("tAZjElGzj7EP6ADX0Yjp1WBxpaQ", 4672, 7008, "Woman with dark curly hair in a black dress posing with a red handbag by a stone wall"),
    ("l538AVyJo73SUiDZPauBtqaHnLM", 4561, 5702, "Man in a beige shirt putting on sunglasses beside a stone pillar"),
    ("fom44fAAxueIQsTxKwRQTL7FI", 2806, 4991, "Young man in a black jacket standing on a busy city street"),
    ("qTYV0z045vEdNxI828cRSRidreI", 4672, 7008, "Woman in a black dress lying on a grassy slope, white shoes beside her"),
    ("my3TpCZY3ocZUZmLlNQm30MYao", 4672, 7008, "Woman in a black dress sitting on wide stone steps with a white handbag"),
    ("MLn9B0DBWwoncdQ7h1vxNHcc", 3668, 6520, "Woman with red hair in a black dress holding a pair of sunglasses"),
    ("aJQBczyBMjzpaDTHCEPth5qGgKQ.png", 3459, 6151, "Woman in a black dress, jacket and sneakers sitting on stone steps"),
    ("EoTzKL4odSqO6ZATcbIn3DSUvI8", 3822, 6794, "Blonde woman in sunglasses and a black outfit standing in an empty parking garage"),
    ("qHGPNfodcVk4MHnKZCV15hzzME", 3931, 6989, "Blonde woman in sunglasses and a black suit sitting on a chair on a city street"),
    ("bIyggWw1zcEyQbAkOO0RTQOqqBM", 4672, 7008, "Woman with curly hair in sunglasses leaning on a round table on an orange court, a red handbag in front of her"),
]

CINEMATIC = [
    ("msNCVoyo6grMl17Zsp9p788jzTw", 1280, 720, "Two people in a car at night, lit in red, one wearing white sunglasses"),
    ("c7J2qDPx6vb6okuKUYoUE3YY", 3741, 5609, "DJ in a hooded jacket behind the decks in orange light and haze"),
    ("JDv7ZzyWDuC5HXjg1eUeALYq1dk", 3403, 6050, "Woman with dark hair and smoky eye makeup wearing layered silver necklaces"),
    ("i1hIUJtODqDD3RcRj7o85NI3Qk", 2774, 4931, "A man sitting alone in a dim cafe at night beside a lit window"),
    ("iTuMkpy92BmLxrmRiWJvip3XBgo", 2910, 5174, "Black-and-white portrait of a man with bleached hair in a white tank top, chin on his hand"),
    ("MHpwXiF0o90EW6z8HqWKRDvmb5g", 7008, 3942, "Woman in a black dress lounging on the grass in front of a building"),
    ("AGKhsbo1cydV0hFBLLbDafvlW5U", 8887, 15800, "Black-and-white photo of a woman resting her head on her hand, eyes closed"),
    ("mGEUu2PRTof9UBsyKiEhZcSc8c", 3709, 4753, "Bartender with curly blond hair behind a bar lit in green"),
    ("RmaKhFL2qPxyGAEXAGgmw7EI3n8", 7008, 4672, "Woman pouring drinks at a stand at a trade fair"),
    ("ylPWpgk9Aj1YZKdxUgAoo0IU8UI", 6057, 10767, "Woman with dark hair and round glasses resting her chin on her hand"),
    ("6b02r1mJScdsu6WpoxcPYdP54", 3178, 4768, "Crowd at a party in red light, a woman in profile in the foreground"),
    ("iLpAA9rQF0EW5nADRV3csvLdsk", 1895, 3368, "Black-and-white portrait of a smiling woman with long dark hair"),
    ("bniF6YMosi3aAr8DRcxuGiKs0", 3456, 5184, "Woman in a green top with a hand in her hair, lit in green against a dark wall"),
]

BRAND = [
    ("9H47vDRf4ysteZ77JPG8fmOw28", 3942, 7008, "Zenco wooden aroma diffuser beside its white gift box on a white background"),
    ("037WZoWI7I7kw2vSIvllPqcC8o", 3963, 6000, "Smiling woman in green medical scrubs with dental loupes standing in a doorway"),
    ("ZaAKq9WhtngsPMAgL0WVSdSTysA", 5711, 4672, "Woman in a grey top showing a tattooed forearm and silver bracelets"),
    ("3tPmnqXvDs42fsI7RarPLLdqG4", 3714, 6603, "Glass and wood aroma diffuser with a black lid on a white background"),
    ("VqB9JkaXUoFrI7RC9iwrUe01c", 5924, 3861, "Toasted flatbread sandwiches with olives and tomatoes on a white plate"),
    ("jiCfqDiG4KqA3yNDqZTvTHZtkfE", 6000, 3837, "Golden pastry with olives and fruit on a plate against a black background"),
    ("tbARwwX8m0FJdUxQqrwyoGEXAjs", 3373, 5451, "Bowl of red pepper stew with olives, served with toasted bread"),
    ("6v9bcmILHrfNfYQ8iOWTOnIK784.jpeg", 7008, 4672, "Person holding up a white sneaker in a shoe shop"),
    ("rCUBfyvxknhoUHm1r0GOYce3QxE", 3723, 5955, "Cup of coffee with latte art on a dark round cafe table, seen from above"),
    ("s0mvOGwt4ptU4sbcxU1kQKaIs", 4000, 6000, "Two people talking outside a restaurant entrance in an old city building"),
    ("jxwozRzL5gSgZQDUDWmg9XdKc", 7008, 4672, "Man in a black tank top drinking from a can at a busy trade fair"),
    ("FLobS2BArz2OPwAw5olKokqvA", 7008, 4672, "Exhibitor in a red cap at a trade fair stand"),
    ("RE6j2yOcEP0P3gPncaNtITd80c", 3955, 5931, "Woman in green medical scrubs smiling with her hands on her hips in a doorway"),
    ("Of0zgfsHLv2UR3w6zUNSX7IOoJM", 7008, 4672, "Blonde woman in a cream knit turtleneck and long earrings, a second face softly blurred beside her"),
    ("XyikakGYDhtWFLTwZRqQoepcg", 7008, 4672, "Woman in a grey top touching a pendant necklace, silver bracelets on her wrist"),
    ("QJecWKAFwAY6ivK8TkouzMAFlk", 3932, 6991, "Open Zenco gift box with a wooden diffuser and accessories inside"),
    ("KJfOIZxpELVkx9bEbvGPI8z2ks", 7008, 4672, "Zenco box beside an open case holding a black device"),
    ("hcMP5uvgsAfdB5PFdaNmchOmI9A", 4000, 6000, "Pastry with olives and fruit on a black table, salt and pepper mills beside it"),
    ("Jq0IDPvVPVL4kjdDP6Pc4ZR54w", 3750, 6000, "Omelette with salad and tomatoes on a plate next to salt and pepper mills"),
    ("kQzkrpzqSW5IlQlsbO2Mhp1p8A.jpeg", 4400, 6600, "Person in a black hooded jacket inside a brightly lit shop"),
    ("l9ffl7cYzDFwHvyr5uURsBU7vQ.jpeg", 2653, 3874, "Hands holding a black sneaker up to the camera"),
    ("nOEySksVYxQVVN38N4y36XNk3E", 7008, 4672, "Visitors talking at a crowded trade fair stand"),
    ("ytvPWuXsYS2hLtsoGDETaRNJw", 7008, 4672, "Visitors walking through a trade fair hall under pink lighting"),
]

FILM_STILLS = [
    ("msNCVoyo6grMl17Zsp9p788jzTw", 1280, 720, "Still from a night film: two people in a car lit in red"),
    ("TkNbLH6fDD3RGRgQM1LLNJI2nM4.jpeg", 1879, 1156, "Still from a music video: a man in a dark hoodie on a street at night under yellow neon"),
    ("LEH3ba89UBxi8xWduiPRsYYbogM", 3456, 5184, "Young woman with long dark hair resting her chin on her hand at night, a red motorcycle behind her"),
]

# address, poster, name, length, caption, date the file was put online (needed by Google)
VIDEOS = [
    ("https://framerusercontent.com/assets/RCJDQIP7UaFeInIDetNGVgWumQ.mp4", FILM_STILLS[0],
     "Night drive", "0:29", "A night sequence shot inside and around a car.", "2026-08-10"),
    ("https://framerusercontent.com/assets/fmUpSn23gWf26pojgEJaQ5msLjA.mp4", FILM_STILLS[1],
     "Music video", "0:43", "Excerpt from a music video shot at night on city streets.", "2026-08-16"),
]

REELS = [
    ("BePZz9hQ7gTLORjctO4hnB7Mkk", 3942, 7008, "Woman with red hair in a black sleeveless dress leaning on a railing in a warmly lit hall"),
    ("KdhcWDNclUXIOaKq2cHzWjmGTg", 3664, 4580, "Two women in black lace outfits posing by a neon-lit window"),
    ("AamzRmzomxuOAhRSD5cZZWFOM", 4672, 7008, "Woman with a choker and a black crop top posing at a brightly lit event"),
]

PROJECTS = [
    dict(slug="portrait", title="Soft Focus", category="Portrait",
         intro="Portraits shaped by natural light and quiet expression.",
         desc="Soft Focus: natural-light portrait photography by IZOPROD, a photographer and filmmaker based in Germany.",
         note='Portrait photography on location in Germany: on riverside promenades, in underpasses, '
              'on cobblestones and beside parked cars. The light is soft or low and the city stays in the '
              'frame, so each portrait keeps a sense of place. For styled shoots, see the '
              '<a href="fashion">fashion photography</a>. For portraits after dark, see '
              '<a href="cinematic">After Midnight</a>.',
         photos=PORTRAIT, strip=[0, 9, 13]),
    dict(slug="fashion", title="Velvet Theory", category="Fashion",
         intro="Fashion and styling stories shot on location in the city.",
         desc="Velvet Theory: fashion and styling photography shot on location by IZOPROD in Germany.",
         note='Fashion and editorial photography in German cities: black suits against glass facades, '
              'white faux fur on cobblestones, puffer jackets on busy streets, a red handbag on an orange '
              'court. The same approach works for lookbooks, editorials and model portfolios. For quieter '
              'work, see the <a href="portrait">portrait photography</a>.',
         photos=FASHION, strip=[0, 4, 26]),
    dict(slug="cinematic", title="After Midnight", category="Cinematic",
         intro="Night scenes lit by streetlights, neon and car interiors.",
         desc="After Midnight: cinematic night photography lit by streetlights, neon and bar light, by IZOPROD.",
         note='Cinematic photography for artists, musicians and night people: a car lit in red, a DJ in '
              'orange haze, a bartender under green light, a man alone in a late cafe. Colour and shadow do '
              'the work that a set would do in a film. The moving version of this mood is in the '
              '<a href="film">music videos and short films</a>.',
         photos=CINEMATIC, strip=[0, 2, 7]),
    dict(slug="brand", title="Brand & Product", category="Commercial",
         intro="Products, food, venues and events photographed for brands.",
         desc="Brand & Product: commercial photography of products, food, venues and trade fairs by IZOPROD in Germany.",
         note='Commercial and product photography for brands, restaurants, medical practices and trade '
              'fair exhibitors in Germany. The set covers products on white, plated food and coffee, staff '
              'portraits in scrubs, and stands and visitors at trade fairs. For clothing and accessories, '
              'see the <a href="fashion">fashion photography</a>.',
         photos=BRAND, strip=[0, 8, 1]),
    dict(slug="film", title="In Motion", category="Film",
         intro="Short films and music video work.",
         desc="In Motion: short films and music video work by IZOPROD, a filmmaker based in Germany.",
         note='Music video and short film work by a filmmaker based in Germany. Night drive is a '
              '29-second sequence shot inside and around a car. Music video is an excerpt filmed on city '
              'streets at night. Still photographs in the same light are in '
              '<a href="cinematic">After Midnight</a>.',
         photos=None, strip=None),
]

# Addresses have no .html: Cloudflare redirects the .html form, and a direct link avoids that.
NAV = [("#work", "Work"), ("film", "Film"), ("#about", "About"), ("#contact", "Contact")]

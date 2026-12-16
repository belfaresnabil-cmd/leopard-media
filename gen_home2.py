# Home body v2 (Fozoco-style layout, owner-approved mockup design/home-v2, 2026-12-03).
# Writes body.html. Replaces the older gen_body.py output (Nos modeles / moment / Toutes les couleurs removed).
import html, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "body.html"  # preview: python gen_home2.py body-preview.html

S = "https://leopard-eyewear-1.kllix.net"
RETRO, MONACO = S + "/products/8", S + "/products/7"
CDN = "https://cdn.kllix.net/uploads/tenant_122/"

# (model, colour, cutout, worn clip or worn photo, best-seller)
RETRO_C = [
    ("Black / Black", "img/r-black-black.webp", "clips/r-blackblack", True),
    ("Black / Blue", "img/r-black-blue.webp", "clips/r-blackblue", True),
    ("Brown", "img/r-brown-owner.webp", "clips/r-brown", False),
    ("Ice / Blue", "img/r-ice-blue.webp", "clips/r-iceblue", False),
    ("Leopard / Brown", "img/r-leopard-brown.webp", "img/c-momo.webp", True),
    ("Grey", "img/r-grey.webp", "clips/r-grey", False),
    ("Green", "img/r-green.webp", None, False),
    ("Leopard / Black", "img/r-leopard-black.webp", None, False),
    ("Black / Gold", "img/r-black-gold.webp", None, False),
]
MONACO_C = [
    ("Transparent / Blue", "img/m01.webp", "clips/m-transpblue", True),
    ("Sunset", "img/m12.webp", "clips/m-sunset", True),
    ("Leopard / blue", "img/m05.webp", "clips/m-leopardblue", True),
    ("Black / brown", "img/m09.webp", "clips/m-blackbrown", True),
    ("Black / Blue", "img/m03.webp", "img/worn-m-blackblue.jpg", True),
    ("Black / black", "img/m06.webp", None, False),
    ("Grey / black", "img/m02.webp", None, False),
    ("Crystal / grey", "img/m11.webp", None, False),
    ("Blue / blue", "img/m10.webp", None, False),
    ("Black / gradient blue", CDN + "9317d13d-0b23-4b2a-bf3e-2d5601f5cf73-1796163230.webp", None, False),
]

# sold out on the store (owner, 2026-12-16): card stays, greyed, "Épuisé". Remove a name here when it is restocked.
SOLD = {("retro", "Black / Black"), ("retro", "Ice / Blue"), ("retro", "Leopard / Brown")}
RETRO_ON_SALE = 7  # colours that can be ordered on /products/8 (includes Leopard/Pink, which has no card)

def worn(w):
    if not w:
        return ""
    if w.startswith("clips/"):
        return f'<video class="on" data-src="{w}.mp4?v=2" poster="{w}.jpg?v=2" muted playsinline loop preload="none"></video><span class="play"></span>'
    return f'<img class="on" src="{w}" alt="" loading="lazy">'

def card(model, name, cut, w, best, row="best"):
    retro = model == "retro"
    href = RETRO if retro else MONACO
    if row == "best":
        badge = '<span class="pb bs">Best-seller</span>' if best else ""
    elif model == "retro":
        badge = '<span class="pb dc">−29%</span>'  # 2 500 vs 3 500 DA (promo fin d'année, until 31 Dec 2026)
    else:
        badge = '<span class="pb pop">Populaire</span>' if best else ""

    sold = (model, name) in SOLD
    if sold:
        badge = '<span class="pb so">Épuisé</span>'
    strip = "Promo <em>|</em> jusqu'au 31 déc." if retro else 'Verres 4 saisons <em>|</em> UV400'
    price = ('<span data-price="retro">2 500 DA</span><s>3 500 DA</s>' if retro
             else '<span data-price="monaco">2 500 DA</span><s>3 500 DA</s>')
    if sold:
        w = None  # plain product photo only, no worn clip
        strip, price = "Autres couleurs disponibles", '<span class="sot">Épuisé pour le moment</span>'
    n = f"{RETRO_ON_SALE} couleurs" if retro else f"{len(MONACO_C)} couleurs"
    label = "Rétro" if retro else "Monaco"
    data = " data-worn" if w else ""
    return (f'<a class="pcard{" sold" if sold else ""}" data-m="{model}" href="{href}" target="_top">'
            f'<div class="swap ph"{data}>{badge}<img class="pk" src="{cut}" alt="{label} {html.escape(name)}" loading="lazy">{worn(w)}'
            f'<div class="ostrip">{strip}</div></div>'
            f'<h3>{label} · {html.escape(name)}</h3><p class="pp">{price}</p><p class="cnt">{n}</p></a>')

# order for "Tout": best-sellers first, then alternate
r, m = list(RETRO_C), list(MONACO_C)
order = [("retro", *r[0]), ("monaco", *m[0]), ("retro", *r[1])]
ri, mi = r[2:], m[1:]
while ri or mi:
    if mi: order.append(("monaco", *mi.pop(0)))
    if ri: order.append(("retro", *ri.pop(0)))
order.sort(key=lambda c: (c[0], c[1]) in SOLD)  # sold-out cards last
cards = "\n".join(card(*c, row="shop") for c in order)
# best-seller row: owner's list, 2026-12-03 (Rétro "Orange" pending: no store colour of that name)
RB = {c[0]: c for c in RETRO_C}; MB = {c[0]: c for c in MONACO_C}
BEST = [("retro", *RB["Black / Black"]), ("monaco", *MB["Transparent / Blue"]), ("retro", *RB["Black / Blue"]),
        ("monaco", *MB["Sunset"]), ("retro", *RB["Leopard / Brown"]), ("monaco", *MB["Leopard / blue"]),
        ("monaco", *MB["Black / Blue"]), ("monaco", *MB["Black / brown"])]
BEST.sort(key=lambda c: (c[0], c[1]) in SOLD)
bests = "\n".join(card(*c) for c in BEST)

TICK = open(".body-v1-src.html", encoding="utf-8").read().split('<svg class="tick"', 1)[1].split("</svg>", 1)[0]
TICK = '<svg class="tick"' + TICK + "</svg>"

def celeb(img, name, pair=None):
    mini = ""
    if pair:
        cut, label, href, key = pair
        m, _, col = label.partition(" · ")
        if (key, col) in SOLD:
            return (f'<figure class="lv"><img class="bg" src="{img}" alt="{name} porte Leopard" loading="lazy"><figcaption>{name} {TICK}</figcaption>'
                    f'<a class="mini" href="{href}" target="_top"><img src="{cut}" alt=""><b>{label}</b><span>Épuisé</span><i>Voir les couleurs</i></a></figure>')
        mini = (f'<a class="mini" href="{href}" target="_top"><img src="{cut}" alt=""><b>{label}</b>'
                f'<span data-price="{key}">2 500 DA</span><i>Commander</i></a>')
    return f'<figure class="lv"><img class="bg" src="{img}" alt="{name} porte Leopard" loading="lazy"><figcaption>{name} {TICK}</figcaption>{mini}</figure>'

def clipcard(clip, who, cut, label, href, key):
    return (f'<figure class="lv"><video class="auto bg" data-src="{clip}.mp4?v=2" poster="{clip}.jpg?v=2" muted playsinline loop preload="none"></video>'
            f'<figcaption>{who}</figcaption><a class="mini" href="{href}" target="_top"><img src="{cut}" alt=""><b>{label}</b>'
            f'<span data-price="{key}">2 500 DA</span><i>Commander</i></a></figure>')

loved = "\n".join([
    celeb("img/c-momo.webp", "Cheb Momo", ("img/r-leopard-brown.webp", "Rétro · Leopard / Brown", RETRO, "retro")),
    celeb("img/c-meddour.webp", "Meddour Slimane"),
    celeb("img/c-alla.webp", "Alla Eddine"),
    celeb("img/c-duks.webp", "Duks"),
])

body = open(".body-v1-src.html", encoding="utf-8").read()
def grab(start, end):
    a = body.index(start); b = body.index(end, a) + len(end); return body[a:b]
OFFER = open("offer-band.html", encoding="utf-8").read()  # live promo band; edit it there (the one in .body-v1-src.html still has the old packs)
WHY = grab('<section class="sec"><div class="wrap"><div class="sec-h"><h2 class="cond">Pourquoi Leopard', "</div></div></section>")
REV = grab('<section class="sec"><div class="wrap"><div class="bignum', "</div></section>")
GUIDE = grab('<section class="sec"><div class="wrap"><a class="guide-band"', "</section>")
HEAD = body.split("<body>", 1)[0]
TAIL = '<script src="blocks.js?v=6"></script>\n' + body.split('<script src="blocks.js?v=6"></script>', 1)[1]

IG = "https://www.instagram.com/leopard.eyewear/"
IGP = ["DcJfzZFK9bL", "DYSd-kKq6z7", "DYNEk7Yikue", "DYH73yQir9i", "DYGDxDTCu1x", "DYCv2mWihhg", "DRkR7rICj6P"]  # owner picks 2026-12-03 (IG1 4 5 6 7 8 10)
igs = "".join(f'<a class="igp" href="https://www.instagram.com/p/{i}/" target="_blank" rel="noopener"><img src="img/ig-{i}.jpg" alt="Leopard Eyewear sur Instagram" loading="lazy"></a>' for i in IGP)

PROMISES = ["✓ Livraison en 48h · 69 wilayas", "✓ Paiement à la livraison", "✓ +5 000 paires vendues"]
MQ = "".join(f"<span>{t}</span><span>✦</span>" for t in ["Paiement à la livraison", "Échange gratuit si erreur", "Livraison 48h", "69 wilayas"] * 3)

new = HEAD.replace('<link rel="stylesheet" href="blocks.css?v=9">', '<link rel="stylesheet" href="blocks.css?v=11">\n<link rel="stylesheet" href="home2.css?v=9">') + f"""<body>
<div class="rot"><button class="ra" aria-label="Précédent">‹</button><div class="rt">{''.join(f'<span class="on">{p}</span>' if k==0 else f'<span>{p}</span>' for k,p in enumerate(PROMISES))}</div><button class="ra" aria-label="Suivant">›</button></div>
<section class="sec shop"><div class="wrap"><div class="tabs"><button class="on" data-f="all">Tout</button><button data-f="retro">Rétro</button><button data-f="monaco">Monaco</button></div></div>
<div class="row prow">
{cards}
</div></section>
{OFFER}
<section class="sec best"><div class="wrap sec-h"><h2 class="cond">Best-sellers</h2></div><div class="row prow brow">
{bests}
</div></section>
<div class="mq"><div class="mqi">{MQ}</div></div>
<section class="tiles wrap">
<a class="tile" href="{RETRO}" target="_top"><img src="clips/r-tile.jpg" alt="Rétro portée" loading="lazy"><div><b class="cond">Rétro</b><u>Voir</u></div></a>
<a class="tile" href="{MONACO}" target="_top"><img src="clips/m-photo1.jpg" alt="Monaco portée" loading="lazy"><div><b class="cond">Monaco</b><u>Voir</u></div></a>
</section>
<section class="sec"><div class="wrap sec-h"><h2 class="cond" style="font-size:40px;white-space:nowrap">Ils portent Leopard <span class="em">🧡</span></h2></div><div class="row lrow">
{loved}
</div></section>
{WHY}
{REV}
<section class="sec ig"><div class="wrap sec-h"><h2 class="cond">Suivez-nous · @leopard.eyewear</h2></div><div class="row igrow"><div class="igtrack">{igs}{igs}</div></div></section>
{GUIDE}
<script src="home2.js?v=6"></script>
{TAIL}"""
open(OUT, "w", encoding="utf-8").write(new)
print("ok", len(new))

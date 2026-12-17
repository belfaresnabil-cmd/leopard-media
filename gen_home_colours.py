# Home v3: colour row "Trouve ta couleur" (owner picks 2026-12-17). Writes home-colours.html.
# Same cards and behaviour as the live home row (blocks.js swap, home2.js arrows, one card per swipe).
# Tap photo per colour: home3/c/<slug>.webp (owner's picks from the "Home colours picker").
import html, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else "home-colours.html"
S = "https://leopard-eyewear-1.kllix.net/products/"
TITLE = "Trouve ta couleur"
TAGS = {"bs": "Best-seller", "pop": "Populaire", "dc": "−29%", "nw": "Nouveau", "so": "Épuisé", "": ""}

# (model, colour, product id, cutout, tag) in the owner's order
C = [
    ("retro", "Black / Blue", 20, "img/r-black-blue.webp", "bs"),
    ("monaco", "Transparent / Blue", 11, "img/m01.webp", "bs"),
    ("retro", "Green", 19, "img/r-green.webp", "dc"),
    ("monaco", "Sunset", 10, "img/m12.webp", "bs"),
    ("retro", "Brown", 22, "img/r-brown-owner.webp", "dc"),
    ("monaco", "Leopard / Blue", 12, "img/m05.webp", "bs"),
    ("retro", "Grey", 23, "img/r-grey.webp", "dc"),
    ("monaco", "Black / Blue", 13, "img/m03.webp", "pop"),
    ("retro", "Leopard / Black", 21, "img/r-leopard-black.webp", "pop"),
    ("monaco", "Black / Brown", 15, "img/m09.webp", "nw"),
    ("retro", "Black / Gold", 25, "img/r-black-gold.webp", "dc"),
    ("monaco", "Black / Black", 14, "img/m06.webp", "pop"),
    ("retro", "Leopard / Pink", 24, "cp/retro-leopard-pink-1.webp", "dc"),
    ("monaco", "Grey / Black", 16, "img/m02.webp", ""),
    ("monaco", "Crystal / Grey", 17, "img/m11.webp", "nw"),
    ("monaco", "Blue / Blue", 18, "img/m10.webp", "nw"),
    ("retro", "Black / Black", 26, "img/r-black-black.webp", "so"),
    ("retro", "Ice / Blue", 27, "img/r-ice-blue.webp", "so"),
    ("retro", "Leopard / Brown", 28, "img/r-leopard-brown.webp", "so"),
]

def slug(m, c):
    return m + "-" + c.lower().replace(" / ", "-").replace(" ", "-")

def card(m, c, pid, cut, tag):
    label = "Rétro" if m == "retro" else "Monaco"
    sold = tag == "so"
    badge = f'<span class="pb {tag}">{TAGS[tag]}</span>' if tag else ""
    if sold:
        strip, price = "Autres couleurs disponibles", '<span class="sot">Épuisé pour le moment</span>'
    else:
        strip = "Promo <em>|</em> jusqu'au 31 déc." if m == "retro" else "Verres 4 saisons <em>|</em> UV400"
        price = f'<span data-price="{m}">2 500 DA</span><s>3 500 DA</s>'
    worn = f'<img class="on" src="home3/c/{slug(m, c)}.webp?v=1" alt="{label} {html.escape(c)} portée" loading="lazy">'
    return (f'<a class="pcard{" sold" if sold else ""}" data-m="{m}" href="{S}{pid}" target="_top">'
            f'<div class="swap ph" data-worn>{badge}<img class="pk" src="{cut}" alt="{label} {html.escape(c)}" loading="lazy">{worn}'
            f'<div class="ostrip">{strip}</div></div><h3>{label} · {html.escape(c)}</h3><p class="pp">{price}</p></a>')

cards = "\n".join(card(*x) for x in C)
page = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="only light">
<title>Leopard Eyewear</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,600..800&family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="blocks.css?v=11">
<link rel="stylesheet" href="home2.css?v=9">
<script>(function(){{var w=innerWidth,d=w>=860;document.documentElement.className=d?'d':'';document.documentElement.style.zoom=d?Math.min(1,w/1200):w/390}})()</script>
<style>html,body{{overflow:hidden;background:#fff}}
.cols{{padding:0 0 10px}}.cols .sec-h{{align-items:center;margin-bottom:12px}}
.cols .sec-h h2{{font:800 28px/1.05 'Bricolage Grotesque',sans-serif;letter-spacing:-.02em;text-transform:none;color:#1f1919}}
.cols .sec-h a{{color:#197278;text-decoration:underline;text-underline-offset:4px;font-size:15px}}
.pb.nw{{background:#e27b30;color:#1f1919}}.pcard.sold .pp .sot{{color:#5f6363}}.pb.dc{{background:#197278;color:#fff}}
.d .cols .sec-h h2{{font-size:38px}}.d .cols .sec-h a{{margin-right:96px}}</style></head>
<body>
<section class="sec cols"><div class="wrap sec-h"><h2>{TITLE}</h2><a href="https://leopard-eyewear-1.kllix.net/products" target="_top">Tout voir</a></div><div class="row prow">
{cards}
</div></section>
<script src="blocks.js?v=6"></script>
<script src="home2.js?v=6"></script></body></html>"""
open(OUT, "w", encoding="utf-8").write(page)
print("ok", len(page))

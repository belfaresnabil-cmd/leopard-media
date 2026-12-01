"""Generate the embed pages (models.html, moment.html, walls.html). Run: python gen.py"""
import os
D = os.path.dirname(os.path.abspath(__file__))
STORE = 'https://leopard-eyewear-5495.kllix.net'
M, R = STORE + '/products/7', STORE + '/products/8'

HEAD = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>%s</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,600..800&family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="blocks.css?v=5">
<script>(function(){var w=innerWidth,d=w>=860;document.documentElement.className=d?'d':'';document.documentElement.style.zoom=d?Math.min(1,w/1200):w/390})()</script>
</head>
<body>
'''
FOOT = '<script src="blocks.js?v=5"></script>\n</body>\n</html>\n'


def worn(kind, key):
    if kind == 'v':
        return ('<video class="on" data-src="clips/%s.mp4?v=2" poster="clips/%s.jpg?v=2" muted playsinline loop preload="none"></video>'
                '<span class="play"></span>') % (key, key)
    if kind == 'i':
        return '<img class="on" src="img/%s" alt="" loading="lazy">' % key
    return ''


def ccard(name, pk, kind, key, href, badge=''):
    b = '<span class="badge">%s</span>' % badge if badge else ''
    dw = ' data-worn' if kind else ''
    return ('<a class="ccard" href="%s" target="_top"><div class="swap"%s>%s<img class="pk" src="img/%s" alt="%s" loading="lazy">%s</div>'
            '<div class="cname">%s</div></a>') % (href, dw, b, pk, name, worn(kind, key), name)


MW = [('Sunset', 'm12.webp', 'v', 'm-sunset'), ('Leopard / blue', 'm05.webp', 'v', 'm-leopardblue'),
      ('Transparent / Blue', 'm01.webp', 'v', 'm-transpblue'), ('Black / brown', 'm09.webp', 'v', 'm-blackbrown'),
      ('Black / Blue', 'm03.webp', 'i', 'worn-m-blackblue.jpg'), ('Black / black', 'm06.webp', None, None),
      ('Grey / black', 'm02.webp', None, None), ('Crystal / grey', 'm11.webp', None, None), ('Blue / blue', 'm10.webp', None, None)]
RW = [('Black / Blue', 'r-black-blue.webp', 'v', 'r-blackblue'), ('Ice / Blue', 'r-ice-blue.webp', 'v', 'r-iceblue'),
      ('Brown', 'r-brown-real.webp', 'v', 'r-brown'), ('Leopard / Brown', 'r-leopard-brown.webp', 'i', 'c-momo.webp'),
      ('Black / Black', 'r-black-black.webp', 'v', 'r-blackblack'), ('Grey', 'r-grey.webp', 'v', 'r-grey'),
      ('Green', 'r-green.webp', None, None), ('Leopard / Black', 'r-leopard-black.webp', None, None), ('Black / Gold', 'r-black-gold.webp', None, None)]

walls = HEAD % 'Toutes les couleurs' + '<section class="sec"><div class="wrap">\n<div class="sec-h"><h2 class="cond">Toutes les couleurs</h2></div>\n'
walls += '<div class="wall-h"><b>Monaco</b><span class="sub" data-price="monaco">2 900 DA</span></div>\n<div class="wall">\n'
walls += '\n'.join(ccard(n, p, k, key, M) for n, p, k, key in MW)
walls += '\n<a class="ccard more" href="%s" target="_top"><div class="swap"><span>Toutes les couleurs sur la page Monaco →</span></div></a>\n</div>\n' % M
walls += '<div class="wall-h"><b>Rétro</b><span class="sub"><span data-price="retro" data-pre="dès ">dès 2 990 DA</span> · 2 = 5 500 DA</span></div>\n<div class="wall">\n'
walls += '\n'.join(ccard(n, p, k, key, R, '2 = 5 500') for n, p, k, key in RW)
walls += '\n<a class="ccard more" href="%s" target="_top"><div class="swap"><span>Mélangez les couleurs : 2 paires 5 500 DA, 3 paires 7 700 DA →</span></div></a>\n</div>\n' % R
walls += '</div></section>\n' + FOOT

models = HEAD % 'Nos modèles' + '''<section class="sec"><div class="wrap">
<div class="sec-h"><h2 class="cond">Nos modèles</h2><a href="%s/products" target="_top">Tout voir →</a></div>
<div class="models">
<a class="mcard" href="%s" target="_top"><div class="swap" data-worn><img class="pk" src="img/m12.webp" alt="Monaco Sunset">%s</div>
<div class="mrow"><h3 class="cond">Monaco</h3><span class="price" data-price="monaco">2 900 DA</span></div><span class="sub">Verres 4 saisons · UV400</span></a>
<a class="mcard" href="%s" target="_top"><div class="swap" data-worn><span class="sticker">−34%%</span><img class="pk" src="img/r-black-blue.webp" alt="Rétro Black / Blue">%s</div>
<div class="mrow"><h3 class="cond">Rétro</h3><span class="price" data-price="retro" data-pre="dès ">dès 2 990 DA</span></div><span class="sub">+5 000 vendues · UV400 · boîte + pochette + chiffon</span></a>
</div>
</div></section>
''' % (STORE, M, worn('v', 'm-sunset'), R, worn('v', 'r-blackblue')) + FOOT

moment = HEAD % 'Monaco Transparent / Blue' + '''<section class="moment"><div class="wrap"><div class="mo">
<a class="mo-media" href="%s" target="_top"><video class="auto" data-src="clips/moment.mp4" poster="clips/moment.jpg" muted playsinline loop preload="none" aria-label="Monaco Transparent / Blue en main"></video></a>
<div class="mo-cap"><b>Monaco · Transparent / Blue</b><span>La plus vendue · <span data-price="monaco">2 900 DA</span></span></div>
<div class="mo-side"><span class="eb">La plus vendue</span><h2 class="cond">Monaco<br>Transparent / Blue</h2><p>Monture transparente, verres bleus 4 saisons : de jour comme de soir, toute l'année. UV400.</p><span class="price" data-price="monaco">2 900 DA</span><a class="cta" href="%s" target="_top">Voir Monaco</a></div>
</div></div></section>
''' % (M, M) + FOOT

for name, html in (('walls.html', walls), ('models.html', models), ('moment.html', moment)):
    open(os.path.join(D, name), 'w', encoding='utf-8').write(html)
    print(name, len(html))

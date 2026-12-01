"""body.html = the whole home below the hero in one light-only page. Run: python gen_body.py (runs gen.py first)."""
import os
D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(D, 'gen.py'), encoding='utf-8').read())


def inner(page):
    a = page.index('<body>\n') + len('<body>\n')
    return page[a:page.index(FOOT)]


TICK = ('<svg class="tick" viewBox="0 0 16 16"><path fill="#0095f6" d="M8 0L9.79 1.34L12 1.07L12.88 3.12L14.93 4L14.66 6.21L16 8L14.66 9.79L14.93 12L12.88 12.88L12 14.93L9.79 14.66L8 16L6.21 14.66L4 14.93L3.12 12.88L1.07 12L1.34 9.79L0 8L1.34 6.21L1.07 4L3.12 3.12L4 1.07L6.21 1.34Z"/>'
        '<path d="M4.7 8.3l2.2 2.1 4.4-4.6" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>')

offer = '''<section class="band"><div class="offer">
<span class="eb">Offre Rétro · au lieu de 3 900 DA la paire</span>
<h2 class="cond">Jusqu'à −34%%</h2>
<div class="tiers"><div class="tier"><i>−23%%</i><b>2 990</b><span>1 paire</span></div><div class="tier"><i>−29%%</i><b>5 500</b><span>2 paires</span></div><div class="tier"><i>−34%%</i><b>7 700</b><span>3 paires</span></div></div>
<div class="orow"><p>Couleurs au choix, mélange autorisé.</p><a class="cta spin" href="%s" target="_top">Commander</a></div>
</div></section>
''' % R

celebs = '<section class="sec"><div class="wrap sec-h"><h2 class="cond">Ils portent Leopard</h2><span class="sub">Glissez →</span></div><div class="row">\n'
for img, name, cap in (('c-momo', 'Cheb Momo', 'porte Rétro Leopard / Brown'), ('c-meddour', 'Meddour Slimane', ''),
                       ('c-alla', 'Alla Eddine', ''), ('c-duks', 'Duks', '')):
    celebs += ('<figure class="celeb"><img src="img/%s.webp" alt="%s porte Leopard" loading="lazy"><figcaption><b>%s %s</b>%s</figcaption></figure>\n'
               % (img, name, name, TICK, '<span>%s</span>' % cap if cap else ''))
celebs += '</div></section>\n'

why = '''<section class="sec"><div class="wrap"><div class="sec-h"><h2 class="cond">Pourquoi Leopard</h2></div><div class="stack">
<div class="scard"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="24" cy="24" r="9"/><path d="M24 4v6M24 38v6M4 24h6M38 24h6M10 10l4 4M34 34l4 4M38 10l-4 4M14 34l-4 4"/></svg><div><h3 class="cond">UV400</h3><p>Protection contre les UV sur tous nos modèles.</p></div></div>
<div class="scard"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M24 8a16 16 0 1 0 0 32 12 12 0 0 1 0-32z"/></svg><div><h3 class="cond">Verres 4 saisons</h3><p>Monaco se porte de jour comme de soir, toute l'année.</p></div></div>
<div class="scard"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"><path d="M6 16l18-8 18 8v18l-18 8-18-8z"/><path d="M6 16l18 8 18-8M24 24v18"/></svg><div><h3 class="cond">Bien emballées</h3><p>Rétro arrive dans sa boîte, avec pochette et chiffon.</p></div></div>
<div class="scard"><svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round"><rect x="6" y="14" width="36" height="22" rx="4"/><circle cx="24" cy="25" r="5"/></svg><div><h3 class="cond">Payez à la livraison</h3><p>Vous vérifiez, puis vous payez. 69 wilayas. <span class="ar">تخلّص كي توصلك</span></p></div></div>
</div></div></section>
'''

REVS = [('review.webp', 'WhatsApp · 2e commande', ''), ('rv-mohsen.webp', 'Instagram · Mohsen · 3 paires', ''),
        ('rv-adel.webp', 'WhatsApp · Adel', ''), ('rv-B2.webp', 'Instagram · 2 paires', ''), ('rv-B4.webp', 'Messenger', ''),
        ('rv-dm.webp', 'Instagram · Oussama', ''), ('rv-notif.webp', 'Instagram · cliente', ' note')]
proof = ('<section class="sec"><div class="wrap"><div class="bignum cond">+5 000<small>paires vendues en Algérie</small></div>'
         '<div class="sec-h"><h2 class="cond">Avis clients</h2><span class="sub">Glissez →</span></div></div><div class="row rrow">\n')
proof += '\n'.join('<figure class="rv%s"><img src="img/%s" alt="Avis client" loading="lazy"><figcaption>%s</figcaption></figure>' % (c, f, cap)
                   for f, cap, c in REVS)
proof += '\n</div></section>\n'

SH = [('<ellipse cx="20" cy="24" rx="16" ry="17"/>', 'Rond', 'longueur et largeur presque égales, joues pleines.', 'des montures angulaires.', [('m12.webp', 'Monaco', M)]),
      ('<ellipse cx="20" cy="24" rx="14" ry="20"/>', 'Ovale', 'plus long que large, front un peu plus large que la mâchoire.', 'presque toutes les formes.', [('m12.webp', 'Monaco', M), ('r-black-blue.webp', 'Rétro', R)]),
      ('<rect x="5" y="6" width="30" height="36" rx="7"/>', 'Carré', 'front, pommettes et mâchoire de même largeur, angles nets.', 'des verres ronds qui adoucissent.', [('r-black-blue.webp', 'Rétro', R)]),
      ('<path d="M5 12c0-5 6-7 15-7s15 2 15 7c0 13-8 26-15 31C13 38 5 25 5 12z"/>', 'Cœur', 'front large, menton fin.', 'des formes rondes.', [('r-black-blue.webp', 'Rétro', R)]),
      ('<rect x="9" y="3" width="22" height="42" rx="11"/>', 'Long', 'nettement plus long que large.', 'des verres hauts et larges (44 mm).', [('m12.webp', 'Monaco', M)]),
      ('<path d="M20 3 35 22 20 45 5 22z" stroke-linejoin="round"/>', 'Diamant', 'pommettes larges, front et mâchoire étroits.', 'des formes rondes ou ovales.', [('r-black-blue.webp', 'Rétro', R)])]
shapes = ''.join(
    '<div class="shape"><svg viewBox="0 0 40 48" class="shp" fill="#ffffff" stroke="#0b1a39" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="2.5 3.5">%s</svg>'
    '<b>%s</b><p>%s</p><p><strong>Ce qui te va :</strong> %s</p>%s</div>'
    % (svg, n, rec, fit, ''.join('<a class="pick" href="%s" target="_top"><img src="img/%s" alt="">%s</a>' % (h, i, t) for i, t, h in picks))
    for svg, n, rec, fit, picks in SH)

guide = '''<section class="sec"><div class="wrap fg">
<h2 class="fs-title cond"><span>Trouve la paire</span><span>pour ton visage</span></h2>
<p class="sub">3 étapes, 1 minute. Ensuite tu sais quelle paire choisir.</p>
<div class="step"><div class="step-h"><i>1</i>Trouve la forme de ton visage</div><div class="how">
<div><b>Le miroir</b>Cheveux attachés, trace le contour de ton visage sur le miroir avec un savon. Recule et regarde la forme.</div>
<div><b>Le selfie</b>Photo bien de face, cheveux en arrière. Regarde où ton visage est le plus large : front, pommettes ou mâchoire.</div>
<div><b>Le mètre ruban</b>Mesure la longueur, le front, les pommettes et la mâchoire. Compare les chiffres.</div></div></div>
<div class="step"><div class="step-h"><i>2</i>Choisis ta forme</div><div class="shapes">%s</div></div>
<div class="step"><div class="step-h"><i>3</i>Vérifie la taille</div><p class="sub">Les 3 chiffres gravés dans la branche de tes lunettes actuelles : verre · pont · branche.</p><div class="sizes">
<div class="sz"><b>Monaco</b><span>52 · 16 · 146</span><small>largeur totale 138 mm · verre 52 × 44 mm</small></div>
<div class="sz"><b>Rétro</b><span>42 · 28 · 146</span><small>verres ronds 42 mm</small></div></div></div>
<p class="sub">Ce sont des repères, pas des règles. Le plus simple reste d'essayer : tu paies à la livraison.</p>
</div></section>
''' % shapes

body = HEAD % 'Leopard Eyewear' + offer + inner(models) + inner(moment) + celebs + inner(walls) + why + proof + guide + FOOT
open(os.path.join(D, 'body.html'), 'w', encoding='utf-8').write(body)
print('body.html', len(body))

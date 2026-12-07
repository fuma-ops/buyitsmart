# Guide cadeaux de Noël cuisine & maison. Exécuté depuis build.py (exec) avant pins.py.
# Les produits nommés viennent de nos guides (mêmes liens, mêmes caractéristiques vérifiées) ;
# les « idées » sans modèle précis renvoient vers une recherche Amazon, avec les critères pour bien choisir.
GIFT_URL = '/guides/christmas-kitchen-gifts/'
GIFT_HERO = '/assets/img/coffee.jpg'


def _gp(lst, name):
    return next(p for p in lst if p[2].startswith(name))


_cf = next(c for c in CATS if c['key'] == 'coffee')['picks']
_bd = next(c for c in CATS if c['key'] == 'sheets')['picks']
GIFT_PICKS = [  # (pour qui, produit tiré d'un guide, guide complet)
    ('For the coffee lover', _gp(_cf, 'Breville Bambino'), '/guides/coffee-maker/'),
    ('For a first apartment', _gp(_cf, 'Keurig K-Mini'), '/guides/coffee-maker/'),
    ('For the family cook', _gp(AF_PICKS, 'COSORI'), '/guides/air-fryer/'),
    ('For the healthy eater', _gp(AF_PICKS, 'Ninja Crispi'), '/guides/air-fryer/'),
    ('For busy parents', _gp(PICKS, 'Roborock'), '/guides/robot-vacuum/'),
    ('For a cozy home', _bd[1], '/guides/bed-sheets/'),
]
GIFT_IDEAS = [  # (titre, recherche Amazon, à quoi faire attention, catégorie)
    ('Enameled cast iron Dutch oven', 'enameled+cast+iron+dutch+oven', 'Enameled cast iron (no seasoning needed), 5.5 to 7 qt for a family, a lid knob that is oven-safe at high heat.', 'Home cooks'),
    ('Chef’s knife', 'chef+knife+8+inch', 'An 8-inch blade, full tang, a comfortable handle. Add a honing rod so it stays sharp.', 'Home cooks'),
    ('Burr coffee grinder', 'burr+coffee+grinder', 'Burrs, not blades, for an even grind. Look for many grind settings if they make espresso.', 'Coffee lovers'),
    ('Insulated tumbler', 'insulated+stainless+steel+tumbler+leak+proof', 'Vacuum-insulated stainless steel, a leak-proof lid, and a base that fits a car cup holder.', 'Coffee lovers'),
    ('Instant-read meat thermometer', 'instant+read+meat+thermometer', 'Reads in a few seconds, backlit screen, water-resistant. The easiest way to never overcook a roast.', 'Stocking stuffer'),
    ('Digital kitchen scale', 'digital+kitchen+scale', '1 g precision, a tare button and at least 11 lb (5 kg) capacity. Bakers love it.', 'Stocking stuffer'),
    ('Fine grater / zester', 'zester+grater+stainless', 'Etched stainless-steel blade and a protective cover for the drawer.', 'Stocking stuffer'),
    ('Silicone spatula set', 'silicone+spatula+set+one+piece', 'One-piece design (no gap for food to hide), heat-resistant and dishwasher-safe.', 'Stocking stuffer'),
]
GIFT_STEPS = [
    ('Check their counter space', 'A big appliance on a small counter ends up in a cupboard. Air fryers, espresso machines and toaster ovens need room around them to vent: measure the spot, or pick a compact model.', 'If you can’t ask, look at a photo of their kitchen: the free counter space tells you the size.'),
    ('Don’t duplicate what they own', 'The most returned kitchen gifts are the ones they already have. A second coffee maker rarely gets used; a grinder or a good tumbler for that coffee maker will.', 'Gift an upgrade or an accessory to what they already love.'),
    ('Match the size to the household', 'A 2-quart air fryer is perfect for one person but too small for a family of four. Bed sheets must match the mattress depth. Our guides give the right size for each case.', 'Air fryer: about 1 quart per person. Sheets: pocket depth = mattress + topper.'),
    ('Think about running costs', 'Pods, filters, bags and replacement brushes cost money every month. A cheap machine with expensive pods is not a cheap gift.', 'Mention the ongoing cost in your gift card so it’s not a surprise.'),
    ('Check the delivery date and the return window', 'Before you order, check the estimated delivery date on the product page, and keep the gift receipt. Retailers usually extend returns for holiday purchases: check the exact dates on the order page.', 'Order big items early: they ship last when stocks run low.'),
]
GIFT_FAQ = [
    ('What is a good kitchen gift for someone who has everything?', 'Pick an upgrade instead of a new gadget: a burr grinder for a coffee lover, an enameled Dutch oven for a home cook, or a glass air fryer for someone who wants to avoid nonstick coatings.'),
    ('What kitchen gifts make good stocking stuffers?', 'Small tools they will use every day: an instant-read thermometer, a digital kitchen scale, a fine zester or a one-piece silicone spatula set. Check today’s price on Amazon: many are under $25.'),
    ('Is an air fryer a good Christmas gift?', 'Yes, if you match the size to the household and they have counter space. Our air fryer guide gives a pick for every budget, including a glass model for health-conscious cooks.'),
    ('Is a robot vacuum a good gift for parents?', 'It is one of the most useful gifts for busy homes, as long as the floors are not covered in cables and toys. A self-emptying model means they rarely have to touch it.'),
]
GIFT_CHECK = [('Enough counter / storage space', 1), ('They don’t already own one', 2), ('Right size for their household', 3), ('Running costs are reasonable', 4), ('Arrives before December 24', 5), ('Gift receipt / return window noted', 5)]

_gift_cards = ''.join(f'''<article class="pick"><span class="badge b2">{who.upper()}</span><div class="phead"><a class="pimg" href="{p[5]}" target="_blank" rel="sponsored nofollow noopener">{img(p[6], p[7], w=800, h=600)}</a><h3 class="h4">{p[2]}</h3></div><div class="for">Best for: {p[3]}</div><ul>{''.join(f'<li>{x}</li>' for x in p[4][:3])}</ul><a class="amz" href="{p[5]}" target="_blank" rel="sponsored nofollow noopener">{AMZ_TXT}</a><div class="price"><a href="{g}#picks">Full review in our guide</a></div></article>''' for who, p, g in GIFT_PICKS)
_gift_ideas = ''.join(f'''<div class="gidea"><div class="kick">{k}</div><h3>{t}</h3><p><b>Look for:</b> {w}</p><a class="gamz" href="https://www.amazon.com/s?k={q}&tag={TAG}" target="_blank" rel="sponsored nofollow noopener">See options on Amazon →</a></div>''' for t, q, w, k in GIFT_IDEAS)
_gift_steps = ''.join(f'<section class="step" id="c{i + 1}"><div class="shead"><div><div class="n">0{i + 1}</div><h3>{h}</h3></div></div><p>{p}</p><div class="tip">💡 {t}</div></section>' for i, (h, p, t) in enumerate(GIFT_STEPS))
_gift_faq = '<section class="faq" id="faq"><h2>Christmas kitchen gift FAQ</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in GIFT_FAQ) + '</section>'
_gift_check = ''.join(f'<li><label><input type="checkbox" data-i="{i}"><span>{t}</span></label><a href="#c{c}" class="why" aria-label="Why: {t}">why?</a></li>' for i, (t, c) in enumerate(GIFT_CHECK))
_gift_css = ('<style>.gideas{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px;margin-top:18px}'
             '.gidea{background:#fff;border:1px solid var(--line,#e6e0d8);border-radius:18px;padding:20px 20px 18px;display:flex;flex-direction:column}'
             '.gidea h3{font-size:20px;margin:6px 0 8px;line-height:1.2}.gidea p{font-size:15px;margin:0 0 14px;flex:1}'
             '.gamz{font-weight:700;text-decoration:underline}</style>')
gift_body = (_gift_css + f'''<div class="crumb"><a href="/">Home</a> › <a href="/guides/">Guides</a> › Christmas gifts</div>
<section class="ghead"><div><div class="kick">Gift guide · Christmas 2026</div><h1>Christmas kitchen gift guide 2026: <i>gifts they’ll actually use</i></h1><p class="lead">The best kitchen and home gifts for coffee lovers, home cooks and busy parents: 6 picks from our buying guides, 8 smart gift ideas including stocking stuffers, and 5 checks so your gift doesn’t end up returned or in a cupboard.</p><div class="by"><span>Updated December 2026</span><span>· 6 min read</span><span>· 14 gift ideas</span></div></div>{img(GIFT_HERO, 'Espresso machine in a cozy kitchen, a favorite Christmas gift for coffee lovers', 'gimg', lazy=False, w=1280, h=854)}</section>
<section class="verdict" id="picks"><h2 class="kick">Our 6 favorite kitchen &amp; home gifts</h2><div class="picks">{_gift_cards}</div><p class="disc">As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. These picks come from our buying guides, chosen by our criteria and published expert tests, not paid placements. We don’t list prices because they change daily in December: check today’s price. Product photos are illustrations.</p></section>
<section class="sec" id="ideas"><h2>More gift ideas for cooks and coffee lovers</h2><p>No single model fits everyone here, so we tell you what to look for and link to the options on Amazon.</p><div class="gideas">{_gift_ideas}</div></section>
<div class="two"><div><h2 style="margin-bottom:24px">How to pick a kitchen gift they’ll keep: 5 checks</h2>{_gift_steps}{_gift_faq}</div>
<aside><div class="check" id="checklist"><h3>Gift checklist ✓</h3><p class="cprog"><span id="cnum">0</span>/{len(GIFT_CHECK)} checked</p><div class="cbar"><i id="cbar"></i></div><ul id="clist">{_gift_check}</ul><p class="cdone" id="cdone" hidden>✓ Perfect gift! <a href="#picks">Back to the picks →</a></p><button type="button" id="csave">⬇ Save the checklist (PDF)</button><button type="button" class="creset" id="creset">Reset</button></div></aside></div>'''
             + check_js('bis-check-gifts'))
_gift_schema = [
    {'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Christmas kitchen gift guide 2026: gifts they’ll actually use', 'image': [SITE + GIFT_HERO], 'datePublished': '2026-12-07', 'dateModified': '2026-12-07', 'author': ORG, 'publisher': ORG, 'mainEntityOfPage': SITE + GIFT_URL},
    {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Best Christmas kitchen and home gifts 2026', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p[2].replace('&amp;', '&'), 'url': p[5]} for i, (w, p, g) in enumerate(GIFT_PICKS)]},
    {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in GIFT_FAQ]},
    {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': SITE + '/guides/'}, {'@type': 'ListItem', 'position': 3, 'name': 'Christmas kitchen gifts', 'item': SITE + GIFT_URL}]},
]
write(GIFT_URL.strip('/') + '/index.html', page('Christmas Kitchen Gift Guide 2026: Best Gifts for Coffee Lovers, Home Cooks & Busy Parents',
      'Best Christmas kitchen gifts 2026: espresso machines, air fryers, robot vacuums, cozy sheets, Dutch ovens and stocking stuffers for cooks and coffee lovers, plus 5 checks so your gift gets used.',
      GIFT_URL, gift_body, image=GIFT_HERO, schema=_gift_schema, preload_img=GIFT_HERO))
EXTRA_PAGES.append((GIFT_URL, '0.9'))

"""Génère les pages HTML du site (python3 tools/build.py depuis la racine du dépôt)."""
import json
import os

SITE = 'https://buyitsmart.fumaops.com'
TAG = 'bloomshop09-20'
UPDATED = '2026-11-02'
# Google Search Console : coller ici le « content » de la balise HTML de vérification (méthode « Balise HTML »).
GSC_VERIFY = ''
# Google Analytics 4 : coller ici l'ID de mesure du flux Web (G-XXXXXXXXXX).
GA_ID = 'G-5P7C3H0959'
# Google Tag Manager : ID du conteneur (GTM-XXXXXXX). Le GA4 se configure dans GTM (balise Google + ID G-…).
GTM_ID = ''
# Pinterest : contenu de la balise <meta name="p:domain_verify"> (Revendiquer le site web).
PIN_VERIFY = 'ac6b99e3c4b6fd89334980767a1009cc'
# GA4 + événement « affiliate_click » à chaque clic vers Amazon (nom du produit, page).
GA_SNIPPET = ('<script async src="https://www.googletagmanager.com/gtag/js?id=__GA__"></script><script>window.dataLayer=window.dataLayer||[];'
              'function gtag(){dataLayer.push(arguments)}gtag("js",new Date());gtag("config","__GA__");'
              'document.addEventListener("click",e=>{const a=e.target.closest(\'a[href*="amazon"]\');if(!a)return;const c=a.closest(".pick");'
              'gtag("event","affiliate_click",{item_name:c?c.querySelector("h3").textContent:a.textContent.trim().slice(0,80),page_path:location.pathname,link_url:a.href,transport_type:"beacon"})})</script>')

# GTM + événement dataLayer « affiliate_click » à chaque clic vers Amazon (déclencheur « Événement personnalisé » dans GTM).
GTM_HEAD = ('<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({"gtm.start":new Date().getTime(),event:"gtm.js"});var f=d.getElementsByTagName(s)[0],'
            'j=d.createElement(s),dl=l!="dataLayer"?"&l="+l:"";j.async=true;j.src="https://www.googletagmanager.com/gtm.js?id="+i+dl;f.parentNode.insertBefore(j,f);'
            '})(window,document,"script","dataLayer","__GTM__");</script><script>document.addEventListener("click",e=>{const a=e.target.closest(\'a[href*="amazon"]\');if(!a)return;'
            'const c=a.closest(".pick");(window.dataLayer=window.dataLayer||[]).push({event:"affiliate_click",item_name:c?c.querySelector("h3").textContent:a.textContent.trim().slice(0,80),'
            'page_path:location.pathname,link_url:a.href})})</script>')
GTM_BODY = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=__GTM__" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'

NAV = '''<header class="wrap"><nav><a class="logo" href="/" aria-label="Buy It Smart home">Buy it <i>smart</i></a><div class="links"><a href="/guides/air-fryer/">Kitchen</a><a href="/guides/robot-vacuum/">Cleaning</a><a href="/guides/coffee-maker/">Coffee</a><a href="/guides/bed-sheets/">Bedroom</a><a href="/#rooms">Storage</a><a href="/about/">How we choose</a></div><a class="pill" href="/guides/robot-vacuum/#checklist">✓ Free checklists</a></nav></header>'''
FOOT = '''<footer><div class="wrap"><b class="flogo">Buy it <i>smart</i></b><br>Smart buying guides for your home. What really matters before you buy, so you only buy it once.<br>As an Amazon Associate we earn from qualifying purchases. This never changes our criteria.<br><a href="/guides/robot-vacuum/">Best robot vacuum guide</a> · <a href="/guides/air-fryer/">Healthy air fryer guide</a> · <a href="/guides/">All guides</a> · <a href="/about/">About &amp; how we choose</a> · <a href="/privacy/">Privacy</a> · <a href="/terms/">Terms</a> · Instagram <a href="https://www.instagram.com/buyitsmartguides/" rel="noopener" target="_blank">@buyitsmartguides</a><br>© 2026 Buy It Smart · Illustration photos: Pixabay &amp; AI-generated</div></footer>'''


def page(title, desc, path, body, image='/assets/img/og.jpg', schema=None, preload_img=None, noindex=False):
    head_extra = (f'<meta name="google-site-verification" content="{GSC_VERIFY}">' if GSC_VERIFY else '') + (GA_SNIPPET.replace('__GA__', GA_ID) if GA_ID else '') + (GTM_HEAD.replace('__GTM__', GTM_ID) if GTM_ID else '') + (f'<meta name="p:domain_verify" content="{PIN_VERIFY}">' if PIN_VERIFY else '')
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    pre = f'<link rel="preload" as="image" href="{preload_img}">' if preload_img else ''
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{'noindex' if noindex else 'index,follow,max-image-preview:large'}"><link rel="canonical" href="{SITE}{path}"><meta property="og:site_name" content="Buy It Smart"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}{image}"><meta property="og:type" content="{'article' if path.startswith('/guides/') else 'website'}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/assets/img/logo-512.png"><meta name="theme-color" content="#F7F3EE">{head_extra}<link rel="preload" href="/assets/fonts/PlayfairDisplay-900-normal.woff2" as="font" type="font/woff2" crossorigin>{pre}<link rel="stylesheet" href="/assets/style.css?v=6">{ld}</head><body>{GTM_BODY.replace('__GTM__', GTM_ID) if GTM_ID else ''}{NAV}<main class="wrap">{body}</main>{FOOT}</body></html>'''


def img(src, alt, cls='', lazy=True, w=1200, h=800):
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img class="{cls}" src="{src}" alt="{alt}" width="{w}" height="{h}"{extra}>'


def write(path, html):
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    with open(path, 'w') as f:
        f.write(html)


ORG = {'@type': 'Organization', 'name': 'Buy It Smart', 'url': SITE, 'logo': SITE + '/assets/img/logo-512.png', 'sameAs': ['https://www.instagram.com/buyitsmartguides/']}

# ---------- Accueil ----------
home = f'''<section class="hero"><div><div class="kick">Smart buying guides for your home</div><h1>Buy it <i>smart.</i><br>Buy it once.</h1><p class="lead">Home buying guides that tell you what really matters before you buy: clear criteria, honest picks for every budget, and checklists you can save.</p>
<form class="search" id="s" role="search"><input id="q" placeholder="What are you shopping for? Robot vacuum, air fryer…" aria-label="Search a buying guide"><button>Find the guide</button></form></div>
<div class="mosaic"><a href="/guides/robot-vacuum/">{img('/assets/img/robot-vacuum.jpg', 'Robot vacuum with LiDAR sensor cleaning a carpet', lazy=False)}<span class="tag">✓ Cleaning</span></a><a href="/guides/air-fryer/">{img('/assets/img/air-fryer.jpg', 'Air fryer with fries on a kitchen counter')}<span class="tag">✓ Kitchen</span></a><a href="/guides/coffee-maker/">{img('/assets/img/coffee.jpg', 'Espresso machine in a cozy kitchen')}<span class="tag">✓ Coffee</span></a></div></section>
<div class="trust"><span><b>No hype.</b> Criteria first, products second</span><span><b>Every budget.</b> Small, medium, premium</span><span><b>Real data.</b> Prices &amp; ratings on Amazon</span></div>
<section class="sec" id="rooms"><h2>Shop smart, room by room</h2><div class="cats">
<a class="cat" href="/guides/air-fryer/">{img('/assets/img/air-fryer.jpg', 'Kitchen appliances buying guides', w=300, h=200)}Kitchen</a><a class="cat" href="/guides/robot-vacuum/">{img('/assets/img/robot-top-wood.jpg', 'Robot vacuum on a wooden floor', w=300, h=200)}Cleaning</a><a class="cat" href="/guides/coffee-maker/">{img('/assets/img/coffee.jpg', 'Coffee machines buying guides', w=300, h=200)}Coffee</a><a class="cat" href="/guides/bed-sheets/">{img('/assets/img/bedroom.jpg', 'Bedding and bedroom buying guides', w=300, h=200)}Bedroom</a><a class="cat" href="/#guides">{img('/assets/img/storage-jars.jpg', 'Kitchen storage jars', w=300, h=200)}Storage</a><a class="cat" href="/#guides">{img('/assets/img/blender.jpg', 'Blender and small appliances', w=300, h=200)}Appliances</a></div></section>
<section class="sec" id="guides" style="padding-top:0"><h2>Latest buying guides</h2><div class="guides">
<a class="card" href="/guides/robot-vacuum/">{img('/assets/img/robot-vacuum.jpg', 'Best robot vacuum 2026 buying guide', 'im')}<div class="bd"><div class="kick">Cleaning</div><h3>Best robot vacuum 2026: the 6 things that matter</h3><p>Navigation, suction, obstacle avoidance… and 3 picks for every budget.</p><div class="meta"><span>7 min read</span><span>· Checklist inside</span></div></div></a>
<a class="card" href="/guides/air-fryer/">{img('/assets/img/air-fryer.jpg', 'Best healthy air fryer 2026 buying guide', 'im')}<div class="bd"><div class="kick">Kitchen</div><h3>Best healthy air fryer 2026: size, coating, cleaning</h3><p>Glass, ceramic or nonstick, basket or oven… and 3 picks for every budget.</p><div class="meta"><span>6 min read</span><span>· Checklist inside</span></div></div></a>
<a class="card" href="/guides/coffee-maker/">{img('/assets/img/cf-breakfast-coffee.jpg', 'Best coffee maker 2026 buying guide', 'im')}<div class="bd"><div class="kick">Coffee</div><h3>Best coffee maker 2026: drip, pod or espresso?</h3><p>Brew style, grinder, cost per cup… and 3 picks for every budget.</p><div class="meta"><span>6 min read</span><span>· Checklist inside</span></div></div></a>
<a class="card" href="/guides/bed-sheets/">{img('/assets/img/bd-white-cotton-sheets.jpg', 'Best bed sheets 2026 buying guide', 'im')}<div class="bd"><div class="kick">Bedroom</div><h3>Best bed sheets 2026: percale, sateen or linen?</h3><p>Weave, fiber, thread count, deep pockets… and 3 picks for every budget.</p><div class="meta"><span>6 min read</span><span>· Checklist inside</span></div></div></a>
<div class="card"><span class="soon">Coming soon</span>{img('/assets/img/pantry.jpg', 'Organized pantry with jars and baskets', 'im')}<div class="bd"><div class="kick">Storage</div><h3>Pantry reset: the only 2 things you need</h3><p>Airtight jars and baskets: how to pick the right ones.</p><div class="meta"><span>4 min read</span><span>· Checklist inside</span></div></div></div></div></section>
<section class="sec" style="padding-top:0"><h2>How we choose</h2><div class="how"><div><b>1. Criteria first</b>We explain what actually changes your daily life with a product, before naming any model.</div><div><b>2. Expert tests &amp; reviews</b>We cross-check published expert tests and recurring buyer complaints, not just the stars.</div><div><b>3. One pick per budget</b>Small, medium, premium. Always check the current price on Amazon.</div></div></section>
<script>document.getElementById('s').addEventListener('submit',e=>{{e.preventDefault();const q=document.getElementById('q').value.trim();if(!q)return;if(/robot|vacuum|roomba|aspir/i.test(q)){{location.href='/guides/robot-vacuum/';return}}if(/air ?fr|fryer|friteuse|airfryer/i.test(q)){{location.href='/guides/air-fryer/';return}}if(/coffee|espresso|keurig|nespresso|caf[eé]|latte/i.test(q)){{location.href='/guides/coffee-maker/';return}}if(/sheet|bedding|duvet|linen|percale|sateen|drap/i.test(q)){{location.href='/guides/bed-sheets/';return}}window.open('https://www.amazon.com/s?k='+encodeURIComponent(q)+'&tag={TAG}','_blank','noopener')}})</script>'''
write('index.html', page('Buy It Smart – Home buying guides: what matters before you buy',
                         'Smart home buying guides: what really matters before you buy a robot vacuum, air fryer or coffee machine, with honest picks for every budget and free checklists.',
                         '/', home, schema=[{'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Buy It Smart', 'url': SITE + '/', 'publisher': ORG}], preload_img='/assets/img/robot-vacuum.jpg'))

# ---------- Guide robot aspirateur ----------
PICKS = [
    ('BEST BUDGET', 'b1', 'Roborock Q10 S5+', 'Apartments, hard floors and long hair, on a budget',
     ['LiDAR navigation and room mapping', 'Dual anti-tangle brushes (great with long hair)', 'Self-emptying dock + mop that lifts on carpets', 'Basic obstacle avoidance: keep floors clear'],
     'https://link.amazon/B0ceuLyPy', '/assets/img/rv-pick-white-dock.jpg', 'White robot vacuum with LiDAR next to its self-emptying dock (illustration)', ''),
    ('BEST OVERALL', 'b2', 'eufy HydroJet robot vacuum &amp; mop', 'Busy homes, pets and mixed floors',
     ['HydroJet roller mop that cleans itself while mopping', 'Zero-tangle brushes for pet and long hair', 'AI obstacle avoidance (cables, socks, pet mess)', 'See the product page for dock details'],
     'https://link.amazon/B0fuQInGd', '/assets/img/rv-pick-mop-station.jpg', 'Robot vacuum and mop with an all-in-one station (illustration)', ' top'),
    ('PREMIUM', 'b3', 'Roborock Saros 10R', 'Large homes that want it all automated',
     ['StarSight 3D navigation + RGB camera', 'Climbs thresholds up to 4 cm (AdaptiLift chassis)', 'Detects dirty areas and re-mops them', 'Premium price: compare with current deals'],
     f'https://www.amazon.com/dp/B0DHCJ571Z?tag={TAG}', '/assets/img/rv-pick-premium-station.jpg', 'Premium robot vacuum with a multi-function station (illustration)', ''),
]
cards = ''.join(f'''<article class="pick{top}"><span class="badge {bc}">{b}</span><div class="phead"><a class="pimg" href="{u}" target="_blank" rel="sponsored nofollow noopener">{img(im, alt, w=800, h=600)}</a><h3 class="h4">{n}</h3></div><div class="for">Best for: {f}</div><ul>{''.join(f'<li>{x}</li>' for x in pts)}</ul><a class="amz" href="{u}" target="_blank" rel="sponsored nofollow noopener">See photos &amp; price on Amazon →</a><div class="price">Price and availability change often: check on Amazon</div></article>''' for b, bc, n, f, pts, u, im, alt, top in PICKS)

STEPS = [
    ('Navigation is the real difference', 'LiDAR (the small tower on top) maps your home and cleans in neat rows, even in the dark. Camera navigation is smart too but needs light. Random “bump &amp; go” models are cheaper but miss spots and take longer.', 'Want no-go zones (kids’ toys, pet bowls)? You need mapping: LiDAR or camera.', '/assets/img/rv-lidar-mapping.jpg', 'Robot vacuum with LiDAR sensor cleaning a wooden floor in straight rows'),
    ('Match suction to your floors', 'A higher suction number (in Pa) isn’t always worth paying for. Mostly hardwood or tile? Mid-range suction is enough. Carpets or pet hair? Go higher and look for automatic carpet boost.', 'Long hair at home? Choose rubber or “anti-tangle” brushes: no more cutting hair off the brush every week.', '/assets/img/rv-carpet-pet-hair.jpg', 'Robot vacuum cleaning pet hair on a carpet, half of it already clean'),
    ('Obstacle avoidance', 'Cables, socks, kids’ toys, pet accidents… Basic models only sense walls and stairs. If your floor isn’t always clear, look for AI or camera-based obstacle avoidance.', 'Read reviews from pet owners: they tell the truth about this feature.', '/assets/img/rv-obstacle-cable-sock.jpg', 'Robot vacuum avoiding a charging cable and a sock, dog in the background'),
    ('Will it actually fit?', 'Measure the space under your sofa and bed, then compare it with the robot’s height. Check the maximum threshold it can climb: door sills, rug edges.', 'Docking stations need free space around them: check the dimensions before you buy.', '/assets/img/rv-under-sofa.jpg', 'Slim robot vacuum fitting under a low sofa'),
    ('A self-emptying base', 'You empty a bag every few weeks instead of a small bin every day. A real plus if someone at home has allergies, since dust stays sealed in the bag.', 'Check the price and availability of replacement bags.', '/assets/img/rv-self-emptying-base.jpg', 'Robot vacuum docked on a self-emptying base station'),
    ('Mopping? Read this first', 'A mop that stays down will wet your rugs. Choose a robot vacuum and mop that lifts its mop on carpets, or that can be set to avoid them.', 'Washing and drying stations reduce odors and maintenance.', '/assets/img/rv-mop-lift-rug.jpg', 'Robot vacuum lifting its mop pads to climb onto a rug'),
]
steps = ''.join(f'<section class="step" id="c{i + 1}"><div class="shead">{img(im, alt, "stepimg", w=800, h=450)}<div><div class="n">0{i + 1}</div><h3>{h}</h3></div></div><p>{p}</p><div class="tip">💡 {t}</div></section>' for i, (h, p, t, im, alt) in enumerate(STEPS))

FAQ = [
    ('What is the best robot vacuum for pet hair?', 'Look for strong suction with automatic carpet boost, rubber or anti-tangle brushes, and AI obstacle avoidance to steer around pet accidents. In our picks, the eufy HydroJet (best overall) and the Roborock Saros 10R (premium) are the strongest fits for homes with pets.'),
    ('LiDAR or camera navigation: which is better?', 'LiDAR maps your home accurately and works in the dark. Camera navigation can also recognize objects but needs light. The best models combine mapping with a camera or 3D sensors for obstacle avoidance.'),
    ('Is a self-emptying robot vacuum worth it?', 'Yes, for most homes. You empty a sealed bag every few weeks instead of a small bin every day, which is cleaner and better for allergies. Check the cost of replacement bags.'),
    ('Do robot vacuums work on thick carpet?', 'Most handle low and medium-pile carpet well. For thick carpet, choose higher suction with carpet boost, and a mop that lifts or a carpet-avoid setting if the robot also mops.'),
    ('How do I choose a robot vacuum that fits under my furniture?', 'Measure the gap under your sofa and bed and compare it with the robot’s height on the product page. Also check the maximum threshold it can climb for door sills and rug edges.'),
]
faq = '<section class="faq" id="faq"><h2>Robot vacuum FAQ</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ) + '</section>'

def check_js(key):
    return '<script>(()=>{const K="'+key+'",b=[...document.querySelectorAll("#clist input")];let st=[];try{st=JSON.parse(localStorage.getItem(K)||"[]")}catch(e){}b.forEach((x,i)=>{x.checked=!!st[i]});const up=()=>{const n=b.filter(x=>x.checked).length;document.getElementById("cnum").textContent=n;document.getElementById("cbar").style.width=(n/b.length*100)+"%";document.getElementById("cdone").hidden=n<b.length;b.forEach(x=>x.closest("li").classList.toggle("on",x.checked));try{localStorage.setItem(K,JSON.stringify(b.map(x=>x.checked)))}catch(e){}};b.forEach(x=>x.addEventListener("change",up));document.getElementById("creset").onclick=()=>{b.forEach(x=>x.checked=false);up()};document.getElementById("csave").onclick=()=>{document.body.classList.add("printcheck");window.print();setTimeout(()=>document.body.classList.remove("printcheck"),500)};up()})()</script>'

CHECK_JS = check_js('bis-check-robot')

guide = f'''<div class="crumb"><a href="/">Home</a> › <a href="/guides/robot-vacuum/">Cleaning</a> › Robot vacuums</div>
<section class="ghead"><div><div class="kick">Smart buying guide · Cleaning</div><h1>Best robot vacuum 2026: how to choose one <i>that actually works</i></h1><p class="lead">Before you buy a robot vacuum, check these 6 things: navigation, suction, obstacle avoidance, height, self-emptying base and mopping. Then pick from our 3 choices for every budget, for pets, carpets and hardwood floors.</p><div class="by"><span>Updated November 2026</span><span>· 7 min read</span><span>· 6 criteria</span></div></div>{img('/assets/img/robot-vacuum.jpg', 'Robot vacuum with LiDAR navigation cleaning a carpet', 'gimg', lazy=False)}</section>
<section class="verdict" id="picks"><h2 class="kick">Quick answer · Our 3 picks for 2026</h2><div class="picks">{cards}</div><p class="disc">As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. Picks are based on our criteria and on published expert tests, not on paid placements. Product photos on this page are illustrations: see the real photos on Amazon.</p></section>
<div class="two"><div><h2 style="margin-bottom:24px">How to choose a robot vacuum: the 6 things that matter</h2>{steps}{faq}</div>
<aside><div class="check" id="checklist"><h3>Before you buy ✓</h3><p class="cprog"><span id="cnum">0</span>/7 checked</p><div class="cbar"><i id="cbar"></i></div><ul id="clist"><li><label><input type="checkbox" data-i="0"><span>LiDAR or camera navigation</span></label><a href="#c1" class="why" aria-label="Why: LiDAR or camera navigation">why?</a></li><li><label><input type="checkbox" data-i="1"><span>Suction that fits your floors</span></label><a href="#c2" class="why" aria-label="Why: Suction that fits your floors">why?</a></li><li><label><input type="checkbox" data-i="2"><span>Obstacle avoidance (if needed)</span></label><a href="#c3" class="why" aria-label="Why: Obstacle avoidance (if needed)">why?</a></li><li><label><input type="checkbox" data-i="3"><span>Height &amp; threshold checked</span></label><a href="#c4" class="why" aria-label="Why: Height &amp; threshold checked">why?</a></li><li><label><input type="checkbox" data-i="4"><span>Self-emptying base</span></label><a href="#c5" class="why" aria-label="Why: Self-emptying base">why?</a></li><li><label><input type="checkbox" data-i="5"><span>Mop that lifts on carpet</span></label><a href="#c6" class="why" aria-label="Why: Mop that lifts on carpet">why?</a></li><li><label><input type="checkbox" data-i="6"><span>Price of spare brushes, filters &amp; bags</span></label><a href="#c5" class="why" aria-label="Why: Price of spare brushes, filters &amp; bags">why?</a></li></ul><p class="cdone" id="cdone" hidden>✓ You’re ready! <a href="#picks">See our 3 picks →</a></p><button type="button" id="csave">⬇ Save the checklist (PDF)</button><button type="button" class="creset" id="creset">Reset</button></div></aside></div>{CHECK_JS}'''

schema = [
    {'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Best robot vacuum 2026: how to choose one that actually works', 'image': [SITE + '/assets/img/robot-vacuum.jpg'], 'datePublished': UPDATED, 'dateModified': UPDATED, 'author': ORG, 'publisher': ORG, 'mainEntityOfPage': SITE + '/guides/robot-vacuum/'},
    {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Best robot vacuums 2026', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p[2].replace('&amp;', '&'), 'url': p[5]} for i, p in enumerate(PICKS)]},
    {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
    {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Robot vacuums', 'item': SITE + '/guides/robot-vacuum/'}]},
]
write('guides/robot-vacuum/index.html', page('Best Robot Vacuum 2026: How to Choose (6 Things That Matter) + 3 Picks',
                                             'Best robot vacuum 2026 for pets, carpet and hardwood floors: LiDAR vs camera, suction, obstacle avoidance, self-emptying base, plus our 3 picks for every budget and a free checklist.',
                                             '/guides/robot-vacuum/', guide, image='/assets/img/robot-vacuum.jpg', schema=schema, preload_img='/assets/img/robot-vacuum.jpg'))

# ---------- Guide friteuse à air (air fryer) ----------
AF_PICKS = [
    ('BEST BUDGET', 'b1', 'COSORI Pro LE 5-Qt Air Fryer', '2 to 4 people, everyday fries, wings &amp; veggies',
     ['5-quart square basket: more usable space than a round one', 'Shake reminder halfway through cooking', 'Basket and crisper plate are dishwasher-safe', 'Nonstick-coated basket: use silicone tongs, never metal'],
     f'https://www.amazon.com/dp/B0936FGLQS?tag={TAG}', '/assets/img/af-pick-square-basket.jpg', 'Compact black air fryer with a square basket (illustration)', ''),
    ('BEST HEALTHY PICK', 'b2', 'Ninja Crispi 4-in-1 Glass Air Fryer', '1 to 2 people, meal prep, cooking in glass',
     ['You cook, serve and store in the same glass container', 'See-through glass: watch it brown without opening', 'Ninja markets the glass containers as PFAS-free (the crisper plate has a ceramic nonstick coating)', 'Small capacity (4 qt): not for a big family'],
     f'https://www.amazon.com/dp/B0DJFB6ZKM?tag={TAG}', '/assets/img/af-pick-glass-bowl.jpg', 'Air fryer with a clear glass bowl and chicken inside (illustration)', ' top'),
    ('PREMIUM', 'b3', 'Breville Smart Oven Air Fryer Pro', 'Families who want to replace the oven and the toaster',
     ['About 1 cu ft: fits a 9×13" pan or 9 slices of bread', '13 cooking functions: air fry, roast, bake, dehydrate…', 'Brushed stainless steel body + mesh air-fry basket', 'Slower to preheat than a basket air fryer'],
     f'https://www.amazon.com/dp/B01N5UPTZS?tag={TAG}', '/assets/img/af-pick-oven.jpg', 'Stainless steel air fryer toaster oven (illustration)', ''),
]
af_cards = ''.join(f'''<article class="pick{top}"><span class="badge {bc}">{b}</span><div class="phead"><a class="pimg" href="{u}" target="_blank" rel="sponsored nofollow noopener">{img(im, alt, w=800, h=600)}</a><h3 class="h4">{n}</h3></div><div class="for">Best for: {f}</div><ul>{''.join(f'<li>{x}</li>' for x in pts)}</ul><a class="amz" href="{u}" target="_blank" rel="sponsored nofollow noopener">See photos &amp; price on Amazon →</a><div class="price">Price and availability change often: check on Amazon</div></article>''' for b, bc, n, f, pts, u, im, alt, top in AF_PICKS)

AF_STEPS = [
    ('Size it to your household', 'Up to 3 quarts: one person. 4 to 5 quarts: two to four people. 6 quarts or an oven-style air fryer: families and batch cooking. Food needs to sit in one layer to get crispy: an overfilled basket steams instead of frying.', 'At the same capacity, a square basket gives you more flat space than a round one.', '/assets/img/af-size-small-medium-large.jpg', 'Small, medium and large air fryers side by side: choosing the right air fryer size'),
    ('Check what touches your food', 'Most baskets have a nonstick coating. It’s fine as long as it isn’t scratched or overheated, but many buyers now prefer glass, stainless steel or ceramic. “PFAS-free” or “PTFE-free” on a product page is the brand’s own claim: read it, and check which parts it covers.', 'Never use metal tongs or scouring pads on a coated basket. Replace the basket if the coating peels.', '/assets/img/af-glass-steel-ceramic-baskets.jpg', 'Glass, stainless steel and ceramic air fryer baskets compared'),
    ('Basket, dual drawer or oven?', 'A single basket is the fastest and crispiest. A dual drawer cooks two foods at once and can finish them together: chicken and veggies ready at the same time. An oven style is bigger with flat trays, bakes and toasts too, but takes longer to preheat and has more to clean.', 'Measure your counter and leave space behind the air fryer: hot air comes out of the back.', '/assets/img/af-basket-dual-drawer-oven.jpg', 'Single basket, dual drawer and oven style air fryers compared'),
    ('Cleaning in 2 minutes', 'You will use it every day, so cleaning decides if you keep using it. Look for a dishwasher-safe basket and crisper plate, few corners where grease hides, and parts that come out easily.', 'Use liners made for air fryers, and never block the airflow holes with foil.', '/assets/img/af-basket-dishwasher.jpg', 'Air fryer basket going into the dishwasher'),
    ('Small features that make a big difference', 'A shake reminder (or a window) means evenly crispy food without guessing. Presets are nice, but you will mostly use 2 or 3: temperature and timer matter more. Check the noise level in reviews if your kitchen is open.', 'A window or glass container lets you check browning without letting the heat out.', '/assets/img/af-shake-fries.jpg', 'Shaking an air fryer basket of fries for even crispiness'),
    ('Is an air fryer actually healthier?', 'It needs far less oil than deep frying, so fried-style food has much less fat. But what you put inside still matters most: vegetables, fish and chicken win. Cook starchy food like fries until golden, not dark brown: over-browning creates more acrylamide.', 'Toss vegetables with one teaspoon of oil: crispy outside, tender inside.', '/assets/img/af-salmon-vegetables.jpg', 'Healthy air fryer meal: salmon and roasted vegetables in the basket'),
]
af_steps = ''.join(f'<section class="step" id="c{i + 1}"><div class="shead">{img(im, alt, "stepimg", w=800, h=450)}<div><div class="n">0{i + 1}</div><h3>{h}</h3></div></div><p>{p}</p><div class="tip">💡 {t}</div></section>' for i, (h, p, t, im, alt) in enumerate(AF_STEPS))

AF_FAQ = [
    ('What is the healthiest air fryer to buy?', 'The one that matches how you cook, with a cooking surface you trust. If you want to avoid traditional nonstick coatings, look at glass, stainless steel or ceramic surfaces. In our picks, the Ninja Crispi cooks in glass containers that Ninja markets as PFAS-free (its crisper plate has a ceramic nonstick coating).'),
    ('What size air fryer do I need?', 'About 2 to 3 quarts for one person, 4 to 5 quarts for two to four people, and 6 quarts or more, or an air fryer oven, for families. Food should fit in one layer to get crispy.'),
    ('Is a dual basket air fryer worth it?', 'Yes if you often cook a main and a side at the same time. If you mostly cook one thing, a single basket is simpler, cheaper and easier to clean.'),
    ('Air fryer or air fryer toaster oven?', 'A basket air fryer is faster and crispier for fries and wings. An air fryer oven is bigger, can bake, toast and roast on flat trays, and can replace a toaster and sometimes the oven, but it preheats more slowly.'),
    ('Are air fryer nonstick coatings safe?', 'Nonstick coatings are generally considered safe when they are not scratched or overheated. Avoid metal utensils and replace a peeling basket. If you prefer to avoid them, choose glass, stainless steel or ceramic surfaces and read the brand’s PFAS-free claims carefully.'),
]
af_faq = '<section class="faq" id="faq"><h2>Air fryer FAQ</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in AF_FAQ) + '</section>'

AF_CHECK = [('Right size for your household', 1), ('Cooking surface you trust (glass, steel, ceramic or nonstick)', 2), ('Basket, dual drawer or oven chosen', 3), ('Counter space measured (+ air vent at the back)', 3), ('Dishwasher-safe basket &amp; plate', 4), ('Shake reminder or window', 5), ('Price of a replacement basket checked', 2)]
af_check = ''.join(f'<li><label><input type="checkbox" data-i="{i}"><span>{t}</span></label><a href="#c{c}" class="why" aria-label="Why: {t}">why?</a></li>' for i, (t, c) in enumerate(AF_CHECK))

af_guide = f'''<div class="crumb"><a href="/">Home</a> › <a href="/guides/air-fryer/">Kitchen</a> › Air fryers</div>
<section class="ghead"><div><div class="kick">Smart buying guide · Kitchen</div><h1>Best healthy air fryer 2026: how to choose <i>the right one</i></h1><p class="lead">Before you buy an air fryer, check these 6 things: size, what touches your food, basket or oven, cleaning, the small features, and what “healthy” really means. Then pick from our 3 choices for every budget.</p><div class="by"><span>Updated November 2026</span><span>· 6 min read</span><span>· 6 criteria</span></div></div>{img('/assets/img/air-fryer.jpg', 'Air fryer with crispy fries and chicken on a kitchen counter', 'gimg', lazy=False)}</section>
<section class="verdict" id="picks"><h2 class="kick">Quick answer · Our 3 picks for 2026</h2><div class="picks">{af_cards}</div><p class="disc">As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. Picks are based on our criteria, published expert tests and brand specs, not on paid placements. Product photos on this page are illustrations: see the real photos on Amazon.</p></section>
<div class="two"><div><h2 style="margin-bottom:24px">How to choose an air fryer: the 6 things that matter</h2>{af_steps}{af_faq}</div>
<aside><div class="check" id="checklist"><h3>Before you buy ✓</h3><p class="cprog"><span id="cnum">0</span>/{len(AF_CHECK)} checked</p><div class="cbar"><i id="cbar"></i></div><ul id="clist">{af_check}</ul><p class="cdone" id="cdone" hidden>✓ You’re ready! <a href="#picks">See our 3 picks →</a></p><button type="button" id="csave">⬇ Save the checklist (PDF)</button><button type="button" class="creset" id="creset">Reset</button></div></aside></div>{check_js('bis-check-airfryer')}'''

af_schema = [
    {'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Best healthy air fryer 2026: how to choose the right one', 'image': [SITE + '/assets/img/air-fryer.jpg'], 'datePublished': UPDATED, 'dateModified': UPDATED, 'author': ORG, 'publisher': ORG, 'mainEntityOfPage': SITE + '/guides/air-fryer/'},
    {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Best air fryers 2026', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p[2], 'url': p[5]} for i, p in enumerate(AF_PICKS)]},
    {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in AF_FAQ]},
    {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Air fryers', 'item': SITE + '/guides/air-fryer/'}]},
]
write('guides/air-fryer/index.html', page('Best Healthy Air Fryer 2026: How to Choose (6 Things That Matter) + 3 Picks',
                                          'Best healthy air fryer 2026: what size you need, glass vs ceramic vs nonstick, basket or oven, easy cleaning, plus our 3 picks for every budget and a free checklist.',
                                          '/guides/air-fryer/', af_guide, image='/assets/img/air-fryer.jpg', schema=af_schema, preload_img='/assets/img/air-fryer.jpg'))

# ---------- Guide Black Friday 2026 (cuisine & maison) ----------
BF_STEPS = [
    ('Check the price history, not the “was” price', 'A big crossed-out price is not proof of a deal. Look at the last 90 days of prices with a free price tracker (Keepa or CamelCamelCamel, as a browser extension or website). A real Black Friday deal is close to the lowest price of the year, not just lower than an inflated “list price”.', 'Set a price alert now: you get an email the moment the price drops, even before Black Friday.'),
    ('Compare the exact model number', 'Brands often sell several versions that look alike: a different capacity, an older generation, or a version without the self-emptying dock. Copy the full model name from the product page and compare it with the one in our guides before you decide the price is good.', 'For robot vacuums, check what is in the box: dock, mop pads, spare brushes and bags.'),
    ('Know what you need before the sale', 'Deals push you toward the bigger, cheaper-looking model. Decide first: how many people you cook for (air fryer size), and your floors, pets and home size (robot vacuum). Our two buying guides take 5 minutes and give you the right type.', 'Write down your top 3 must-have features and your maximum price.'),
    ('Count the running costs', 'A cheap robot vacuum can cost more over time if its bags, filters and brushes are expensive or hard to find. For air fryers, check the price of a replacement basket or crisper plate.', 'Search the model name + “replacement bags” or “replacement basket” on Amazon before you buy.'),
    ('Check who sells it and the return window', 'Prefer items shipped and sold by Amazon or by the brand’s official store. Check the return date shown at checkout: Amazon has offered extended returns on holiday purchases in recent years, which helps for gifts.', 'Keep the box until the return date if it is a gift.'),
    ('Don’t wait for the last minute', 'Popular deals sell out, and many Black Friday prices start days before the Friday. If the price you wanted shows up early, it is usually smarter to take it than to wait for a lower one that may never come.', 'Come back to this page: we update it when Amazon announces its Black Friday dates.'),
]
bf_steps = ''.join(f'<section class="step" id="c{i + 1}"><div class="shead"><div><div class="n">0{i + 1}</div><h3>{h}</h3></div></div><p>{p}</p><div class="tip">💡 {t}</div></section>' for i, (h, p, t) in enumerate(BF_STEPS))
BF_FOR = {  # idée cadeau par produit (produits déjà vérifiés dans les deux guides)
    'COSORI Pro LE 5-Qt Air Fryer': ('Air fryer', 'a first air fryer, new homeowners, families of 2 to 4'),
    'Ninja Crispi 4-in-1 Glass Air Fryer': ('Air fryer', 'healthy cooks, small kitchens and meal prep'),
    'Breville Smart Oven Air Fryer Pro': ('Air fryer oven', 'hosts and families who want to replace the oven and toaster'),
    'Roborock Q10 S5+': ('Robot vacuum', 'apartments, hard floors and long hair'),
    'eufy HydroJet robot vacuum &amp; mop': ('Robot vacuum + mop', 'pet owners and busy homes with mixed floors'),
    'Roborock Saros 10R': ('Robot vacuum + mop', 'large homes that want everything automated'),
}
PRICE_TIP = 'Good deal = near its lowest price of the last 90 days'
AMZ_TXT = 'Check today’s price on Amazon →'
bf_cards = ''.join(f'''<article class="pick"><span class="badge b2">{BF_FOR[n][0].upper()}</span><div class="phead"><a class="pimg" href="{u}" target="_blank" rel="sponsored nofollow noopener">{img(im, alt, w=800, h=600)}</a><h3 class="h4">{n}</h3></div><div class="for">Great gift for {BF_FOR[n][1]}</div><ul>{''.join(f'<li>{x}</li>' for x in pts[:3])}</ul><a class="amz" href="{u}" target="_blank" rel="sponsored nofollow noopener">{AMZ_TXT}</a><div class="price">{PRICE_TIP}</div></article>''' for b, bc, n, f, pts, u, im, alt, top in AF_PICKS + PICKS)
BF_FAQ = [
    ('When is Black Friday 2026?', 'Black Friday 2026 is on Friday, November 27, 2026, the day after Thanksgiving (Thursday, November 26). Cyber Monday is on Monday, November 30, 2026.'),
    ('When does Amazon’s Black Friday sale start in 2026?', 'As of early November 2026, Amazon has not announced its Black Friday dates. In recent years its Black Friday sale started several days before the Friday. We will update this guide as soon as the dates are official.'),
    ('Is Black Friday the cheapest time to buy an air fryer or a robot vacuum?', 'Often, but not always: prices can be just as low during Prime Day or other sales. The only reliable test is the price history of the exact model: if today’s price is at or near its lowest of the last 90 days, it is a good deal.'),
    ('What is a good kitchen gift for mom or for new homeowners?', 'A basket air fryer is one of the most used kitchen gifts: the COSORI Pro LE 5-Qt for a family, the Ninja Crispi glass air fryer for a healthy cook or a small kitchen. For new homeowners, a robot vacuum like the Roborock Q10 S5+ saves time every day.'),
    ('Are special “Black Friday” models worse than regular ones?', 'Sometimes stores sell versions with small differences (smaller capacity, fewer accessories). Compare the exact model number with the one in a trusted review before you buy.'),
]
bf_faq = '<section class="faq" id="faq"><h2>Black Friday FAQ</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in BF_FAQ) + '</section>'
BF_CHECK = [('Price history checked (90 days)', 1), ('Exact model number compared', 2), ('Right size / type for my home', 3), ('Running costs checked (bags, filters, basket)', 4), ('Sold by Amazon or official store', 5), ('Return date noted (for gifts)', 5), ('Price alert set', 6)]
bf_check = ''.join(f'<li><label><input type="checkbox" data-i="{i}"><span>{t}</span></label><a href="#c{c}" class="why" aria-label="Why: {t}">why?</a></li>' for i, (t, c) in enumerate(BF_CHECK))
BF_URL = '/guides/black-friday-kitchen-home-deals/'
BF_HERO = img('/assets/img/air-fryer.jpg', 'Air fryer with crispy fries on a kitchen counter, a popular Black Friday kitchen deal', 'gimg', lazy=False)
bf_guide = (f'''<div class="crumb"><a href="/">Home</a> › <a href="/guides/">Guides</a> › Black Friday 2026</div>
<section class="ghead"><div><div class="kick">Smart buying guide · Black Friday 2026</div><h1>Black Friday 2026 kitchen &amp; home deals: <i>how to spot a real deal</i></h1><p class="lead">Black Friday is on <b>November 27, 2026</b> and Cyber Monday on <b>November 30</b>. Before you buy an air fryer or a robot vacuum on sale, use these 6 checks to tell a real deal from a fake discount, then pick from our shortlist: smart buys and gift ideas for every home.</p><div class="by"><span>Updated November 2026</span><span>· 5 min read</span><span>· 6 checks</span></div></div>{BF_HERO}</section>
<section class="verdict" id="picks"><h2 class="kick">Our Black Friday shortlist · 6 smart buys and gift ideas</h2><div class="picks">{bf_cards}</div><p class="disc">As an Amazon Associate we earn from qualifying purchases, at no extra cost to you. We don’t list prices because they change constantly during Black Friday: always check the current price and its history. Product photos on this page are illustrations: see the real photos on Amazon. Full reviews: <a href="/guides/air-fryer/"><u>air fryer guide</u></a> · <a href="/guides/robot-vacuum/"><u>robot vacuum guide</u></a>.</p></section>
<div class="two"><div><h2 style="margin-bottom:24px">How to spot a real Black Friday deal: 6 checks</h2>{bf_steps}{bf_faq}</div>
<aside><div class="check" id="checklist"><h3>Black Friday checklist ✓</h3><p class="cprog"><span id="cnum">0</span>/{len(BF_CHECK)} checked</p><div class="cbar"><i id="cbar"></i></div><ul id="clist">{bf_check}</ul><p class="cdone" id="cdone" hidden>✓ Ready to buy smart! <a href="#picks">See the shortlist →</a></p><button type="button" id="csave">⬇ Save the checklist (PDF)</button><button type="button" class="creset" id="creset">Reset</button></div></aside></div>'''
            + check_js('bis-check-blackfriday'))
bf_schema = [
    {'@context': 'https://schema.org', '@type': 'Article', 'headline': 'Black Friday 2026 kitchen & home deals: how to spot a real deal', 'image': [SITE + '/assets/img/air-fryer.jpg'], 'datePublished': UPDATED, 'dateModified': UPDATED, 'author': ORG, 'publisher': ORG, 'mainEntityOfPage': SITE + BF_URL},
    {'@context': 'https://schema.org', '@type': 'ItemList', 'name': 'Black Friday 2026 kitchen and home shortlist', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': p[2].replace('&amp;', '&'), 'url': p[5]} for i, p in enumerate(AF_PICKS + PICKS)]},
    {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in BF_FAQ]},
    {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': SITE + '/guides/'}, {'@type': 'ListItem', 'position': 3, 'name': 'Black Friday 2026', 'item': SITE + BF_URL}]},
]
write(BF_URL.strip('/') + '/index.html', page('Black Friday 2026 Kitchen & Home Deals: Air Fryers, Robot Vacuums + How to Spot a Real Deal',
      'Black Friday 2026 (Nov 27) kitchen and home deals: 6 checks to spot a real air fryer or robot vacuum deal, plus our shortlist of 6 smart buys and gift ideas.',
      BF_URL, bf_guide, image='/assets/img/air-fryer.jpg', schema=bf_schema, preload_img='/assets/img/air-fryer.jpg'))

# ---------- À propos ----------
about = '''<div class="prose"><div class="kick">About</div><h1>How we choose</h1><p>Buy It Smart helps you buy the right product the first time. Every guide starts with the criteria that change your daily life, then gives one pick per budget.</p><h2>Our method</h2><ul><li><b>Criteria first.</b> We explain what to look for before naming any model.</li><li><b>Expert tests &amp; reviews.</b> We cross-check published expert tests and the recurring complaints of verified buyers.</li><li><b>One pick per budget.</b> Small, medium and premium, so everyone finds an option.</li><li><b>Honest limits.</b> We tell you what a product does not do. Specs and prices change: always check the product page.</li></ul><h2>How we earn money</h2><p>As an Amazon Associate we earn from qualifying purchases. When you buy through our links, we may receive a commission at no extra cost to you. It never changes our criteria or our picks.</p><h2>Photos</h2><p>Illustration photos come from Pixabay or are AI-generated illustrations. Real product photos and prices are on Amazon.</p><h2>Contact</h2><p>Instagram: <a href="https://www.instagram.com/buyitsmartguides/" target="_blank" rel="noopener"><u>@buyitsmartguides</u></a></p></div>'''
write('about/index.html', page('About Buy It Smart & how we choose products', 'How Buy It Smart chooses products: criteria first, expert tests and buyer reviews, one pick per budget.', '/about/', about, schema=[{'@context': 'https://schema.org', **ORG}]))

priv = '''<div class="prose"><div class="kick">Legal</div><h1>Privacy policy</h1><p>Last updated: November 2026.</p><h2>What we collect</h2><p>This site has no account, no form and no newsletter. We do not ask for any personal data.</p><h2>Amazon links</h2><p>Buy It Smart is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. When you click a link to Amazon, Amazon may use cookies to attribute a purchase. Amazon's own privacy notice applies on its website.</p>'''+("<h2>Audience measurement</h2><p>We use Google Analytics to count visits and see which guides and links are useful (pages viewed, clicks to Amazon, device and country). Google may set cookies for this. We do not use it to identify you. You can block it with your browser settings or the <a href=\"https://tools.google.com/dlpage/gaoptout\" target=\"_blank\" rel=\"noopener\"><u>Google Analytics opt-out add-on</u></a>.</p>" if (GA_ID or GTM_ID) else '')+'''<h2>Hosting</h2><p>The site is hosted by Vercel, which may keep technical logs (such as IP addresses) for security and performance.</p><h2>Contact</h2><p>Questions: Instagram <a href="https://www.instagram.com/buyitsmartguides/" target="_blank" rel="noopener"><u>@buyitsmartguides</u></a>.</p></div>'''
# La page de confidentialité contient une section « Fuma Ops Publisher » ajoutée à la main : ne pas l'écraser.
if not (os.path.exists('privacy/index.html') and 'Publisher' in open('privacy/index.html').read()):
    write('privacy/index.html', page('Privacy policy – Buy It Smart', 'Privacy policy of Buy It Smart.', '/privacy/', priv))


# ---------- Conditions d'utilisation + retour d'autorisation TikTok ----------
terms = '''<div class="prose"><div class="kick">Legal</div><h1>Terms of service</h1><p>Last updated: November 2026.</p><h2>What this site is</h2><p>Buy It Smart publishes free home buying guides and the related posts and videos on our social accounts (Facebook, Instagram, TikTok). Our content is for general information: always check the product page, price and conditions before you buy.</p><h2>Affiliate links</h2><p>As an Amazon Associate we earn from qualifying purchases. Clicking a link costs you nothing extra and never changes our picks.</p><h2>Our publishing tool</h2><p>We use our own internal tool to publish our videos to our own social accounts through the platforms' official APIs (including the TikTok Content Posting API). It only acts on accounts we own, with our explicit authorization, and stores no data about other users.</p><h2>Intellectual property</h2><p>Texts and visuals are ours unless stated otherwise (illustration photos: Pixabay or AI-generated; music credited in each video).</p><h2>Contact</h2><p>Instagram <a href="https://www.instagram.com/buyitsmartguides/" target="_blank" rel="noopener"><u>@buyitsmartguides</u></a>.</p></div>'''
write('terms/index.html', page('Terms of service – Buy It Smart', 'Terms of service of Buy It Smart.', '/terms/', terms))
cb = '''<div class="prose"><div class="kick">Authorization</div><h1>Almost done ✓</h1><p id="msg">Copy the code below and send it back to finish connecting your account.</p><p><textarea id="code" readonly style="width:100%;min-height:120px;font:14px monospace;padding:12px;border-radius:12px;border:1px solid var(--line)"></textarea></p><p><button id="cp" class="pill" style="border:0;cursor:pointer">Copy the code</button></p></div>
<script>const q=new URLSearchParams(location.search);const c=q.get('code');const e=q.get('error');document.getElementById('code').value=c?('code='+c+'\\nstate='+(q.get('state')||'')):('error='+(e||'none')+' '+(q.get('error_description')||''));if(!c)document.getElementById('msg').textContent='No code received: the authorization was cancelled or failed.';document.getElementById('cp').onclick=()=>{navigator.clipboard.writeText(document.getElementById('code').value);document.getElementById('cp').textContent='Copied ✓'}</script>'''
write('tiktok/callback/index.html', page('Authorization – Buy It Smart', 'Authorization callback.', '/tiktok/callback/', cb, noindex=True))
write('oauth/callback/index.html', page('Authorization – Buy It Smart', 'Authorization callback.', '/oauth/callback/', cb, noindex=True))

exec(open('tools/categories.py').read())

# ---------- Tous les guides + 404 ----------
GUIDES = [('/guides/christmas-kitchen-gifts/', '/assets/img/coffee.jpg', 'Christmas 2026', 'Christmas kitchen gift guide 2026: gifts they’ll actually use', '6 picks from our guides, 8 gift ideas and stocking stuffers for cooks and coffee lovers.', '6 min read'),
          ('/guides/black-friday-kitchen-home-deals/', '/assets/img/air-fryer.jpg', 'Black Friday 2026', 'Black Friday 2026: how to spot a real kitchen &amp; home deal', '6 checks before you buy on sale + our shortlist of 6 smart gifts.', '5 min read'),
          ('/guides/air-fryer/', '/assets/img/air-fryer.jpg', 'Kitchen', 'Best healthy air fryer 2026: size, coating, cleaning', 'Glass, ceramic or nonstick, basket or oven… and 3 picks for every budget.', '6 min read'),
          ('/guides/coffee-maker/', '/assets/img/cf-breakfast-coffee.jpg', 'Coffee', 'Best coffee maker 2026: drip, pod or espresso?', 'Brew style, grinder, cost per cup… and 3 picks for every budget.', '6 min read'),
          ('/guides/bed-sheets/', '/assets/img/bd-white-cotton-sheets.jpg', 'Bedroom', 'Best bed sheets 2026: percale, sateen or linen?', 'Weave, fiber, thread count, deep pockets… and 3 picks for every budget.', '6 min read'),
          ('/guides/robot-vacuum/', '/assets/img/robot-vacuum.jpg', 'Cleaning', 'Best robot vacuum 2026: the 6 things that matter', 'Navigation, suction, obstacle avoidance… and 3 picks for every budget.', '7 min read')]
gcards = ''.join(f'''<a class="card" href="{u}">{img(im, t, 'im', w=600, h=400)}<div class="bd"><div class="kick">{k}</div><h2 class="h3" style="font-size:24px;margin-top:8px;line-height:1.15">{t}</h2><p>{d}</p><div class="meta"><span>{r}</span><span>· Checklist inside</span></div></div></a>''' for u, im, k, t, d, r in GUIDES)
hub_body = f'''<div class="crumb"><a href="/">Home</a> › Guides</div><section class="sec" style="padding-top:10px"><div class="kick">Smart buying guides</div><h1 style="font-size:48px">All our buying guides</h1><p class="lead">What really matters before you buy, then one exact pick per budget, with a free checklist in every guide.</p><div class="guides">{gcards}</div></section>'''
write('guides/index.html', page('All buying guides – Buy It Smart', 'All Buy It Smart buying guides: robot vacuums, air fryers, coffee makers, bed sheets and more. What matters before you buy, exact picks for every budget and free checklists.', '/guides/', hub_body,
      schema=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'All buying guides', 'url': SITE + '/guides/', 'hasPart': [{'@type': 'Article', 'headline': g[3], 'url': SITE + g[0]} for g in GUIDES]},
              {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'}, {'@type': 'ListItem', 'position': 2, 'name': 'Guides', 'item': SITE + '/guides/'}]}]))
nf = '''<div class="prose"><div class="kick">404</div><h1>This page doesn’t exist</h1><p>The link may be old or mistyped. Here is where to go next:</p><ul><li><a href="/guides/air-fryer/"><u>Best healthy air fryer guide</u></a></li><li><a href="/guides/robot-vacuum/"><u>Best robot vacuum guide</u></a></li><li><a href="/guides/coffee-maker/"><u>Best coffee maker guide</u></a></li><li><a href="/guides/bed-sheets/"><u>Best bed sheets guide</u></a></li><li><a href="/guides/black-friday-kitchen-home-deals/"><u>Black Friday 2026 guide</u></a></li><li><a href="/guides/"><u>All buying guides</u></a></li></ul></div>'''
write('404.html', page('Page not found – Buy It Smart', 'This page does not exist.', '/404', nf, noindex=True))

exec(open('tools/usecases.py').read())
exec(open('tools/products.py').read())
exec(open('tools/gifts.py').read())
exec(open('tools/pins.py').read())

pages = [('/', '1.0'), ('/guides/', '0.6'), ('/guides/black-friday-kitchen-home-deals/', '0.9'), ('/guides/robot-vacuum/', '0.9'), ('/guides/air-fryer/', '0.9'), ('/guides/coffee-maker/', '0.9'), ('/guides/bed-sheets/', '0.9'), ('/about/', '0.3'), ('/privacy/', '0.1')]
pages += [(u, '0.7') for u in PIN_PAGES]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'
      + ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{UPDATED}</lastmod><priority>{pr}</priority>' + (f'<image:image><image:loc>{SITE}/assets/img/robot-vacuum.jpg</image:loc></image:image>' if 'robot' in p else f'<image:image><image:loc>{SITE}/assets/img/cf-breakfast-coffee.jpg</image:loc></image:image>' if 'coffee' in p else f'<image:image><image:loc>{SITE}/assets/img/bd-white-cotton-sheets.jpg</image:loc></image:image>' if 'bed-sheets' in p else f'<image:image><image:loc>{SITE}/assets/img/air-fryer.jpg</image:loc></image:image>' if ('air-fryer' in p or 'black-friday' in p) else '') + '</url>' for p, pr in pages + EXTRA_PAGES) + '</urlset>\n')
print('ok')

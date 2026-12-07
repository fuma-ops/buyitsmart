"""Pinterest sur tout le site (exécuté par tools/build.py après toutes les pages).
1) Chaque pin de tools/pins.json renvoie DIRECTEMENT vers son guide complet (aucun clic de plus) :
   l'image du pin (2:3) + le bouton « Save on Pinterest » sont insérés en haut du guide.
2) Chaque image du site devient épinglable : data-pin-media / data-pin-description / data-pin-url
   (lus aussi par l'extension Pinterest) + un bouton rouge « Save » posé sur l'image.
   Lien épinglé = la page de notre site (jamais Amazon) ; mention d'affiliation dans chaque description.
3) /pins/ : galerie de tous les pins, chacun menant à son guide."""
import glob as _glob
import html as _h
import re as _re
from urllib.parse import urlencode as _ue

PINS = json.load(open('tools/pins.json'))
AFF = 'Affiliate link: I may earn a commission at no extra cost to you. #affiliate'
TAGS = [  # (motif dans le chemin, hashtags)
    ('christmas', ['#christmasgifts', '#giftideas', '#kitchengifts', '#giftsforcooks', '#coffeegifts']),
    ('coffee', ['#coffeemaker', '#espressomachine', '#coffeelovers', '#coffeebar', '#kitchenappliances']),
    ('air-fryer', ['#airfryer', '#airfryerrecipes', '#healthycooking', '#kitchengadgets', '#kitchenappliances']),
    ('robot', ['#robotvacuum', '#cleaningtips', '#cleaninghacks', '#smarthome', '#homecleaning']),
    ('bed', ['#bedsheets', '#bedding', '#bedroomdecor', '#cozybedroom', '#sleepbetter']),
    ('black-friday', ['#blackfriday', '#blackfridaydeals', '#kitchendeals', '#homedeals', '#giftideas']),
]
BASE_TAGS = ['#homeessentials', '#buyingguide', '#homebuyingguide']


def _tags(path):
    for k, t in TAGS:
        if k in path:
            return (t + BASE_TAGS)[:8]
    return (['#kitchenappliances', '#cleaningtips', '#bedroomdecor'] + BASE_TAGS)[:8]


def _clip(lines):
    text = '\n'.join(x for x in lines if x)
    return text if len(text) <= 500 else text[:497] + '…'


def pin_link(url, media, desc):
    return 'https://www.pinterest.com/pin/create/button/?' + _ue({'url': url, 'media': media, 'description': desc})


PIN_SVG = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-3.6 19.3c-.1-.8-.2-2 0-2.9l1.2-5s-.3-.6-.3-1.5c0-1.4.8-2.4 1.8-2.4.9 0 1.3.6 1.3 1.4 0 .9-.5 2.2-.8 3.4-.2 1 .5 1.8 1.5 1.8 1.8 0 3.2-1.9 3.2-4.7 0-2.5-1.8-4.2-4.3-4.2-2.9 0-4.6 2.2-4.6 4.4 0 .9.3 1.8.8 2.3.1.1.1.2.1.3l-.3 1.2c0 .2-.2.2-.4.1-1.3-.6-2.1-2.5-2.1-4 0-3.3 2.4-6.3 6.9-6.3 3.6 0 6.4 2.6 6.4 6 0 3.6-2.3 6.5-5.4 6.5-1.1 0-2.1-.6-2.4-1.2l-.7 2.5c-.2.9-.9 2.1-1.3 2.8A10 10 0 1 0 12 2z"/></svg>'
PIN_CSS = ('<style>.pinbtn{display:inline-flex;align-items:center;gap:8px;background:#E60023;color:#fff!important;font-weight:800;padding:12px 20px;border-radius:999px;text-decoration:none;font-size:16px}'
           '.pinbtn:hover{background:#ad081b}.pinrow{display:flex;align-items:center;gap:16px;margin:18px 0 4px}.pinrow img{width:92px;height:auto;border-radius:10px;box-shadow:0 6px 16px rgba(0,0,0,.15)}'
           '.pinrow small{display:block;font-size:13px;opacity:.7;margin-top:6px}.pinsave{position:absolute;z-index:5;display:flex;align-items:center;justify-content:center;width:30px;height:30px;'
           'border-radius:50%;background:#E60023;color:#fff;box-shadow:0 2px 6px rgba(0,0,0,.25);opacity:.85;transition:opacity .15s,transform .15s}.pinsave:hover{opacity:1;transform:scale(1.1)}.pinsave svg{width:18px;height:18px}'
'.pingrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:26px;margin-top:24px}.pingrid a.pc{display:block;text-decoration:none;color:inherit}'
           '.pingrid img{width:100%;height:auto;border-radius:14px}.pingrid h2{font-size:19px;line-height:1.2;margin:10px 0 8px}</style>')
# Bouton « Save » posé sur chaque image épinglable (positionné sur la page, donc jamais imbriqué dans un lien).
PIN_JS = ('<script>(()=>{const svg=' + json.dumps(PIN_SVG) + ',L=[];'
          'function mk(i){const a=document.createElement("a");a.className="pinsave";a.target="_blank";a.rel="noopener noreferrer";'
          'a.href="https://www.pinterest.com/pin/create/button/?"+new URLSearchParams({url:i.dataset.pinUrl,media:i.dataset.pinMedia,description:i.dataset.pinDescription});'
          'a.setAttribute("aria-label","Save this image on Pinterest");a.innerHTML=svg;a.title="Save on Pinterest";'
          'a.addEventListener("click",()=>{try{navigator.clipboard&&navigator.clipboard.writeText(i.dataset.pinDescription.split("\\n")[0])}catch(_){}});document.body.appendChild(a);L.push([i,a])}'
          'function place(){for(const[i,a]of L){const r=i.getBoundingClientRect(),ok=r.width>=140&&r.height>=90&&getComputedStyle(i).visibility!=="hidden";'
          'a.style.display=ok?"":"none";if(ok){a.style.left=(r.right+scrollX-38)+"px";a.style.top=(r.top+scrollY+8)+"px"}}}'
          'function init(){document.querySelectorAll("img[data-pin-media]").forEach(mk);place();addEventListener("resize",place);addEventListener("load",place);'
          'if(window.ResizeObserver)new ResizeObserver(place).observe(document.body)}'
          'document.readyState==="loading"?document.addEventListener("DOMContentLoaded",init):init();'
          'document.addEventListener("click",e=>{const b=e.target.closest(".pinbtn");if(b&&b.dataset.title)try{navigator.clipboard.writeText(b.dataset.title)}catch(_){}})})()</script>')


def _meta(src, prop):
    m = _re.search(rf'<meta (?:property|name)="{prop}" content="([^"]*)"', src)
    return _h.unescape(m.group(1)) if m else ''


GUIDE_PIN = {p['guide']: p for p in PINS}

for f in sorted(_glob.glob('**/index.html', recursive=True)):
    src = open(f, encoding='utf-8').read()
    if 'content="noindex' in src or 'data-pin-media' in src:
        continue
    path = '/' + f[:-len('index.html')]
    url = SITE + path
    title = _meta(src, 'og:title').replace(' – Buy It Smart', '').strip()
    desc = _meta(src, 'description')
    tags = ' '.join(_tags(path))

    def _attr(m):
        tag = m.group(0)
        s = _re.search(r'src="([^"]+)"', tag).group(1)
        if not s.startswith('/assets/img/') or 'logo' in s or not s.lower().endswith(('.jpg', '.jpeg', '.png')):
            return tag
        alt = _h.unescape((_re.search(r'alt="([^"]*)"', tag) or [None, ''])[1]).replace(' (illustration)', '')
        d = _clip([title, f'{alt}.' if alt else '', desc, AFF, tags])
        return tag[:-1] + f' data-pin-media="{SITE}{s}" data-pin-url="{url}" data-pin-description="{_h.escape(d)}">'

    main_start, main_end = src.find('<main'), src.find('</main>')
    if main_start < 0:
        continue
    body = _re.sub(r'<img [^>]*>', _attr, src[main_start:main_end])
    p = GUIDE_PIN.get(path)
    if p:  # le pin arrive ici : son image + le bouton en haut du guide complet
        d = _clip([p['pin_title'], p['desc'], f"Category: {p['category']}", AFF, ' '.join(_tags(path))])
        row = (f'<div class="pinrow"><img src="{p["image"]}" alt="{_h.escape(p["alt"])}" width="1000" height="1500" data-pin-nopin="true">'
               f'<div><a class="pinbtn" href="{_h.escape(pin_link(url, SITE + p["image"], d))}" target="_blank" rel="noopener noreferrer" data-title="{_h.escape(p["pin_title"])}">{PIN_SVG}Save this guide on Pinterest</a>'
               f'<small>{_h.escape(p["pin_title"])}</small></div></div>')
        body, n = _re.subn(r'(<div class="by">.*?</div>)', lambda m: m.group(1) + row, body, count=1, flags=_re.S)
        assert n == 1, path
    if 'data-pin-media' not in body:
        continue
    src = src[:main_start] + body + src[main_end:]
    src = src.replace('</head>', PIN_CSS + '</head>', 1).replace('</body>', PIN_JS + '</body>', 1)
    write(f, src)

grid = ''.join(f'''<div><a class="pc" href="{p['guide']}"><img src="{p['image']}" alt="{_h.escape(p['alt'])}" width="1000" height="1500" loading="lazy" decoding="async"><h2>{p['pin_title']}</h2></a>'''
               f'''<a class="pinbtn" href="{_h.escape(pin_link(SITE + p['guide'], SITE + p['image'], _clip([p['pin_title'], p['desc'], f"Category: {p['category']}", AFF, ' '.join(_tags(p['guide']))])))}" target="_blank" rel="noopener noreferrer" data-title="{_h.escape(p['pin_title'])}">{PIN_SVG}Save on Pinterest</a></div>''' for p in PINS)
write('pins/index.html', page('Pins: smart buying picks to save on Pinterest – Buy It Smart',
      'Our buying-guide pins: the best picks for every budget, ready to save on Pinterest. Coffee makers, air fryers, robot vacuums, bedding and more.', '/pins/',
      PIN_CSS + f'<div class="crumb"><a href="/">Home</a> › Pins</div><section class="sec" style="padding-top:10px"><div class="kick">Save for later</div><h1 style="font-size:46px">Smart picks to save on Pinterest</h1><p class="lead">Each pin opens the full buying guide: the picks for every budget and what to check before you buy.</p><div class="pingrid">{grid}</div></section>' + PIN_JS,
      schema=[{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Buy It Smart pins', 'url': SITE + '/pins/',
               'hasPart': [{'@type': 'Article', 'headline': p['title'], 'url': SITE + p['guide'], 'image': SITE + p['image']} for p in PINS]}]))
PIN_PAGES = ['/pins/']

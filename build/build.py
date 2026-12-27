#!/usr/bin/env python3
"""Builds THE SOUND site (run from the repo root: python3 build/build.py site): static English and Danish pages, SEO files.
usage: build.py OUTDIR [--preview]   (--preview: links end in index.html so the artifact preview can follow them)
"""
import json, os, posixpath, re, shutil, sys, html
from content import *

OUT = sys.argv[1]
PREVIEW = '--preview' in sys.argv
SRC = os.path.dirname(os.path.abspath(__file__))
V = '13'
GTM = 'GTM-N8D79FQ6'
OG = SITE + '/img/og.jpg'
esc = html.escape

HERO_SVG = open(os.path.join(SRC, 'hero-map.svg')).read()

def path(pid, lang): return PATHS[pid][0 if lang == 'en' else 1]
def url(pid, lang): return SITE + path(pid, lang)

def rel(frm, to):
    """relative link between two site paths (both end in / for pages)"""
    a = posixpath.dirname(frm.rstrip('/') + '/x')
    r = posixpath.relpath(to, a) if to != '/' else posixpath.relpath('/', a)
    if to.endswith('/') and not r.endswith('/'): r += '/'
    if r == './': r = './'
    if PREVIEW and r.endswith('/'): r += 'index.html'
    return r

def base(frm):
    d = frm.strip('/').count('/') + (1 if frm.strip('/') else 0)
    return '../' * d

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(',', ':')) + '</script>'

ORG = {'@type': 'Organization', '@id': SITE + '/#org', 'name': 'THE SOUND', 'url': SITE + '/', 'logo': SITE + '/img/logo.png',
       'description': 'THE SOUND is a collection of printed guidebooks about places. Book one: North Zealand, Denmark.',
       'sameAs': ['https://www.instagram.com/thesound/']}

def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(items)]}

def head(lang, pid, title, desc, graph, here, og_type='website', extra=''):
    en, da = url(pid, 'en'), url(pid, 'da')
    b = base(here)
    return f'''<!DOCTYPE html>
<html lang="{lang}" data-base="{b}">
<head>
<meta charset="utf-8">
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':
new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
}})(window,document,'script','dataLayer','{GTM}');</script>
<!-- End Google Tag Manager -->
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>document.documentElement.className+=' js';</script>{extra}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url(pid, lang)}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="da" href="{da}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="THE SOUND">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url(pid, lang)}">
<meta property="og:image" content="{OG}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="THE SOUND, book one: North Zealand">
<meta property="og:locale" content="{'da_DK' if lang == 'da' else 'en_GB'}">
<meta property="og:locale:alternate" content="{'en_GB' if lang == 'da' else 'da_DK'}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121110">
<link rel="icon" href="{b}favicon.ico" sizes="48x48">
<link rel="icon" href="{b}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{b}apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;1,6..96,400&family=EB+Garamond:ital,wght@0,400;1,400&family=Jost:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{b}style.css?v={V}">
{ld({'@context': 'https://schema.org', '@graph': [ORG] + graph})}
</head>
'''

def body_open(home=False):
    return f'''<body{' class="is-loading" data-home' if home else ' class="inner"'}>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<div class="grain" aria-hidden="true"></div>
'''

def nav(lang, pid, here, home=False):
    u = UI[lang]
    other = u['other']
    alt = rel(here, path(pid, other))
    cur_en = ' aria-current="true"' if lang == 'en' else ''
    cur_da = ' aria-current="true"' if lang == 'da' else ''
    en_href = rel(here, path(pid, 'en')); da_href = rel(here, path(pid, 'da'))
    logo = '#top' if home else rel(here, path('home', lang))
    mid = u['navMid'] if home else f'<a href="{rel(here, path("nz", lang))}">{u["guides"]}</a> · <a href="{rel(here, path("journal", lang))}">{u["journal"]}</a> · <a href="{rel(here, path("hosts", lang))}">{u["hosts"]}</a>'
    return f'''<header class="nav">
  <a href="{logo}" class="nav-logo" translate="no">THE SOUND</a>
  <span class="nav-mid">{mid}</span>
  <span class="nav-right"><span class="lang" role="group" aria-label="{'Sprog' if lang == 'da' else 'Language'}"><a href="{da_href}" hreflang="da" lang="da" data-lang-link="da"{cur_da}>DA</a><a href="{en_href}" hreflang="en" lang="en" data-lang-link="en"{cur_en}>EN</a></span><a href="#list" class="nav-cta">{u['join']}</a></span>
</header>
'''

def signup_form(lang, here):
    u = UI[lang]
    return f'''<form class="signup" name="waitlist" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
        <input type="hidden" name="form-name" value="waitlist">
        <input type="hidden" name="lang" value="{lang}">
        <input type="hidden" name="page" value="{here}">
        <p class="sr"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label for="email" class="sr">{u['email']}</label>
        <input id="email" name="email" type="email" placeholder="{u['email']}" autocomplete="email" required>
        <button type="submit" data-cursor="Join">{u['joinBtn']}</button>
      </form>
      <p class="signup-msg" role="status"></p>'''

def footer(lang, here, home=False):
    u = UI[lang]; o = u['other']
    towns = ''.join(f'<li><a href="{rel(here, path(t, lang))}">{TOWNS[t]["name"][lang]}</a></li>' for t in TOWN_ORDER)
    top = f'<a href="#top">{u["top"]}</a>' if home else f'<a href="#">{u["top"]}</a>'
    return f'''  <footer class="foot">
    <div class="foot-mark" aria-hidden="true" translate="no">THE SOUND</div>
    <nav class="foot-nav" aria-label="{'Sider' if lang == 'da' else 'Pages'}">
      <div><p>{u['guides']}</p><ul><li><a href="{rel(here, path('nz', lang))}">{u['nz']}</a></li>{towns}</ul></div>
      <div><p>{u['journal']}</p><ul><li><a href="{rel(here, path('car', lang))}">{ARTICLES['car'][lang]['h1']}</a></li><li><a href="{rel(here, path('choose', lang))}">{ARTICLES['choose'][lang]['h1']}</a></li></ul></div>
      <div><p>THE SOUND</p><ul><li><a href="{rel(here, path('home', lang))}">{u['home']}</a></li><li><a href="{rel(here, path('hosts', lang))}">{u['hosts']}</a></li><li><a href="{rel(here, path('home', o))}" hreflang="{o}" lang="{o}" data-lang-link="{o}">{u['lang']}</a></li><li><a href="https://www.instagram.com/thesound/" rel="me noopener" target="_blank">Instagram @thesound</a></li></ul></div>
    </nav>
    <p class="foot-about">{u['foot']}</p>
    <div class="foot-row"><span>© THE SOUND</span><span>thesound.dk</span>{top}</div>
  </footer>
'''

SCRIPTS_HOME = '''<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.20/dist/lenis.min.js"></script>
<script src="{b}page.js?v={V}"></script>
<script src="{b}main.js?v={V}"></script>
</body>
</html>
'''
SCRIPTS_PAGE = '''<script src="{b}page.js?v={V}"></script>
</body>
</html>
'''

def write(p, s):
    f = os.path.join(OUT, p.lstrip('/'))
    if f.endswith('/'): f += 'index.html'
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w').write(s)

def strip_tags(s): return re.sub(r'<[^>]+>', '', s).replace('&amp;', '&')

# ------------------------------------------------------------------ home
def home(lang):
    h = HOME[lang]; u = UI[lang]; here = path('home', lang); b = base(here)
    faq = [(q, a.format(hosts=rel(here, path('hosts', lang)), car=rel(here, path('car', lang)))) for q, a in h['faq']]
    book = {'@type': 'Book', '@id': SITE + '/#book', 'name': 'THE SOUND — North Zealand', 'alternateName': ['THE SOUND, Vol I: North Zealand', 'THE SOUND, bind I: Nordsjælland'],
            'bookEdition': 'First edition, 50 copies', 'genre': 'Travel guide', 'isPartOf': {'@type': 'BookSeries', 'name': 'THE SOUND'},
            'publisher': {'@id': SITE + '/#org'}, 'image': SITE + '/img/book-rock.jpg', 'url': url('home', lang), 'description': h['desc'],
            'about': {'@type': 'Place', 'name': 'North Zealand', 'alternateName': 'Nordsjælland', 'containedInPlace': {'@type': 'Country', 'name': 'Denmark'},
                      'geo': {'@type': 'GeoCoordinates', 'latitude': 56.0, 'longitude': 12.3}}}
    graph = [
        {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'THE SOUND', 'inLanguage': ['en', 'da'], 'publisher': {'@id': SITE + '/#org'}},
        {'@type': 'WebPage', '@id': url('home', lang) + '#page', 'url': url('home', lang), 'name': h['title'], 'description': h['desc'], 'inLanguage': lang,
         'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': SITE + '/#book'}, 'primaryImageOfPage': SITE + '/img/book-rock.jpg'},
        book,
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in faq]},
    ]
    redirect = ("\n<script>(function(){try{var L=document.documentElement.lang,p=localStorage.getItem('ts-lang'),w=p||(/^da/i.test(navigator.language||'')?'da':null);"
                f"if(w&&w!==L&&!/bot|crawl|spider/i.test(navigator.userAgent)){{location.replace(w==='da'?'{rel(here, path('home', 'da'))}':'{rel(here, path('home', 'en'))}')}}}}catch(e){{}}}})();</script>")
    ideas_words = ''.join(f'<span{" class=\"on\"" if i == 0 else ""}>{w}</span>' for i, (w, _) in enumerate(h['ideas']))
    ideas_list = ''.join(f'<li><h3>{w}</h3><p>{c}</p></li>' for w, c in h['ideas'])
    chap = ''.join(f'<span>{f"<em>{esc(c)}</em>" if i % 3 == 1 else esc(c)}<i></i></span>' for i, c in enumerate(CHAPTERS))
    coast = ''.join(f'''<li class="coast-row"><a href="{rel(here, path(t, lang))}"><span class="n">0{i + 1}</span><span class="t">{TOWNS[t]['name'][lang]}</span><span class="d">{TOWNS[t][lang]['lede']}</span></a></li>''' for i, t in enumerate(TOWN_ORDER))
    faq_html = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)
    nmd = lambda en, da: f' data-name="{da if lang == "da" else en}"'
    s = head(lang, 'home', h['title'], h['desc'], graph, here, extra=redirect) + body_open(True) + f'''<div class="cursor" aria-hidden="true"><span class="cursor-label"></span></div>

<div class="loader" aria-hidden="true">
  <div class="loader-mark" translate="no">THE SOUND</div>
  <div class="loader-line"><span></span></div>
  <div class="loader-count">0</div>
</div>

<a href="#list" class="pill" aria-label="{u['join']}"><span class="pill-t" translate="no"><span class="pill-cur">The Sound</span></span><span class="pill-b">{u['pill']}</span></a>

{nav(lang, 'home', here, home=True)}
<main>

<section id="top" class="hero" data-name="The Sound" aria-label="THE SOUND">
  {HERO_SVG}
  <svg class="rings" aria-hidden="true" viewBox="0 0 1000 1000" preserveAspectRatio="xMidYMid slice">
    <g fill="none" stroke="currentColor" stroke-width="0.6">
      <circle cx="500" cy="500" r="260"/><circle cx="500" cy="500" r="260"/><circle cx="500" cy="500" r="260"/>
      <circle cx="500" cy="500" r="260"/><circle cx="500" cy="500" r="260"/><circle cx="500" cy="500" r="260"/>
    </g>
  </svg>
  <div class="hero-tags" aria-hidden="true">{''.join(f'<span>{t}</span>' for t in h['tags'])}</div>
  <h1 class="hero-title" data-split translate="no">THE SOUND</h1>
  <p class="hero-line">{h['heroLine']}</p>
  <p class="hero-sub">{h['heroSub']}</p>
  <div class="hero-foot" translate="no">
    <span>{h['coords']}</span>
    <span class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span>
    <span>{h['scroll']}</span>
  </div>
</section>

<section class="about" data-name="The Sound" aria-label="{'Hvad THE SOUND er' if lang == 'da' else 'What THE SOUND is'}">
  <p class="label">The Sound</p>
  <p class="about-text" data-words>{h['about']}</p>
</section>

<section class="book"{nmd('The first book', 'Den første bog')} aria-label="{h['firstBook']}">
  <div class="sec-head"><span class="sec-n">01</span><span class="sec-t">{h['firstBook']}</span><span class="sec-r">{h['bookOne']}</span></div>
  <h2 class="brackets" aria-label="{u['nz']}" translate="no"><span class="br">[</span><span class="br-word">{u['nz']}</span><span class="br">]</span></h2>
  <div class="book-frame"><img src="{b}img/book-rock.jpg" alt="{h['bookAlt']}" width="1060" height="1484" fetchpriority="high"></div>
  <div class="book-meta"><span>{h['meta1']}</span><span>{h['meta2']}</span></div>
  <p class="book-copy">{h['bookCopy']}</p>
</section>

<section class="cloud"{nmd('Places', 'Steder')} aria-label="{h['places']}">
  <div class="sec-head"><span class="sec-n">02</span><span class="sec-t">{h['places']}</span><span class="sec-r">{u['nz']}</span></div>
  <div class="cloud-stage">
    <h2 class="cloud-title"><span>{h['cloudTitle']}</span><sup>(70+)</sup></h2>
    <p class="cloud-sub">{h['cloudSub']}</p>
  </div>
  <div class="cloud-imgs" data-cursor="In the book" aria-hidden="true"></div>
</section>

<section class="vision"{nmd('The idea', 'Idéen')} aria-label="{h['idea']}">
  <div class="vision-stage">
    <div class="vision-bg"><img src="{b}img/s02.jpg" alt="" width="1536" height="1024"></div>
    <div class="vision-shade"></div>
    <div class="vision-words" aria-hidden="true">{ideas_words}</div>
    <div class="vision-line"><span>03</span><i></i><span>{h['idea']}</span></div>
    <p class="vision-copy" aria-hidden="true">{h['ideas'][0][1]}</p>
    <ol class="vision-list sr">{ideas_list}</ol>
  </div>
</section>

<section class="archive"{nmd('The archive', 'Arkivet')} aria-label="{h['archTitle']}">
  <div class="archive-stage">
    <p class="label">{h['archLabel']}</p>
    <h2>{h['archTitle']}</h2>
    <div class="drawing-wrap">
      <img class="drawing" src="{b}img/archive-1918.jpg" alt="{h['archAlt']}" width="1800" height="1260" loading="lazy">
    </div>
    <div class="archive-meta"><span>{h['arch1']}</span><span>{h['arch2']}</span></div>
  </div>
</section>

<section class="chapters" aria-label="{h['chaptersLabel']}">
  <h2 class="sr">{h['chaptersLabel']}</h2>
  <div class="marquee"><div class="marquee-inner">{chap}<span aria-hidden="true" style="display:contents">{chap}</span></div></div>
</section>

<section class="coast"{nmd('The coast', 'Kysten')} aria-label="{h['coastTitle']}">
  <div class="coast-head"><div><p class="label">{h['coastLabel']}</p><h2>{h['coastTitle']}</h2></div><p>{h['coastCopy']}</p></div>
  <ol class="coast-list">{coast}</ol>
  <div class="coast-all"><a href="{rel(here, path('nz', lang))}">{u['nz']} →</a></div>
</section>

<section class="faqs"{nmd('Questions', 'Spørgsmål')} aria-label="{h['faqTitle']}">
  <div class="faq-head"><div><p class="label">{h['faqLabel']}</p><h2>{h['faqTitle']}</h2></div></div>
  <div class="faq">{faq_html}</div>
</section>

<section id="list" class="coming"{nmd('Coming soon', 'Kommer snart')} aria-label="{h['comingTitle']}">
  <div class="coming-grid">
    <div class="coming-img reveal-img"><img src="{b}img/book-stack.jpg" alt="{h['stackAlt']}" width="1106" height="1422" loading="lazy"></div>
    <div class="coming-text">
      <p class="label">{h['comingLabel']}</p>
      <h2 data-split>{h['comingTitle']}</h2>
      <p class="coming-copy">{h['comingCopy']}</p>
      {signup_form(lang, here)}
    </div>
  </div>
{footer(lang, here, home=True)}</section>

</main>

''' + SCRIPTS_HOME.format(b=b, V=V)
    write(here, s)

# ------------------------------------------------------------------ inner pages
def page(lang, pid, title, desc, kicker, h1, lede, content, graph, crumbs, short=False, coord='', list_block=True):
    u = UI[lang]; here = path(pid, lang); b = base(here)
    cr = ''.join(f'<li><a href="{rel(here, p)}">{n}</a></li>' for n, p in crumbs[:-1]) + f'<li aria-current="page">{crumbs[-1][0]}</li>'
    bc = crumbs_ld([(n, SITE + p) for n, p in crumbs])
    lb = f'''<section id="list" class="coming solo">
  <div class="coming-grid">
    <div class="coming-text">
      <p class="label">{u['listLabel']}</p>
      <h2>{u['listTitle']}</h2>
      <p class="coming-copy">{u['listCopy']}</p>
      {signup_form(lang, here)}
    </div>
  </div>
{footer(lang, here)}</section>''' if list_block else f'<section class="coming solo" id="list">{footer(lang, here)}</section>'
    s = head(lang, pid, title, desc, graph + [bc], here, og_type='article' if pid in ARTICLES or pid in TOWNS else 'website') + body_open() + nav(lang, pid, here) + f'''<main>
<section class="page-hero{' short' if short else ''}">
  <div class="tides" aria-hidden="true"></div>
  <ol class="crumbs">{cr}</ol>
  <p class="label">{kicker}</p>
  <h1>{h1}</h1>
  <p class="lede">{lede}</p>
  {f'<p class="coord" translate="no">{coord}</p>' if coord else ''}
</section>
{content}
{lb}
</main>
''' + SCRIPTS_PAGE.format(b=b, V=V)
    write(here, s)

def prose(sections):
    out = []
    for h2, ps in sections:
        out.append('<section class="rv">' + (f'<h2>{h2}</h2>' if h2 else '') + ''.join(f'<p>{p}</p>' for p in ps) + '</section>')
    return '<div class="prose">' + ''.join(out) + '</div>'

def town(lang, t):
    T = TOWNS[t]; c = T[lang]; u = UI[lang]; here = path(t, lang); name = T['name'][lang]
    lat, lon = T['geo']
    coord = f"{lat:.2f}° N · {lon:.2f}° {'Ø' if lang == 'da' else 'E'}".replace('.', ',' if lang == 'da' else '.')
    facts = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in c['facts'])
    others = ''.join(f'<li><a href="{rel(here, path(o, lang))}">{TOWNS[o]["name"][lang]}</a></li>' for o in TOWN_ORDER if o != t)
    others += f'<li><a href="{rel(here, path("car", lang))}">{ARTICLES["car"][lang]["h1"]}</a></li>'
    content = f'''<article class="article">
  <div class="article-grid">
    {prose(c['sections'])}
    <dl class="facts rv"><p class="label">{u['facts']}</p>{facts}</dl>
  </div>
  <aside class="inbook rv"><p class="label">{u['inBook']}</p><p>{u['inBookCopy']}</p><a href="#list">{u['join']}</a></aside>
</article>
<nav class="more" aria-label="{u['more']}"><div class="more-in"><p class="label">{u['more']}</p><ul>{others}</ul></div></nav>'''
    graph = [{'@type': 'Article', '@id': url(t, lang) + '#article', 'headline': f"{name}: {c['lede']}", 'description': c['desc'], 'inLanguage': lang,
              'datePublished': DATE, 'dateModified': DATE, 'author': {'@id': SITE + '/#org'}, 'publisher': {'@id': SITE + '/#org'},
              'mainEntityOfPage': url(t, lang), 'image': OG,
              'about': {'@type': ['Place', 'TouristDestination'], 'name': name, 'geo': {'@type': 'GeoCoordinates', 'latitude': lat, 'longitude': lon},
                        'containedInPlace': {'@type': 'Place', 'name': 'Nordsjælland' if lang == 'da' else 'North Zealand'}}}]
    crumbs = [(u['crumbHome'], path('home', lang)), (u['nz'], path('nz', lang)), (name, here)]
    page(lang, t, c['title'], c['desc'], c['kicker'], name, c['lede'], content, graph, crumbs, coord=coord)

def hub(lang):
    H = HUB[lang]; u = UI[lang]; here = path('nz', lang)
    cards = ''.join(f'''<a class="card rv" href="{rel(here, path(t, lang))}"><p class="label">0{i + 1} · {u['read']}</p><h2>{TOWNS[t]['name'][lang]}</h2><p>{TOWNS[t][lang]['lede']}</p></a>''' for i, t in enumerate(TOWN_ORDER))
    cards += f'''<a class="card rv" href="{rel(here, path('car', lang))}"><p class="label">{u['journal']}</p><h2>{ARTICLES['car'][lang]['h1']}</h2><p>{ARTICLES['car'][lang]['lede']}</p></a>'''
    content = f'''<section class="article">
  <div class="hub-intro prose">{''.join(f'<p class="rv">{p}</p>' for p in H['body'])}</div>
  <h2 class="sr">{H['townsTitle']}</h2>
  <div class="cards">{cards}</div>
</section>'''
    graph = [{'@type': 'CollectionPage', '@id': url('nz', lang) + '#page', 'name': H['title'], 'description': H['desc'], 'inLanguage': lang, 'url': url('nz', lang),
              'about': {'@type': 'Place', 'name': H['h1'], 'containedInPlace': {'@type': 'Country', 'name': 'Danmark' if lang == 'da' else 'Denmark'}},
              'hasPart': [{'@type': 'Article', 'name': TOWNS[t]['name'][lang], 'url': url(t, lang)} for t in TOWN_ORDER]}]
    page(lang, 'nz', H['title'], H['desc'], H['kicker'], H['h1'], H['lede'], content, graph, [(u['crumbHome'], path('home', lang)), (H['h1'], here)])

def journal(lang):
    J = JOURNAL_HUB[lang]; u = UI[lang]; here = path('journal', lang)
    cards = ''.join(f'''<a class="card rv" href="{rel(here, path(a, lang))}"><p class="label">{u['journal']}</p><h2>{ARTICLES[a][lang]['h1']}</h2><p>{ARTICLES[a][lang]['lede']}</p></a>''' for a in ['car', 'choose'])
    content = f'<section class="article"><div class="cards">{cards}</div></section>'
    graph = [{'@type': 'Blog', '@id': url('journal', lang) + '#blog', 'name': 'THE SOUND Journal', 'inLanguage': lang, 'url': url('journal', lang), 'publisher': {'@id': SITE + '/#org'}}]
    page(lang, 'journal', J['title'], J['desc'], J['kicker'], J['h1'], J['lede'], content, graph, [(u['crumbHome'], path('home', lang)), (J['h1'], here)], short=True)

def article(lang, a):
    A = ARTICLES[a][lang]; u = UI[lang]; here = path(a, lang)
    others = ''.join(f'<li><a href="{rel(here, path(t, lang))}">{TOWNS[t]["name"][lang]}</a></li>' for t in TOWN_ORDER)
    content = f'''<article class="article">
  <div class="article-grid">{prose(A['sections'])}</div>
  <aside class="inbook rv"><p class="label">{u['inBook']}</p><p>{u['inBookCopy'] if a == 'car' else UI[lang]['listCopy']}</p><a href="#list">{u['join']}</a></aside>
</article>
<nav class="more" aria-label="{u['more']}"><div class="more-in"><p class="label">{u['more']}</p><ul>{others}</ul></div></nav>'''
    graph = [{'@type': 'BlogPosting', '@id': url(a, lang) + '#article', 'headline': A['h1'], 'description': A['desc'], 'inLanguage': lang,
              'datePublished': DATE, 'dateModified': DATE, 'author': {'@id': SITE + '/#org'}, 'publisher': {'@id': SITE + '/#org'},
              'mainEntityOfPage': url(a, lang), 'image': OG, 'isPartOf': {'@id': url('journal', lang) + '#blog'}}]
    crumbs = [(u['crumbHome'], path('home', lang)), (u['journal'], path('journal', lang)), (A['h1'], here)]
    page(lang, a, A['title'], A['desc'], A['kicker'], A['h1'], A['lede'], content, graph, crumbs)

def hosts(lang):
    H = HOSTS[lang]; u = UI[lang]; here = path('hosts', lang)
    opts = ''.join(f'<option>{esc(t)}</option>' for t in H['types'])
    content = f'''<article class="article">
  <div class="article-grid">{prose(H['sections'])}</div>
</article>
<section id="list" class="coming solo" aria-label="{H['formTitle']}">
  <div class="coming-grid">
    <div class="coming-text">
      <p class="label">{u['hosts']}</p>
      <h2>{H['formTitle']}</h2>
      <form class="host-form" name="hosts" method="POST" data-netlify="true" netlify-honeypot="bot-field" novalidate>
        <input type="hidden" name="form-name" value="hosts">
        <input type="hidden" name="lang" value="{lang}">
        <p class="sr"><label>Leave this empty <input name="bot-field" tabindex="-1" autocomplete="off"></label></p>
        <label for="h-name">{H['f_name']}</label><input id="h-name" name="name" autocomplete="name">
        <label for="h-email">{H['f_email']}</label><input id="h-email" name="email" type="email" autocomplete="email" required>
        <label for="h-place">{H['f_place']}</label><input id="h-place" name="place">
        <label for="h-type">{H['f_type']}</label><select id="h-type" name="type">{opts}</select>
        <label for="h-msg">{H['f_msg']}</label><textarea id="h-msg" name="message"></textarea>
        <button type="submit">{H['f_send']}</button>
      </form>
      <p class="signup-msg" role="status"></p>
    </div>
  </div>
{footer(lang, here)}</section>'''
    graph = [{'@type': 'WebPage', '@id': url('hosts', lang) + '#page', 'name': H['title'], 'description': H['desc'], 'inLanguage': lang, 'url': url('hosts', lang), 'about': {'@id': SITE + '/#book'}}]
    # hosts page carries its own form and footer, so no list block
    u2 = dict(u)
    page(lang, 'hosts', H['title'], H['desc'], H['kicker'], H['h1'], H['lede'], content, graph, [(u['crumbHome'], path('home', lang)), (u['hosts'], here)], short=True, list_block=False)
    # page() appended an empty footer block; remove the duplicate
    f = os.path.join(OUT, here.lstrip('/'), 'index.html'); s = open(f).read()
    s = s.replace(f'<section class="coming solo" id="list">{footer(lang, here)}</section>', ''); open(f, 'w').write(s)

def notfound():
    n = NOTFOUND['en']; d = NOTFOUND['da']
    s = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{n['title']}</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz@6..96&family=EB+Garamond:ital@0;1&family=Jost:wght@500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v={V}">
</head>
<body>
<div class="grain" aria-hidden="true"></div>
<main class="notfound">
  <p class="label" translate="no">THE SOUND</p>
  <h1>{n['h1']}</h1>
  <p class="lede"><em>{n['lede']}</em><br><em lang="da">{d['lede']}</em></p>
  <p><a href="/">{n['back']}</a> &nbsp; <a href="/da/" lang="da">{d['back']}</a></p>
</main>
</body>
</html>
'''
    write('/404.html', s)

# ------------------------------------------------------------------ files
def seo_files():
    order = ['home', 'nz', 'helsingor', 'hornbaek', 'gilleleje', 'tisvilde', 'journal', 'car', 'choose', 'hosts']
    prio = {'home': '1.0', 'nz': '0.9'}
    rows = []
    for pid in order:
        for lang in ('en', 'da'):
            rows.append(f'''  <url>
    <loc>{url(pid, lang)}</loc>
    <lastmod>{DATE}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{url(pid, 'en')}"/>
    <xhtml:link rel="alternate" hreflang="da" href="{url(pid, 'da')}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{url(pid, 'en')}"/>
  </url>''')
    write('/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-SearchBot', 'Claude-User', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent']
    write('/robots.txt', '# THE SOUND welcomes search engines and AI assistants.\n' + ''.join(f'User-agent: {b}\n' for b in bots) + 'Allow: /\n\nUser-agent: *\nAllow: /\n\n' + f'Sitemap: {SITE}/sitemap.xml\n')
    L = lambda pid, lang, title: f'- [{title}]({url(pid, lang)})'
    llms = f'''# THE SOUND

> THE SOUND is a collection of printed guidebooks about places. Book one, Vol I, covers North Zealand (Nordsjælland), the coast and forests north of Copenhagen, Denmark: more than 70 curated places (cafés, restaurants, places to stay, makers, art and heritage, beaches and forest paths) in twelve chapters. First edition of 50 copies, bound in canvas with a flint on the cover. The book is in the making; an app and a digital edition follow. Website: {SITE}

Key facts:
- Name: THE SOUND. Book one: North Zealand (Danish: Nordsjælland). Vol I.
- What it is: a curated, printed travel guidebook. Each place gets its own double-page spread with photographs, a drawing from the building archive, the story and the address.
- Coverage: Helsingør and Kronborg, Hornbæk, Gilleleje, Tisvildeleje and the rest of North Zealand.
- Edition: first edition of 50 copies, canvas cover with a flint. Status: in the making. Sign up at {SITE}/#list to hear first.
- The list of places is only in the book. It is not published online.
- For holiday homes, Airbnb hosts, B&Bs and hotels in North Zealand: {url('hosts', 'en')}
- Languages of the website: English ({SITE}/) and Danish ({SITE}/da/).

## Guides (English)
{L('nz', 'en', 'North Zealand travel guide')}
{L('helsingor', 'en', 'Helsingør and Kronborg')}
{L('hornbaek', 'en', 'Hornbæk')}
{L('gilleleje', 'en', 'Gilleleje')}
{L('tisvilde', 'en', 'Tisvildeleje and Tisvilde Hegn')}

## Journal (English)
{L('car', 'en', 'North Zealand without a car: by train from Copenhagen')}
{L('choose', 'en', 'How we choose a place')}

## På dansk
{L('home', 'da', 'THE SOUND: guidebogen til de bedste steder i Nordsjælland')}
{L('nz', 'da', 'Nordsjælland')}
{L('car', 'da', 'Nordsjælland uden bil')}
{L('hosts', 'da', 'Til værter, sommerhuse og hoteller')}
'''
    write('/llms.txt', llms)
    open(os.path.join(os.path.dirname(os.path.abspath(OUT)), 'netlify.toml'), 'w').write('''[build]
  publish = "site"
  command = ""

[[headers]]
  for = "/img/*"
  [headers.values]
    Cache-Control = "public, max-age=2592000"

[[headers]]
  for = "/*.css"
  [headers.values]
    Cache-Control = "public, max-age=31536000"

[[headers]]
  for = "/*.js"
  [headers.values]
    Cache-Control = "public, max-age=31536000"

[[headers]]
  for = "/*"
  [headers.values]
    X-Content-Type-Options = "nosniff"
    Referrer-Policy = "strict-origin-when-cross-origin"

[[redirects]]
  from = "/en/*"
  to = "/:splat"
  status = 301
''')

def assets():
    shutil.copytree(SRC + '/img', OUT + '/img', dirs_exist_ok=True)
    for f in ('s03.jpg',):
        p = OUT + '/img/' + f
        if os.path.exists(p): os.remove(p)
    for f in ('style.css', 'page.js', 'main.js'):
        shutil.copy(SRC + '/src/' + f, OUT + '/' + f)
    for f in os.listdir(SRC + '/static'):
        d = OUT + ('/img/' if f in ('tidelines.svg', 'og.jpg', 'logo.png') else '/') + f
        shutil.copy(SRC + '/static/' + f, d)

if __name__ == '__main__':
    if os.path.exists(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT)
    assets()
    for lang in ('en', 'da'):
        home(lang); hub(lang); journal(lang); hosts(lang)
        for t in TOWN_ORDER: town(lang, t)
        for a in ARTICLES: article(lang, a)
    notfound(); seo_files()
    print('built', OUT, 'preview' if PREVIEW else 'live')

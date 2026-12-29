#!/usr/bin/env python3
"""Generator podstron trzeciak.pl.
Uruchom z katalogu repo:  python3 src/gen.py
Bierze CSS i stopkę ze strony głównej (public/index.html), dokłada src/sub.css i src/site.js,
zapisuje public/assets/site.css, public/assets/site.js oraz podstrony w public/<adres>/index.html."""
import re, base64, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
home = open(P('public/index.html'), encoding='utf-8').read()

# ---------- CSS: style strony głównej (fonty jako pliki) + podstrony ----------
css = home[home.index('<style>') + 7:home.index('</style>')]
fonts = {open(P('public/design/fonts', f), 'rb').read(): f for f in os.listdir(P('public/design/fonts'))}
css = re.sub(r'url\(data:font/woff2;base64,([^)]+)\)', lambda m: f'url(/design/fonts/{fonts[base64.b64decode(m.group(1))]})', css)
os.makedirs(P('public/assets'), exist_ok=True)
open(P('public/assets/site.css'), 'w', encoding='utf-8').write(css + open(P('src/sub.css'), encoding='utf-8').read())
open(P('public/assets/site.js'), 'w', encoding='utf-8').write(open(P('src/site.js'), encoding='utf-8').read())

i = home.index('<svg width="0" height="0"'); LOGO = home[i:home.index('</svg>', i) + 6]
foot = home[home.index('<footer class="foot"'):home.index('</footer>') + 9]
foot = re.sub(r'(<a [^>]*?)href="#', r'\1href="/#', foot).replace('href="/#o-mnie"', 'href="/o-mnie/"').replace('href="/#ksiazki"', 'href="/ksiazki/"').replace('href="/#kontakt"', 'href="/kontakt/"')
foot = foot.replace('href="/#marketing-polityczny"', 'href="/pracuj-ze-mna/marketing-polityczny/"').replace('href="/#personal-branding"', 'href="/pracuj-ze-mna/personal-branding/"')

# Newsletter: na stronie głównej stoi w osobnym pasie, na podstronach wraca do stopki
_ni = home.index('<section class="news" id="newsletter"'); NEWS = home[_ni:home.index('</section>', _ni) + 10]
_fi = foot.index('<div class="foot-news">'); foot = foot[:_fi] + NEWS + foot[foot.index('</div>', foot.index('class="link"', _fi)) + 6:]
ARROW = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
CHECK = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
ICONS = {
  'mic': '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
  'user': '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
  'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
  'compass': '<circle cx="12" cy="12" r="10"/><path d="m16.24 7.76-2.12 6.36-6.36 2.12 2.12-6.36z"/>',
  'board': '<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>',
  'vote': '<path d="m9 11 3 3L22 4"/><path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>',
  'map': '<path d="M14.1 6 9 3.5l-6 3v14l6-3 5.1 2.5 6-3v-14z"/><path d="M9 3.5v14"/><path d="M15 6v14"/>',
  'mail': '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-10 6L2 7"/>',
  'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
  'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
  'news': '<path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"/><path d="M18 14h-8"/><path d="M15 18h-5"/><path d="M10 6h8v4h-8V6Z"/>',
  'book': '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
  'cap': '<path d="M22 10 12 5 2 10l10 5 10-5Z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
  'pause': '<rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/>',
  'play': '<path d="m6 3 14 9-14 9V3z"/>',
  'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5"/><path d="M12 15V3"/>',
}
def ic(n, cls='icon'): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg>'
def iclg(n): return f'<span class="icon-lg">{ic(n)}</span>'
def e(s): return html.escape(s, quote=True)

def marquee(items, speed=40, label='Przewijany pas'):
    its = ''.join(f'<span class="mq-item">{e(t)}</span>' for t in items)
    return (f'<div class="marquee" style="--mq:{speed}s" role="region" aria-label="{e(label)}"><div class="marquee-win"><div class="marquee-track">{its}</div></div>'
            f'<button class="mq-pause" type="button" aria-pressed="false" aria-label="Zatrzymaj przewijanie">{ic("pause","icon i-pause")}{ic("play","icon i-play")}</button></div>')

def book(img=None, title='', alt='', red=False):
    cover = (f'<img src="/img/{img}.webp" alt="{e(alt)}" loading="lazy" decoding="async">' if img else
             f'<span class="typo-cover{" typo-cover--red" if red else ""}"><small>Sergiusz Trzeciak</small><strong>{e(title)}</strong></span>')
    return f'<span class="book3d"><span class="book3d-in"><span class="book3d-back"></span><span class="book3d-pages"></span><span class="book3d-cover">{cover}</span></span></span>'

def cta(title, text, forma=''):
    q = f'?forma={forma}' if forma else ''
    return f'''<section class="cta-band" aria-labelledby="cta-h" data-reveal>
  <svg class="cta-orbit" viewBox="-100 -100 200 200" aria-hidden="true"><circle r="96"/><g class="rot"><circle r="78" stroke-dasharray="110 12 170 12 130 22"/><circle r="60"/><circle cx="62" cy="-48" r="6" fill="#fff"/></g></svg>
  <div class="container">
    <h2 id="cta-h">{title}<span class="dot" aria-hidden="true"></span></h2>
    <p>{text}</p>
    <div class="ph-actions"><a class="btn btn--white mag" href="/kontakt/{q}">Umów konsultację</a><a class="btn btn--navy" href="tel:+48222035965">+48 22 20 35 965</a></div>
  </div>
</section>'''

NAV = [('O mnie', '/o-mnie/'), ('Pracuj ze mną', '/#wspolpraca'), ('Książki', '/ksiazki/'), ('Artykuły', '/artykuly/'), ('Kontakt', '/kontakt/')]
SUB = [('Personal branding', '/pracuj-ze-mna/personal-branding/', 'Marka osobista menedżerów i ekspertów'),
       ('Marketing polityczny', '/pracuj-ze-mna/marketing-polityczny/', 'Kampanie, kandydaci i samorząd')]

def header(cur):
    def item(n, h, drawer=False):
        a = ' aria-current="page"' if h == cur or (h == '/ksiazki/' and cur.startswith(h)) or (n == 'Pracuj ze mną' and cur.startswith('/pracuj-ze-mna/')) else ''
        if n == 'Pracuj ze mną':
            if drawer:
                return f'<a href="{h}"{a}>{n}</a>' + ''.join(f'<a class="drawer-sub" href="{sh}">{sn}</a>' for sn, sh, _ in SUB)
            subs = ''.join(f'<a href="{sh}">{sn}<small>{sd}</small></a>' for sn, sh, sd in SUB)
            return f'<span class="has-sub"><a href="{h}"{a}>{n}</a><span class="submenu">{subs}</span></span>'
        return f'<a href="{h}"{a}>{n}</a>'
    return f'''<header class="top" id="top">
  <div class="pill">
    <a class="logo" href="/" aria-label="dr Sergiusz Trzeciak, Mentor Liderów: strona główna">
      <svg class="l-dark" viewBox="0 0 975 288" aria-hidden="true"><use href="#logo" width="975" height="288"/></svg>
      <svg class="l-white" viewBox="0 0 975 288" aria-hidden="true"><use href="#logo-white" width="975" height="288"/></svg>
    </a>
    <nav class="menu" aria-label="Menu główne">{''.join(item(n, h) for n, h in NAV)}</nav>
    <a class="btn btn--red mag" id="topCta" href="/kontakt/"><span class="cta-long">Zapytaj o współpracę</span><span class="cta-short" aria-hidden="true">Zapytaj</span></a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="drawer" aria-label="Otwórz menu"><svg class="icon" viewBox="0 0 24 24"><line x1="4" x2="20" y1="8" y2="8"/><line x1="4" x2="20" y1="16" y2="16"/></svg></button>
  </div>
</header>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="drawer-head">
    <svg viewBox="0 0 975 288" aria-hidden="true"><use href="#logo-white" width="975" height="288"/></svg>
    <button class="burger" id="drawerClose" aria-label="Zamknij menu"><svg class="icon" viewBox="0 0 24 24"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg></button>
  </div>
  <nav aria-label="Menu główne">{''.join(item(n, h, True) for n, h in NAV)}</nav>
  <a class="btn btn--white" href="/kontakt/">Zapytaj o współpracę</a>
</div>'''

def crumbs(*items):
    out = ['<a href="/">Strona główna</a>']
    for n, h in items:
        out.append('<span aria-hidden="true">/</span>')
        out.append(f'<a href="{h}">{n}</a>' if h else f'<span aria-current="page">{n}</span>')
    return f'<nav class="crumbs" aria-label="Okruszki">{"".join(out)}</nav>'

def page(path, title, desc, body, ld=''):
    doc = f'''<!doctype html>
<html lang="pl">
<head><meta name="robots" content="noindex, nofollow">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#F8F9FB">
<link rel="preload" href="/fonts/schibsted-grotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/public-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
{ld}
</head>
<body>
{LOGO}
<a class="skip" href="#tresc">Przejdź do treści</a>
<div class="bar" id="bar" aria-hidden="true"></div>
{header(path)}
<main id="tresc" class="sub">
{body}
</main>
{foot}
<script src="/assets/site.js" defer></script>
</body>
</html>
'''
    d = P('public', path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(doc)
    print('ok', path)

def ldjson(obj):
    import json
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

from pages import build
build(globals())
from migrate import build_migrated
build_migrated(globals())

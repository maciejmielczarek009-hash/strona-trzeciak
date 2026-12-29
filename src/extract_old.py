#!/usr/bin/env python3
"""Jednorazowe wyciągnięcie treści starej trzeciak.pl (WordPress REST API) do src/content/*.json.
Użycie: python3 src/extract_old.py <katalog z posts1.json posts2.json pages.json>
Wynik: lista bloków (typ, tekst z linkami), obrazki jako ('img', url, alt)."""
import json, re, sys, os
from html.parser import HTMLParser

SKIP = ('script', 'style', 'noscript', 'svg', 'form', 'button', 'iframe', 'nav')
BLOCK = ('h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'blockquote')
JUNK = re.compile(r'^(Umów się na konsultację|KUP KSIĄŻKĘ|KUP ZESTAW|Zobacz więcej|CZYTAJ WIĘCEJ|Facebook|Linkedin|Youtube)\b', re.I)

class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.out = []; s.cur = ''; s.tag = None; s.skip = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t in SKIP: s.skip += 1
        if s.skip: return
        if t in BLOCK: s.flush(); s.tag = t
        if t == 'br': s.cur += ' '
        if t == 'img':
            src = a.get('data-src') or a.get('src') or ''
            if '/wp-content/uploads/' in src:
                s.flush(); s.out.append(('img', src, a.get('alt', '')))
        if t == 'a' and a.get('href') and not a['href'].startswith('#'): s.cur += '\x01' + a['href'] + '\x02'
        if t in ('strong', 'b'): s.cur += '\x04'
    def handle_endtag(s, t):
        if t in SKIP: s.skip = max(0, s.skip - 1); return
        if s.skip: return
        if t == 'a': s.cur += '\x03'
        if t in ('strong', 'b'): s.cur += '\x05'
        if t in BLOCK: s.flush()
    def handle_data(s, d):
        if not s.skip: s.cur += d
    def flush(s):
        x = re.sub(r'\s+', ' ', s.cur).strip()
        plain = re.sub(r'[\x01-\x05]|(?<=\x01)[^\x02]*\x02', '', x)
        plain = re.sub(r'\x01[^\x02]*\x02', '', x); plain = re.sub(r'[\x03\x04\x05]', '', plain).strip()
        if plain and not JUNK.match(plain): s.out.append((s.tag or 'p', x))
        s.cur = ''; s.tag = None

def blocks(h):
    p = P(); p.feed(h); p.flush(); out = p.out
    # odetnij stopkę szablonu: „dr Sergiusz / Trzeciak”, „Opinie”
    for i, b in enumerate(out):
        if b[0] != 'img' and b[1].strip() in ('dr Sergiusz', 'Opinie') and b[0].startswith('h'):
            out = out[:i]; break
    return out

if __name__ == '__main__':
    d = sys.argv[1]
    posts = json.load(open(os.path.join(d, 'p1.json'))) + json.load(open(os.path.join(d, 'p2.json')))
    pages = json.load(open(os.path.join(d, 'pages.json')))
    def rec(x, kind):
        import html
        return {'kind': kind, 'id': x['id'], 'slug': x['slug'], 'link': x['link'], 'date': x.get('date', '')[:10], 'title': html.unescape(x['title']['rendered']),
                'cats': x.get('categories', []), 'blocks': blocks(x['content']['rendered']), 'featured': x.get('featured_media', 0)}
    out = {'posts': [rec(x, 'post') for x in posts if not x['link'].startswith('https://trzeciak.pl/szlak-trafil/')],
           'pages': [rec(x, 'page') for x in pages if 'przyklad_' not in x['link']]}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content/old.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(out['posts']), 'wpisów,', len(out['pages']), 'stron')

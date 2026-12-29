# Pełne treści ze starej trzeciak.pl (src/content/old.json, wyciągnięte przez src/extract_old.py):
# artykuły, oferty (podstrony usług), książki, „Dla mediów” z publikacjami, polityka prywatności.
# Uruchamiane z gen.py po pages.py. Podcast (Szlak Trafił), kurs i strona kongresu zostają poza serwisem.
import json, os, re, html, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, 'src/content/old.json'), encoding='utf-8'))
IMGS = json.load(open(os.path.join(ROOT, 'src/content/img-map.json'), encoding='utf-8'))

MONTHS = ['stycznia', 'lutego', 'marca', 'kwietnia', 'maja', 'czerwca', 'lipca', 'sierpnia', 'września', 'października', 'listopada', 'grudnia']
def pl_date(d):
    y, m, dd = d.split('-'); return f'{int(dd)} {MONTHS[int(m) - 1]} {y}'

def slugify(s):
    s = urllib.parse.unquote(s).lower()
    s = s.translate(str.maketrans('ąćęłńóśźż', 'acelnoszz'))
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', s)).strip('-')

CATS = {'marketing-polityczny': ('mp', 'Marketing polityczny'), 'personal-branding': ('pb', 'Personal branding'), 'kariera': ('kariera', 'Kariera')}

# ---- usługi: podstrony ofert (stary adres zostaje bez zmian) ----
SERVICES = {
    '/pracuj-ze-mna/personal-branding/': [
        ('wystapienia-inspiracyjne', 'mic', 'wystapienie'),
        ('strategia-i-narzedzia-budowania-marki-osobistej', 'user', 'konsultacja'),
        ('marka-osobista-pracownika-a-marka-firmy', 'users', 'szkolenie'),
        ('program-budowania-marki-osobistej', 'compass', 'doradztwo'),
    ],
    '/pracuj-ze-mna/marketing-polityczny/': [
        ('jak-wygrac-wybory-warsztat-strategiczny-z-kandydatem', 'compass', 'konsultacja'),
        ('przygotowanie-i-prowadzenie-kampanii-wyborczej-szkolenie', 'users', 'szkolenie'),
        ('marka-osobista-a-marka-samorzadu-szkolenie-osobiste', 'user', 'szkolenie'),
        ('doradztwo-w-kampanii-wyborczej', 'vote', 'doradztwo'),
    ],
}

# ---- książki: stary slug -> (nowy slug, okładka, tagline z listy, linki do księgarni, fragment) ----
BOOKS = [
    ('kampania-wyborcza-w-internecie', 'kampania-w-internecie', None, [], None),
    ('pr-w-ngo-jak-poprzez-marke-osobista-zbudowac-marke-organizacji', 'pr-w-ngo', 'cov_prngo', [], None),
    ('personal-branding-for-leaders', 'personal-branding-for-leaders', 'cov_pb', [('Księgarnia ICAN', 'https://www.ican.pl/sklep/personal-branding-for-leaders-1.html')], 'personal-branding-for-leaders.pdf'),
    ('wizerunek-publiczny-w-internecie-kim-jestes-w-sieci', 'wizerunek-publiczny', 'cov_wizerunek', [('Wydawnictwo Onepress (e-book)', 'https://onepress.pl/ksiazki/wizerunek-publiczny-w-internecie-kim-jestes-w-sieci-sergiusz-trzeciak,wizpub.htm#format/e')], 'wizerunek-publiczny-w-internecie.pdf'),
    ('coaching-marki-osobistej-czyli-kariera-lidera', 'coaching-marki-osobistej', 'cov_coaching', [('Wydawnictwo Onepress (e-book)', 'https://onepress.pl/ksiazki/coaching-marki-osobistej-czyli-kariera-lidera-sergiusz-trzeciak,e_2x7h.htm#format/e')], 'coaching-marki-osobistej.pdf'),
    ('drzewo-kampanii-wyborczej-czyli-jak-wygrac-wybory', 'drzewo-kampanii', None, [], None),
    ('polands-eu-accession', 'polands-eu-accession', 'cov_eu', [('Wydawnictwo Routledge', 'https://www.routledge.com/Polands-EUAccession/Trzeciak/p/book/9781138481442')], None),
    ('marketing-polityczny-w-internecie', 'marketing-polityczny-w-internecie', 'cov_marketing', [('Fragmenty książki (Issuu)', 'https://issuu.com/wydawnictwomuza/docs/marketingpolitycznywinternecie')], None),
    ('gra-o-europe-negocjacje-akcesyjne-polski-z-unia-europejska', 'gra-o-europe', 'cov_gra', [('e-Księgarnia PISM', 'https://eksiegarnia.pism.pl/pl/products/gra-o-europe-negocjacje-akcesyjne-polski-z-unia-europejska-40.html')], 'gra-o-europe.pdf'),
    ('kampania-wyborcza-strategia-sukcesu', 'kampania-wyborcza-strategia-sukcesu', 'cov_kampania', [('Wydawnictwo Zysk i S-ka', 'https://sklep.zysk.com.pl/kampania-wyborcza-strategia-sukcesu.html')], None),
    ('jak-wygrac-wybory-samorzadowe', 'jak-wygrac-wybory-samorzadowe', None, [], None),
    ('strategie-kampanii-wyborczej', 'strategie-kampanii-wyborczej', 'cov_strategie', [], None),
]

BYSLUG = {x['slug']: x for x in DATA['posts'] + DATA['pages']}
def _post_slug(x): return slugify(x['slug'])
ART_SLUGS = {_post_slug(x): x for x in DATA['posts']}
BOOK_PATHS = {o: f'/ksiazki/{n}/' for o, n, *_ in BOOKS}
BOOK_PATHS.update({'drzewo-kampanii-wyborczej-2-0-czyli-jak-wygrac-wybory': '/ksiazki/drzewo-kampanii-wyborczej-2-0/',
                   'mapa-kariery-wystartuj-przyspiesz-zmien': '/ksiazki/mapa-kariery/', 'ksiazka-sergiusza-vol-2': '/ksiazki/coaching-marki-osobistej/'})
PUBS = {'gotowy-pomysl-na-siebie': 'Gotowy pomysł na siebie', 'jak-wyznaczac-cele': 'Jak wyznaczać cele?', 'o-reputacji-politykow': 'O reputacji polityków'}
SERVICE_SLUGS = {s: p for p, items in SERVICES.items() for s, *_ in items}
EXTRA = {'dla-mediow': '/dla-mediow/', 'polityka-prywatnosci': '/polityka-prywatnosci/', 'o-mnie': '/o-mnie/', 'kontakt': '/kontakt/', 'ksiazki': '/ksiazki/', 'artykuly': '/artykuly/',
         'pracuj-ze-mna': '/pracuj-ze-mna/', 'marketing-polityczny': '/pracuj-ze-mna/marketing-polityczny/', 'personal-branding': '/pracuj-ze-mna/personal-branding/',
         'mam-juz-dosc-nie-robie-kliknij-jesli-w-twojej-pracy-jest-naprawde-zle': '/artykuly/mam-juz-dosc-nie-robie/'}

def map_link(u):
    """Link ze starej strony -> adres nowej (albo None, gdy cel nie istnieje w nowym serwisie)."""
    if not u.startswith('http') and not u.startswith('/'): return u
    if 'trzeciak.pl' in u and 'sklep.trzeciak.pl' not in u:
        pu = urllib.parse.urlparse(u)
        parts = [p for p in pu.path.split('/') if p]
        if not parts: return '/'
        if parts[0] == 'wp-content':
            f = parts[-1]
            return {'Sergiusz-Trzeciak-Coaching-marki-osobistej-fragmenty-ksiazki.pdf': '/pliki/fragmenty/coaching-marki-osobistej.pdf',
                    'Wizerunek-publiczny-w-internecie-Kim-jestes-w-sieci-fragmenty-ksiazki.pdf': '/pliki/fragmenty/wizerunek-publiczny-w-internecie.pdf',
                    'Personal-Branding-for-Leaders-Trzeciak-fragment.pdf': '/pliki/fragmenty/personal-branding-for-leaders.pdf',
                    'Dossier-667-znakow-1.docx': '/pliki/sergiusz-trzeciak-dossier-krotkie.docx', 'Dossier-1555-znakow-2.docx': '/pliki/sergiusz-trzeciak-dossier-srednie.docx',
                    'Dossier-2347-znakow-1.docx': '/pliki/sergiusz-trzeciak-dossier-pelne.docx'}.get(f) or ('/pliki/fragmenty/gra-o-europe.pdf' if f.startswith('Gra-o-Europe') else None)
        s = parts[-1]; k = slugify(s)
        if s in PUBS: return f'/dla-mediow/{s}/'
        if s in BOOK_PATHS: return BOOK_PATHS[s]
        if k in ART_SLUGS: return f'/artykuly/{k}/'
        if s in SERVICE_SLUGS: return SERVICE_SLUGS[s] + s + '/'
        return EXTRA.get(s)
    if 'sklep.trzeciak.pl' in u: return None   # sklep wróci po wyborze operatora płatności
    return u

def inline(s):
    """Tekst z znacznikami (\x01url\x02 ... \x03 = link, \x04 \x05 = pogrubienie) -> bezpieczny HTML.
    Linki, których celu nie ma w nowym serwisie, zostają zwykłym tekstem."""
    t = html.escape(s, quote=False)
    out = []; stack = []
    for m in re.finditer(r'\x01([^\x02]*)\x02|\x03|\x04|\x05|[^\x01\x03\x04\x05]+', t):
        g = m.group(0)
        if g.startswith('\x01'):
            h = map_link(html.unescape(m.group(1)))
            if h:
                ext = h.startswith('http')
                out.append(f'<a href="{html.escape(h, quote=True)}"' + (' rel="noopener" target="_blank"' if ext else '') + '>')
            stack.append(bool(h))
        elif g == '\x03':
            if stack and stack.pop(): out.append('</a>')
        elif g == '\x04': out.append('<strong>')
        elif g == '\x05': out.append('</strong>')
        else: out.append(g)
    return ''.join(out)

def plain(s): return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', inline(s))).strip()

def img_html(src, alt, eager=False):
    m = IMGS.get(src)
    if not m or m['w'] < 120: return ''
    return f'<figure class="art-fig"><img src="/img/old/{m["f"]}" width="{m["w"]}" height="{m["h"]}" alt="{html.escape(alt, quote=True)}" loading="lazy" decoding="async"></figure>'

def render(blocks, e, skip_first_title=True, id_prefix='s', h_shift=None):
    """Bloki -> HTML (.prose). Zwraca (html, toc[(id, tekst)], pierwszy akapit jako lead)."""
    blocks = [b for b in blocks if not (b[0] == 'h1')]
    levels = sorted({int(b[0][1]) for b in blocks if re.fullmatch(r'h[2-6]', b[0]) and len(plain(b[1])) <= 110})
    lv = {l: ('h2' if i == 0 else 'h3') for i, l in enumerate(levels)}
    out = []; toc = []; ul = []; n = 0; seen_img = set(); lead = None; first_p = True
    def flush():
        nonlocal ul
        if ul: out.append('<ul>' + ''.join(f'<li>{x}</li>' for x in ul) + '</ul>'); ul = []
    for b in blocks:
        t = b[0]
        if t == 'img':
            flush()
            if b[1] in seen_img: continue
            seen_img.add(b[1]); out.append(img_html(b[1], b[2] or '')); continue
        if t == 'li': ul.append(inline(b[1])); continue
        flush()
        txt = inline(b[1])
        if not plain(b[1]): continue
        if re.fullmatch(r'h[2-6]', t):
            if len(plain(b[1])) > 110:     # długi „nagłówek” z szablonu = akapit wstępu
                out.append(f'<p class="lead">{txt}</p>' if first_p else f'<p>{txt}</p>'); first_p = False; continue
            tag = lv[int(t[1])]
            if tag == 'h2':
                n += 1; hid = f'{id_prefix}{n}'; toc.append((hid, plain(b[1]))); out.append(f'<h2 id="{hid}">{txt}</h2>')
            else: out.append(f'<h3>{txt}</h3>')
        elif t == 'blockquote': out.append(f'<blockquote>{txt}</blockquote>')
        else:
            out.append(f'<p class="lead">{txt}</p>' if first_p else f'<p>{txt}</p>'); first_p = False
    flush()
    return '\n'.join(x for x in out if x), toc

def first_text(blocks, n=170):
    for b in blocks:
        if b[0] in ('p', 'h2', 'h3') and len(plain(b[1])) > 60:
            s = plain(b[1]); return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + '…'
    return ''

def read_min(blocks):
    w = sum(len(plain(b[1]).split()) for b in blocks if b[0] != 'img')
    return max(1, round(w / 190))

def build_migrated(g):
    page, crumbs, cta, book, ic, iclg, e, ldjson = (g[k] for k in 'page crumbs cta book ic iclg e ldjson'.split())
    ARROW, CHECK = g['ARROW'], g['CHECK']

    # ======================= ARTYKUŁY =======================
    arts = []
    for x in DATA['posts']:
        cat = x['link'].split('/')[3]
        arts.append(dict(x, cat=CATS[cat], k=_post_slug(x)))
    mam = BYSLUG.get('mam-juz-dosc-nie-robie-kliknij-jesli-w-twojej-pracy-jest-naprawde-zle')
    if mam:   # strona-lądowanie do Mapy kariery: traktujemy jak tekst z działu Kariera
        arts.append(dict(mam, cat=CATS['kariera'], k='mam-juz-dosc-nie-robie', date='2024-05-02'))
    arts.sort(key=lambda a: a['date'], reverse=True)

    cards = ''
    for i, a in enumerate(arts):
        c, cn = a['cat']
        m = read_min(a['blocks'])
        cls = 'post post--feat' if i == 0 else 'post'
        meta = f'<span>{pl_date(a["date"])}</span><span aria-hidden="true">·</span><span>{m} min czytania</span>'
        cards += (f'<a class="{cls}" href="/artykuly/{a["k"]}/" data-cat="{c}" data-reveal style="--d:{i % 3}">'
                  f'<span class="cat{" cat--mp" if c == "mp" else ""}">{cn}</span><h3>{html.escape(a["title"])}</h3><p class="meta">{meta}</p></a>')
    cnt = {k: sum(1 for a in arts if a['cat'][0] == k) for k in ('mp', 'pb', 'kariera')}
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Artykuły', None))}
    <div data-reveal>
      <h1>Artykuły<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Poradniki o marketingu politycznym, marce osobistej i karierze. Praktycznie, na przykładach z kampanii i z pracy z liderami.</p>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-label="Lista artykułów">
  <div class="container">
    <div class="filters" role="group" aria-label="Filtruj według tematu">
      <button type="button" data-f="all" aria-pressed="true">Wszystkie<span>{len(arts)}</span></button>
      <button type="button" data-f="mp" aria-pressed="false">Marketing polityczny<span>{cnt["mp"]}</span></button>
      <button type="button" data-f="pb" aria-pressed="false">Personal branding<span>{cnt["pb"]}</span></button>
      <button type="button" data-f="kariera" aria-pressed="false">Kariera<span>{cnt["kariera"]}</span></button>
    </div>
    <div class="posts">{cards}</div>
  </div>
</section>
{cta('Teoria to początek', 'Jeśli chcesz przełożyć te zasady na swoją kampanię albo markę osobistą, porozmawiajmy o doradztwie.', 'doradztwo')}'''
    page('/artykuly/', 'Artykuły: marketing polityczny, personal branding, kariera. dr Sergiusz Trzeciak',
         'Poradniki dr. Sergiusza Trzeciaka o kampaniach wyborczych, marce osobistej i karierze.', body)

    for a in arts:
        c, cn = a['cat']
        content, toc = render(a['blocks'], e)
        m = read_min(a['blocks'])
        tocl = ''.join(f'<a href="#{i}">{html.escape(t)}</a>' for i, t in toc)
        toc_html = f'<nav class="toc" aria-label="Spis treści"><b>W tym tekście</b>{tocl}</nav>' if len(toc) >= 3 else ''
        grid_cls = 'art-grid' if toc_html else 'art-grid art-grid--one'
        same = [b for b in arts if b['cat'][0] == c and b['k'] != a['k']]
        idx = next((i for i, b in enumerate(arts) if b['k'] == a['k']), 0)
        rel = sorted(same, key=lambda b: abs(arts.index(b) - idx))[:3]
        relc = ''.join(f'<a class="post" href="/artykuly/{b["k"]}/" data-reveal style="--d:{i}"><span class="cat{" cat--mp" if c == "mp" else ""}">{cn}</span><h3>{html.escape(b["title"])}</h3><p class="meta"><span>{pl_date(b["date"])}</span></p></a>' for i, b in enumerate(rel))
        title = a['title']
        body = f'''<article>
<header class="ph" style="padding-bottom:0">
  <div class="container">
    {crumbs(('Artykuły', '/artykuly/'), (cn, None))}
    <div class="art-head" data-reveal>
      <h1>{html.escape(title)}<span class="dot" aria-hidden="true"></span></h1>
      <p class="art-meta"><span>dr Sergiusz Trzeciak</span><time datetime="{a["date"]}">{pl_date(a["date"])}</time><span>{m} min czytania</span></p>
    </div>
  </div>
</header>
<div class="container" style="margin-top:clamp(32px,5vw,56px)">
  <div class="{grid_cls}">
    {toc_html}
    <div class="prose">
{content}
    </div>
  </div>
</div>
</article>
<div style="height:var(--section)"></div>
<section class="sec sec--tint" aria-labelledby="rel-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="rel-h">Czytaj dalej<span class="dot" aria-hidden="true"></span></h2><p><a class="link" href="/artykuly/">Wszystkie artykuły {ARROW}</a></p></div>
    <div class="posts">{relc}</div>
  </div>
</section>
{cta('Porozmawiajmy o Twojej sprawie', 'Napisz, co chcesz osiągnąć. Zaproponuję formę współpracy, od której warto zacząć.', 'doradztwo')}'''
        page(f'/artykuly/{a["k"]}/', f'{title}. dr Sergiusz Trzeciak', first_text(a['blocks']), body,
             ldjson({"@context": "https://schema.org", "@type": "Article", "headline": title, "datePublished": a['date'], "author": {"@type": "Person", "name": "Sergiusz Trzeciak"}}))

    # ======================= USŁUGI =======================
    def service_page(parent, slug, icon, forma):
        x = BYSLUG[slug]
        content, _ = render(x['blocks'], e, id_prefix='o')
        pname, ppath = ('Personal branding', '/pracuj-ze-mna/personal-branding/') if 'personal' in parent else ('Marketing polityczny', '/pracuj-ze-mna/marketing-polityczny/')
        lead = first_text(x['blocks'], 260)
        content = re.sub(r'^<p class="lead">.*?</p>\n?', '', content, count=1, flags=re.S)
        body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Pracuj ze mną', '/pracuj-ze-mna/'), (pname, ppath), (x['title'], None))}
    <div data-reveal>
      <h1>{html.escape(x['title'])}<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">{html.escape(lead)}</p>
      <div class="ph-actions"><a class="btn btn--navy mag" href="/kontakt/?forma={forma}">Zapytaj o termin</a><a class="btn btn--white" href="{ppath}">Wszystkie formy współpracy</a></div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-label="Zakres współpracy">
  <div class="container"><div class="prose prose--wide" data-reveal>
{content}
  </div></div>
</section>
{cta('Zacznijmy od rozmowy', 'Napisz, w jakiej jesteś sytuacji. Dobiorę zakres i formę do Twoich celów.', forma)}'''
        page(f'{parent}{slug}/', f'{x["title"]}: dr Sergiusz Trzeciak', lead, body,
             ldjson({"@context": "https://schema.org", "@type": "Service", "name": x['title'], "provider": {"@type": "Person", "name": "Sergiusz Trzeciak"}, "areaServed": "PL", "url": f"https://trzeciak.pl{parent}{slug}/"}))
    for parent, items in SERVICES.items():
        for slug, icon, forma in items: service_page(parent, slug, icon, forma)

    cardsv = ''
    k = 0
    for parent, items in SERVICES.items():
        for slug, icon, forma in items:
            x = BYSLUG[slug]
            cardsv += f'<a class="bcard svc" href="{parent}{slug}/" data-reveal style="--d:{k % 4}">{iclg(icon)}<h3>{html.escape(x["title"])}</h3><p>{html.escape(first_text(x["blocks"], 130))}</p><span class="bc-cta">Zobacz zakres {ARROW}</span></a>'
            k += 1
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Pracuj ze mną', None))}
    <div data-reveal>
      <h1>Pracuj ze mną<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Doradztwo, szkolenia i wystąpienia z marketingu politycznego oraz personal brandingu. Wybierz obszar albo konkretną formę współpracy.</p>
      <div class="ph-actions"><a class="btn btn--red mag" href="/pracuj-ze-mna/marketing-polityczny/">Marketing polityczny</a><a class="btn btn--white" href="/pracuj-ze-mna/personal-branding/">Personal branding</a></div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-label="Formy współpracy">
  <div class="container"><div class="shelf shelf--svc">{cardsv}</div></div>
</section>
{cta('Nie wiesz, od czego zacząć?', 'Napisz kilka zdań o swojej sytuacji. Zaproponuję formę współpracy, od której warto zacząć.', 'doradztwo')}'''
    page('/pracuj-ze-mna/', 'Pracuj ze mną: doradztwo, szkolenia i wystąpienia. dr Sergiusz Trzeciak',
         'Doradztwo, szkolenia i wystąpienia z marketingu politycznego i personal brandingu.', body)

    # ======================= KSIĄŻKI =======================
    for old, new, cov, buys, frag in BOOKS:
        x = BYSLUG[old]; bl = x['blocks']
        title = x['title']
        premiera = next((plain(b[1]) for b in bl if b[0] == 'p' and b[1].startswith('Premiera')), '')
        formaty = next((plain(b[1]) for b in bl if b[0] == 'p' and b[1].startswith('Książka ukazała się w formatach')), '')
        uwaga = next((plain(b[1]) for b in bl if b[0] == 'p' and b[1].startswith('Uwaga:')), '')
        tag = next((plain(b[1]) for b in bl if b[0] == 'h3'), '')
        desc = []; ops = []; mode = 'd'
        for b in bl:
            t = b[0]
            if t.startswith('h') and plain(b[1]) == 'Opinie o książce': mode = 'o'; continue
            if t.startswith('h') and plain(b[1]).startswith(('Sprawdź, gdzie', 'Poznaj inne')): break
            if mode == 'd':
                pl = plain(b[1]) if t != 'img' else ''
                if t == 'h1' or (t == 'p' and (pl == 'dr Sergiusz Trzeciak' or b[1].startswith(('Premiera', 'Książka ukazała się', 'Uwaga:')) or (len(pl) < 40 and 'wersja' in pl))): continue
                if t == 'h3' and pl == tag and not desc: continue
                if t == 'p' and re.fullmatch(r'(Kliknij tutaj|Pobierz fragmen\w+ książki|Zobacz fragmen\w+ książki)', pl): continue
                desc.append(b)
            else: ops.append(b)
        quotes = []; j = 0
        while j < len(ops):
            if ops[j][0] == 'p' and j + 1 < len(ops) and ops[j + 1][0] == 'h4':
                q = plain(ops[j][1]); who = plain(ops[j + 1][1]); org = ''
                if j + 2 < len(ops) and ops[j + 2][0] == 'p' and len(plain(ops[j + 2][1])) < 60: org = plain(ops[j + 2][1]); j += 1
                if not (('PR w NGO' in q) and new != 'pr-w-ngo'): quotes.append((q, who, org))
                j += 2
            else: j += 1
        dh, _ = render(desc, e, id_prefix='k')
        bk = book(cov, title if not cov else '', 'Okładka: ' + title, red=(new in ('kampania-w-internecie', 'jak-wygrac-wybory-samorzadowe')))
        facts = ''.join(f'<li>{CHECK}<span>{html.escape(t)}</span></li>' for t in (premiera, formaty) if t)
        links = [(n, u, True) for n, u in buys]
        if frag: links.insert(0, ('Pobierz fragment (PDF)', f'/pliki/fragmenty/{frag}', False))
        lk = ''.join(f'<a class="btn {"btn--navy" if i == 0 else "btn--white"}" href="{u}"' + (' rel="noopener" target="_blank"' if ext else ' download') + f'>{html.escape(n)}</a>' for i, (n, u, ext) in enumerate(links))
        if not links: lk = '<a class="btn btn--navy" href="/kontakt/?forma=inne">Zapytaj o dostępność</a>'
        qs = ''.join(f'<blockquote class="bq"><p>{html.escape(q)}</p><footer>{html.escape(w)}{", " + html.escape(o) if o else ""}</footer></blockquote>' for q, w, o in quotes)
        qsec = f'<section class="sec" aria-labelledby="op-h"><div class="container"><div class="sec-intro"><h2 class="sec-title" id="op-h" data-reveal>Opinie o książce<span class="dot" aria-hidden="true"></span></h2></div><div class="bqs">{qs}</div></div></section>' if quotes else ''
        note = f'<p class="note">{html.escape(uwaga)}</p>' if uwaga else ''
        lead = html.escape(tag or first_text(bl, 200))
        body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Książki', '/ksiazki/'), (title, None))}
    <div class="ph-grid ph-grid--book">
      <div data-reveal>
        <h1>{html.escape(title)}<span class="dot" aria-hidden="true"></span></h1>
        <p class="ph-lead">{lead}</p>
        <ul class="facts">{facts}</ul>
        <div class="ph-actions">{lk}</div>
      </div>
      <div class="ph-book" data-reveal style="--d:2">{bk}</div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-label="O książce">
  <div class="container"><div class="prose prose--wide" data-reveal>
{note}
{dh}
  </div></div>
</section>
{qsec}
{cta('Książka to dopiero początek', 'Jeśli chcesz przełożyć wiedzę z książki na swoją kampanię albo markę, porozmawiajmy o doradztwie.', 'doradztwo')}'''
        page(f'/ksiazki/{new}/', f'{title}: dr Sergiusz Trzeciak', first_text(bl, 190), body,
             ldjson({"@context": "https://schema.org", "@type": "Book", "name": title, "author": {"@type": "Person", "name": "Sergiusz Trzeciak"}, "inLanguage": "en" if ('EU Accession' in title or 'Leaders' in title) else "pl"}))

    # ======================= DLA MEDIÓW + PUBLIKACJE =======================
    for slug, ttl in PUBS.items():
        x = BYSLUG[slug]
        bl = [b for b in x['blocks'] if b[0] != 'h1']
        content, _ = render(bl, e, id_prefix='p')
        src = next((plain(b[1]) for b in bl if b[0] == 'h2' and b[1].startswith(('Artykuł został', 'Rozmawiał'))), '')
        lead = first_text(bl, 220)
        body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Dla mediów', '/dla-mediow/'), (ttl, None))}
    <div data-reveal>
      <h1>{html.escape(ttl)}<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Publikacja w mediach. {html.escape(src)}</p>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0"><div class="container"><div class="prose prose--wide" data-reveal>
{content}
</div></div></section>
{cta('Potrzebujesz komentarza eksperta?', 'Napisz albo zadzwoń. Staram się odpowiadać jak najszybciej.', 'inne')}'''
        page(f'/dla-mediow/{slug}/', f'{ttl}: publikacja w mediach. dr Sergiusz Trzeciak', lead, body)

    dm = BYSLUG['dla-mediow']
    topics = [plain(b[1]) for b in dm['blocks'] if b[0] == 'li' and not b[1].startswith(('Telefon', 'Mail'))][:4]
    tl = ''.join(f'<li data-reveal style="--d:{i}">{CHECK}<span>{html.escape(t.rstrip(",").rstrip("."))}</span></li>' for i, t in enumerate(topics))
    pubs = ''.join(f'<a class="bcard svc" href="/dla-mediow/{s}/" data-reveal style="--d:{i}">{iclg("news")}<h3>{ttl}</h3><p>{html.escape(next((plain(b[1]) for b in BYSLUG[s]["blocks"] if b[0] == "p" and len(plain(b[1])) > 80), "")[:140])}…</p><span class="bc-cta">Czytaj {ARROW}</span></a>' for i, (s, ttl) in enumerate(PUBS.items()))
    dos = ''.join(f'<a class="dl-card" href="/pliki/sergiusz-trzeciak-dossier-{f}.docx" download data-reveal style="--d:{i}"><span class="dl-n">{n}</span><h3>{t}</h3><p>{d}</p><span class="dl-meta">DOCX · {z} znaków</span><span class="dl-ic">{ic("download")}</span></a>'
                  for i, (f, n, t, d, z) in enumerate([('krotkie', 'S', 'Krótkie', 'Do zapowiedzi i programu wydarzenia.', '670'), ('srednie', 'M', 'Średnie', 'Do materiału prasowego i strony organizatora.', '1 550'), ('pelne', 'L', 'Pełne', 'Pełny biogram z wykształceniem i dorobkiem.', '2 350')]))
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Dla mediów', None))}
    <div data-reveal>
      <h1>Dla mediów<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Potrzebujesz profesjonalnego komentarza eksperta? Zyskaj wartościowy głos w dyskusji o polityce, wizerunku i sprawach społecznych. Komentowałem dla ponad 150 polskich i zagranicznych mediów.</p>
      <div class="ph-actions"><a class="btn btn--navy mag" href="mailto:biuro@trzeciak.pl">biuro@trzeciak.pl</a><a class="btn btn--white" href="tel:+48222035965">+48 22 20 35 965</a></div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-labelledby="tem-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="tem-h" data-reveal>Udzielam wypowiedzi na temat<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Nie zawsze mogę odebrać telefon, ale staram się jak najszybciej oddzwaniać i odpowiadać na maile.</p></div>
    <ul class="for">{tl}</ul>
  </div>
</section>
<section class="sec" id="materialy" aria-labelledby="mat-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="mat-h" data-reveal>Materiały dla mediów<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Biogram w trzech długościach do pobrania w pliku Word. Zdjęcia prześlę na prośbę: napisz na biuro@trzeciak.pl.</p></div>
    <div class="dl">{dos}</div>
  </div>
</section>
<section class="sec" aria-labelledby="pub-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="pub-h" data-reveal>Publikacje w mediach<span class="dot" aria-hidden="true"></span></h2></div>
    <div class="shelf shelf--svc">{pubs}</div>
  </div>
</section>
{cta('Piszesz materiał o polityce lub wizerunku?', 'Odezwę się najszybciej, jak to możliwe.', 'inne')}'''
    page('/dla-mediow/', 'Dla mediów: komentarze eksperta. dr Sergiusz Trzeciak',
         'Komentarze i wypowiedzi eksperta o polityce, marketingu politycznym i wizerunku publicznym. Materiały prasowe do pobrania.', body)

    # ======================= POLITYKA PRYWATNOŚCI =======================
    x = BYSLUG['polityka-prywatnosci']
    content, _ = render(x['blocks'], e, id_prefix='pp')
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Polityka prywatności', None))}
    <div data-reveal><h1>Polityka prywatności<span class="dot" aria-hidden="true"></span></h1></div>
  </div>
</section>
<section class="sec" style="padding-top:0"><div class="container"><div class="prose prose--wide">
{content}
</div></div></section>'''
    page('/polityka-prywatnosci/', 'Polityka prywatności. dr Sergiusz Trzeciak', 'Zasady przetwarzania danych osobowych na stronie trzeciak.pl.', body)

    write_redirects()

def write_redirects():
    p = os.path.join(ROOT, 'public/_redirects')
    base = open(p, encoding='utf-8').read().split('# --- migracja')[0].rstrip('\n')
    L = ['# --- migracja ze starej trzeciak.pl (generowane przez src/migrate.py) ---']
    for x in DATA['posts']:
        k = _post_slug(x)
        old = urllib.parse.urlparse(x['link']).path.rstrip('/')
        L.append(f'{old}/ /artykuly/{k}/ 301')
        enc = urllib.parse.quote(urllib.parse.unquote(old))
        if enc != old: L.append(f'{enc}/ /artykuly/{k}/ 301')
    L.append('/mam-juz-dosc-nie-robie-kliknij-jesli-w-twojej-pracy-jest-naprawde-zle/ /artykuly/mam-juz-dosc-nie-robie/ 301')
    for old, new, *_ in BOOKS: L.append(f'/ksiazki/{old}/ /ksiazki/{new}/ 301')
    L += ['/ksiazki/drzewo-kampanii-wyborczej-2-0-czyli-jak-wygrac-wybory/ /ksiazki/drzewo-kampanii-wyborczej-2-0/ 301',
          '/ksiazki/mapa-kariery-wystartuj-przyspiesz-zmien/ /ksiazki/mapa-kariery/ 301',
          '/ksiazki/ksiazka-sergiusza-vol-2/ /ksiazki/coaching-marki-osobistej/ 301',
          '/o-mnie/dla-mediow/ /dla-mediow/ 301']
    for s in PUBS: L.append(f'/o-mnie/{s}/ /dla-mediow/{s}/ 301')
    L += ['/artykuly/marketing-polityczny/ /artykuly/ 301', '/artykuly/kariera/ /artykuly/ 301']
    open(p, 'w', encoding='utf-8').write(base + '\n' + '\n'.join(L) + '\n')

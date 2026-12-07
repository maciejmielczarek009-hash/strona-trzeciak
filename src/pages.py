# Treści podstron, streszczone ze starej trzeciak.pl (grudzień 2026). Do podmiany na teksty docelowe.

def build(g):
    page, crumbs, cta, marquee, book, ic, iclg, e, ldjson = (g[k] for k in 'page crumbs cta marquee book ic iclg e ldjson'.split())
    ARROW, CHECK = g['ARROW'], g['CHECK']

    # ================= O MNIE =================
    timeline = [
        ('1998', 'Niezależny konsultant i trener', 'Strategie wyborcze i szkolenia dla samorządów.'),
        ('2004', 'London School of Economics', 'Graduate Teaching Assistant.'),
        ('2006', 'Instytut Sobieskiego', 'Prezes zarządu think tanku.'),
        ('2007', 'Konsultant i trener OBWE', 'Ponad 300 przeszkolonych liderów w Europie, Azji i Afryce Północnej.'),
        ('2008', 'Collegium Civitas', 'Wykładowca marketingu politycznego (do 2018).'),
        ('2012', 'Instytut Nauk Ekonomicznych PAN', 'Wykłady z personal brandingu w programach MBA i DBA.'),
        ('2016', 'Komunikacja strategiczna', 'PR i public affairs dla firm i instytucji.'),
        ('2018', 'Trzeciak|Chmal', 'Współzałożyciel firmy doradztwa strategicznego w public affairs.'),
    ]
    tl = ''.join(f'<li><time>{y}</time><div><strong>{t}</strong><p>{d}</p></div></li>' for y, t, d in timeline)
    edu = [
        ('UAM, Poznań', 'Magister prawa', '1994–1999'.replace('–', '-'), 'Praca o misji OBWE w Bośni i Hercegowinie.'),
        ('Central European University, Budapeszt', 'Magister porównawczego prawa konstytucyjnego', '1999-2000', ''),
        ("Oxford, St Antony's College", 'Stypendysta Chevening', '2000-2001', 'Stypendium Josepha Conrada, British Council.'),
        ('London School of Economics', 'Doktorat, stosunki międzynarodowe', '2002-2006', 'Polityka wewnętrzna a stanowiska Polski w negocjacjach z UE.'),
    ]
    educ = ''.join(f'<article class="mcard{" mcard--navy" if i == 3 else ""} b-third" data-reveal style="--d:{i}">{iclg("cap")}<span class="num">{y}</span><h3>{s}</h3><p><strong>{d}</strong>{". " + n if n else ""}</p></article>'
                   for i, (s, d, y, n) in enumerate(edu))
    educ = educ.replace('b-third" data-reveal style="--d:3"', 'b-full" data-reveal style="--d:3"')
    DL = ic('download') if 'download' in g['ICONS'] else ARROW
    DOSSIERS = ''.join(f'<a class="dl-card" href="/pliki/sergiusz-trzeciak-dossier-{f}.docx" download data-reveal style="--d:{i}"><span class="dl-n">{n}</span><h3>{t}</h3><p>{d}</p><span class="dl-meta">DOCX · {z} znaków</span><span class="dl-ic">{DL}</span></a>'
                       for i, (f, n, t, d, z) in enumerate([('krotkie', 'S', 'Krótkie', 'Do zapowiedzi i programu wydarzenia.', '670'), ('srednie', 'M', 'Średnie', 'Do materiału prasowego i strony organizatora.', '1 550'), ('pelne', 'L', 'Pełne', 'Pełny biogram z wykształceniem i dorobkiem.', '2 350')]))
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('O mnie', None))}
    <div class="ph-grid">
      <div data-reveal>
        <h1>O mnie<span class="dot" aria-hidden="true"></span></h1>
        <p class="ph-lead">Doradzam liderom polityki i biznesu w kampaniach, wizerunku publicznym i budowaniu marki osobistej. Od ponad 25 lat.</p>
        <div class="ph-actions"><a class="btn btn--navy mag" href="/kontakt/">Umów konsultację</a><a class="btn btn--white" href="#dossier">Pobierz dossier</a></div>
      </div>
      <figure class="ph-media" data-reveal style="--d:2"><img src="/img/about.webp" width="900" height="1350" alt="Sergiusz Trzeciak w jasnej marynarce, oparty o drzewo w parku" fetchpriority="high"><figcaption class="ph-badge"><i aria-hidden="true"></i>Od ponad 25 lat w doradztwie</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-label="Dorobek w liczbach">
  <div class="container">
    <div class="tickers">
      <div class="tick" data-reveal><b data-count="25" data-suffix="+">25+</b><span>lat doradztwa dla partii, sztabów i kandydatów</span></div>
      <div class="tick" data-reveal style="--d:1"><b data-count="300" data-suffix="+">300+</b><span>przeszkolonych parlamentarzystów</span></div>
      <div class="tick" data-reveal style="--d:2"><b data-count="1000" data-suffix="+">1&nbsp;000+</b><span>wójtów, burmistrzów i prezydentów miast</span></div>
      <div class="tick" data-reveal style="--d:3"><b data-count="150" data-suffix="+">150+</b><span>mediów z moimi komentarzami</span></div>
    </div>
  </div>
</section>

{marquee(['London School of Economics', 'Oxford', 'Central European University', 'UAM Poznań', 'Collegium Civitas', 'INE PAN', 'OBWE', 'National Democratic Institute', 'Trzeciak|Chmal', 'Polski Instytut Liderów'], 46, 'Uczelnie i instytucje')}

<section class="sec" aria-labelledby="kim-h">
  <div class="container">
    <div class="bio">
      <h2 class="sec-title" id="kim-h" data-reveal>Kim jestem<span class="dot" aria-hidden="true"></span></h2>
      <div class="prose" data-reveal style="--d:1">
        <p class="lead">Jestem konsultantem politycznym, prawnikiem i ekspertem od wizerunku publicznego, marketingu politycznego i public relations. Szkoliłem i doradzałem premierom, głowom państw i liderom polskiego biznesu.</p>
        <h3>Doradztwo i szkolenia</h3>
        <p>Od blisko 25 lat doradzam partiom politycznym, sztabom wyborczym i kandydatom. Moje szkolenia z marketingu politycznego, treningu medialnego, PR i marki osobistej przeszło kilkanaście tysięcy osób, w tym 300 parlamentarzystów i tysiąc wójtów, burmistrzów i prezydentów miast.</p>
        <p>Jako konsultant i trener OBWE przeszkoliłem ponad 300 liderów politycznych w Europie, Azji i Afryce Północnej. Doradzam też firmom i osobom publicznym w budowaniu marki osobistej i wizerunku, zajmuję się komunikacją strategiczną i public affairs. Komentowałem dla ponad 150 mediów.</p>
        <h3>Nauka i dydaktyka</h3>
        <p>Studiowałem prawo na UAM w Poznaniu i w Central European University w Budapeszcie. Byłem stypendystą British Council w St Antony's College w Oksfordzie, a doktorat ze stosunków międzynarodowych obroniłem w London School of Economics, gdzie prowadziłem zajęcia.</p>
        <p>Jestem absolwentem i wykładowcą Szkoły Liderów, uczę personal brandingu w programie DBA w Instytucie Nauk Ekonomicznych PAN. Wcześniej wykładałem marketing polityczny w Collegium Civitas i personal branding w programach Executive MBA. W latach 2006-2008 byłem prezesem Instytutu Sobieskiego.</p>
        <h3>Książki i firmy</h3>
        <p>Napisałem 14 książek, m.in. <a href="/ksiazki/drzewo-kampanii-wyborczej-2-0/">Drzewo kampanii wyborczej 2.0</a>, Kampanię wyborczą w internecie, PR w NGO i <a href="/ksiazki/mapa-kariery/">Mapę kariery</a>. Jestem współzałożycielem firmy Trzeciak|Chmal i fundatorem Polskiego Instytutu Liderów.</p>
      </div>
    </div>
  </div>
</section>

<section class="sec" id="dossier" aria-labelledby="dos-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="dos-h" data-reveal>Dossier do pobrania<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Gotowy biogram do zapowiedzi, programu konferencji albo materiału prasowego. Wybierz długość i pobierz plik Word.</p></div>
    <div class="dl">{DOSSIERS}</div>
  </div>
</section>

<section class="navy-block" data-theme="navy" aria-labelledby="dosw-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="dosw-h" data-reveal>Doświadczenie<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Od pierwszych kampanii w 1998 roku do doradztwa strategicznego dla firm i instytucji.</p></div>
    <ol class="tl tl--navy"><span class="tl-fill" aria-hidden="true"></span>{tl}</ol>
  </div>
</section>

<section class="sec" aria-labelledby="edu-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="edu-h" data-reveal>Wykształcenie<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Prawo i nauki polityczne w Poznaniu, Budapeszcie, Oksfordzie i Londynie.</p></div>
    <div class="bento">{educ}</div>
    <div class="sec-intro" style="margin:56px 0 20px"><h3 class="t7" data-reveal>Stypendia, granty i staże</h3></div>
    <ul class="tags" data-reveal>
      <li class="tag">LSE Research Studentship</li><li class="tag">NATO Fellowship</li><li class="tag">Joseph Conrad Scholarship (Chevening)</li><li class="tag">CEU Fellowship</li><li class="tag">Boeing Scholarship</li><li class="tag">Stypendium naukowe UAM</li><li class="tag">Szkoła Liderów, Birmingham 1995</li><li class="tag">National Democratic Institute, Londyn 1997</li>
    </ul>
  </div>
</section>

<section class="sec sec--tint" id="media" aria-labelledby="media-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="media-h" data-reveal>Dla mediów<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Potrzebujesz komentarza eksperta do materiału o polityce, wizerunku albo sprawach społecznych? Komentowałem dla ponad 150 polskich i zagranicznych mediów.</p></div>
    <div class="bento">
      <article class="mcard b-third" data-reveal>{iclg('news')}<h3>Bieżąca polityka</h3><p>Analiza wydarzeń i strategii partii.</p></article>
      <article class="mcard b-third" data-reveal style="--d:1">{iclg('vote')}<h3>Marketing polityczny</h3><p>Kampanie, hasła, debaty i wizerunek kandydatów.</p></article>
      <article class="mcard b-third" data-reveal style="--d:2">{iclg('user')}<h3>Marka osobista</h3><p>Wizerunek publiczny liderów i osób publicznych.</p></article>
      <article class="mcard mcard--navy b-full" data-reveal style="--d:3"><h3>Materiały dla mediów</h3><p>Dossier w trzech długościach pobierzesz od razu. Zdjęcia prasowe wyślę na prośbę. Nie zawsze odbieram telefon, ale oddzwaniam i odpowiadam na każdy e-mail.</p><a class="link" href="#dossier">Pobierz dossier {ARROW}</a></article>
    </div>
  </div>
</section>

<div style="height:var(--section)"></div>
{cta('Porozmawiajmy', 'Opowiedz, z czym przychodzisz. Pierwsza rozmowa pomaga ustalić, jaka forma współpracy ma sens.')}'''
    page('/o-mnie/', 'O mnie: dr Sergiusz Trzeciak, konsultant polityczny i ekspert wizerunku',
         'Konsultant polityczny, prawnik i ekspert wizerunku publicznego. Ponad 25 lat doradztwa, LSE, Oxford, 14 książek, komentarze w 150+ mediach.', body,
         ldjson({"@context": "https://schema.org", "@type": "Person", "name": "Sergiusz Trzeciak", "honorificPrefix": "dr", "jobTitle": "Konsultant polityczny", "alumniOf": ["London School of Economics", "University of Oxford", "Central European University", "Uniwersytet im. Adama Mickiewicza w Poznaniu"], "url": "https://trzeciak.pl/o-mnie/"}))

    # ================= USŁUGI =================
    def service(path, name, eyebrow, lead, img, alt, quote, who, offers, steps, bk, forma, cta_t, cta_p):
        whol = ''.join(f'<li data-reveal style="--d:{i}">{CHECK}<span>{w}</span></li>' for i, w in enumerate(who))
        cls = ['b-wide beam', 'b-narrow mcard--navy', 'b-narrow', 'b-wide']
        offs = ''.join(f'<article class="mcard {cls[i]}" data-reveal style="--d:{i}">{iclg(o[0])}<span class="num">0{i+1}</span><h3>{o[1]}</h3><p>{o[2]}</p><a class="link" href="/kontakt/?forma={o[3]}">Zapytaj o termin {ARROW}</a></article>' for i, o in enumerate(offers))
        st = ''.join(f'<li class="step" data-reveal style="--d:{i}"><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(steps))
        bimg, btitle, bdesc, bhref = bk
        body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Pracuj ze mną', '/#wspolpraca'), (name, None))}
    <div class="ph-grid">
      <div data-reveal>
        <h1>{name}<span class="dot" aria-hidden="true"></span></h1>
        <p class="ph-lead">{lead}</p>
        <div class="ph-actions"><a class="btn btn--navy mag" href="/kontakt/?forma={forma}">Umów konsultację</a><a class="btn btn--white" href="#oferta">Zobacz ofertę</a></div>
      </div>
      <figure class="ph-media" data-reveal style="--d:2"><img src="/img/{img}.webp" alt="{e(alt)}" fetchpriority="high"><figcaption class="ph-badge"><i aria-hidden="true"></i>{quote}</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-labelledby="dla-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="dla-h" data-reveal>Dla kogo<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Każdą współpracę dopasowuję do sytuacji i celu. Zaczynamy od rozmowy.</p></div>
    <ul class="for">{whol}</ul>
  </div>
</section>

<section class="navy-block" id="oferta" data-theme="navy" aria-labelledby="of-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="of-h" data-reveal>W czym mogę pomóc<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Wybierz formę, która pasuje do Ciebie albo do Twojego zespołu. Szczegóły i zakres ustalamy indywidualnie.</p></div>
    <div class="bento">{offs}</div>
  </div>
</section>

<section class="sec" aria-labelledby="jak-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="jak-h" data-reveal>Jak pracujemy<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Trzy kroki od pierwszego kontaktu do planu, który da się wdrożyć.</p></div>
    <ol class="steps">{st}</ol>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-labelledby="bk-h">
  <div class="container">
    <div class="feat"><article class="feat-card feat-card--navy" style="grid-column:1/-1" data-reveal>
      <a href="{bhref}" aria-label="{e(btitle)}">{book(bimg, btitle, 'Okładka: ' + btitle)}</a>
      <div><h3 id="bk-h">{btitle}</h3><p>{bdesc}</p><a class="btn btn--white mag" href="{bhref}">Zobacz książkę</a></div>
    </article></div>
  </div>
</section>

{cta(cta_t, cta_p, forma)}'''
        page(path, f'{name}: doradztwo i szkolenia, dr Sergiusz Trzeciak', lead, body,
             ldjson({"@context": "https://schema.org", "@type": "Service", "name": name, "provider": {"@type": "Person", "name": "Sergiusz Trzeciak"}, "areaServed": "PL", "url": "https://trzeciak.pl" + path}))

    service('/pracuj-ze-mna/personal-branding/', 'Personal branding', 'Marka osobista',
            'Pomagam świadomie kształtować wizerunek i zbudować markę osobistą, która wspiera Ciebie i Twoją firmę.',
            'about2', 'Sergiusz Trzeciak w granatowym garniturze przy drzewie', 'Strategia marki krok po kroku',
            ['Chcesz świadomie zarządzać swoim wizerunkiem', 'Promujesz siebie albo firmę i budujesz relacje biznesowe', 'Kierujesz zespołem, który ma występować w imieniu firmy', 'Organizujesz wydarzenie i szukasz prelegenta'],
            [('mic', 'Wystąpienia inspiracyjne', 'O budowaniu marki osobistej w zgodzie z marką firmy. Dla kilkudziesięciu do kilkuset słuchaczy.', 'wystapienie'),
             ('user', 'Warsztaty indywidualne', 'Cele, grupy docelowe, przekaz i narzędzia. Wiesz, co rozwijać dalej.', 'konsultacja'),
             ('users', 'Zamknięte szkolenia grupowe', 'Dla pracowników, którzy promują siebie i firmę oraz budują relacje z klientami.', 'szkolenie'),
             ('compass', 'Doradztwo z mentoringiem', 'Autorski, długofalowy program: przygotowanie i wdrożenie Twojej strategii marki osobistej.', 'doradztwo')],
            [('Rozmowa', 'Poznaję Twoją sytuację, cele i otoczenie, w którym działasz.'), ('Strategia', 'Razem ustalamy przekaz, grupy docelowe i narzędzia.'), ('Wdrożenie', 'Pracujemy na Twoich przykładach, a ja wspieram Cię w kolejnych krokach.')],
            ('cov_pb', 'Personal Branding for Leaders', 'Książka dla polityków, menedżerów, ekspertów, konsultantów, dziennikarzy i absolwentów, którzy budują swoją markę.', '/ksiazki/#personal-branding-for-leaders'),
            'doradztwo', 'Zbuduj swoją markę', 'Napisz, na jakim etapie jesteś. Zaproponuję formę, od której warto zacząć.')

    service('/pracuj-ze-mna/marketing-polityczny/', 'Marketing polityczny', 'Kampanie i samorząd',
            'Pomagam skutecznie realizować cele wyborcze: od planu kampanii po wizerunek kandydata i pracę sztabu w terenie.',
            'ev_kms', 'Sergiusz Trzeciak przemawia podczas Kongresu Młodego Samorządu', 'Ponad 25 lat w kampaniach',
            ['Kandydujesz albo planujesz start w wyborach samorządowych', 'Jesteś politykiem i chcesz wzmocnić swój wizerunek', 'Należysz do sztabu wyborczego albo wspierasz partię', 'Reprezentujesz miasto lub region i chcesz go promować'],
            [('compass', 'Warsztat strategiczny z kandydatem', 'Przygotowanie do kampanii i praktyczna wiedza, która zwiększa szanse na wygraną.', 'konsultacja'),
             ('users', 'Szkolenia dla sztabów', 'Planowanie, organizacja i prowadzenie kampanii w terenie, dla kandydatów i członków sztabów.', 'szkolenie'),
             ('user', 'Szkolenia osobiste dla samorządowców', 'Jak budować markę osobistą i promować miasto lub region, który reprezentujesz.', 'szkolenie'),
             ('vote', 'Doradztwo w kampanii', 'Kampania zaczyna się długo przed ogłoszeniem wyborów. Przygotujemy plan i będziemy się go trzymać.', 'doradztwo')],
            [('Diagnoza', 'Analizujemy elektorat, konkurencję i czynniki, które wpłyną na wynik.'), ('Plan kampanii', 'Cele, temat, hasło, kalendarz i budżet, czyli Drzewo kampanii.'), ('Kampania', 'Szkolę sztab i wspieram Cię doradczo aż do dnia wyborów.')],
            ('drzewo', 'Drzewo kampanii wyborczej 2.0', 'Jak wygrać wybory: autorska koncepcja kampanii, zaktualizowana o zmiany w kampaniach internetowych.', '/ksiazki/drzewo-kampanii-wyborczej-2-0/'),
            'doradztwo', 'Wygraj wybory', 'Kampania zaczyna się dużo wcześniej, niż myślisz. Porozmawiajmy, zanim ruszy konkurencja.')

    # ================= KSIĄŻKI =================
    books = [
        ('kampania-w-internecie', None, 'Kampania wyborcza w internecie', 'Przewodnik po mediach społecznościowych dla kandydatów.', 'buy'),
        ('pr-w-ngo', 'cov_prngo', 'PR w NGO. Jak poprzez markę osobistą zbudować markę organizacji?', 'Dla osób, które zmieniają otoczenie w organizacjach pozarządowych.', 'free'),
        ('personal-branding-for-leaders', 'cov_pb', 'Personal Branding for Leaders', 'Dla polityków, biznesu, ekspertów, konsultantów i dziennikarzy.', 'buy'),
        ('wizerunek-publiczny', 'cov_wizerunek', 'Wizerunek publiczny w internecie. Kim jesteś w sieci?', 'Krok po kroku do świadomej obecności w sieci.', 'buy'),
        ('coaching-marki-osobistej', 'cov_coaching', 'Coaching marki osobistej, czyli kariera lidera', 'Dla menedżerów, coachów, ekspertów i studentów.', 'buy'),
        ('drzewo-kampanii', None, 'Drzewo kampanii wyborczej, czyli jak wygrać wybory', 'Pierwsze wydanie autorskiej koncepcji kampanii z 2014 roku.', 'buy'),
        ('polands-eu-accession', 'cov_eu', "Poland's EU Accession", 'Negocjacje akcesyjne Polski z UE w latach 1998-2003 (Routledge).', 'buy'),
        ('marketing-polityczny-w-internecie', 'cov_marketing', 'Marketing polityczny w Internecie', 'Jak kształtować wizerunek publiczny w sieci.', 'more'),
        ('gra-o-europe', 'cov_gra', 'Gra o Europę', 'Negocjacje akcesyjne Polski z Unią Europejską i rola polityki wewnętrznej.', 'buy'),
        ('kampania-wyborcza-strategia-sukcesu', 'cov_kampania', 'Kampania wyborcza. Strategia sukcesu', 'Kompendium dla kandydatów do parlamentu i samorządów.', 'more'),
        ('jak-wygrac-wybory-samorzadowe', None, 'Jak wygrać wybory samorządowe', 'Poradnik dla sztabów i kandydatów na radnych.', 'more'),
        ('strategie-kampanii-wyborczej', 'cov_strategie', 'Strategie kampanii wyborczej', 'Dlaczego każda kampania potrzebuje strategii.', 'more'),
    ]
    # Bez sklepu: link ma tylko tytuł do pobrania za darmo, reszta to opis (księgarnie dopiszemy po weryfikacji)
    shelf = ''
    for i, (bid, img, t, d, kind) in enumerate(books):
        inner = f'{book(img, t, "Okładka: " + t, red=(i % 2 == 1))}<h3>{t}</h3><p>{d}</p>'
        if kind == 'free':
            shelf += f'<a class="bcard" id="{bid}" href="/kontakt/?forma=inne" data-reveal style="--d:{i % 4}">{inner}<span class="bc-cta bc-free">Poproś o darmowy PDF {ARROW}</span></a>'
        else:
            shelf += f'<article class="bcard" id="{bid}" data-reveal style="--d:{i % 4}">{inner}</article>'
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Książki', None))}
    <div data-reveal>
      <h1>Książki<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Napisałem 14 książek po polsku i angielsku: o personal brandingu, kampaniach wyborczych, karierze i analizie politycznej.</p>
      <div class="ph-actions"><a class="btn btn--red mag" href="/ksiazki/drzewo-kampanii-wyborczej-2-0/">Drzewo kampanii 2.0</a><a class="btn btn--white" href="/ksiazki/mapa-kariery/">Mapa kariery</a></div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-label="Polecane książki">
  <div class="container">
    <div class="feat">
      <article class="feat-card feat-card--navy" id="drzewo-kampanii-wyborczej-2-0" data-reveal>
        <a href="/ksiazki/drzewo-kampanii-wyborczej-2-0/" aria-label="Drzewo kampanii wyborczej 2.0: opis książki">{book('drzewo', '', 'Okładka: Drzewo kampanii wyborczej 2.0')}</a>
        <div><h3>Drzewo kampanii wyborczej 2.0</h3><p>Jak wygrać wybory. Nowe wydanie autorskiej koncepcji kampanii, uzupełnione o zmiany w kampaniach internetowych.</p><a class="btn btn--white mag" href="/ksiazki/drzewo-kampanii-wyborczej-2-0/">Poznaj książkę</a></div>
      </article>
      <article class="feat-card beam" id="mapa-kariery" data-reveal style="--d:1">
        <a href="/ksiazki/mapa-kariery/" aria-label="Mapa kariery: opis zestawu">{book('mapa', '', 'Okładka: Mapa kariery')}</a>
        <div><h3>Mapa kariery. Wystartuj, przyspiesz, zmień</h3><p>Podręcznik i planer do uzupełnienia, który pomaga zaplanować zmiany w rozwoju zawodowym i osobistym.</p><a class="btn btn--navy mag" href="/ksiazki/mapa-kariery/">Poznaj zestaw</a></div>
      </article>
    </div>
  </div>
</section>

{marquee(['Rozwój osobisty', 'Marketing polityczny', 'Public relations', 'Politologia', 'Doradztwo strategiczne', 'Personal branding', 'Kampanie wyborcze'], 38, 'Tematy książek')}

<section class="sec" id="wszystkie" aria-labelledby="all-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="all-h" data-reveal>Wszystkie tytuły<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Najedź na okładkę. Starsze tytuły znajdziesz w bibliotekach i antykwariatach, a PR w NGO udostępniam za darmo.</p></div>
    <div class="shelf">{shelf}</div>
  </div>
</section>

{cta('Książka to dopiero początek', 'Jeśli chcesz przełożyć wiedzę z książek na swoją kampanię albo markę, porozmawiajmy o doradztwie.', 'doradztwo')}'''
    page('/ksiazki/', 'Książki: dr Sergiusz Trzeciak, 14 tytułów o kampaniach, wizerunku i karierze',
         '14 książek o personal brandingu, kampaniach wyborczych i karierze, sprzedanych w ponad 80 000 egzemplarzy. Drzewo kampanii wyborczej 2.0 i Mapa kariery.', body)

    # ================= ARTYKUŁY =================
    posts = [
        ('pb', 'Personal branding', 'Jak wyznaczyć cele? Metoda SMART', '/artykuly/jak-wyznaczyc-cele-metoda-smart/', '16.10.2023', 3),
        ('mp', 'Marketing polityczny', 'Public affairs: skuteczna komunikacja i obopólne korzyści', None, '', 0),
        ('mp', 'Marketing polityczny', 'Ulotka wyborcza: jak zrobić ją dobrze?', None, '', 0),
        ('mp', 'Marketing polityczny', 'Kampania bezpośrednia: spotkania publiczne z wyborcami', None, '', 0),
        ('pb', 'Personal branding', 'Budowanie marki osobistej w 3 krokach', None, '', 0),
        ('mp', 'Marketing polityczny', 'Jak zorganizować skuteczny sztab wyborczy?', None, '', 0),
        ('kariera', 'Kariera', 'Zmiany są dobre, czyli nie bój się nowych kierunków na mapie kariery', None, '', 0),
        ('pb', 'Personal branding', 'Wystąpienia publiczne: jak przygotować przemówienie?', None, '', 0),
        ('mp', 'Marketing polityczny', 'Jak stworzyć dobre hasło wyborcze?', None, '', 0),
        ('kariera', 'Kariera', 'Rozmowa kwalifikacyjna: najważniejsze zasady', None, '', 0),
        ('pb', 'Personal branding', 'Czym jest marka osobista?', None, '', 0),
        ('mp', 'Marketing polityczny', 'Jak dokonać analizy swojego elektoratu?', None, '', 0),
        ('kariera', 'Kariera', 'Jak napisać CV?', None, '', 0),
    ]
    cnt = {k: sum(1 for p in posts if p[0] == k) for k in ('mp', 'pb', 'kariera')}
    cards = ''
    for i, (c, cn, t, h, d, m) in enumerate(posts):
        cls = 'post post--feat' if i == 0 else 'post'
        meta = f'<span>{d}</span><span aria-hidden="true">·</span><span>{m} min czytania</span>' if h else '<span>Tekst do przeniesienia ze starej strony</span>'
        inner = f'<span class="cat{" cat--mp" if c == "mp" else ""}">{cn}</span><h3>{t}</h3><p class="meta">{meta}</p>'
        cards += (f'<a class="{cls}" href="{h}" data-cat="{c}" data-reveal style="--d:{i % 3}">{inner}</a>' if h else
                  f'<article class="{cls}" data-cat="{c}" data-reveal style="--d:{i % 3}">{inner}</article>')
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
      <button type="button" data-f="all" aria-pressed="true">Wszystkie<span>{len(posts)}</span></button>
      <button type="button" data-f="mp" aria-pressed="false">Marketing polityczny<span>{cnt["mp"]}</span></button>
      <button type="button" data-f="pb" aria-pressed="false">Personal branding<span>{cnt["pb"]}</span></button>
      <button type="button" data-f="kariera" aria-pressed="false">Kariera<span>{cnt["kariera"]}</span></button>
    </div>
    <div class="posts">{cards}</div>
  </div>
</section>
<section class="navy-block" data-theme="navy" aria-labelledby="nl-h">
  <div class="container">
    <div class="sec-intro" style="margin:0"><h2 class="sec-title" id="nl-h" data-reveal>Nowe teksty prosto na skrzynkę<span class="dot" aria-hidden="true"></span></h2><div data-reveal><p>Wybierz temat: marketing polityczny, personal branding albo kariera.</p><p style="margin-top:24px"><a class="btn btn--white mag" href="#newsletter">Zapisz się na newsletter</a></p></div></div>
  </div>
</section>'''
    page('/artykuly/', 'Artykuły: marketing polityczny, personal branding, kariera. dr Sergiusz Trzeciak',
         'Poradniki dr. Sergiusza Trzeciaka o kampaniach wyborczych, marce osobistej i karierze.', body)

    # ================= ARTYKUŁ =================
    toc = [('cele', 'Jakie mogą być cele?'), ('ambitne', 'Czy warto stawiać ambitne cele?'), ('porazka', 'Lęk przed porażką'), ('sukces', 'Sukces a szczęście'), ('smart', 'Metoda SMART')]
    tocl = ''.join(f'<a href="#{a}">{b}</a>' for a, b in toc)
    body = f'''<article>
<header class="ph" style="padding-bottom:0">
  <div class="container">
    {crumbs(('Artykuły', '/artykuly/'), ('Metoda SMART', None))}
    <div class="art-head" data-reveal>
      <h1>Jak wyznaczyć cele? Metoda SMART<span class="dot" aria-hidden="true"></span></h1>
      <p class="art-meta"><span>dr Sergiusz Trzeciak</span><time datetime="2023-10-16">16 października 2023</time><span>3 min czytania</span></p>
    </div>
    <figure class="art-cover" data-reveal style="--d:1"><img src="/img/ev_slp.webp" alt="Sergiusz Trzeciak prowadzi szkolenie w sali pełnej uczestników" fetchpriority="high"></figure>
  </div>
</header>
<div class="container">
  <div class="art-grid">
    <nav class="toc" aria-label="Spis treści"><b>W tym tekście</b>{tocl}</nav>
    <div class="prose">
      <p class="lead">Zanim zaczniesz realizować cele, wyznacz je dobrze. Powinny być jasne, ambitne i realne, a przede wszystkim zapisane.</p>
      <p class="note">Wersja pokazowa: streszczenie artykułu ze starej strony (fragment książki „PR w NGO”). Pełny tekst przeniesiemy przy migracji treści.</p>
      <p>Plan zaczyna się od celu: zawodowego i życiowego. Dzielenie dużego celu na małe zadania pomaga utrzymać motywację, bo każde zamknięte zadanie daje poczucie postępu.</p>
      <h2 id="cele">Jakie mogą być cele?</h2>
      <p>Cele są tak różne, jak ludzie. Muszą jednak zgadzać się z Twoimi wartościami i poglądami. Sam odmawiałem ofert pracy, które do nich nie pasowały.</p>
      <ul><li>według priorytetu: najważniejsze i poboczne,</li><li>według horyzontu czasu: krótkie, średnie i długie,</li><li>według tematu: rodzina, finanse, praca, rozwój osobisty.</li></ul>
      <h2 id="ambitne">Czy warto stawiać ambitne cele?</h2>
      <p>Tak. Duży cel, czyli myślenie w stylu „moonshot”, motywuje bardziej niż bezpieczny plan. Jeśli to za dużo, pomyśl, jak Twój cel zmieni otoczenie: miasto, firmę albo środowisko.</p>
      <blockquote>Cel, którego nie zapiszesz, zostaje tylko życzeniem.</blockquote>
      <h2 id="porazka">Lęk przed porażką</h2>
      <p>Porażka też ma wartość: uczy i pokazuje, co poprawić. Firmy, które stawiają ambitne cele, z góry zakładają, że części z nich nie osiągną, i traktują to jako normalny koszt rozwoju.</p>
      <h2 id="sukces">Sukces a szczęście</h2>
      <p>Szczęście często prowadzi do sukcesu, ale nie zawsze działa to w drugą stronę. Warto nie skupiać się wyłącznie na sobie i doceniać drobne przyjemności po drodze.</p>
      <h2 id="smart">Metoda SMART</h2>
      <p>Dobrze wyznaczony cel spełnia pięć warunków:</p>
      <div class="smart" aria-label="Pięć cech celu SMART">
        <div><b>S</b><span>Konkretny</span></div><div><b>M</b><span>Mierzalny</span></div><div><b>A</b><span>Osiągalny</span></div><div><b>R</b><span>Istotny</span></div><div><b>T</b><span>Określony w czasie</span></div>
      </div>
      <p>Do tego cel powinien być elastyczny i sformułowany pozytywnie. Sprawdzaj go regularnie: raz w roku, co miesiąc, co tydzień, a najlepiej codziennie.</p>
    </div>
  </div>
</div>
</article>
<div style="height:var(--section)"></div>
<section class="sec sec--tint" aria-labelledby="rel-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="rel-h">Czytaj dalej<span class="dot" aria-hidden="true"></span></h2><p><a class="link" href="/artykuly/">Wszystkie artykuły {ARROW}</a></p></div>
    <div class="feat"><article class="feat-card" style="grid-column:1/-1;background:#fff">
      <a href="/ksiazki/#pr-w-ngo" aria-label="PR w NGO">{book('cov_prngo', '', 'Okładka: PR w NGO')}</a>
      <div><h3>PR w NGO. Jak poprzez markę osobistą zbudować markę organizacji?</h3><p>Ten tekst pochodzi z książki, którą możesz pobrać za darmo.</p><a class="btn btn--navy mag" href="/ksiazki/#pr-w-ngo">Zobacz książkę</a></div>
    </article></div>
  </div>
</section>'''
    page('/artykuly/jak-wyznaczyc-cele-metoda-smart/', 'Jak wyznaczyć cele? Metoda SMART. dr Sergiusz Trzeciak',
         'Jak wyznaczać cele, które da się osiągnąć: rodzaje celów, ambitne plany, lęk przed porażką i metoda SMART.', body,
         ldjson({"@context": "https://schema.org", "@type": "Article", "headline": "Jak wyznaczyć cele? Metoda SMART", "datePublished": "2023-10-16", "author": {"@type": "Person", "name": "Sergiusz Trzeciak"}}))

    # ================= KONTAKT =================
    home = g['home']
    form = home[home.index('<form class="card-form form" id="contactForm"'):home.index('</form>', home.index('id="contactForm"')) + 7]
    body = f'''<section class="ph">
  <div class="container">
    {crumbs(('Kontakt', None))}
    <div data-reveal>
      <h1>Porozmawiajmy<span class="dot" aria-hidden="true"></span></h1>
      <p class="ph-lead">Napisz, z czym przychodzisz. Zaczynamy od rozmowy, a formę współpracy ustalamy potem.</p>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-label="Dane kontaktowe">
  <div class="container">
    <div class="c-cards">
      <a class="c-card mcard" href="mailto:biuro@trzeciak.pl" data-reveal>{iclg('mail')}<small>E-mail</small><strong>biuro@trzeciak.pl</strong></a>
      <a class="c-card mcard" href="tel:+48222035965" data-reveal style="--d:1">{iclg('phone')}<small>Telefon</small><strong>+48 22 20 35 965</strong></a>
      <div class="c-card mcard" data-reveal style="--d:2">{iclg('pin')}<small>Biuro</small><strong>ul. Nowy Świat 61/1<br>00-042 Warszawa</strong></div>
    </div>
  </div>
</section>
<section class="sec" style="padding-top:0" aria-labelledby="form-h">
  <div class="container contact-wrap">
    <div data-reveal>
      <h2 class="sec-title" id="form-h">Napisz wiadomość<span class="dot" aria-hidden="true"></span></h2>
      <p class="ph-lead" style="font-size:19px">Odpowiadam na każdą wiadomość. Nie zawsze odbieram telefon, ale zawsze oddzwaniam.</p>
      <ul class="for" style="margin-top:28px;grid-template-columns:1fr">
        <li>{CHECK}<span>Doradztwo: marketing polityczny i personal branding</span></li>
        <li>{CHECK}<span>Szkolenia, warsztaty i wystąpienia</span></li>
        <li>{CHECK}<span>Komentarze i wywiady dla mediów</span></li>
      </ul>
      <div class="socials">
        <a href="https://www.facebook.com/SergiuszTrzeciakAutor" aria-label="Facebook"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg></a>
        <a href="https://www.linkedin.com/in/sergiusz-trzeciak-llm-phd-02038910" aria-label="LinkedIn"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-4 0v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg></a>
        <a href="https://www.youtube.com/@drsergiusztrzeciak" aria-label="YouTube"><svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 17a24 24 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.6 49.6 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24 24 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.6 49.6 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/></svg></a>
      </div>
    </div>
    <div class="beam" style="border-radius:var(--r-xl)" data-reveal>{form}</div>
  </div>
</section>'''
    page('/kontakt/', 'Kontakt: dr Sergiusz Trzeciak, biuro Warszawa', 'Kontakt z dr. Sergiuszem Trzeciakiem: biuro@trzeciak.pl, +48 22 20 35 965, ul. Nowy Świat 61/1, Warszawa.', body)

    from books import build_books
    build_books(g)

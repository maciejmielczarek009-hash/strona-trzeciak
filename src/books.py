# Podstrony dwóch wyróżnionych książek: opis, dla kogo, co w środku, e-book, gdzie kupić papier.
# Bez sklepu: e-book sprzedajemy po wyborze operatora płatności (na razie okno z informacją),
# papier tylko w zweryfikowanych księgarniach albo przez biuro.

def build_books(g):
    page, crumbs, cta, marquee, book, ic, iclg, e, ldjson = (g[k] for k in 'page crumbs cta marquee book ic iclg e ldjson'.split())
    ARROW, CHECK = g['ARROW'], g['CHECK']

    def gallery(items):
        # items: (plik, alt, klasa siatki)
        return '<div class="gal">' + ''.join(
            f'<figure class="gal-i {c}" data-reveal style="--d:{i % 3}"><img src="/img/{f}.webp" alt="{e(a)}" loading="lazy" decoding="async"></figure>'
            for i, (f, a, c) in enumerate(items)) + '</div>'

    def ebook_dialog(did, title, price):
        pr = f'<p class="dlg-price">{price}</p>' if price else ''
        return f'''<dialog class="dlg" id="{did}" aria-labelledby="{did}-h">
  <form method="dialog"><button class="dlg-x" aria-label="Zamknij"><svg class="icon" viewBox="0 0 24 24"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg></button></form>
  <h2 id="{did}-h">E-book: {title}</h2>{pr}
  <p>Płatność online podłączymy po wyborze operatora. Po zakupie plik PDF trafi od razu na Twój e-mail.</p>
  <p class="dlg-note">To wersja pokazowa strony: przycisk jeszcze niczego nie sprzedaje.</p>
  <a class="btn btn--navy" href="mailto:biuro@trzeciak.pl?subject={e(title).replace(' ', '%20')}%20-%20e-book">Napisz do biura</a>
</dialog>'''

    def buy(did, title, ebook_lines, price, paper_html):
        lis = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in ebook_lines)
        pr = f'<p class="buy-price">{price}</p>' if price else '<p class="buy-price buy-price--soon">Cena wkrótce</p>'
        return f'''<section class="sec" id="kup" aria-labelledby="kup-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="kup-h" data-reveal>Kup e-book albo wersję papierową<span class="dot" aria-hidden="true"></span></h2><p data-reveal>E-book sprzedaję sam, bez pośredników. Wersję papierową kupisz w księgarni albo zamówisz przez biuro.</p></div>
    <div class="buy">
      <article class="buy-card buy-card--main beam" data-reveal>
        {iclg('book')}<h3>E-book (PDF)</h3>{pr}
        <ul class="buy-list">{lis}</ul>
        <button class="btn btn--red mag" type="button" data-dialog="{did}">Kup e-book</button>
      </article>
      <article class="buy-card" data-reveal style="--d:1">
        {iclg('pin')}<h3>Wersja papierowa</h3>
        {paper_html}
      </article>
    </div>
  </div>
</section>'''

    def author(text):
        return f'''<section class="sec" aria-labelledby="aut-h">
  <div class="container">
    <div class="aut" data-reveal>
      <img src="/img/portrait.webp" alt="dr Sergiusz Trzeciak" loading="lazy" decoding="async">
      <div><h2 class="sec-title" id="aut-h">O autorze<span class="dot" aria-hidden="true"></span></h2>
      <p>{text}</p>
      <a class="link" href="/o-mnie/">Więcej o mnie {ARROW}</a></div>
    </div>
  </div>
</section>'''

    # ================= MAPA KARIERY =================
    topics = ['Moja droga kariery', 'Znasz siebie czy dopiero się poznajesz?', 'Zaplanuj własną drogę', 'Mapa kontaktów, czyli buduj i utrzymuj relacje',
              'Komunikuj się i buduj swój przekaz', 'Narzędzia, które pomogą ci w drodze do kariery', 'Zdrowe życie, zdrowa kariera', 'Uniwersytet osobisty: metoda wielkiego skoku']
    tops = ''.join(f'<li data-reveal style="--d:{i % 4}"><span class="tp-n">0{i+1}</span><span>{t}</span></li>' for i, t in enumerate(topics))
    who = ['Zaczynasz karierę i chcesz od początku iść w dobrą stronę.', 'Od lat pracujesz w jednej firmie i szukasz kolejnego kroku.',
           'Myślisz o zmianie branży albo roli i chcesz to dobrze zaplanować.', 'Masz za sobą długą drogę zawodową i szukasz nowej energii.']
    whol = ''.join(f'<li data-reveal style="--d:{i}">{CHECK}<span>{w}</span></li>' for i, w in enumerate(who))
    paper = '''<p>Zestaw: podręcznik, Planer Kariery i składana mapa.</p>
        <ul class="shops">
          <li><a href="https://www.taniaksiazka.pl/mapa-kariery-wystartuj-przyspiesz-zmien-sergiusz-trzeciak-p-2028215.html" rel="noopener" target="_blank">TaniaKsiazka.pl<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg></a></li>
          <li><a href="mailto:biuro@trzeciak.pl?subject=Mapa%20kariery%20-%20zam%C3%B3wienie">Zamów przez biuro (także hurtowo, z dedykacją)<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg></a></li>
        </ul>'''
    body = f'''<section class="ph bp">
  <div class="container">
    {crumbs(('Książki', '/ksiazki/'), ('Mapa kariery', None))}
    <div class="ph-grid">
      <div data-reveal>
        <h1>Mapa kariery<span class="dot" aria-hidden="true"></span></h1>
        <p class="ph-lead">Wystartuj, przyspiesz, zmień. Podręcznik, planer i mapa, dzięki którym zaplanujesz swoją drogę zawodową krok po kroku, zamiast zdawać się na przypadek.</p>
        <div class="ph-actions"><a class="btn btn--red mag" href="#kup">Kup e-book</a><a class="btn btn--white" href="#w-srodku">Co jest w środku</a></div>
      </div>
      <div class="bp-book" data-reveal style="--d:2">{book('mapa', '', 'Okładka: Mapa kariery. Wystartuj, przyspiesz, zmień')}</div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-label="Zestaw w liczbach">
  <div class="container">
    <div class="tickers">
      <div class="tick" data-reveal><b data-count="3">3</b><span>części zestawu: podręcznik, planer i mapa</span></div>
      <div class="tick" data-reveal style="--d:1"><b data-count="536" data-suffix="+">536+</b><span>stron podręcznika</span></div>
      <div class="tick" data-reveal style="--d:2"><b data-count="50" data-suffix="+">50+</b><span>ćwiczeń do zrobienia od razu</span></div>
      <div class="tick" data-reveal style="--d:3"><b data-count="8">8</b><span>tematów, od samopoznania po relacje</span></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="dla-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="dla-h" data-reveal>Dla kogo<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Kariera to nie jeden wybór, tylko seria decyzji. Mapa pomaga podjąć je świadomie na każdym etapie.</p></div>
    <ul class="for">{whol}</ul>
  </div>
</section>

<section class="sec" id="w-srodku" aria-labelledby="sr-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="sr-h" data-reveal>Trzy części, jeden plan<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Teoria i praktyka w jednym: czytasz, robisz ćwiczenia, zapisujesz decyzje i widzisz całą drogę na jednej mapie.</p></div>
    <div class="bento">
      <article class="mcard mcard--img b-wide" data-reveal><img src="/img/mapa_ksiazka.webp" alt="Podręcznik Mapa kariery z niebieską okładką i zakładką" loading="lazy"><div class="mc-cap"><h3>Podręcznik</h3><p>Ponad 500 stron wiedzy i ćwiczeń: od poznania siebie po budowę strategii kariery.</p></div></article>
      <article class="mcard mcard--img b-narrow" data-reveal style="--d:1"><img src="/img/mapa_planer.webp" alt="Bordowy Planer Kariery w twardej oprawie" loading="lazy"><div class="mc-cap"><h3>Planer Kariery</h3><p>Codzienne przypomnienia i miejsce na cele.</p></div></article>
      <article class="mcard mcard--img b-full" data-reveal style="--d:2"><img src="/img/mapa_mapa.webp" alt="Rozłożona Mapa kariery z zaznaczoną trasą i etapami" loading="lazy"><div class="mc-cap"><h3>Mapa B2</h3><p>Składana do formatu B5. Rozkładasz ją na biurku i rysujesz własną trasę.</p></div></article>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="tp-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="tp-h" data-reveal>Osiem tematów<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Każdy rozdział kończy się ćwiczeniami, a wnioski przenosisz do planera i na mapę.</p></div>
    <ol class="topics">{tops}</ol>
  </div>
</section>

<section class="sec" aria-label="Zdjęcia zestawu">
  <div class="container">
    {gallery([('mapa_zestaw', 'Cały zestaw: mapa, podręcznik i planer', 'g-big'), ('mapa_cele', 'Rozkładówka planera z rozdziałem Moje cele', ''), ('mapa_cwiczenia', 'Strony z ćwiczeniami do uzupełnienia', '')])}
  </div>
</section>

{buy('dlg-mapa', 'Mapa kariery', ['Pełna treść podręcznika w PDF', 'Czytasz na komputerze, tablecie i czytniku', 'Plik od razu na Twój e-mail'], '39,97 zł', paper)}

<section class="sec" aria-labelledby="ab-h">
  <div class="container">
    <div class="ab" data-reveal>
      <img src="/img/mapa_audiobook.webp" alt="Audiobook Mapa kariery na ekranie telefonu" loading="lazy">
      <div><h2 class="sec-title" id="ab-h">Wolisz słuchać<span class="dot" aria-hidden="true"></span></h2><p>Mapa kariery jest też audiobookiem. Czyta Tomasz Kućma.</p></div>
    </div>
  </div>
</section>

{author('Politolog i prawnik, doktor London School of Economics. Od ponad 25 lat doradzam liderom polityki i biznesu, a szkolenia z marki osobistej i rozwoju kariery prowadzę dla menedżerów i studentów MBA. Mapa kariery zbiera to, czego uczę na tych zajęciach.')}

{ebook_dialog('dlg-mapa', 'Mapa kariery', '39,97 zł')}
{cta('Chcesz przejść tę drogę z przewodnikiem', 'Jeśli wolisz pracować nad karierą i marką osobistą indywidualnie, porozmawiajmy o konsultacjach.', 'doradztwo')}'''
    page('/ksiazki/mapa-kariery/', 'Mapa kariery. Wystartuj, przyspiesz, zmień: podręcznik, planer i mapa',
         'Mapa kariery dr. Sergiusza Trzeciaka: podręcznik, Planer Kariery i składana mapa. 50+ ćwiczeń, 8 tematów. E-book PDF i wersja papierowa.', body,
         ldjson({"@context": "https://schema.org", "@type": "Book", "name": "Mapa kariery. Wystartuj, przyspiesz, zmień", "author": {"@type": "Person", "name": "Sergiusz Trzeciak"},
                 "bookFormat": ["https://schema.org/Hardcover", "https://schema.org/EBook"], "inLanguage": "pl", "url": "https://trzeciak.pl/ksiazki/mapa-kariery/"}))

    # ================= DRZEWO KAMPANII 2.0 =================
    learn = [('vote', 'Strategia', 'Jak zbudować strategię kampanii, zanim wydasz pierwszą złotówkę.'),
             ('mic', 'Wystąpienia', 'Jak przemawiać, debatować i odpowiadać na trudne pytania.'),
             ('users', 'Kampania bezpośrednia', 'Spotkania z wyborcami, wolontariusze i praca w terenie.'),
             ('news', 'Media', 'Jak pracować z dziennikarzami i budować przekaz.'),
             ('board', 'Materiały wyborcze', 'Ulotki, plakaty i hasła, które ktoś zapamięta.'),
             ('compass', 'Internet', 'Rozszerzony moduł o mediach społecznościowych i kampanii w sieci.')]
    lrn = ''.join(f'<article class="mcard b-third{" mcard--navy" if i == 5 else ""}" data-reveal style="--d:{i % 3}">{iclg(a)}<h3>{b}</h3><p>{c}</p></article>' for i, (a, b, c) in enumerate(learn))
    who = ['Kandydujesz w wyborach samorządowych, parlamentarnych albo europejskich.', 'Pracujesz w sztabie albo nim kierujesz.',
           'Jesteś politykiem, radnym albo działaczem partii.', 'Zajmujesz się PR i komunikacją albo po prostu obserwujesz politykę.']
    whol = ''.join(f'<li data-reveal style="--d:{i}">{CHECK}<span>{w}</span></li>' for i, w in enumerate(who))
    paper = '''<p>Twarda oprawa, około 400 stron, wstążka.</p>
        <ul class="shops">
          <li><a href="mailto:biuro@trzeciak.pl?subject=Drzewo%20kampanii%20wyborczej%202.0%20-%20zam%C3%B3wienie">Zamów przez biuro (także dla całego sztabu)<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7"/><path d="M7 7h10v10"/></svg></a></li>
        </ul>'''
    body = f'''<section class="ph bp">
  <div class="container">
    {crumbs(('Książki', '/ksiazki/'), ('Drzewo kampanii wyborczej 2.0', None))}
    <div class="ph-grid">
      <div data-reveal>
        <h1>Drzewo kampanii wyborczej 2.0<span class="dot" aria-hidden="true"></span></h1>
        <p class="ph-lead">Czyli jak wygrać wybory. Nowe wydanie mojej koncepcji kampanii: od korzeni, czyli strategii, po owoce, czyli głosy w dniu wyborów.</p>
        <div class="ph-actions"><a class="btn btn--red mag" href="#kup">Kup e-book</a><a class="btn btn--white" href="https://drive.google.com/file/d/1N268X0z2CaOZnUSgmbYV7jXADaqqjCG2/view" rel="noopener" target="_blank">Przeczytaj fragment</a></div>
      </div>
      <div class="bp-book" data-reveal style="--d:2">{book('drzewo', '', 'Okładka: Drzewo kampanii wyborczej 2.0. Czyli jak wygrać wybory')}</div>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0" aria-label="Książka i autor w liczbach">
  <div class="container">
    <div class="tickers">
      <div class="tick" data-reveal><b data-count="400">400</b><span>stron w twardej oprawie</span></div>
      <div class="tick" data-reveal style="--d:1"><b data-count="6">6</b><span>obszarów kampanii w jednym modelu</span></div>
      <div class="tick" data-reveal style="--d:2"><b data-count="300" data-suffix="+">300+</b><span>przeszkolonych parlamentarzystów</span></div>
      <div class="tick" data-reveal style="--d:3"><b data-count="1000" data-suffix="+">1&nbsp;000+</b><span>przeszkolonych wójtów, burmistrzów i prezydentów</span></div>
    </div>
  </div>
</section>

<section class="sec" aria-labelledby="dla-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="dla-h" data-reveal>Dla kogo<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Dla każdego, kto chce prowadzić kampanię według planu, a nie od plakatu do plakatu.</p></div>
    <ul class="for">{whol}</ul>
  </div>
</section>

<section class="sec" aria-labelledby="lr-h">
  <div class="container">
    <div class="sec-intro"><h2 class="sec-title" id="lr-h" data-reveal>Czego się nauczysz<span class="dot" aria-hidden="true"></span></h2><p data-reveal>Sześć obszarów, które decydują o wyniku. Każdy z ćwiczeniami i przykładami z polskich i zagranicznych kampanii.</p></div>
    <div class="bento">{lrn}</div>
  </div>
</section>

<section class="sec" aria-labelledby="nw-h">
  <div class="container">
    <div class="split">
      <div data-reveal>
        <h2 class="sec-title" id="nw-h">Co nowego w wydaniu 2.0<span class="dot" aria-hidden="true"></span></h2>
        <p class="split-lead">Pierwsze Drzewo ukazało się w 2014 roku. Od tego czasu kampanie przeniosły się w dużej części do sieci, więc książkę przepisałem.</p>
        <ul class="ticks">
          <li>{CHECK}<span>Rozszerzony moduł o mediach społecznościowych</span></li>
          <li>{CHECK}<span>Schematy i diagramy wyborcze</span></li>
          <li>{CHECK}<span>Ćwiczenia do zrobienia ze sztabem</span></li>
          <li>{CHECK}<span>Kody QR z materiałami dodatkowymi</span></li>
          <li>{CHECK}<span>Trendy w Polsce i na świecie oraz lista lektur</span></li>
        </ul>
      </div>
      <figure class="split-img" data-reveal style="--d:2"><img src="/img/drzewo_drzewo.webp" alt="Rozkładówka książki z ilustracją drzewa kampanii" loading="lazy"></figure>
    </div>
  </div>
</section>

<section class="sec" aria-label="Zdjęcia książki">
  <div class="container">
    {gallery([('drzewo_ksiazka', 'Drzewo kampanii wyborczej 2.0 w twardej oprawie z zieloną wstążką', 'g-big'), ('drzewo_okladka', 'Okładka Drzewa kampanii wyborczej 2.0', ''), ('drzewo_tyl', 'Tylna okładka książki', '')])}
  </div>
</section>

{buy('dlg-drzewo', 'Drzewo kampanii wyborczej 2.0', ['Pełna treść książki w PDF', 'Czytasz na komputerze, tablecie i czytniku', 'Plik od razu na Twój e-mail'], '', paper)}

{author('Konsultant polityczny i prawnik, doktor London School of Economics. Od ponad 25 lat doradzam partiom, sztabom i kandydatom. Prowadziłem szkolenia dla ponad 300 parlamentarzystów i tysiąca wójtów, burmistrzów i prezydentów miast. Drzewo kampanii to metoda, którą stosuję w tej pracy.')}

{ebook_dialog('dlg-drzewo', 'Drzewo kampanii wyborczej 2.0', '')}
{cta('Wolisz, żebym przyjrzał się Twojej kampanii', 'Książka daje metodę. Jeśli chcesz ją zastosować w swojej kampanii z doradcą, porozmawiajmy.', 'doradztwo')}'''
    page('/ksiazki/drzewo-kampanii-wyborczej-2-0/', 'Drzewo kampanii wyborczej 2.0. Czyli jak wygrać wybory',
         'Drzewo kampanii wyborczej 2.0 dr. Sergiusza Trzeciaka: strategia, wystąpienia, kampania bezpośrednia, media i internet. Około 400 stron. E-book PDF i wersja papierowa.', body,
         ldjson({"@context": "https://schema.org", "@type": "Book", "name": "Drzewo kampanii wyborczej 2.0. Czyli jak wygrać wybory", "author": {"@type": "Person", "name": "Sergiusz Trzeciak"},
                 "bookFormat": ["https://schema.org/Hardcover", "https://schema.org/EBook"], "inLanguage": "pl", "url": "https://trzeciak.pl/ksiazki/drzewo-kampanii-wyborczej-2-0/"}))

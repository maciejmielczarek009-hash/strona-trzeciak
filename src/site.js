/* Podstrony trzeciak.pl: lekki skrypt bez bibliotek.
   Komponenty wzorowane na Magic UI (MIT): Blur Fade, Number Ticker, Marquee, Magic Card; oś czasu rysowana przewijaniem. */
(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!reduce) root.classList.add('fx');
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];

  /* Pasek: zmniejsza się po przewinięciu i ciemnieje nad granatowymi blokami */
  const top = $('#top'), bar = $('#bar');
  const dark = $$('[data-theme=navy]');
  const onScroll = () => {
    const y = scrollY;
    top.classList.toggle('is-scrolled', y > 40);
    const probe = 50;
    top.classList.toggle('is-dark', dark.some(el => { const r = el.getBoundingClientRect(); return r.top <= probe && r.bottom >= probe; }));
    const h = document.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.transform = `scaleX(${h > 0 ? y / h : 0})`;
    tlUpdate();
  };

  /* Menu na telefonie */
  const drawer = $('#drawer'), burger = $('#burger');
  const setMenu = open => { drawer.classList.toggle('is-open', open); burger.setAttribute('aria-expanded', open); document.body.style.overflow = open ? 'hidden' : ''; (open ? $('#drawerClose') : burger).focus(); };
  burger.addEventListener('click', () => setMenu(true));
  $('#drawerClose').addEventListener('click', () => setMenu(false));
  $$('a', drawer).forEach(a => a.addEventListener('click', () => setMenu(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && drawer.classList.contains('is-open')) setMenu(false); });

  /* Blur Fade: wejście treści */
  const rv = $$('[data-reveal]');
  if (reduce || !('IntersectionObserver' in window)) rv.forEach(el => el.classList.add('in'));
  else {
    const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { threshold: .12, rootMargin: '0px 0px -6% 0px' });
    rv.forEach(el => io.observe(el));
  }

  /* Number Ticker: w HTML stoi docelowa liczba; liczymy od zera dopiero, gdy element wjeżdża na ekran */
  const fmt = n => n.toLocaleString('pl-PL').replace(/ /g, ' ');
  if (!reduce && 'IntersectionObserver' in window) {
    const tio = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      const el = en.target; tio.unobserve(el);
      const end = +el.dataset.count, suf = el.dataset.suffix || '', t0 = performance.now(), D = 1600;
      const step = t => { const p = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - p, 4); el.textContent = fmt(Math.round(end * e)) + suf; if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }), { threshold: .6 });
    $$('[data-count]').forEach(el => tio.observe(el));
  }

  /* Marquee: kopia treści dla płynnej pętli + przycisk pauzy (WCAG 2.2.2) */
  $$('.marquee').forEach(m => {
    const tr = $('.marquee-track', m);
    [...tr.children].forEach(c => { const k = c.cloneNode(true); k.setAttribute('aria-hidden', 'true'); k.classList.add('mq-dup'); tr.appendChild(k); });
    const b = $('.mq-pause', m);
    if (b) b.addEventListener('click', () => { const p = m.classList.toggle('is-paused'); b.setAttribute('aria-pressed', p); b.setAttribute('aria-label', p ? 'Wznów przewijanie' : 'Zatrzymaj przewijanie'); });
  });

  /* Magic Card: światło idzie za kursorem */
  if (!reduce) $$('.mcard').forEach(c => c.addEventListener('pointermove', e => {
    const r = c.getBoundingClientRect();
    c.style.setProperty('--mx', `${e.clientX - r.left}px`); c.style.setProperty('--my', `${e.clientY - r.top}px`);
  }));

  /* Oś czasu: linia rośnie wraz z przewijaniem, kropki zapalają się po drodze */
  const tl = $('.tl'), fill = tl && $('.tl-fill', tl), tli = tl ? $$('li', tl) : [];
  function tlUpdate() {
    if (!tl || reduce) return;
    const r = tl.getBoundingClientRect(), mid = innerHeight * .6;
    const p = Math.min(1, Math.max(0, (mid - r.top) / r.height));
    fill.style.setProperty('--p', p.toFixed(3));
    tli.forEach(li => li.classList.toggle('on', li.getBoundingClientRect().top < mid));
  }
  if (tl && reduce) tli.forEach(li => li.classList.add('on'));

  /* Spis treści artykułu: podświetla bieżący rozdział */
  const toc = $$('.toc a');
  if (toc.length && 'IntersectionObserver' in window) {
    const map = new Map(toc.map(a => [a.getAttribute('href').slice(1), a]));
    const hio = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { toc.forEach(a => a.classList.remove('on')); map.get(en.target.id)?.classList.add('on'); } }), { rootMargin: '-20% 0px -70% 0px' });
    $$('.prose h2[id]').forEach(h => hio.observe(h));
  }

  /* Filtry artykułów */
  const fbtn = $$('.filters button');
  fbtn.forEach(b => b.addEventListener('click', () => {
    fbtn.forEach(x => x.setAttribute('aria-pressed', x === b));
    const f = b.dataset.f;
    $$('.post').forEach(p => p.classList.toggle('is-hidden', f !== 'all' && p.dataset.cat !== f));
  }));

  /* Formularze prototypu: sprawdzenie pól, bez wysyłki */
  const mail = v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
  const form = (id, msgId, check, ok) => {
    const f = $(id); if (!f) return;
    const msg = $(msgId);
    f.addEventListener('submit', e => {
      e.preventDefault();
      const err = check(f);
      msg.className = 'form-msg' + (err ? ' is-error' : '');
      msg.textContent = err || ok;
      if (!err) f.reset();
    });
  };
  form('#contactForm', '#contactMsg', f => {
    if (!f.nazwa.value.trim()) return 'Podaj imię i nazwisko.';
    if (!mail(f.email.value)) return 'Podaj poprawny adres e-mail.';
    if (!f.wiadomosc.value.trim()) return 'Napisz kilka słów wiadomości.';
    if (!f.zgoda.checked) return 'Zaznacz zgodę na przetwarzanie danych.';
  }, 'Dziękuję! To wersja pokazowa, więc wiadomość nie została jeszcze wysłana.');
  form('#newsForm', '#newsMsg', f => {
    if (!f.imie.value.trim()) return 'Podaj imię.';
    if (!mail(f.email.value)) return 'Podaj poprawny adres e-mail.';
    if (!$$('input[name=segment]:checked', f).length) return 'Zaznacz co najmniej jeden temat.';
    if (!f.zgoda.checked) return 'Zaznacz zgodę na newsletter.';
  }, 'Dziękuję! To wersja pokazowa, więc zapis jeszcze nie działa.');

  /* Kontakt: forma współpracy z adresu (?forma=doradztwo) */
  const q = new URLSearchParams(location.search).get('forma');
  if (q) { const r = $(`#contactForm input[name=forma][value="${CSS.escape(q)}"]`); if (r) r.checked = true; }

  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', onScroll);
  onScroll();
})();

/* E-book: okno z informacją (natywny <dialog>, Esc i focus obsługuje przeglądarka) */
document.querySelectorAll('[data-dialog]').forEach(b => b.addEventListener('click', () => {
  const d = document.getElementById(b.dataset.dialog); if (d && d.showModal) d.showModal();
}));
document.querySelectorAll('dialog.dlg').forEach(d => d.addEventListener('click', ev => { if (ev.target === d) d.close(); }));

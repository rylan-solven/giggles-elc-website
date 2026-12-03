(() => {
  const d = document, root = d.documentElement;
  root.classList.add('js');
  const io = (cb, opts) => ('IntersectionObserver' in window ? new IntersectionObserver(cb, opts) : null);

  // header shadow once the page moves
  const hdr = d.querySelector('.hdr'), top = d.getElementById('top-sentinel');
  const ho = io(([e]) => hdr && hdr.classList.toggle('scrolled', !e.isIntersecting));
  if (ho && top) ho.observe(top);

  // desktop dropdown
  d.querySelectorAll('.dd').forEach((dd) => {
    const b = dd.querySelector('button');
    const set = (v) => { dd.classList.toggle('open', v); b.setAttribute('aria-expanded', v); };
    b.addEventListener('click', () => set(!dd.classList.contains('open')));
    if (matchMedia('(hover:hover)').matches) {
      let t; dd.addEventListener('mouseenter', () => { clearTimeout(t); set(true); });
      dd.addEventListener('mouseleave', () => { t = setTimeout(() => set(false), 140); });
    }
    d.addEventListener('click', (e) => { if (!dd.contains(e.target)) set(false); });
    dd.addEventListener('keydown', (e) => { if (e.key === 'Escape') { set(false); b.focus(); } });
  });

  // mobile menu sheet
  const sheet = d.getElementById('menu'), openBtn = d.querySelector('.menu-btn');
  if (sheet && openBtn) {
    const closeBtn = sheet.querySelector('.menu-close');
    const open = (v) => {
      sheet.classList.toggle('open', v); d.body.classList.toggle('lock', v);
      openBtn.setAttribute('aria-expanded', v); sheet.inert = !v;
      (v ? closeBtn : openBtn).focus({ preventScroll: true });
    };
    sheet.inert = true;
    openBtn.addEventListener('click', () => open(true));
    closeBtn.addEventListener('click', () => open(false));
    sheet.addEventListener('keydown', (e) => { if (e.key === 'Escape') open(false); });
    sheet.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => open(false)));
  }

  // sticky mobile call/book bar appears once the hero has scrolled away
  const bar = d.querySelector('.mbar'), hero = d.querySelector('[data-hero]');
  if (bar) {
    if (!hero) bar.classList.add('show');
    else { const bo = io(([e]) => bar.classList.toggle('show', !e.isIntersecting && e.boundingClientRect.top < 0)); bo ? bo.observe(hero) : bar.classList.add('show'); }
  }

  // reveal on scroll
  const rv = d.querySelectorAll('.rv');
  const ro = io((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); ro.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  rv.forEach((el) => (ro ? ro.observe(el) : el.classList.add('in')));

  // booking calendar: load the GHL widget when it is close to view
  const cals = d.querySelectorAll('[data-cal]');
  let scriptAdded = false;
  const loadCal = (box) => {
    if (box.dataset.loaded) return; box.dataset.loaded = '1';
    const f = d.createElement('iframe');
    f.src = box.dataset.cal; f.id = box.dataset.calId; f.title = 'Book a free tour of Giggles';
    f.setAttribute('scrolling', 'no'); f.style.overflow = 'hidden';
    box.appendChild(f);
    if (!scriptAdded) { scriptAdded = true; const s = d.createElement('script'); s.src = 'https://link.msgsndr.com/js/form_embed.js'; s.async = true; d.body.appendChild(s); }
    f.addEventListener('load', () => box.classList.add('ready'));
  };
  const co = io((es) => es.forEach((e) => { if (e.isIntersecting) { loadCal(e.target); co.unobserve(e.target); } }), { rootMargin: '900px 0px' });
  cals.forEach((c) => (c.hasAttribute('data-eager') || !co ? loadCal(c) : co.observe(c)));

  // map: load when close to view
  const maps = d.querySelectorAll('iframe[data-src]');
  const mo = io((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.src = e.target.dataset.src; mo.unobserve(e.target); } }), { rootMargin: '600px 0px' });
  maps.forEach((m) => (mo ? mo.observe(m) : (m.src = m.dataset.src)));

  // gallery lightbox
  const lb = d.getElementById('lb');
  if (lb && lb.showModal) {
    const img = lb.querySelector('img'), cap = lb.querySelector('p');
    d.querySelectorAll('[data-full]').forEach((b) => b.addEventListener('click', () => {
      img.src = b.dataset.full; img.alt = b.querySelector('img').alt; cap.textContent = b.dataset.cap || ''; lb.showModal();
    }));
    lb.querySelector('button').addEventListener('click', () => lb.close());
    lb.addEventListener('click', (e) => { if (e.target === lb) lb.close(); });
  }

  // simple event hooks for ads/analytics (picked up by GTM or Meta pixel if added later)
  window.dataLayer = window.dataLayer || [];
  d.addEventListener('click', (e) => {
    const a = e.target.closest('a,button'); if (!a) return;
    const href = a.getAttribute('href') || '';
    if (href.startsWith('tel:')) window.dataLayer.push({ event: 'call_click', location: a.dataset.loc || '' });
    else if (href.includes('/book-a-tour/')) window.dataLayer.push({ event: 'book_tour_click', location: a.dataset.loc || '' });
  });
})();

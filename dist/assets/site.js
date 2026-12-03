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

  // ---------- tracking: dataLayer always, Meta Pixel when <html data-pixel> is set
  window.dataLayer = window.dataLayer || [];
  const uid = () => (crypto.randomUUID ? crypto.randomUUID() : Date.now().toString(36) + Math.random().toString(36).slice(2));
  const PIXEL = root.dataset.pixel;
  if (PIXEL) {
    /* Meta Pixel base code */
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,d,'script','https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', PIXEL); fbq('track', 'PageView');
  }
  const track = (name, params = {}, eventID, custom) => {
    window.dataLayer.push({ event: name, ...params });
    if (window.fbq) fbq(custom ? 'trackCustom' : 'track', name, params, eventID ? { eventID } : undefined);
  };

  // ---------- attribution: keep ad click ids and UTMs for the booking
  const qs = new URLSearchParams(location.search);
  const ATTR_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'fbclid', 'gclid'];
  try {
    const got = {}; ATTR_KEYS.forEach((k) => qs.get(k) && (got[k] = qs.get(k)));
    if (Object.keys(got).length) sessionStorage.setItem('gg_attr', JSON.stringify({ ...got, landing: location.pathname }));
  } catch {}
  const cookie = (k) => (d.cookie.match('(?:^|; )' + k + '=([^;]*)') || [])[1];
  if (qs.get('fbclid') && !cookie('_fbc')) d.cookie = `_fbc=fb.1.${Date.now()}.${qs.get('fbclid')}; path=/; max-age=7776000; SameSite=Lax`;

  // call and book clicks
  d.addEventListener('click', (e) => {
    const a = e.target.closest('a,button'); if (!a) return;
    const href = a.getAttribute('href') || '';
    if (href.startsWith('tel:')) track('Contact', { method: 'phone', location: a.dataset.loc || '' });
    else if (href.includes('/book-a-tour/')) window.dataLayer.push({ event: 'book_tour_click', location: a.dataset.loc || '' });
  });

  // ---------- GHL booking calendar: load when close to view
  const cals = d.querySelectorAll('[data-cal]');
  let scriptAdded = false, seen = false;
  const loadCal = (box) => {
    if (box.dataset.loaded) return; box.dataset.loaded = '1';
    const f = d.createElement('iframe');
    let src = box.dataset.cal;
    try { const a = JSON.parse(sessionStorage.getItem('gg_attr') || '{}'); const u = new URLSearchParams(Object.entries(a).filter(([k]) => k.startsWith('utm_'))); if ([...u].length) src += '?' + u; } catch {}
    f.src = src; f.id = box.dataset.calId; f.title = 'Book a free visit to Giggles';
    f.setAttribute('scrolling', 'no'); f.style.overflow = 'hidden';
    box.appendChild(f);
    if (!scriptAdded) { scriptAdded = true; const sc = d.createElement('script'); sc.src = 'https://link.msgsndr.com/js/form_embed.js'; sc.async = true; d.body.appendChild(sc); }
    f.addEventListener('load', () => box.classList.add('ready'));
  };
  const co = io((es) => es.forEach((e) => {
    if (e.isIntersecting) { loadCal(e.target); if (!seen) { seen = true; track('ViewContent', { content_name: 'Visit calendar' }); } }
  }), { rootMargin: '700px 0px 0px 0px' });
  cals.forEach((c) => (c.hasAttribute('data-eager') || !co ? loadCal(c) : null));
  cals.forEach((c) => co && co.observe(c));
  // hide the sticky bar while the calendar itself is on screen
  const vo = io((es) => es.forEach((e) => bar && bar.classList.toggle('away', e.isIntersecting)), { threshold: 0.25 });
  cals.forEach((c) => vo && vo.observe(c));

  // thank-you page (GHL calendar redirects here after a booking): count the conversion once per session
  if (d.querySelector('.ty-hero')) {
    try {
      if (!sessionStorage.getItem('gg_booked')) {
        sessionStorage.setItem('gg_booked', '1');
        const id = uid();
        track('Schedule', { content_name: 'Centre visit' }, id);
        track('Lead', { content_name: 'Centre visit' }, id + '-l');
      }
    } catch {}
  }
})();

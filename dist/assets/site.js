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

  // ---------- booker: our front end, GHL calendar behind it
  const TZ = 'Australia/Sydney';
  const fDay = new Intl.DateTimeFormat('en-AU', { timeZone: TZ, weekday: 'short' });
  const fNum = new Intl.DateTimeFormat('en-AU', { timeZone: TZ, day: 'numeric' });
  const fMon = new Intl.DateTimeFormat('en-AU', { timeZone: TZ, month: 'short' });
  const fTime = new Intl.DateTimeFormat('en-AU', { timeZone: TZ, hour: 'numeric', minute: '2-digit' });
  const fLong = new Intl.DateTimeFormat('en-AU', { timeZone: TZ, weekday: 'long', day: 'numeric', month: 'long' });
  const tm = (dt) => fTime.format(dt).replace(/\s/g, '').toLowerCase();
  const nice = (iso) => { const dt = new Date(iso); return `${fLong.format(dt)} at ${tm(dt)}`; };
  let slotsP = null;
  const getSlots = (calId) => slotsP || (slotsP = (async () => {
    const now = Date.now();
    const r = await fetch(`https://backend.leadconnectorhq.com/calendars/${calId}/free-slots?startDate=${now}&endDate=${now + 30 * 864e5}&timezone=${TZ}`);
    if (!r.ok) throw new Error('slots ' + r.status);
    const j = await r.json(); delete j.traceId;
    const days = Object.keys(j).filter((k) => j[k].slots && j[k].slots.length).sort().map((k) => ({ key: k, slots: j[k].slots }));
    if (!days.length) throw new Error('no slots');
    return days;
  })().catch((e) => { slotsP = null; throw e; }));

  const phoneOK = (v) => { const n = v.replace(/[^\d+]/g, '').replace(/^\+?61/, '0'); return /^0[2-478]\d{8}$/.test(n); };
  const emailOK = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim());

  const setupBooker = (bk) => {
    if (bk.dataset.ready) return; bk.dataset.ready = '1';
    const calId = bk.dataset.calId, loc = bk.dataset.loc;
    const daysEl = bk.querySelector('.bk-days'), timesEl = bk.querySelector('.bk-times');
    const s1 = bk.querySelector('[data-step="1"]'), form = bk.querySelector('[data-step="2"]'), oops = bk.querySelector('[data-step="err"]');
    const picked = bk.querySelector('.bk-picked b'), submit = form.querySelector('.bk-submit');
    const started = Date.now(); let slot = null, days = [];
    const show = (step) => { [s1, form, oops].forEach((el) => (el.hidden = el !== step)); };
    const fail = (h) => { if (h) oops.querySelector('.bk-oops-h').textContent = h; show(oops); };
    const renderTimes = (day) => {
      timesEl.innerHTML = day.slots.map((iso) => `<button type="button" class="bk-time" data-slot="${iso}">${tm(new Date(iso))}</button>`).join('');
    };
    const renderDays = () => {
      daysEl.innerHTML = days.map((dd, i) => {
        const dt = new Date(dd.slots[0]);
        return `<button type="button" class="bk-day" data-i="${i}" aria-pressed="${i === 0}"><small>${fDay.format(dt)}</small><b>${fNum.format(dt)}</b><small>${fMon.format(dt)}</small></button>`;
      }).join('');
      renderTimes(days[0]);
    };
    getSlots(calId).then((d0) => { days = d0; renderDays(); }).catch(() => fail());
    daysEl.addEventListener('click', (e) => {
      const b = e.target.closest('.bk-day'); if (!b) return;
      daysEl.querySelectorAll('.bk-day').forEach((x) => x.setAttribute('aria-pressed', x === b));
      renderTimes(days[+b.dataset.i]);
    });
    timesEl.addEventListener('click', (e) => {
      const b = e.target.closest('.bk-time'); if (!b) return;
      slot = b.dataset.slot; picked.textContent = nice(slot);
      track('TourTimeSelected', { location: loc }, null, true);
      show(form);
      if (!bk.closest('dialog') && (bk.getBoundingClientRect().top < 0 || innerWidth <= 900)) bk.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
      form.querySelector('[name=name]').focus({ preventScroll: true });
    });
    bk.querySelector('.bk-back').addEventListener('click', () => { show(s1); timesEl.querySelector(`[data-slot="${slot}"]`)?.focus(); });
    const err = (name, msg) => { const f = form.querySelector(`[name=${name}]`); f.closest('.bk-f').classList.toggle('bad', !!msg); f.setAttribute('aria-invalid', !!msg); f.nextElementSibling.textContent = msg || ''; return !msg; };
    form.addEventListener('input', (e) => { const f = e.target.closest('.bk-f.bad'); if (f) { f.classList.remove('bad'); f.querySelector('.bk-err').textContent = ''; } });
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const v = Object.fromEntries(new FormData(form));
      const ok = [err('name', v.name.trim().length < 2 ? 'Please add your name' : ''),
        err('phone', phoneOK(v.phone) ? '' : 'Please check your mobile number'),
        err('email', emailOK(v.email) ? '' : 'Please check your email address')];
      if (ok.includes(false)) { form.querySelector('.bad input')?.focus(); return; }
      if (v.company || Date.now() - started < 2500) return; // bots
      submit.disabled = true; submit.classList.add('loading'); submit.firstElementChild.textContent = 'Booking your visit';
      const ids = { schedule: uid(), lead: uid() };
      let attr = {}; try { attr = JSON.parse(sessionStorage.getItem('gg_attr') || '{}'); } catch {}
      try {
        const r = await fetch('/api/book', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({
          calendarId: calId, slot, name: v.name.trim(), phone: v.phone, email: v.email.trim(), age: v.age,
          page: location.href, attr, fbp: cookie('_fbp'), fbc: cookie('_fbc'), eventIds: ids }) });
        const j = await r.json().catch(() => ({}));
        if (r.status === 409) { slotsP = null; submit.disabled = false; submit.classList.remove('loading'); submit.firstElementChild.textContent = 'Book my free visit';
          show(s1); timesEl.innerHTML = '<p class="bk-note">Sorry, that time was just taken. Here are the latest times.</p>'; getSlots(calId).then((d0) => { days = d0; renderDays(); }).catch(() => fail()); return; }
        if (!r.ok || !j.ok) throw new Error(j.error || r.status);
        track('Schedule', { content_name: 'Centre visit', location: loc }, ids.schedule);
        track('Lead', { content_name: 'Centre visit', location: loc }, ids.lead);
        try { sessionStorage.setItem('gg_booked', '1'); } catch {}
        location.href = '/thank-you/?t=' + encodeURIComponent(slot);
      } catch (x) {
        submit.disabled = false; submit.classList.remove('loading'); submit.firstElementChild.textContent = 'Book my free visit';
        window.dataLayer.push({ event: 'booking_error', error: String(x) });
        fail("Sorry, we couldn't lock that time in online.");
      }
    });
  };
  const bks = d.querySelectorAll('.bk:not(.bk-modal .bk)');
  let seen = false;
  const bo2 = io((es) => es.forEach((e) => {
    if (e.isIntersecting) { setupBooker(e.target); if (!seen) { seen = true; track('ViewContent', { content_name: 'Tour calendar' }); } }
    if (bar) bar.classList.toggle('away', e.isIntersecting);
  }), { rootMargin: '600px 0px -10% 0px' });
  bks.forEach((b) => (b.hasAttribute('data-eager') || !bo2 ? setupBooker(b) : null));
  bks.forEach((b) => bo2 && bo2.observe(b));
  if (bks.length && !bo2) bks.forEach(setupBooker);


  // ---------- booking overlay: every "Book" link opens the booker in a pop-up (falls back to /book-a-tour/)
  const modal = d.getElementById('bk-modal');
  if (modal && modal.showModal) {
    const mbk = modal.querySelector('.bk');
    let lastFocus = null;
    const close = () => { modal.close(); };
    d.addEventListener('click', (e) => {
      const a = e.target.closest('a[href="/book-a-tour/"], a[href="/book-a-tour"]');
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey) return;
      e.preventDefault(); lastFocus = a;
      setupBooker(mbk);
      if (sheet && sheet.classList.contains('open')) sheet.querySelector('.menu-close')?.click();
      modal.showModal();
      track('ViewContent', { content_name: 'Booking overlay', location: a.dataset.loc || '' }, null, true);
    });
    modal.querySelector('.bk-x').addEventListener('click', close);
    modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
    modal.addEventListener('close', () => lastFocus && lastFocus.focus({ preventScroll: true }));
  }

  // thank-you page: show the booked time
  const tyt = d.querySelector('[data-ty-time]'), tq = qs.get('t');
  if (tyt && tq && !isNaN(Date.parse(tq))) { tyt.querySelector('b').textContent = nice(tq); tyt.hidden = false; }

  // thank-you page: count the conversion once per session (skipped when the booker already sent it)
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

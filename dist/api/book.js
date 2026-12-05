// POST /api/book : books a centre visit in the GHL calendar and reports it to Meta (Conversions API).
// Vercel Node function (also runs on Netlify with a small wrapper). Secrets live in the host's env vars:
//   GHL_TOKEN          GHL Private Integration token (scopes: contacts.write, calendars/events.write)
//   GHL_LOCATION_ID    GHL sub-account (location) ID
//   GHL_CALENDAR_ID    optional, defaults to the Giggles visit calendar
//   VISIT_MINUTES      optional, defaults to 30
//   META_PIXEL_ID      optional, Meta dataset/pixel ID (CAPI is skipped without it)
//   META_CAPI_TOKEN    optional, Conversions API access token
//   META_TEST_CODE     optional, test_event_code while checking in Events Manager
const crypto = require('crypto');

const GHL = 'https://services.leadconnectorhq.com';
const sha = (v) => crypto.createHash('sha256').update(String(v).trim().toLowerCase()).digest('hex');
const e164 = (p) => { let n = String(p).replace(/[^\d+]/g, ''); if (n.startsWith('+')) return n; if (n.startsWith('61')) return '+' + n; if (n.startsWith('0')) return '+61' + n.slice(1); return '+61' + n; };
const clean = (v, max = 120) => String(v || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, max);

async function ghl(path, body, version, method = 'POST') {
  const r = await fetch(GHL + path, {
    method, headers: { Authorization: `Bearer ${process.env.GHL_TOKEN}`, Version: version, 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify(body),
  });
  const j = await r.json().catch(() => ({}));
  return { ok: r.ok, status: r.status, j };
}

async function capi(evts, req, b, url) {
  const { META_PIXEL_ID: px, META_CAPI_TOKEN: tok, META_TEST_CODE: test } = process.env;
  if (!px || !tok) return 'skipped';
  const [fn, ...ln] = clean(b.name).split(/\s+/);
  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || req.socket?.remoteAddress;
  const user_data = {
    em: [sha(b.email)], ph: [sha(e164(b.phone).replace('+', ''))], fn: [sha(fn)], ...(ln.length ? { ln: [sha(ln.join(' '))] } : {}),
    country: [sha('au')], client_ip_address: ip, client_user_agent: req.headers['user-agent'],
    ...(b.fbp ? { fbp: b.fbp } : {}), ...(b.fbc ? { fbc: b.fbc } : {}),
  };
  const now = Math.floor(Date.now() / 1000);
  const data = evts.map(([event_name, event_id]) => ({ event_name, event_time: now, event_id, action_source: 'website', event_source_url: url, user_data, custom_data: { content_name: 'Centre visit' } }));
  const r = await fetch(`https://graph.facebook.com/v21.0/${px}/events?access_token=${encodeURIComponent(tok)}`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ data, ...(test ? { test_event_code: test } : {}) }),
  });
  return r.ok ? 'sent' : 'failed ' + r.status;
}

module.exports = async function handler(req, res) {
  const send = (code, obj) => { res.statusCode = code; res.setHeader('Content-Type', 'application/json'); res.setHeader('Cache-Control', 'no-store'); res.end(JSON.stringify(obj)); };
  if (req.method !== 'POST') return send(405, { ok: false, error: 'method' });
  const { GHL_TOKEN, GHL_LOCATION_ID } = process.env;
  const CAL = process.env.GHL_CALENDAR_ID || 'g5eWUE80S676K8Geshs0';
  if (!GHL_TOKEN || !GHL_LOCATION_ID) return send(503, { ok: false, error: 'not configured' });

  let b = req.body;
  if (!b || typeof b === 'string') { try { b = JSON.parse(b || (await new Promise((r) => { let s = ''; req.on('data', (c) => (s += c)); req.on('end', () => r(s)); }))); } catch { return send(400, { ok: false, error: 'json' }); } }

  const name = clean(b.name, 80), email = clean(b.email, 120), phone = clean(b.phone, 30), age = clean(b.age, 20);
  const start = new Date(b.slot);
  if (b.calendarId && b.calendarId !== CAL) return send(400, { ok: false, error: 'calendar' });
  if (name.length < 2 || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !/^\+61[2-478]\d{8}$/.test(e164(phone)) || isNaN(start) || start < Date.now())
    return send(400, { ok: false, error: 'invalid' });
  const end = new Date(+start + (Number(process.env.VISIT_MINUTES) || 30) * 60000);
  const attr = b.attr && typeof b.attr === 'object' ? b.attr : {};
  const [firstName, ...rest] = name.split(/\s+/);

  // 1. contact (create or update by email/phone)
  const tags = ['website booking', 'centre visit booked', attr.fbclid || /facebook|instagram|meta|fb|ig/i.test(attr.utm_source || '') ? 'source: meta ads' : null, attr.gclid ? 'source: google ads' : null].filter(Boolean);
  const c = await ghl('/contacts/upsert', {
    locationId: GHL_LOCATION_ID, firstName, lastName: rest.join(' ') || undefined, name, email, phone: e164(phone),
    source: clean(attr.utm_source ? `Website (${attr.utm_source}${attr.utm_campaign ? ' / ' + attr.utm_campaign : ''})` : 'Website booking', 100), tags,
  }, '2021-07-28');
  const contactId = c.j?.contact?.id;
  if (!c.ok || !contactId) { console.error('GHL contact failed', c.status, JSON.stringify(c.j).slice(0, 300)); return send(502, { ok: false, error: 'contact' }); }

  // 2. appointment (GHL rejects it if the slot is no longer free)
  const a = await ghl('/calendars/events/appointments', {
    calendarId: CAL, locationId: GHL_LOCATION_ID, contactId, startTime: start.toISOString(), endTime: end.toISOString(),
    title: `Centre visit: ${name}`, appointmentStatus: 'confirmed', toNotify: true,
  }, '2021-04-15');
  if (!a.ok) {
    const msg = JSON.stringify(a.j || {});
    console.error('GHL appointment failed', a.status, msg.slice(0, 300));
    return send(/slot|availab|booked|conflict/i.test(msg) ? 409 : 502, { ok: false, error: 'appointment' });
  }

  // 3. note with the extra details (never blocks the booking)
  const note = [age && `Child's age: ${age}`, `Booked on: ${clean(b.page, 200)}`, Object.keys(attr).length && `Attribution: ${Object.entries(attr).map(([k, v]) => `${k}=${clean(v, 80)}`).join(', ')}`].filter(Boolean).join('\n');
  ghl(`/contacts/${contactId}/notes`, { body: note }, '2021-07-28').catch(() => {});

  // 4. Meta Conversions API, same event IDs as the browser pixel so Meta de-duplicates
  const ids = b.eventIds || {};
  const meta = await capi([['Schedule', clean(ids.schedule, 64)], ['Lead', clean(ids.lead, 64)]], req, { ...b, name, email, phone }, clean(b.page, 300)).catch(() => 'failed');
  return send(200, { ok: true, start: start.toISOString(), meta });
};

# Giggles website (build files)

Static 20-page site. No framework. Look: the approved v8 "Garden Party" mock (beige, green, coral CTA, Grandstander + Nunito), applied to every page 3 Dec 2026. Upload the `dist/` folder to any static host (Vercel, Netlify, Cloudflare Pages).

- Words: `src/pages.py` (all copy, one place)
- Styles: `src/site.css`, behaviour: `src/site.js`
- Build: `python3 build.py` (writes `dist/`)
- Photos: originals in `../../Photos/Originals (WhatsApp 3 Dec)/`. Re-grade with `python3 src/assets.py <logo-render.png>`
- Preview: `cd dist && python3 -m http.server 8765` then open http://127.0.0.1:8765

Booking: our own booker (home, /book-a-tour/, /contact/) in the site's style, with GHL as the backend.
- Times load live from GHL calendar g5eWUE80S676K8Geshs0 (public free-slots feed).
- Bookings POST to /api/book (api/book.js, a Vercel function) which upserts the contact, creates the appointment in that GHL calendar (notifications on, so GHL workflows fire), adds a note (child's age, page, UTMs) and sends Meta CAPI events.
- Then the visitor lands on /thank-you/ showing their time. If anything fails they get call + backup GHL calendar.
- Host env vars needed: GHL_TOKEN (Private Integration, contacts + calendar events write), GHL_LOCATION_ID. For Meta: META_PIXEL_ID, META_CAPI_TOKEN (optional META_TEST_CODE). Also set BIZ["meta_pixel"] in src/pages.py to load the browser pixel.
- Meta events: PageView, ViewContent (booker seen), TourTimeSelected (custom), Schedule + Lead on booking (browser + server, same event IDs so Meta de-duplicates), Contact on call taps.
- Test the function without touching GHL: node with a mocked fetch (see git history); never test against the live calendar without telling the centre.

Before launch:
- Point giggleselc.com (currently Squarespace "Coming soon") at the host
- Submit sitemap.xml in Google Search Console
- Add Meta pixel / GA4 if ads run (CTA clicks already push `book_tour_click` and `call_click` to dataLayer)
- Centre to confirm: ages taken, which schools for before/after school care, acknowledgement of Country wording

Local SEO in place: ChildCare + LocalBusiness JSON-LD with geo coordinates (Karlowan Place, from OpenStreetMap), service area (Forster, Tuncurry, Green Point, Hallidays Point, Great Lakes), opening hours, ACECQA ID, geo meta tags, breadcrumbs, FAQPage, sitemap.xml, robots.txt, llms.txt, Forster and Tuncurry location pages.
Biggest remaining local lever is off-site: claim/verify the Google Business Profile, match its pin to GEO in build.py, add its URL to sameAs, and ask families for Google reviews.

# Giggles website (build files)

Static 20-page site. No framework. Look: the approved v8 "Garden Party" mock (beige, green, coral CTA, Grandstander + Nunito), applied to every page 3 Dec 2026. Upload the `dist/` folder to any static host (Vercel, Netlify, Cloudflare Pages).

- Words: `src/pages.py` (all copy, one place)
- Styles: `src/site.css`, behaviour: `src/site.js`
- Build: `python3 build.py` (writes `dist/`)
- Photos: originals in `../../Photos/Originals (WhatsApp 3 Dec)/`. Re-grade with `python3 src/assets.py <logo-render.png>`
- Preview: `cd dist && python3 -m http.server 8765` then open http://127.0.0.1:8765

Booking calendar: GHL widget g5eWUE80S676K8Geshs0 (embedded on home, /book-a-tour/, /contact/).
Set the calendar's redirect after booking to https://giggleselc.com/thank-you/ in GHL.

Before launch:
- Point giggleselc.com (currently Squarespace "Coming soon") at the host
- Submit sitemap.xml in Google Search Console
- Add Meta pixel / GA4 if ads run (CTA clicks already push `book_tour_click` and `call_click` to dataLayer)
- Centre to confirm: ages taken, which schools for before/after school care, acknowledgement of Country wording

Local SEO in place: ChildCare + LocalBusiness JSON-LD with geo coordinates (Karlowan Place, from OpenStreetMap), service area (Forster, Tuncurry, Green Point, Hallidays Point, Great Lakes), opening hours, ACECQA ID, geo meta tags, breadcrumbs, FAQPage, sitemap.xml, robots.txt, llms.txt, Forster and Tuncurry location pages.
Biggest remaining local lever is off-site: claim/verify the Google Business Profile, match its pin to GEO in build.py, add its URL to sameAs, and ask families for Google reviews.

# Giggles website (build files)

Static 20-page site. No framework. Look: the approved v8 "Garden Party" mock (beige, green, coral CTA, Grandstander + Nunito), applied to every page 3 Dec 2026. Upload the `dist/` folder to any static host (Vercel, Netlify, Cloudflare Pages).

- Words: `src/pages.py` (all copy, one place)
- Styles: `src/site.css`, behaviour: `src/site.js`
- Build: `python3 build.py` (writes `dist/`)
- Photos: originals in `../../Photos/Originals (WhatsApp 3 Dec)/`. Re-grade with `python3 src/assets.py <logo-render.png>`
- Preview: `cd dist && python3 -m http.server 8765` then open http://127.0.0.1:8765

Booking: the real GHL calendar widget g5eWUE80S676K8Geshs0, unchanged, inside a styled card (home, /book-a-tour/, /contact/).
- In GHL set the calendar's redirect after booking to https://giggleselc.com/thank-you/ (the thank-you page fires Meta Schedule + Lead once per session).
- In GHL calendar customisation, set the primary colour to #1b7149 so the widget matches the site.
- For server-side Meta events, use GHL's own Facebook Conversions API workflow action on "appointment booked".
- Set BIZ["meta_pixel"] in src/pages.py to load the Meta Pixel (PageView, ViewContent, Contact on call taps, Schedule + Lead on thank-you).

Before launch:
- Point giggleselc.com (currently Squarespace "Coming soon") at the host
- Submit sitemap.xml in Google Search Console
- Add Meta pixel / GA4 if ads run (CTA clicks already push `book_tour_click` and `call_click` to dataLayer)
- Centre to confirm: ages taken, which schools for before/after school care, acknowledgement of Country wording

Local SEO in place: ChildCare + LocalBusiness JSON-LD with geo coordinates (Karlowan Place, from OpenStreetMap), service area (Forster, Tuncurry, Green Point, Hallidays Point, Great Lakes), opening hours, ACECQA ID, geo meta tags, breadcrumbs, FAQPage, sitemap.xml, robots.txt, llms.txt, Forster and Tuncurry location pages.
Biggest remaining local lever is off-site: claim/verify the Google Business Profile, match its pin to GEO in build.py, add its URL to sameAs, and ask families for Google reviews.

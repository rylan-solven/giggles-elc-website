# Giggles website: handoff (3 Dec 2026)

## Goal
Restyle the real 20-page Giggles site so it looks exactly like the approved v8 mock (the user hated the first purple design). Keep all copy, pages and SEO. Photos are already regraded (punchier).

- v8 reference: `~/Solven Growth/04 Sales and Funnels/Prospect Mockups/Giggles ELC/giggles-v8.html` (source: `build.py`, `src/play.css` around lines 364 to 470 for the cinematic hero)
- This build: `python3 build.py` writes `dist/`. Copy is in `src/pages.py`, images in `src/assets.py`.

## Done
- `src/assets.py`: new strong grade applied, `assets/img` regenerated.
- `assets/fonts/grandstander.woff2` downloaded.
- `src/site.css`: FULLY REWRITTEN in the v8 style (beige sky `#e2d8c8`, ground `#f1ebe1`, ink `#17352a`, green `#1b7149`, coral CTA `#ff8a5c`, Grandstander + Nunito, yellow `mark`).

## Status 3 Dec 2026: ALL TO-DO ITEMS BELOW DONE (v8 look live in dist/, screenshots checked desktop 1440 + mobile 390, no console errors, calendar and map load, local SEO added). Left: create GitHub repo RylanYoung/giggles-elc-website and push; deploy.

## To do (done)
1. `header()`: on the home page add class `over` to `.hdr` and `has-over` to `<body>`. Render both logos in `.brand`: `<img class="logo-col">` (colour) and `<img class="logo-dark">` (giggles-logo-on-dark). Keep `#top-sentinel`.
2. `home_body()` in this order, using the CSS classes now in site.css:
   - `.hero[data-hero]` with `.hero-bg` picture (desktop fort-slides, mobile fort-climb), `.hero-copy` (H1 "Childcare in Forster, full of <mark>giggles.</mark>", `.sub`, `.btns` with "Book your free visit" coral + "Call us" `.btn-light`, `.cta-note` "Free 30 minute visit. No obligation."), then `.rcard` (Stephanie K. review, rotated).
   - `.day` section: `ol.track` of 5 `.dcard.k1..k5` (`.ph` image, `.body` with `.ic`, `small` time, h3, p). Photos: reading-tent, home-corner, fort-slides, sensory-tub, sorting. No breakfast claim.
   - `.trust`: heading left "Peace of mind, before your first visit" + register link and SE-00007339, `ul.tgrid` 2x2 white cards with `.fi.c-*` icons.
   - `.split` "Small enough to know your child by name" with `.small-pic` (`.frame` img + `.sun` "<b>29</b><small>places</small>") and `.ticks`.
   - `.mosaic` "Take a look around": yard-wide `.big`, fort-climb, sandpit, yard-slide `.wide`, home-corner, nature-table, reading-tent, bubbles. Link to /gallery/.
   - `.pgrid` care cards: `.pcard.p1` long day care (sorting), `.p2` preschool (nature-table), `.p3` OSHC (fort-climb), `.p4` vacation care (yard-slide). Background pastels via `.k1..k4`.
   - `.green` band "Leave the snacks and nappies to us." with `ul` items (`.ck` icon, `b`, `span`) + `.blob`.
   - `.home-quote` `.qcard` (mobile only).
   - `.steps` (3 visit steps), `.faq-wrap` (sec-head left, `.faq` details right, `.pm` plus icon).
   - Calendar `.book` + `.cal[data-cal]` and `.visit` map (keep for CRO).
   - `.close` photo panel "Come and see the giggles for yourself." (`img.bg` + h2 + p + btns + cta-note).
3. `b_cta` becomes the `.close` panel, `b_quote` becomes `.qcard`, `b_faq` uses `.faq-wrap`, `b_features` uses `.fi.c-*`.
4. `footer()`: colour logo on beige (`.ftr`, `.ftr-grid`, `.ftr-brand`, `.ftr-low`).
5. Update `HOME` in `src/pages.py` to the v8 text above.
6. Run `python3 build.py`, screenshot desktop 1440 + mobile 390 (CDP scripts in the old session scratchpad may be gone: rewrite a small Node CDP or Playwright script; serve `dist/` on 127.0.0.1:8765 if it is still running, else use file:// URLs). Compare against v8, fix in one batch.
7. Recheck: no em or en dashes anywhere, no broken internal links, one H1 per page, JSON-LD parses, no console errors, calendar loads.
8. Update `README.md` and memory (`giggles-client.md`) to say the site now uses the v8 look.

## Rules
- No fees, no NQS rating, no invented claims, no staff names. No em dashes.
- Pages are forced light (user's Mac is in dark mode).
- Never delete user files: archive to `~/_To Review (safe to delete?)/`.
- Do not start background servers with nohup (it was denied last time).
- Still open: not deployed (giggleselc.com on Squarespace, no host picked), GHL redirect to /thank-you/ not set, centre to confirm ages, OSHC schools and the Worimi acknowledgement.

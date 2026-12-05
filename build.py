"""Giggles Early Learning Centre website. Static, no framework.

Edit content in src/pages.py, styles in src/site.css, behaviour in src/site.js.
Run:   python3 build.py        -> writes dist/ (upload dist/ to any static host)
Photos: python3 src/assets.py <rendered-logo.png>  (only when photos/logo change)
"""
import os, re, json, shutil, html, datetime, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))
from pages import BIZ, PAGES, PHOTOS, HOME, NAV_CARE  # noqa: E402

DIST = os.path.join(ROOT, "dist")
SITE = BIZ["url"]
TODAY = datetime.date.today().isoformat()
CAL = "https://api.leadconnectorhq.com/widget/booking/g5eWUE80S676K8Geshs0"
CAL_ID = "g5eWUE80S676K8Geshs0"
BOOK = "/book-a-tour/"

# ---------------------------------------------------------------- helpers
_icons = {}
def icon(name, cls=""):
    if name not in _icons:
        svg = open(os.path.join(ROOT, "assets", "icons", f"{name}.svg")).read()
        inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
        inner = re.sub(r'<rect width="256" height="256" fill="none"\s*/>', "", inner)
        _icons[name] = inner
    return f'<svg class="i i-{name} {cls}" viewBox="0 0 256 256" aria-hidden="true" focusable="false">{_icons[name]}</svg>'

def widths(key):
    w = PHOTOS[key]["w"]
    return [t for t in (640, 1200, 1920) if t == 640 or t <= w]

def src(key, w=1200):
    ws = widths(key)
    best = max([x for x in ws if x <= w] or [640])
    return f"/assets/img/{key}-{best}.webp"

def pic(key, sizes="100vw", cls="", eager=False, pos=None, alt=None):
    p = PHOTOS[key]
    ws = widths(key)
    srcset = ", ".join(f"/assets/img/{key}-{t}.webp {min(t, p['w'])}w" for t in ws)
    h = round(p["h"] * 1200 / p["w"])
    style = f' style="object-position:{pos}"' if pos else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    a = html.escape(alt if alt is not None else p["alt"], quote=True)
    return (f'<img class="{cls}" src="{src(key)}" srcset="{srcset}" sizes="{sizes}" width="1200" height="{h}" '
            f'alt="{a}" {load}{style}>')

def esc(s):
    return html.escape(s, quote=True)

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

STARS = '<div class="stars" role="img" aria-label="5 out of 5 stars">' + icon("star-fill") * 5 + "</div>"

def btn_book(loc, cls="", label="Book a free tour"):
    return f'<a class="btn {cls}" href="{BOOK}" data-loc="{loc}">{label} {icon("arrow-right")}</a>'

def btn_call(loc, cls="btn-ghost", label=None):
    return f'<a class="btn {cls}" href="tel:{BIZ["tel"]}" data-loc="{loc}">{icon("phone")} {label or BIZ["phone"]}</a>'

# ---------------------------------------------------------------- shared blocks
def review_card(cls="rcard"):
    r = BIZ["review"]
    return (f'<figure class="{cls}">{STARS}<blockquote><p>{r["short"]}</p></blockquote>'
            f'<figcaption><span class="g-badge">{icon("google-logo")}</span><span><strong>{r["name"]}</strong>'
            f'Giggles parent, Google review</span></figcaption></figure>')

def b_quote(b=None, cls=""):
    r = BIZ["review"]
    return f'''
<section class="sec-tight{cls}" aria-label="What parents say"><div class="wrap">
  <figure class="qcard rv">{STARS}
    <blockquote><p>&ldquo;{r["text"]}&rdquo;</p></blockquote>
    <cite>{r["name"]}<small>Giggles parent, Google review</small></cite>
  </figure>
</div></section>'''

def btn_visit(loc, label="Book your free visit"):
    return f'<a class="btn" href="{BOOK}" data-loc="{loc}">{label} {icon("arrow-right")}</a>'

def b_cta(b=None):
    b = b or {}
    h = b.get("h", "Come and see the <mark>giggles</mark> for yourself.")
    p = b.get("p", "Tours are free, relaxed and take about as long as a cuppa. Bring your little one along.")
    img = b.get("img", "yard-wide")
    return f'''
<section class="sec-tight"><div class="wrap">
  <div class="close rv">{pic(img, sizes="(max-width:1200px) 100vw, 1200px", cls="bg", alt="")}
    <h2>{h}</h2><p>{p}</p>
    <div class="btns">{btn_visit("close")}{btn_call("close", "btn-light", "Call us")}</div>
    <p class="cta-note">{HOME["cta_note"]}</p>
  </div>
</div></section>'''

AGES = ["Under 1", "1 year", "2 years", "3 years", "4 years", "5 years"]
def cal_box(loc, eager=False):
    """Our own booking front end. Times come live from the GHL calendar; bookings go to GHL via /api/book (token stays on the server)."""
    ages = "".join(f"<option>{a}</option>" for a in AGES)
    u = f"bk-{loc}"
    return f'''<div class="bk" data-booker data-cal-id="{CAL_ID}" data-loc="{loc}"{' data-eager' if eager else ''}>
  <aside class="bk-side">
    <p class="bk-org">Giggles Early Learning Centre</p>
    <p class="bk-title" id="{u}-h">Free centre visit</p>
    <ul class="bk-meta"><li>{icon("clock")}30 minutes</li><li>{icon("map-pin")}9 Karlowan Place, Forster</li><li>{icon("smiley")}Bring your little one</li></ul>
    <p class="bk-desc">Meet the educators, see the rooms and the yard, and ask about available days. No obligation.</p>
  </aside>
  <div class="bk-main">
    <div class="bk-step" data-step="1">
      <p class="bk-label" id="{u}-d">1. Pick a day</p>
      <div class="bk-days" role="group" aria-labelledby="{u}-d"><span class="bk-skel"></span><span class="bk-skel"></span><span class="bk-skel"></span><span class="bk-skel"></span><span class="bk-skel"></span></div>
      <p class="bk-label" id="{u}-t">2. Pick a time</p>
      <div class="bk-times" role="group" aria-labelledby="{u}-t" aria-live="polite"><span class="bk-skel"></span><span class="bk-skel"></span><span class="bk-skel"></span><span class="bk-skel"></span></div>
    </div>
    <form class="bk-step" data-step="2" hidden novalidate>
      <div class="bk-picked"><span class="bk-pick-ic">{icon("calendar-check")}</span><b></b><button type="button" class="bk-back">Change</button></div>
      <div class="bk-fields">
        <label class="bk-f"><span>Your name</span><input name="name" autocomplete="name" required enterkeyhint="next"><em class="bk-err"></em></label>
        <label class="bk-f"><span>Mobile</span><input name="phone" type="tel" inputmode="tel" autocomplete="tel" placeholder="0412 345 678" required enterkeyhint="next"><em class="bk-err"></em></label>
        <label class="bk-f"><span>Email</span><input name="email" type="email" inputmode="email" autocomplete="email" required enterkeyhint="next"><em class="bk-err"></em></label>
        <label class="bk-f"><span>Child's age <i>(optional)</i></span><select name="age"><option value="">Select</option>{ages}</select></label>
      </div>
      <input class="bk-hp" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn bk-submit" type="submit"><span>Book my free visit</span>{icon("arrow-right")}</button>
      <p class="bk-fine">No obligation. We only use your details to arrange your visit. <a href="/privacy-policy/">Privacy</a></p>
    </form>
    <div class="bk-step bk-oops" data-step="err" hidden role="alert">
      <p class="bk-oops-h">We couldn't load the booking times.</p>
      <p>Call us and we'll find a time together, or use our backup calendar.</p>
      <div class="btns">{btn_call("booker-fallback", "", "Call " + BIZ["phone"])}<a class="btn btn-ghost" href="{CAL}" target="_blank" rel="noopener" data-loc="booker-fallback">Backup calendar</a></div>
    </div>
  </div>
  <noscript><p class="bk-noscript">Booking needs JavaScript. <a href="{CAL}">Open our booking calendar</a> or call <a href="tel:{BIZ["tel"]}">{BIZ["phone"]}</a>.</p></noscript>
</div>'''

def bk_modal():
    """The same booker in a pop-up overlay. Every 'Book' button opens it; without JS the link still goes to /book-a-tour/."""
    return f'''<dialog class="bk-modal" id="bk-modal" aria-labelledby="bk-overlay-h">
  <div class="bk-modal-in"><button type="button" class="bk-x" aria-label="Close booking">{icon("x")}</button>{cal_box("overlay")}</div>
</dialog>'''

def b_book(b=None):
    b = b or {}
    h = b.get("h", "Pick a time to come and visit.")
    p = b.get("p", "Choose a day and time that suits you. We'll show you around, answer your questions and check which days are free for your child.")
    ticks = b.get("ticks", ["Free, with no obligation to enrol", "Bring your child along", "Check available days and your fee estimate"])
    li = "".join(f"<li>{icon('check-circle')}<span>{t}</span></li>" for t in ticks)
    top = b.get("h1")
    tag = "h1" if top else "h2"
    r = BIZ["review"]
    proof = (f'<div class="book-proof">{STARS}<p>&ldquo;{r["text"].split(". ")[0]}.&rdquo; <span>{r["name"]}, Google review</span></p></div>')
    return f'''
<section class="sec{" book-top" if top else ""}" id="book"><div class="wrap">
  <div class="book-head"><{tag}>{h}</{tag}><p class="lede">{p}</p>{proof}</div>
  <div class="book-cal">{cal_box("page" if top else "sec", b.get("eager", False))}</div>
  <div class="book-more"><ul class="ticks">{li}</ul>
    <div class="book-call"><span class="fi c-purple">{icon("phone")}</span><div><small>Rather talk to someone?</small><a href="tel:{BIZ["tel"]}" data-loc="book-section">{BIZ["phone"]}</a></div></div>
  </div>
</div></section>'''

MAP_Q = "9+Karlowan+Place,+Forster+NSW+2428"
GEO = (-32.1910, 152.5176)  # Karlowan Place, Forster (OpenStreetMap). Match to the Google Business Profile pin.
def b_visit(b=None):
    a = BIZ["address"]
    return f'''
<section class="sec-tight" id="visit"><div class="wrap">
  <div class="visit rv">
    <div class="visit-info"><h2>{(b or {}).get("h", "Find us in Forster")}</h2>
      <dl>
        <div><dt>Address</dt><dd>{a["street"]}<br>{a["locality"]} {a["region"]} {a["postcode"]}<br><a class="link-arrow" href="https://www.google.com/maps/dir/?api=1&amp;destination={MAP_Q}" target="_blank" rel="noopener">Get directions {icon("arrow-up-right")}</a></dd></div>
        <div><dt>Opening hours</dt><dd>Monday to Friday, 7am to 6pm</dd></div>
        <div><dt>Phone</dt><dd><a href="tel:{BIZ["tel"]}" data-loc="visit">{BIZ["phone"]}</a></dd></div>
        <div><dt>Email</dt><dd><a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a></dd></div>
      </dl>
    </div>
    <iframe title="Map showing Giggles Early Learning Centre, 9 Karlowan Place, Forster" data-src="https://www.google.com/maps/embed?origin=mfe&amp;pb=!1m3!2m1!1s{MAP_Q}!6i15" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
  </div>
</div></section>'''

def areas_strip(p):
    a = BIZ["areas"]
    names = ", ".join(a[:-1]) + " and " + a[-1]
    return (f'<section class="sec-tight areas"><div class="wrap"><div class="areas-in rv"><span class="fi c-lime">{icon("map-pin")}</span>'
            f'<p><b>{p["service"]} for families across the Great Lakes.</b> Giggles is at 9 Karlowan Place, Forster, and welcomes families from {names}. '
            f'<a href="/childcare-forster/">Childcare in Forster</a> &middot; <a href="/childcare-tuncurry/">Childcare near Tuncurry</a></p></div></div></section>')

def b_answer(b):
    return f'<section class="sec-tight" style="padding-bottom:0"><div class="wrap"><div class="answer rv"><p>{b["text"]}</p></div></div></section>'

def b_prose(b):
    cls = "sec band" if b.get("band") else "sec"
    return f'<section class="{cls}"><div class="wrap"><div class="prose rv"><h2>{b["h"]}</h2>{b["html"]}</div></div></section>'

def b_split(b):
    rev = " rev" if b.get("rev") else ""
    cls = "sec band" if b.get("band") else "sec"
    wide = " wide" if PHOTOS[b["img"]]["w"] > PHOTOS[b["img"]]["h"] else ""
    return f'''<section class="{cls}"><div class="wrap split{rev}">
  <div class="split-img{wide} rv">{pic(b["img"], sizes="(max-width:860px) 100vw, 50vw")}</div>
  <div class="prose rv" style="--d:1"><h2>{b["h"]}</h2>{b["html"]}</div>
</div></section>'''

def b_features(b):
    cls = "sec band" if b.get("band") else "sec"
    items = "".join(
        f'<li class="rv" style="--d:{i % 2}"><span class="fi c-{c}">{icon(ic)}</span><div><h3>{t}</h3><p>{p}</p></div></li>'
        for i, (ic, c, t, p) in enumerate(b["items"]))
    intro = f'<p>{b["intro"]}</p>' if b.get("intro") else ""
    return f'<section class="{cls}"><div class="wrap"><div class="sec-head rv"><h2>{b["h"]}</h2>{intro}</div><ul class="features">{items}</ul></div></section>'

def b_steps(b):
    cls = "sec band" if b.get("band") else "sec"
    n = len(b["items"])
    items = "".join(f'<li class="rv" style="--d:{i}"><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(b["items"]))
    intro = f'<p>{b["intro"]}</p>' if b.get("intro") else ""
    extra = f'<div class="btns" style="margin-top:40px">{btn_book("steps")}</div>' if b.get("cta") else ""
    return f'<section class="{cls}"><div class="wrap"><div class="sec-head rv"><h2>{b["h"]}</h2>{intro}</div><ol class="steps{" four" if n == 4 else ""}">{items}</ol>{extra}</div></section>'

def b_timeline(b):
    items = "".join(
        f'<li class="rv"><span class="when">{w}</span><div><h3>{t}</h3><p>{p}</p></div></li>' for w, t, p in b["items"])
    return f'<section class="sec"><div class="wrap"><div class="sec-head rv"><h2>{b["h"]}</h2><p>{b.get("intro","")}</p></div><ol class="timeline">{items}</ol></div></section>'

def b_faq(b):
    cls = "sec band" if b.get("band") else "sec"
    qs = "".join(
        f'<details><summary>{q}<span class="pm">{icon("plus")}</span></summary><div><p>{a}</p></div></details>'
        for q, a in b["items"])
    intro = f'<p>{b["intro"]}</p>' if b.get("intro") else ""
    return (f'<section class="{cls}" id="faq"><div class="wrap faq-wrap"><div class="sec-head rv"><h2>{b.get("h", "Questions parents ask")}</h2>{intro}</div>'
            f'<div class="faq rv" style="--d:1">{qs}</div></div></section>')

def b_related(b):
    by = {p["slug"]: p for p in PAGES}
    cards = "".join(
        f'<a href="/{s}/"><b>{by[s]["nav"]}</b><span>{by[s]["blurb"]}</span><span class="go">Read more {icon("arrow-right")}</span></a>'
        for s in b["items"])
    return f'<section class="sec-tight"><div class="wrap"><div class="sec-head rv"><h2>{b.get("h", "Keep exploring")}</h2></div><div class="related rv">{cards}</div></div></section>'

def b_gallery(b):
    figs = []
    for key in b["items"]:
        p = PHOTOS[key]
        figs.append(f'<figure><button type="button" data-full="{src(key, 1920)}" data-cap="{esc(p["cap"])}" aria-label="View larger: {esc(p["cap"])}">'
                    f'{pic(key, sizes="(max-width:700px) 100vw, 33vw")}</button><figcaption>{p["cap"]}</figcaption></figure>')
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="gal">{"".join(figs)}</div></div></section>
<dialog class="lb" id="lb" aria-label="Photo viewer"><button type="button" aria-label="Close photo">{icon("x")}</button><img alt=""><p></p></dialog>'''

def dcard(key, k, ic, small, h, p, sizes="(max-width:1000px) 280px, 20vw"):
    sm = f"<small>{small}</small>" if small else ""
    return (f'<li class="dcard {k}"><div class="ph">{pic(key, sizes=sizes)}</div>'
            f'<div class="body"><span class="ic">{icon(ic)}</span>{sm}<h3>{h}</h3><p>{p}</p></div></li>')

STRIP_ICONS = ["tree", "sparkle", "cookie", "leaf", "drop", "book-open", "sun", "paint-brush"]
def b_strip(b=None):
    b = b or {}
    cards = "".join(dcard(key, f"k{i % 5 + 1}", STRIP_ICONS[i % len(STRIP_ICONS)], "", t, s_)
                    for i, (key, t, s_) in enumerate(HOME["strip"]))
    return f'''<section class="sec" id="day"><div class="wrap">
  <div class="sec-head rv"><h2>{b.get("h", "A day at Giggles")}</h2><p>{b.get("p", "")}</p></div>
  <ol class="track scroll" tabindex="0" aria-label="Photos of play spaces at Giggles">{cards}</ol>
  <a class="link-arrow" style="margin-top:20px" href="/gallery/">See every photo in the gallery {icon("arrow-right")}</a>
</div></section>'''

def b_table(b):
    head = "".join(f"<th scope='col'>{h}</th>" for h in b["head"])
    rows = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in b["rows"])
    note = f'<p class="note" style="margin-top:12px">{b["note"]}</p>' if b.get("note") else ""
    return f'<section class="sec-tight"><div class="wrap"><div class="prose rv" style="max-width:none"><h2>{b["h"]}</h2>{b.get("intro","")}<div class="tbl-wrap"><table class="tbl"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>{note}</div></div></section>'

def b_html(b):
    return b["html"].replace("@@TICK@@", icon("check")).replace("@@CAL@@", icon("calendar-check")).replace("@@ARROW@@", icon("arrow-right"))

BLOCKS = dict(answer=b_answer, prose=b_prose, split=b_split, features=b_features, steps=b_steps, timeline=b_timeline,
              faq=b_faq, related=b_related, gallery=b_gallery, quote=b_quote, cta=b_cta, book=b_book, visit=b_visit,
              strip=b_strip, table=b_table, html=b_html)

# ---------------------------------------------------------------- home page body
def home_body():
    h = HOME
    day = "".join(dcard(*d) for d in h["day"])
    tcards = "".join(f'<li class="rv" style="--d:{i % 2}"><span class="fi c-{c}">{icon(ic)}</span><h3>{t}</h3><p>{p}</p></li>'
                     for i, (ic, c, t, p) in enumerate(h["trust_cards"]))
    ticks = "".join(f"<li>{icon('check-circle')}<span>{t}</span></li>" for t in h["small"]["ticks"])
    mos = "".join(f'<a class="{c}" href="/gallery/">{pic(k, sizes="(max-width:760px) 50vw, " + ("50vw" if c else "25vw"), alt=PHOTOS[k]["alt"])}</a>'
                  for k, c in h["look"])
    def pcard(i, c):
        slug, _, title, text, ic, _, img = c
        return (f'<a class="pcard p{i + 1} k{i + 1} rv" style="--d:{i % 3}" href="/{slug}/"><div class="ph">{pic(img, sizes="(max-width:600px) 100vw, (max-width:900px) 50vw, 40vw", pos="50% 45%")}</div>'
                f'<div class="body"><span class="ic">{icon(ic)}</span><h3>{title}</h3><p>{text}</p><span class="go">Find out more {icon("arrow-right")}</span></div></a>')
    cards = "".join(pcard(i, c) for i, c in enumerate(h["care"]))
    incl = "".join(f'<li><span class="ck">{icon("check")}</span><div><b>{t}</b><span>{p}</span></div></li>' for _, _, t, p in h["included"])
    cl = h["close"]
    return f'''
<section class="hero" data-hero aria-labelledby="h1">
  <div class="hero-bg"><picture>
    <source media="(max-width:860px)" srcset="/assets/img/fort-climb-640.webp 640w, /assets/img/fort-climb-1200.webp 1200w" sizes="100vw">
    {pic("fort-slides", sizes="100vw", eager=True)}
  </picture></div>
  <div class="wrap">
    <div class="hero-copy">
      <h1 id="h1">{h["h1"]}</h1>
      <p class="sub">{h["sub"]}</p>
      <div class="btns">{btn_visit("hero")}{btn_call("hero", "btn-light", "Call us")}</div>
      <p class="cta-note">{h["cta_note"]}</p>
    </div>
    {review_card()}
  </div>
</section>

<section class="day" id="day" aria-labelledby="h-day"><div class="wrap">
  <div class="sec-head center"><h2 id="h-day">{h["day_h"]}</h2><p>{h["day_p"]}</p></div>
  <ol class="track" tabindex="0" aria-label="A typical day at Giggles">{day}</ol>
</div></section>

<section class="sec" aria-labelledby="h-trust"><div class="wrap trust">
  <div class="rv"><h2 id="h-trust">{h["trust"]["h"]}</h2><p class="lede">{h["trust"]["p"]}</p>
    <a class="link-arrow" href="{BIZ["register"]}" target="_blank" rel="noopener">See our national register listing {icon("arrow-up-right")}</a>
    <p class="trust-id">Service approval {BIZ["approval"]}</p></div>
  <ul class="tgrid">{tcards}</ul>
</div></section>

<section class="sec" aria-labelledby="h-small"><div class="wrap split">
  <div class="small-pic rv"><div class="frame">{pic("sensory-tub", sizes="(max-width:860px) 100vw, 50vw")}</div>
    <div class="sun" aria-hidden="true"><b>29</b><small>places</small></div></div>
  <div class="rv" style="--d:1"><h2 id="h-small">{h["small"]["h"]}</h2>{h["small"]["html"]}<ul class="ticks">{ticks}</ul>{btn_visit("small")}</div>
</div></section>

<section class="sec" aria-labelledby="h-look" style="padding-top:0"><div class="wrap">
  <div class="gal-head rv"><h2 id="h-look">{h["look_h"]}</h2><p>{h["look_p"]}</p></div>
  <div class="mosaic rv">{mos}</div>
  <div class="btns center" style="margin-top:28px">{btn_visit("gallery")}<a class="link-arrow" href="/gallery/">See every photo {icon("arrow-right")}</a></div>
</div></section>

<section class="sec band" id="care" aria-labelledby="h-care"><div class="wrap">
  <div class="sec-head center rv"><h2 id="h-care">{h["care_h"]}</h2><p>{h["care_p"]}</p></div>
  <div class="pgrid">{cards}</div>
</div></section>

<section class="sec-tight" aria-labelledby="h-incl"><div class="wrap">
  <div class="green rv"><span class="blob" aria-hidden="true"></span>
    <h2 id="h-incl">{h["incl_band_h"]}</h2><p>{h["incl_p"]}</p>
    <ul>{incl}</ul>
  </div>
</div></section>

{b_quote(cls=" home-quote")}
{b_steps(dict(h="Starting at Giggles is easy", intro="Three simple steps from your first hello to your child's first day.", items=h["steps"], cta=True))}
{b_faq(dict(h="Questions Forster parents ask us.", intro="Anything else? Call us on <a href='tel:" + BIZ["tel"] + "'>" + BIZ["phone"] + "</a>.", items=h["faq"]))}
{b_book()}
{b_visit()}
{b_cta(cl)}
'''

# ---------------------------------------------------------------- chrome
def header(slug):
    care_links = "".join(
        f'<a href="/{s}/"{" aria-current=page" if s == slug else ""}><span class="dot-ic c-{c}">{icon(ic)}</span><span><b>{t}</b><small>{d}</small></span></a>'
        for s, t, d, ic, c in NAV_CARE)
    def a(s, label):
        cur = ' aria-current="page"' if s == slug else ""
        return f'<a href="/{s}/"{cur}>{label}</a>'
    sub = "".join(f'<a href="/{s}/">{t}</a>' for s, t, *_ in NAV_CARE)
    return f'''<a class="skip" href="#main">Skip to content</a>
<div id="top-sentinel" style="position:absolute;top:0;height:1px;width:1px"></div>
<header class="hdr{" over" if slug == "" else ""}"><div class="wrap">
  <a class="brand" href="/" aria-label="Giggles Early Learning Centre home"><img class="logo-col" src="/assets/logo/giggles-logo-360.webp" width="360" height="{BIZ["logo_h360"]}" alt="Giggles Early Learning Centre"><img class="logo-dark" src="/assets/logo/giggles-logo-on-dark-360.webp" width="360" height="{BIZ["logo_h360"]}" alt="" aria-hidden="true"></a>
  <nav class="nav" aria-label="Main">
    <div class="dd"><button type="button" aria-expanded="false" aria-haspopup="true">Our care {icon("caret-down")}</button><div class="dd-menu">{care_links}</div></div>
    {a("our-centre", "Our centre")}{a("fees-and-child-care-subsidy", "Fees &amp; CCS")}{a("enrolment", "Enrolment")}{a("about", "About")}{a("contact", "Contact")}
  </nav>
  <div class="hdr-cta">
    <a class="hdr-phone" href="tel:{BIZ["tel"]}" data-loc="header">{icon("phone")}<span>{BIZ["phone"]}</span></a>
    {btn_book("header", "btn-sm", "Book a visit")}
    <a class="call-btn" href="tel:{BIZ["tel"]}" aria-label="Call Giggles on {BIZ["phone"]}" data-loc="header-mobile">{icon("phone")}</a>
    <button class="menu-btn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="menu">{icon("list")}</button>
  </div>
</div></header>
<div class="sheet" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="sheet-top"><img src="/assets/logo/giggles-logo-360.webp" width="360" height="{BIZ["logo_h360"]}" alt="Giggles Early Learning Centre"><button class="menu-btn menu-close" type="button" aria-label="Close menu" style="display:grid">{icon("x")}</button></div>
  <nav aria-label="Mobile">
    <a href="/">Home</a><a href="/long-day-care/">Our care</a><div class="sub">{sub}</div>
    <a href="/school-readiness/">School readiness</a><a href="/our-centre/">Our centre</a><a href="/a-day-at-giggles/">A day at Giggles</a><a href="/fees-and-child-care-subsidy/">Fees &amp; Child Care Subsidy</a>
    <a href="/enrolment/">Enrolment</a><a href="/about/">About us</a><a href="/faq/">FAQ</a><a href="/contact/">Contact</a>
  </nav>
  <div class="sheet-foot">{btn_call("menu", "btn-ghost", "Call us")}{btn_book("menu", "", "Book a tour")}</div>
</div>'''

def footer(home=False):
    a = BIZ["address"]
    col = lambda items: "".join(f'<li><a href="/{s}/">{t}</a></li>' for s, t in items)
    return f'''<footer class="ftr"><div class="wrap">
  <div class="ftr-grid">
    <div class="ftr-brand"><img src="/assets/logo/giggles-logo-360.webp" width="360" height="{BIZ["logo_h360"]}" alt="Giggles Early Learning Centre" loading="lazy">
      <address class="nap"><span>{a["street"]}, {a["locality"]} {a["region"]} {a["postcode"]}</span><a href="tel:{BIZ["tel"]}" data-loc="footer">{BIZ["phone"]}</a><a href="mailto:{BIZ["email"]}">{BIZ["email"]}</a><span>Monday to Friday, 7am to 6pm</span></address>
      <p class="ftr-areas">Childcare for families in {", ".join(BIZ["areas"])} and the Great Lakes.</p>
      <div class="ftr-cta">{btn_book("footer", "btn-sm", "Book a free visit")}</div>
    </div>
    <div><h2>Our care</h2><ul>{col([("long-day-care","Long day care"),("preschool-program","Preschool program"),("school-readiness","School readiness"),("long-day-care-vs-preschool","Long day care vs preschool"),("a-day-at-giggles","A day at Giggles"),("whats-included","What's included")])}</ul></div>
    <div><h2>For parents</h2><ul>{col([("fees-and-child-care-subsidy","Fees and CCS"),("enrolment","How to enrol"),("starting-childcare","Starting childcare"),("choosing-a-childcare-centre","Choosing a centre"),("faq","FAQ"),("gallery","Photo gallery")])}</ul></div>
    <div><h2>Giggles</h2><ul>{col([("about","About us"),("our-centre","Our centre"),("book-a-tour","Book a tour"),("contact","Contact"),("childcare-forster","Childcare in Forster"),("childcare-tuncurry","Childcare near Tuncurry")])}</ul></div>
  </div>
  <p class="ack">Giggles acknowledges the Worimi people, the Traditional Custodians of the land where our children play and learn, and pays respect to Elders past and present.</p>
  <div class="ftr-low"><p>&copy; {datetime.date.today().year} Giggles Early Learning Centre. Approved service {BIZ["approval"]} under the National Quality Framework.</p>
    <p><a href="/privacy-policy/">Privacy policy</a> &nbsp; <a href="{BIZ["facebook"]}" target="_blank" rel="noopener">Facebook</a></p></div>
</div></footer>
<div class="mbar" aria-label="Quick actions">{btn_call("sticky-bar", "btn-ghost", "Call")}{btn_book("sticky-bar", "", "Book a free visit")}</div>
{bk_modal()}'''

# ---------------------------------------------------------------- schema
def org():
    a = BIZ["address"]
    return {
        "@type": ["ChildCare", "LocalBusiness"], "@id": SITE + "/#centre", "name": BIZ["name"], "alternateName": "Giggles ELC",
        "url": SITE + "/", "telephone": "+61-2-6555-2522", "email": BIZ["email"],
        "logo": SITE + "/assets/logo/giggles-logo-720.png", "image": [SITE + "/assets/img/og.jpg", SITE + src("yard-wide", 1920), SITE + src("sorting", 1920)],
        "description": BIZ["desc"],
        "address": {"@type": "PostalAddress", "streetAddress": a["street"], "addressLocality": a["locality"], "addressRegion": a["region"], "postalCode": a["postcode"], "addressCountry": "AU"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "areaServed": [{"@type": "City", "name": a + ", NSW"} for a in BIZ["areas"]] + [{"@type": "AdministrativeArea", "name": "Great Lakes, NSW"}],
        "isAccessibleForFree": False, "currenciesAccepted": "AUD",
        "knowsAbout": ["Long day care", "Preschool program", "School readiness", "Early Years Learning Framework", "Child Care Subsidy"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"}],
        "identifier": {"@type": "PropertyValue", "propertyID": "ACECQA service approval", "value": BIZ["approval"]},
        "sameAs": [BIZ["facebook"], BIZ["register"]],
        "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAP_Q,
        "potentialAction": {"@type": "ReserveAction", "name": "Book a free tour", "target": SITE + BOOK},
    }

def schema(page):
    url = SITE + ("/" if page["slug"] == "" else f"/{page['slug']}/")
    graph = [org(), {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": BIZ["name"], "publisher": {"@id": SITE + "/#centre"}, "inLanguage": "en-AU"}]
    wp = {"@type": page.get("pagetype", "WebPage"), "@id": url + "#page", "url": url, "name": page["title"], "description": page["desc"],
          "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#centre"}, "inLanguage": "en-AU", "dateModified": TODAY}
    if page.get("img"):
        wp["primaryImageOfPage"] = SITE + src(page["img"], 1200)
    graph.append(wp)
    if page["slug"]:
        graph.append({"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": page["nav"], "item": url}]})
    if page.get("service"):
        graph.append({"@type": "Service", "@id": url + "#service", "name": page["service"] + " in Forster", "serviceType": page["service"], "provider": {"@id": SITE + "/#centre"},
                      "areaServed": [{"@type": "City", "name": a + ", NSW"} for a in BIZ["areas"]],
                      "availableChannel": {"@type": "ServiceChannel", "serviceLocation": {"@id": SITE + "/#centre"}, "servicePhone": BIZ["tel"], "serviceUrl": SITE + BOOK},
                      "hoursAvailable": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "07:00", "closes": "18:00"},
                      "description": page["desc"], "url": url})
    if page.get("article"):
        graph.append({"@type": "Article", "@id": url + "#article", "headline": page["h1"], "description": page["desc"], "dateModified": TODAY, "datePublished": "2026-12-03",
                      "author": {"@id": SITE + "/#centre"}, "publisher": {"@id": SITE + "/#centre"}, "mainEntityOfPage": url,
                      "image": SITE + src(page.get("img") or "yard-wide", 1200)})
    faqs = [it for b in page["blocks"] if b["type"] == "faq" for it in b["items"]]
    if faqs:
        graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))

# ---------------------------------------------------------------- page
def page_hero(p):
    crumbs = f'<ol class="crumbs"><li><a href="/">Home</a></li><li aria-current="page">{p["nav"]}</li></ol>'
    ctas = p.get("hero_ctas", True)
    btns = f'<div class="btns" style="--d:3">{btn_book("page-hero")}{btn_call("page-hero")}</div>' if ctas else ""
    img = f'<div class="pimg">{pic(p["img"], sizes="(max-width:860px) 100vw, 50vw", eager=True, pos=p.get("pos"))}</div>' if p.get("img") else ""
    cls = "phero" + ("" if p.get("img") else " noimg")
    return f'''<section class="{cls}"><div class="wrap">
  <div class="ptxt">{crumbs}<h1 style="--d:1">{p["h1"]}</h1><p class="lede" style="--d:2">{p["lede"]}</p>{btns}</div>{img}
</div></section>'''

def render(p, body, home=False):
    url = SITE + ("/" if p["slug"] == "" else f"/{p['slug']}/")
    robots = "noindex, follow" if p.get("noindex") else "index, follow, max-image-preview:large"
    og_img = SITE + "/assets/img/og.jpg"
    preload = ""
    if home:
        preload = ('<link rel="preload" as="image" href="/assets/img/fort-slides-1920.webp" imagesrcset="/assets/img/fort-slides-640.webp 640w, /assets/img/fort-slides-1200.webp 1200w, /assets/img/fort-slides-1920.webp 1920w" imagesizes="100vw" media="(min-width:861px)">'
                   '<link rel="preload" as="image" href="/assets/img/fort-climb-640.webp" imagesrcset="/assets/img/fort-climb-640.webp 640w, /assets/img/fort-climb-1200.webp 1200w" imagesizes="100vw" media="(max-width:860px)">')
    body_cls = ' class="has-over"' if home else ""
    px = f' data-pixel="{BIZ["meta_pixel"]}"' if BIZ.get("meta_pixel") else ""
    return f'''<!DOCTYPE html>
<html lang="en-AU"{px}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p["title"]}</title>
<meta name="description" content="{esc(p["desc"])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#f1ebe1">
<meta name="geo.region" content="AU-NSW"><meta name="geo.placename" content="Forster"><meta name="geo.position" content="{GEO[0]};{GEO[1]}"><meta name="ICBM" content="{GEO[0]}, {GEO[1]}">
<meta property="og:type" content="{"article" if p.get("article") else "website"}"><meta property="og:site_name" content="{BIZ["name"]}"><meta property="og:locale" content="en_AU">
<meta property="og:title" content="{esc(p.get("og_title", p["title"]))}"><meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og_img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The wooden fort with green and blue slides in the Giggles yard">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" type="image/png" sizes="192x192" href="/assets/logo/icon-192.png"><link rel="apple-touch-icon" href="/assets/logo/icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fonts/grandstander.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="preconnect" href="https://api.leadconnectorhq.com"><link rel="preconnect" href="https://link.msgsndr.com">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">
<script type="application/ld+json">{schema(p)}</script>
</head>
<body{body_cls}>
{header(p["slug"])}
<main id="main">
{body}
</main>
{footer(home)}
<script src="/assets/site.js?v={ASSET_V}" defer></script>
</body>
</html>
'''

def build():
    global ASSET_V
    os.makedirs(DIST, exist_ok=True)
    for n in os.listdir(DIST):  # empty dist in place, so a running preview server keeps working
        q = os.path.join(DIST, n)
        shutil.rmtree(q) if os.path.isdir(q) else os.remove(q)
    # assets
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(DIST, "assets"), ignore=shutil.ignore_patterns("icons", "*.png") if False else shutil.ignore_patterns("icons"))
    shutil.copytree(os.path.join(ROOT, "api"), os.path.join(DIST, "api"))
    for f in ("site.css", "site.js"):
        shutil.copy(os.path.join(ROOT, "src", f), os.path.join(DIST, "assets", f))
    import hashlib
    ASSET_V = hashlib.md5(open(os.path.join(ROOT, "src", "site.css"), "rb").read() + open(os.path.join(ROOT, "src", "site.js"), "rb").read()).hexdigest()[:8]
    # favicon.ico from the 32px png
    from PIL import Image
    Image.open(os.path.join(ROOT, "assets", "logo", "icon-32.png")).save(os.path.join(DIST, "favicon.ico"), sizes=[(32, 32), (16, 16)])

    urls = []
    for p in [HOME_PAGE] + PAGES:
        if p["slug"] == "":
            body = home_body()
            out = os.path.join(DIST, "index.html")
        else:
            blocks = [BLOCKS[b["type"]](b) for b in p["blocks"]]
            if p.get("service"):
                blocks.insert(len(blocks) - 1, areas_strip(p))
            body = (page_hero(p) if not p.get("custom_hero") else "") + "".join(blocks)
            d = os.path.join(DIST, p["slug"])
            os.makedirs(d, exist_ok=True)
            out = os.path.join(d, "index.html")
        doc = render(p, body, home=p["slug"] == "")
        open(out, "w").write(doc)
        if not p.get("noindex"):
            urls.append((SITE + ("/" if p["slug"] == "" else f"/{p['slug']}/"), p.get("priority", "0.7")))
    # 404
    nf = dict(slug="404", nav="Page not found", title="Page not found | Giggles Early Learning Centre", desc="That page has wandered off. Head back to the Giggles home page.",
              h1="That page has wandered off to the sandpit.", lede="The link may be old or mistyped. Try one of these instead, or book a tour and see the real thing.", blocks=[], noindex=True)
    body = page_hero(nf) + b_related(dict(h="Popular pages", items=["long-day-care", "our-centre", "book-a-tour"]))
    open(os.path.join(DIST, "404.html"), "w").write(render(nf, body).replace('<link rel="canonical" href="https://giggleselc.com/404/">', ""))
    # sitemap, robots, llms, manifest
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u, pr in urls)
    open(os.path.join(DIST, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nDisallow: /thank-you/\n\nSitemap: {SITE}/sitemap.xml\n")
    open(os.path.join(DIST, "llms.txt"), "w").write(llms(urls))
    open(os.path.join(DIST, "site.webmanifest"), "w").write(json.dumps({
        "name": BIZ["name"], "short_name": "Giggles", "start_url": "/", "display": "browser", "background_color": "#f1ebe1", "theme_color": "#1b7149",
        "icons": [{"src": "/assets/logo/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/assets/logo/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    # hosting helpers (Netlify / Cloudflare Pages read _headers; Vercel reads vercel.json)
    open(os.path.join(DIST, "_headers"), "w").write("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    gone = [("/before-and-after-school-care/", "/long-day-care/"), ("/vacation-care/", "/long-day-care/")]
    open(os.path.join(DIST, "_redirects"), "w").write("".join(f"{f} {t} 301\n{f.rstrip('/')} {t} 301\n" for f, t in gone))
    open(os.path.join(DIST, "vercel.json"), "w").write(json.dumps({"cleanUrls": True, "trailingSlash": True, "redirects": [{"source": f.rstrip("/"), "destination": t, "permanent": True} for f, t in gone] + [{"source": f, "destination": t, "permanent": True} for f, t in gone], "headers": [{"source": "/assets/(.*)", "headers": [{"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]}]}, indent=1))
    print(f"built {len(urls)} indexable pages + thank-you + 404 into dist/")

def llms(urls):
    by = {p["slug"]: p for p in PAGES}
    lines = [f"# {BIZ['name']}", "", f"> {BIZ['desc']}", "",
             f"- Address: {BIZ['address']['street']}, Forster NSW 2428, Australia",
             f"- Phone: {BIZ['phone']}", f"- Email: {BIZ['email']}", "- Hours: Monday to Friday, 7am to 6pm",
             f"- Approved places: 29 children per day", f"- ACECQA service approval: {BIZ['approval']}",
             "- Care: long day care and a preschool (school readiness) program",
             "- Included: morning tea, afternoon tea, nappies, education program, incursions and excursions",
             "- Fees: not published; families can call for an estimate after Child Care Subsidy",
             f"- Book a free tour: {SITE}{BOOK}", "", "## Pages", ""]
    for u, _ in urls:
        slug = u.replace(SITE, "").strip("/")
        p = by.get(slug)
        name = p["nav"] if p else "Home"
        desc = p["desc"] if p else HOME_PAGE["desc"]
        lines.append(f"- [{name}]({u}): {desc}")
    return "\n".join(lines) + "\n"

from pages import HOME_PAGE  # noqa: E402
ASSET_V = "1"
if __name__ == "__main__":
    build()

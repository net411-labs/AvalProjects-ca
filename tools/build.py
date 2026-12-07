#!/usr/bin/env python3
"""Builds the Aval Projects website into the repository root.

Edit the data and text in this file, then run:  python3 tools/build.py
Every page shares the same header, footer and styles (assets/css/site.css).
"""
import html, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------------------------------------------------------------- settings
SITE_URL = "https://www.avalprojects.ca"
PHONE = "604.562.4004"
PHONE_TEL = "+16045624004"
EMAIL = "info@avalprojects.com"
# Estimate requests are emailed to this address by FormSubmit (free, no account).
# The very first request triggers a one-time "activate this form" email to it.
FORM_EMAIL = EMAIL
LICENCE = "45174"
ADDRESS = ("Unit 17 – 14722 64 Ave", "Surrey", "BC", "V3S 1X7")
SOCIAL = {
    "Instagram": "https://instagram.com/aval.projects",
    "Facebook": "https://facebook.com/aval.projects",
    "YouTube": "https://www.youtube.com/@avalprojects7408",
}

PROJECTS = [
    dict(id="willoughby-206", name="Willoughby 206 St", area="Langley", hood="Willoughby", type="Custom home", bed=7, bath=8, lv=3, sqft=5055, cover="f1", video=True),
    dict(id="cloverdale-58", name="Cloverdale 58 Ave", area="Surrey", hood="Cloverdale", type="Custom home", bed=5, bath=6, lv=2, sqft=3400, cover="f2"),
    dict(id="panorama-55", name="Panorama 55 Ave", area="Surrey", hood="Panorama Ridge", type="Custom home", bed=7, bath=8, lv=3, sqft=7500, cover="f3"),
    dict(id="sunshine-70", name="Sunshine 70 Ave", area="North Delta", hood="Sunshine Hills", type="Garden suite", bed=10, bath=11, lv=3, sqft=7400, cover="exterior-1"),
    dict(id="clayton-179", name="Clayton 179 St", area="Surrey", hood="Clayton", type="Garden suite", bed=10, bath=10, lv=3, sqft=6300, cover="exterior-3"),
    dict(id="north-delta-115", name="North Delta 115 St", area="North Delta", hood="North Delta", type="Custom home", bed=11, bath=10, lv=3, sqft=6300, cover="exterior-2"),
    dict(id="cloverdale-172", name="Cloverdale 172 St", area="Surrey", hood="Cloverdale", type="Custom home", bed=6, bath=6, lv=2, sqft=3700, cover="g-ext"),
    dict(id="scottsdale-116", name="Scottsdale 116 St", area="North Delta", hood="Scottsdale", type="Custom home", bed=6, bath=6, lv=3, sqft=3400, cover="hero"),
    dict(id="duplex-19", name="16 Avenue Duplex 19", area="Surrey", hood="South Surrey", type="Duplex", bed=6, bath=6, lv=3, sqft=2830, cover="cta"),
    dict(id="duplex-20", name="16 Avenue Duplex 20", area="Surrey", hood="South Surrey", type="Duplex", bed=6, bath=6, lv=3, sqft=2830, cover="f1"),
]
ROOMS = [
    dict(id="exteriors", label="Exteriors", io="exterior", photos=["exterior-1", "exterior-2", "exterior-3"]),
    dict(id="kitchens", label="Kitchens", io="interior", photos=["kitchen-1", "kitchen-2", "kitchen-3"]),
    dict(id="living", label="Living rooms", io="interior", photos=["living-1", "living-2", "living-3"]),
    dict(id="suites", label="Primary suites", io="interior", photos=["bedroom-1", "bedroom-2", "bedroom-3"]),
    dict(id="ensuites", label="Ensuites", io="interior", photos=["ensuite-1", "ensuite-2", "ensuite-3"]),
    dict(id="offices", label="Home offices", io="interior", photos=["g-off"]),
]
TILE = {"exteriors": "exterior-3", "kitchens": "kitchen-2", "living": "living-1", "suites": "bedroom-1", "ensuites": "ensuite-1", "offices": "g-off"}
NAV = [("projects", "Projects"), ("gallery", "Gallery"), ("design-build", "Design + Build"), ("about", "About"), ("contact", "Contact")]

e = lambda s: html.escape(str(s), quote=True)


def img(name, pre):
    ext = "png" if name == "logo" else "jpg"
    return f"{pre}img/{name}.{ext}"


def url(page, pre):
    return pre + ("" if page == "home" else f"{page}/")


# ---------------------------------------------------------------- shared pieces
def head(title, desc, pre, path, image="hero"):
    canonical = SITE_URL + "/" + path
    org = {
        "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness",
        "name": "Aval Projects Ltd.", "url": SITE_URL, "telephone": PHONE_TEL, "email": EMAIL,
        "logo": SITE_URL + "/img/logo.png", "image": SITE_URL + "/img/hero.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": ADDRESS[0], "addressLocality": ADDRESS[1],
                    "addressRegion": ADDRESS[2], "postalCode": ADDRESS[3], "addressCountry": "CA"},
        "areaServed": ["Surrey", "Langley", "Cloverdale", "White Rock", "Delta", "Metro Vancouver"],
        "foundingDate": "2018", "sameAs": list(SOCIAL.values()),
    }
    return f"""<!doctype html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE_URL}/img/{image}.jpg">
<meta name="theme-color" content="#f5f3ef">
<link rel="icon" href="{pre}img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600&family=Jost:wght@300;400;500&display=swap">
<link rel="stylesheet" href="{pre}assets/css/site.css">
<script type="application/ld+json">{json.dumps(org)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>"""


def header(active, pre):
    links = "".join(
        f'<a href="{url(k, pre)}"{" aria-current=\"page\"" if k == active else ""}>{lbl}</a>' for k, lbl in NAV)
    return f"""
<header class="site" id="hdr"><div class="wrap">
  <a class="logo" href="{url('home', pre)}"><img src="{img('logo', pre)}" alt="Aval Projects" width="720" height="248"></a>
  <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mainNav">Menu</button>
  <nav class="main" id="mainNav" aria-label="Main">{links}</nav>
  <a class="btn arrow hdr-btn" href="{url('contact', pre)}">Start your project</a>
</div></header>
<main id="main">"""


ICONS = {
    "Instagram": '<path d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zm0 8.2a3.2 3.2 0 1 1 0-6.4 3.2 3.2 0 0 1 0 6.4zM17.3 5.5a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zM16.5 1h-9A6.5 6.5 0 0 0 1 7.5v9A6.5 6.5 0 0 0 7.5 23h9a6.5 6.5 0 0 0 6.5-6.5v-9A6.5 6.5 0 0 0 16.5 1zm4.7 15.5a4.7 4.7 0 0 1-4.7 4.7h-9a4.7 4.7 0 0 1-4.7-4.7v-9a4.7 4.7 0 0 1 4.7-4.7h9a4.7 4.7 0 0 1 4.7 4.7z"/>',
    "Facebook": '<path d="M14 8V6.2c0-.9.6-1.2 1.1-1.2H18V1h-3.7C10.5 1 10 3.7 10 5.6V8H7v4h3v11h4V12h3.4l.6-4z"/>',
    "YouTube": '<path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15V9l5.8 3z"/>',
}


def footer(pre, script=True):
    links = "".join(f'<a href="{url(k, pre)}">{lbl}</a>' for k, lbl in NAV)
    social = "".join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[n]}</svg></a>'
        for n, u in SOCIAL.items())
    year = datetime.date.today().year
    return f"""
</main>
<footer><div class="wrap">
  <div class="row">
    <a class="logo" href="{url('home', pre)}"><img src="{img('logo', pre)}" alt="Aval Projects" width="720" height="248"></a>
    <nav aria-label="Footer">{links}</nav>
    <div class="social">{social}<span class="sep"></span><span class="small">Surrey, BC</span></div>
  </div>
  <div class="legal"><span>© {year} Aval Projects Ltd. · BC builder licence #{LICENCE} · <a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span><span>Design &nbsp;|&nbsp; Build &nbsp;|&nbsp; Manage</span></div>
</div></footer>
<div class="callbar"><a href="tel:{PHONE_TEL}">Call {PHONE}</a><a href="{url('contact', pre)}">Start your project</a></div>
{'<script src="' + pre + 'assets/js/site.js" defer></script>' if script else ''}
</body>
</html>
"""


def sec_head(title, link=""):
    return f'<div class="sec-head"><div><span class="rule"></span><h2>{title}</h2></div>{link}</div>'


def meta(p):
    return f'<div class="meta"><span>{p["bed"]} Bed</span><span>{p["bath"]} Bath</span><span>{p["sqft"]:,} SQ FT</span><span>{e(p["area"])}</span></div>'


def card(p, pre):
    return (f'<a class="card" href="{pre}projects/{p["id"]}/" data-type="{e(p["type"])}" data-area="{e(p["area"])}">'
            f'<div class="img"><img src="{img(p["cover"], pre)}" alt="{e(p["name"])} exterior" loading="lazy"></div>'
            f'<h3>{e(p["name"])}</h3>{meta(p)}<span class="arrow">View project</span></a>')


def cta(pre, title="Let’s build something extraordinary."):
    return f"""
<section class="cta"><img src="{img('cta', pre)}" alt="" loading="lazy"><div class="wrap"><span class="rule"></span><h2>{title}</h2><p>Your dream home is closer than you think.</p><a class="btn arrow light" href="{url('contact', pre)}">Start your project</a></div></section>"""


STEPS = [("Discover", "We understand your vision, property and goals."),
         ("Design", "Architecture, floor plans, interiors and materials."),
         ("Plan", "Specifications, selections, budget and schedule."),
         ("Build", "Our team manages construction and trades."),
         ("Complete", "Inspections, warranty and handover.")]


def steps():
    return '<ol class="steps" style="list-style:none;padding:0;margin-block:20px 0">' + "".join(
        f'<li class="step"><span class="n">0{i + 1}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS)) + "</ol>"


def gal_item(photo, room, i, pre):
    return (f'<button class="gitem" type="button" data-lb="{i}" data-full="{img(photo, pre)}" data-cap="{e(room["label"])}" '
            f'data-room="{room["id"]}" data-io="{room["io"]}"><img src="{img(photo, pre)}" alt="{e(room["label"])}" loading="lazy"><span>{e(room["label"])}</span></button>')


LIGHTBOX = """
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer">
  <button class="x" id="lbX" type="button" aria-label="Close">✕</button>
  <img id="lbImg" alt="">
  <div class="bar"><span class="label" id="lbCap"></span><div style="display:flex;gap:8px"><button id="lbPrev" type="button" aria-label="Previous photo">‹</button><button id="lbNext" type="button" aria-label="Next photo">›</button></div></div>
</div>"""


def opts(a):
    return "".join(f"<option>{e(x)}</option>" for x in a)


def quote_form(pre):
    return f"""
<form class="quote" id="quote" method="POST" action="https://formsubmit.co/{FORM_EMAIL}" data-ajax="https://formsubmit.co/ajax/{FORM_EMAIL}">
 <input type="hidden" name="_subject" value="New estimate request from avalprojects.ca">
 <input type="hidden" name="_template" value="table">
 <input type="hidden" name="_captcha" value="false">
 <input type="hidden" name="_next" value="{SITE_URL}/thank-you/">
 <div class="hp" aria-hidden="true"><label for="q-honey">Leave this empty</label><input id="q-honey" type="text" name="_honey" tabindex="-1" autocomplete="off"></div>
 <div class="field"><label for="q-name">Full name *</label><input id="q-name" name="Name" required autocomplete="name"></div>
 <div class="field"><label for="q-phone">Phone number *</label><input id="q-phone" name="Phone" type="tel" required autocomplete="tel"></div>
 <div class="field full"><label for="q-email">Email *</label><input id="q-email" name="email" type="email" required autocomplete="email"></div>
 <div class="field"><label for="q-type">Project type *</label><select id="q-type" name="Project type" required>{opts(["New custom home", "Knockdown and rebuild", "Home with legal suite or coach house", "Duplex or multiplex", "Other"])}</select></div>
 <div class="field"><label for="q-loc">Lot location *</label><input id="q-loc" name="Lot location" required placeholder="e.g. Cloverdale, Surrey"></div>
 <div class="field"><label for="q-own">Do you own the lot?</label><select id="q-own" name="Owns lot">{opts(["Yes", "Buying soon", "Still looking"])}</select></div>
 <div class="field"><label for="q-budget">Estimated budget</label><select id="q-budget" name="Budget">{opts(["Not sure yet", "Under $800K", "$800K to $1.2M", "$1.2M to $1.8M", "Over $1.8M"])}</select></div>
 <div class="field full"><label for="q-time">When do you want to start?</label><select id="q-time" name="Start">{opts(["Within 3 months", "3 to 6 months", "6 to 12 months", "Just exploring"])}</select></div>
 <div class="field full"><label for="q-msg">Tell us about your project</label><textarea id="q-msg" name="Message" rows="4" placeholder="Size, style, must-haves, or a link to plans"></textarea></div>
 <div class="full" style="display:flex;gap:16px;align-items:center;flex-wrap:wrap"><button class="btn solid arrow" type="submit">Request my free estimate</button><span class="note">No cost and no obligation. Or call {PHONE}.</span></div>
 <div class="form-status" id="formStatus" role="status" aria-live="polite" hidden></div>
</form>"""


# ---------------------------------------------------------------- pages
def page_home():
    pre = ""
    tiles = "".join(
        f'<a class="tile" href="gallery/#{r["id"]}"><img src="{img(TILE[r["id"]], pre)}" alt="{e(r["label"])}" loading="lazy"><span>{e(r["label"])}</span></a>'
        for r in ROOMS)
    feat = "".join(card(p, pre) for p in PROJECTS[:3])
    body = f"""
<section class="hero"><img src="{img('hero', pre)}" alt="Modern two-storey custom home with stone and wood cladding at dusk" fetchpriority="high">
 <div class="wrap"><h1>Designed for<br>your life.<br>Built for<br>the future.</h1><span class="rule"></span><span class="tag">Design &nbsp;•&nbsp; Build &nbsp;•&nbsp; Manage</span>
 <p style="max-width:44ch;color:rgba(255,255,255,.85)">Licensed custom home builder in Surrey, Langley and Metro Vancouver, with a 2-5-10 home warranty on every build.</p>
 <div style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn arrow light" href="contact/">Start your project</a><a class="btn light" href="tel:{PHONE_TEL}">Call {PHONE}</a></div></div></section>
<section><div class="wrap">{sec_head("Featured projects", '<a class="arrow" href="projects/">View all projects</a>')}<div class="cards">{feat}</div></div></section>
<section class="alt"><div class="wrap">{sec_head("The gallery", '<a class="arrow" href="gallery/">Explore our spaces</a>')}<div class="tiles">{tiles}</div></div></section>
<section><div class="wrap">{sec_head("From vision to home")}{steps()}</div></section>
{cta(pre)}"""
    return (head("Custom Home Builder Surrey & Langley | Aval Projects",
                 "Licensed custom home builder in Surrey, Langley and Metro Vancouver. Design, permits and construction with a 2-5-10 home warranty. Get a free estimate.",
                 pre, "") + header("home", pre) + body + footer(pre))


def page_projects():
    pre = "../"
    types = ["All", "Custom home", "Garden suite", "Duplex"]
    areas = ["All", "Surrey", "Langley", "North Delta"]
    f1 = "".join(f'<button type="button" data-ftype="{t}" aria-pressed="{str(t == "All").lower()}">{"All types" if t == "All" else t + "s"}</button>' for t in types)
    f2 = "".join(f'<button type="button" data-farea="{a}" aria-pressed="{str(a == "All").lower()}">{"All areas" if a == "All" else a}</button>' for a in areas)
    body = f"""
<div class="pagehead"><div class="wrap"><span class="rule"></span><h1>Projects</h1><p class="lede">Custom homes we have designed, built and managed across Surrey, Langley and Metro Vancouver.</p></div></div>
<section style="padding-top:28px"><div class="wrap">
 <div class="filters" role="group" aria-label="Filter by type">{f1}</div>
 <div class="filters" role="group" aria-label="Filter by area">{f2}</div>
 <p class="count" id="pcount">{len(PROJECTS)} of {len(PROJECTS)} homes</p>
 <div class="cards" id="pgrid">{"".join(card(p, pre) for p in PROJECTS)}</div>
 <p class="empty" id="pempty" hidden>No homes match those filters yet.</p>
</div></section>{cta(pre)}"""
    return (head("Custom Homes We've Built in Surrey & Langley | Aval",
                 "See new custom homes Aval Projects has designed and built across Surrey, Langley and Metro Vancouver. Photos, details and video tours.",
                 pre, "projects/") + header("projects", pre) + body + footer(pre))


def page_project(p):
    pre = "../../"
    k = PROJECTS.index(p)
    photos = [(p["cover"], ROOMS[0])] + [(r["photos"][(k + j) % len(r["photos"])], r) for j, r in enumerate(ROOMS[1:])]
    grid = "".join(gal_item(ph, r, i, pre) for i, (ph, r) in enumerate(photos))
    extra = ", plus a separate garden suite" if p["type"] == "Garden suite" else (" and a detached garage" if p["type"] == "Duplex" else "")
    kind = "duplex" if p["type"] == "Duplex" else "home"
    video = (f'<a class="arrow" href="{SOCIAL["YouTube"]}" target="_blank" rel="noopener">Watch the video walkthrough</a>' if p.get("video") else "")
    more = "".join(card(x, pre) for x in [q for q in PROJECTS if q is not p][:3])
    body = f"""
<div class="pd-hero"><img src="{img(p['cover'], pre)}" alt="{e(p['name'])} exterior"></div>
<section style="padding-top:40px"><div class="wrap pd">
 <div class="story"><nav class="crumbs" aria-label="Breadcrumb"><a href="{pre}projects/">Projects</a> / {e(p['hood'])}</nav><span class="rule"></span><h1 style="font-size:clamp(2rem,4vw,3.2rem)">{e(p['name'])}</h1>
  <p class="lede">A {p['lv']}-level, {p['sqft']:,} sq ft {kind} in {e(p['hood'])}, {e(p['area'])}, with {p['bed']} bedrooms and {p['bath']} bathrooms{extra}.</p>
  <p>Designed, built and managed by Aval Projects, and covered by the 2-5-10 home warranty.</p>
  {video}
  <div class="gal" style="margin-top:8px">{grid}</div>
 </div>
 <aside class="sheet"><h3>Project details</h3><dl><dt>Neighbourhood</dt><dd>{e(p['hood'])}</dd><dt>City</dt><dd>{e(p['area'])}</dd><dt>Type</dt><dd>{e(p['type'])}</dd><dt>Bedrooms</dt><dd>{p['bed']}</dd><dt>Bathrooms</dt><dd>{p['bath']}</dd><dt>Levels</dt><dd>{p['lv']}</dd><dt>Floor area</dt><dd>{p['sqft']:,} sq ft</dd><dt>Warranty</dt><dd>2-5-10</dd></dl><a class="btn solid arrow" href="{pre}contact/">Build something like this</a></aside>
</div></section>
<section class="alt"><div class="wrap">{sec_head("More projects", f'<a class="arrow" href="{pre}projects/">View all projects</a>')}<div class="cards">{more}</div></div></section>
{LIGHTBOX}"""
    return (head(f"{p['name']}: {p['type']} in {p['hood']}, {p['area']} | Aval Projects",
                 f"{p['name']}: a {p['sqft']:,} sq ft, {p['bed']}-bedroom {kind} in {p['hood']}, {p['area']}, designed and built by Aval Projects.",
                 pre, f"projects/{p['id']}/", p["cover"]) + header("projects", pre) + body + footer(pre))


def page_gallery():
    pre = "../"
    items, i = [], 0
    for r in ROOMS:
        for ph in r["photos"]:
            items.append(gal_item(ph, r, i, pre)); i += 1
    io = "".join(f'<button type="button" data-fio="{k}" aria-pressed="{str(k == "all").lower()}">{l}</button>' for k, l in [("all", "All spaces"), ("interior", "Interiors"), ("exterior", "Exteriors")])
    rooms = '<button type="button" data-froom="all" aria-pressed="true">Every room</button>' + "".join(
        f'<button type="button" data-froom="{r["id"]}" data-io="{r["io"]}" aria-pressed="false">{e(r["label"])}</button>' for r in ROOMS)
    body = f"""
<div class="pagehead"><div class="wrap"><span class="rule"></span><h1>The gallery</h1><p class="lede">Modern interiors and exteriors. Filter by space to find ideas for your home.</p></div></div>
<section style="padding-top:28px"><div class="wrap">
 <div class="filters" role="group" aria-label="Interior or exterior">{io}</div>
 <div class="filters" role="group" aria-label="Room">{rooms}</div>
 <p class="count" id="gcount">{len(items)} photos</p>
 <div class="gal" id="ggrid">{"".join(items)}</div>
</div></section>{cta(pre, "Imagine this in your home.")}{LIGHTBOX}"""
    return (head("Custom Home Gallery: Kitchens, Ensuites & Exteriors | Aval Projects",
                 "Browse modern custom home interiors and exteriors: kitchens, living rooms, primary suites, ensuites and more from Aval Projects in Surrey and Langley.",
                 pre, "gallery/") + header("gallery", pre) + body + footer(pre))


def page_design_build():
    pre = "../"
    body = f"""
<div class="pagehead"><div class="wrap"><span class="rule"></span><h1>Design + Build</h1><p class="lede">One team takes your home from first sketch to handover, under one fixed-price contract with every selection written down.</p></div></div>
<section><div class="wrap svc">
 <div><h3>Design</h3><p>We plan the home around your lot, family and budget: architecture, floor plans, interiors and materials. You choose finishes, products and colours with our help.</p></div>
 <div><h3>Build</h3><p>One project manager runs the trades, schedule and inspections from excavation to final occupancy, with regular photo updates and site walk-throughs.</p></div>
 <div><h3>Manage</h3><p>We coordinate drawings, engineering and City of Surrey or Township of Langley permits, so you deal with one team the whole way.</p></div>
</div></section>
<section class="alt"><div class="wrap">{sec_head("From vision to home")}{steps()}</div></section>
<section><div class="wrap">{sec_head("2-5-10 home warranty")}<div class="warr">
 <div><b>2</b><h3>Years</h3><p>Materials and labour, including most systems in the home.</p></div>
 <div><b>5</b><h3>Years</h3><p>The building envelope, including protection from water getting in.</p></div>
 <div><b>10</b><h3>Years</h3><p>Structural defects in the frame and foundation.</p></div></div></div></section>
{cta(pre)}"""
    return (head("Design-Build Custom Homes in Surrey & Langley | Aval Projects",
                 "Design, permits and construction under one fixed-price contract. See how Aval Projects builds custom homes, from first sketch to 2-5-10 warranty handover.",
                 pre, "design-build/") + header("design-build", pre) + body + footer(pre))


def page_about():
    pre = "../"
    body = f"""
<div class="pagehead"><div class="wrap"><span class="rule"></span><h1>About Aval</h1><p class="lede">Custom homes in Surrey, Langley and across Metro Vancouver, designed, built and managed by one dedicated team.</p></div></div>
<section><div class="wrap split"><img src="{img('living-1', pre)}" alt="Open living room with floor-to-ceiling windows">
 <div class="txt"><span class="label" style="color:var(--bronze)">Our story</span><h2>Building homes families are proud to live in</h2>
 <p class="lede" style="color:var(--ink)">Aval Projects Ltd. is a licensed residential builder based in Surrey, BC. Since 2018 we have designed and built single-family custom homes, homes with garden suites, and duplexes across Surrey, Langley, North Delta and the wider Lower Mainland.</p>
 <p>Our team brings more than twenty years of hands-on construction and home technology experience to every project. That experience shows in the details that matter most: a layout that fits the way your family lives, materials chosen to last, and a build that runs on schedule and on budget.</p>
 <p>Whether you are building your family's forever home on your own lot or a spec home for resale, we take full responsibility from the first sketch to the day we hand you the keys.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="facts">
 <div><b>2018</b><span>Building in Metro Vancouver since</span></div>
 <div><b>20+</b><span>Years of construction experience</span></div>
 <div><b>7,500</b><span>Square feet in our largest custom home</span></div>
 <div><b>2·5·10</b><span>Year home warranty on every build</span></div>
</div></div></section>
<section class="alt"><div class="wrap">{sec_head("Why homeowners choose Aval")}<div class="svc four">
 <div><h3>One team, start to finish</h3><p>Design, permits and construction sit under one roof, with one project manager who knows your home inside out. You never have to chase separate designers, engineers and trades.</p></div>
 <div><h3>A price you can plan around</h3><p>Before work begins you sign a fixed-price contract with a detailed specification of every selection you've made. You know exactly what you're getting and what it costs.</p></div>
 <div><h3>Local permits, handled</h3><p>We know the City of Surrey and Township of Langley processes well. We prepare the drawings, engineering and applications, and we manage every inspection.</p></div>
 <div><h3>Built to last, and backed</h3><p>Every Aval home is built by a BC licensed builder, licence #{LICENCE}, and protected by a 2-5-10 home warranty covering materials and labour, the building envelope and the structure.</p></div>
</div></div></section>
<section><div class="wrap split rev"><img src="{img('exterior-3', pre)}" alt="Modern two-storey home with cedar and stone exterior" loading="lazy">
 <div class="txt"><span class="label" style="color:var(--bronze)">Our promise</span><h2>Clear communication at every step</h2>
 <p>Building a home is one of the biggest investments you will make, and you deserve to know where it stands. Throughout the build you get regular photo updates and site walk-throughs, and a direct line to the person running your project.</p>
 <p>We keep you involved in the choices that shape your home, from floor plans to finishes, and we stand behind the result long after you move in.</p>
 <a class="btn arrow" href="{pre}contact/" style="justify-self:start">Book a free consultation</a></div></div></section>
{cta(pre)}"""
    return (head("About Aval Projects | Surrey Custom Home Builder",
                 "Aval Projects is a licensed BC residential builder based in Surrey since 2018. One team for design, permits and construction, with a 2-5-10 warranty.",
                 pre, "about/") + header("about", pre) + body + footer(pre))


def page_contact():
    pre = "../"
    maps = "https://www.google.com/maps/search/?api=1&query=14722+64+Ave+Surrey+BC"
    body = f"""
<div class="pagehead"><div class="wrap"><span class="rule"></span><h1>Start your project</h1><p class="lede">Tell us a little about your project and we'll call you within one business day. No cost and no obligation.</p></div></div>
<section style="padding-top:32px"><div class="wrap contact">
 <div class="info">
  <div><span class="label">Call</span><a class="v" href="tel:{PHONE_TEL}" style="text-decoration:none">{PHONE}</a></div>
  <div><span class="label">Email</span><a class="v" href="mailto:{EMAIL}" style="text-decoration:none">{EMAIL}</a></div>
  <div><span class="label">Office</span><span class="v">{ADDRESS[0]}<br>{ADDRESS[1]}, {ADDRESS[2]} {ADDRESS[3]}</span><a class="arrow" style="margin-top:6px" href="{maps}" target="_blank" rel="noopener">Open in Google Maps</a></div>
  <div><span class="label">Where we build</span><span class="v">Surrey, Langley, Cloverdale, White Rock, Delta and Metro Vancouver</span></div>
  <div style="border:0"><span class="label">Licence</span><span class="v">BC builder licence #{LICENCE}</span></div>
 </div>
 {quote_form(pre)}
</div></section>"""
    return (head("Free Custom Home Estimate in Surrey | Aval Projects",
                 "Planning a new home in Surrey or Langley? Tell us about your lot and budget and we'll call you within one business day. Free, no obligation.",
                 pre, "contact/") + header("contact", pre) + body + footer(pre))


def page_thanks():
    pre = "../"
    body = f"""
<section class="thanks"><div class="wrap" style="display:grid;gap:18px"><span class="rule"></span><h1>Thank you</h1>
<p class="lede">We've got your details. A member of the Aval Projects team will call you within one business day. If it's urgent, call us at <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
<a class="btn arrow" href="{pre}projects/" style="justify-self:start">Browse our projects</a></div></section>"""
    h = head("Thank You | Aval Projects", "Your estimate request was received.", pre, "thank-you/").replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    return h + header("", pre) + body + footer(pre)


def page_404():
    pre = "/"
    body = f"""
<section class="thanks"><div class="wrap" style="display:grid;gap:18px"><span class="rule"></span><h1>Page not found</h1>
<p class="lede">That page has moved or no longer exists.</p><a class="btn arrow" href="/" style="justify-self:start">Go to the home page</a></div></section>"""
    h = head("Page Not Found | Aval Projects", "This page could not be found.", pre, "404.html").replace("<head>", '<head>\n<meta name="robots" content="noindex">', 1)
    return h + header("", pre) + body + footer(pre)


# ---------------------------------------------------------------- write
def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    pages = {
        "index.html": page_home(),
        "projects/index.html": page_projects(),
        "gallery/index.html": page_gallery(),
        "design-build/index.html": page_design_build(),
        "about/index.html": page_about(),
        "contact/index.html": page_contact(),
        "thank-you/index.html": page_thanks(),
        "404.html": page_404(),
    }
    for p in PROJECTS:
        pages[f"projects/{p['id']}/index.html"] = page_project(p)
    for rel, text in pages.items():
        write(rel, text)
    today = datetime.date.today().isoformat()
    locs = [rel[:-len("index.html")] for rel in pages if rel.endswith("index.html") and not rel.startswith("thank-you")]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
          "".join(f"  <url><loc>{SITE_URL}/{l}</loc><lastmod>{today}</lastmod></url>\n" for l in locs) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"Built {len(pages)} pages")


if __name__ == "__main__":
    main()

"""Static site generator for adasecho.com. Run: python3 build.py [GA_ID]"""
import json, os, shutil, sys, html
from content import *
from content_dec24 import GUIDE_DISCLAIMER
from shops import SHOPS, AS_OF
from news import NEWS
from email.utils import format_datetime
import datetime as _dt

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
GA_ID = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GA_ID", "G-SQHMKN0FNX")
if GA_ID in ("", "G-B8SKQ9HHPZ"):
    GA_ID = "G-SQHMKN0FNX"  # ADAS Echo GA4 stream measurement ID
U = SITE["url"]
TODAY = "2026-12-14"
def nice_date(d):
    import datetime
    x = datetime.date.fromisoformat(d)
    return x.strftime("%B ") + str(x.day) + x.strftime(", %Y")
PAGES = []  # (path, priority)

LOGO = """<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="8" cy="20" r="4" fill="currentColor"/><path d="M15 11a13 13 0 0 1 0 18" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M22 5a21 21 0 0 1 0 30" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" opacity=".65"/><path d="M29 1a28 28 0 0 1 0 38" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" opacity=".35"/></svg>"""

CSS = """
:root{--ink:#0f1b2d;--muted:#55627a;--line:#dfe5ee;--bg:#ffffff;--soft:#f3f6fa;--accent:#0b6bcb;--accent-d:#08508f;--ok:#0f7a4f}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
a{color:var(--accent)}a:hover{color:var(--accent-d)}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header.site{border-bottom:1px solid var(--line);background:#fff;position:sticky;top:0;z-index:10}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:800;font-size:20px;letter-spacing:-.3px}
.logo-mark{width:30px;height:30px;color:var(--accent)}
nav.main{display:flex;gap:20px;align-items:center;font-size:15px}
nav.main a{color:var(--ink);text-decoration:none}nav.main a:hover{color:var(--accent)}
.btn{display:inline-block;background:var(--accent);color:#fff!important;text-decoration:none;padding:12px 20px;border-radius:8px;font-weight:600;border:0;font-size:16px;cursor:pointer}
.btn:hover{background:var(--accent-d)}.btn.sm{padding:8px 14px;font-size:15px}
.btn.ghost{background:transparent;color:var(--accent)!important;border:2px solid var(--accent)}
.menu-toggle{display:none;background:none;border:0;font-size:26px;color:var(--ink)}
@media(max-width:820px){nav.main{display:none;position:absolute;top:64px;left:0;right:0;background:#fff;flex-direction:column;padding:16px 20px;border-bottom:1px solid var(--line);align-items:flex-start}nav.main.open{display:flex}.menu-toggle{display:block}}
.hero{background:linear-gradient(180deg,var(--soft),#fff);padding:64px 0 40px}
.hero h1{font-size:44px;line-height:1.1;margin:0 0 16px;letter-spacing:-1px;max-width:760px}
.hero p.lead{font-size:20px;color:var(--muted);max-width:680px;margin:0 0 24px}
.hero .actions{display:flex;gap:12px;flex-wrap:wrap}
@media(max-width:600px){.hero h1{font-size:32px}.hero p.lead{font-size:18px}}
main section{padding:36px 0}
h1{font-size:38px;line-height:1.15;letter-spacing:-.6px;margin:8px 0 14px}
h2{font-size:26px;line-height:1.25;margin:32px 0 10px;letter-spacing:-.3px}
h3{font-size:19px;margin:20px 0 6px}
.page-head{padding-top:36px;padding-bottom:8px}.page-head p.lead{font-size:19px;color:var(--muted);max-width:720px}
.crumbs{font-size:14px;color:var(--muted)}.crumbs a{color:var(--muted)}
.content{max-width:760px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{border:1px solid var(--line);border-radius:12px;padding:20px;background:#fff;text-decoration:none;color:var(--ink);display:block}
a.card:hover{border-color:var(--accent);box-shadow:0 4px 18px rgba(11,107,203,.08)}
.card h3{margin:0 0 6px}.card p{margin:0;color:var(--muted);font-size:15px}
ul.checks{list-style:none;padding:0}ul.checks li{padding-left:28px;position:relative;margin:8px 0}
ul.checks li:before{content:"";position:absolute;left:4px;top:9px;width:12px;height:7px;border-left:2.5px solid var(--ok);border-bottom:2.5px solid var(--ok);transform:rotate(-45deg)}
.cta{background:var(--ink);color:#fff;border-radius:14px;padding:32px;margin:40px 0}
.cta h2{margin-top:0;color:#fff}.cta p{color:#cfd8e6;max-width:640px}
.figure{border:1px solid var(--line);border-radius:12px;padding:12px;background:#fff;margin:20px 0}
.figure img{width:100%;height:auto;display:block}
.figure figcaption{font-size:14px;color:var(--muted);padding:6px 4px 0}
.steps{counter-reset:s;list-style:none;padding:0}.steps li{counter-increment:s;position:relative;padding-left:44px;margin:14px 0}
.steps li:before{content:counter(s);position:absolute;left:0;top:0;width:30px;height:30px;border-radius:50%;background:var(--accent);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:15px}
details{border:1px solid var(--line);border-radius:10px;padding:12px 16px;margin:10px 0}
summary{font-weight:600;cursor:pointer}
table.shops{width:100%;border-collapse:collapse;font-size:15px}
table.shops th,table.shops td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line);vertical-align:top}
table.shops th{font-size:13px;text-transform:uppercase;letter-spacing:.4px;color:var(--muted)}
@media(max-width:700px){table.shops thead{display:none}table.shops tr{display:block;border:1px solid var(--line);border-radius:10px;margin:10px 0;padding:6px}table.shops td{display:block;border:0;padding:4px 8px}table.shops td[data-label]:before{content:attr(data-label)": ";font-weight:600;color:var(--muted)}}
.note{font-size:14px;color:var(--muted)}
form.book{display:grid;gap:14px;max-width:640px}
form.book label{font-weight:600;font-size:15px;display:block;margin-bottom:4px}
form.book input,form.book select,form.book textarea{width:100%;padding:11px 12px;border:1px solid #c7d0dc;border-radius:8px;font:inherit}
.req{color:#c0392b;font-weight:700}form.book .invalid{border-color:#c0392b;background:#fdf3f2}.formmsg{font-weight:600;margin:0}.formmsg.ok{color:var(--ok)}.formmsg.err{color:#c0392b}form.book .row{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:600px){form.book .row{grid-template-columns:1fr}}
.pill{display:inline-block;background:var(--soft);border:1px solid var(--line);border-radius:999px;padding:3px 10px;font-size:13px;margin:2px 4px 2px 0;color:var(--muted)}
.callout{background:var(--soft);border:1px solid var(--line);border-left:4px solid var(--accent,#0b6);border-radius:8px;padding:14px 16px;margin:18px 0}
.steps li{margin:6px 0}
.meta{font-size:14px;color:var(--muted);margin:-4px 0 18px}.tag{display:inline-block;background:#e8f1fb;color:var(--accent-d);border-radius:4px;padding:1px 8px;font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:.4px;margin-right:8px}ol.sources{font-size:14px;color:var(--muted);padding-left:20px}ol.sources li{margin:6px 0}ol.sources a{word-break:break-word}.newslist .card .meta{margin:0 0 6px}footer.site{border-top:1px solid var(--line);margin-top:56px;padding:36px 0;font-size:15px;color:var(--muted);background:var(--soft)}
footer.site .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:20px}
footer.site h4{margin:0 0 8px;color:var(--ink);font-size:15px}footer.site a{color:var(--muted);text-decoration:none;display:block;margin:4px 0}footer.site a:hover{color:var(--accent)}
"""

NAV = [("/technicians/", "Grow your business"), ("/body-shops/", "For body shops"), ("/services/", "Services"), ("/locations/", "Areas"), ("/guides/", "Guides"), ("/pricing/", "Pricing")]


def ga_tag():
    if not GA_ID:
        return ""
    return f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>"""


def org_schema():
    return {
        "@type": "Organization",
        "@id": U + "/#business",
        "name": SITE["name"],
        "url": U + "/",
        "email": SITE["email"],
        "logo": U + "/icon-512.png",
        "description": "ADAS Echo connects drivers, body shops and glass shops with independent ADAS calibration technicians, and publishes guides, prices and a used equipment marketplace.",
        "areaServed": {"@type": "Country", "name": "United States"},
    }


def crumbs_schema(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": U + p} for i, (n, p) in enumerate(trail)]}


def page(path, title, desc, body, trail=None, extra_schema=None, priority="0.6", h1_in_body=False):
    """Write one page. path like '/services/radar-calibration/'."""
    graph = [org_schema(), {"@type": "WebPage", "@id": U + path, "url": U + path, "name": title, "description": desc,
                             "isPartOf": {"@type": "WebSite", "url": U + "/", "name": SITE["name"]}}]
    if trail:
        graph.append(crumbs_schema([("Home", "/")] + trail))
    if extra_schema:
        graph.extend(extra_schema)
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    crumbs = ""
    if trail:
        parts = ['<a href="/">Home</a>'] + [f'<a href="{p}">{html.escape(n)}</a>' for n, p in trail[:-1]] + [html.escape(trail[-1][0])]
        crumbs = '<div class="crumbs">' + " / ".join(parts) + "</div>"
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    full_title = title if SITE["name"] in title else f"{title} | {SITE['name']}"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{U}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{SITE['name']}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{U}{path}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
<link rel="alternate" type="application/rss+xml" title="ADAS Echo News" href="/news/feed.xml">
{ga_tag()}
<script type="application/ld+json">{schema}</script>
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="/">{LOGO}<span>ADAS Echo</span></a>
<button class="menu-toggle" aria-label="Menu" onclick="document.querySelector('nav.main').classList.toggle('open')">&#9776;</button>
<nav class="main">{nav}<a class="btn sm" href="/book/">Request a calibration</a></nav>
</div></header>
<main>
{('<div class="wrap page-head">' + crumbs + '</div>') if crumbs and not h1_in_body else ''}
{body}
</main>
<footer class="site"><div class="wrap cols">
<div><a class="brand" href="/" style="margin-bottom:8px">{LOGO}<span>ADAS Echo</span></a><p>ADAS Echo helps calibration businesses start and grow, and helps drivers and shops find them.</p><a href="mailto:{SITE['email']}">{SITE['email']}</a></div>
<div><h4>Services</h4>{''.join(f'<a href="/services/{s["slug"]}/">{s["title"]}</a>' for s in SERVICES)}</div>
<div><h4>Areas</h4>{''.join(f'<a href="/{c["slug"]}/">ADAS calibration {c["name"]}, {c["state"]}</a>' for c in NATIONAL_CITIES)}<a href="/locations/">North Carolina and all cities</a></div>
<div><h4>Resources</h4><a href="/body-shops/">For body shops</a><a href="/glass-partners/">Glass shop partners</a><a href="/insurance/">Insurance and documentation</a><a href="/guides/">Guides</a><a href="/news/">News and recalls</a><a href="/warning-lights/">Warning lights</a><a href="/makes/">By make</a><a href="/shops/">Body shop directory</a><a href="/calibration-checker/">Calibration checker</a><a href="/guides/adas-statistics/">ADAS statistics</a><a href="/mobile-adas-calibration/">Mobile ADAS calibration</a><a href="/used-adas-equipment/">Used ADAS equipment</a><a href="/sell-adas-equipment/">Sell ADAS equipment</a><a href="/technicians/">Grow your calibration business</a><a href="/advertise/">Partner with ADAS Echo</a><a href="/partners/">Become a partner technician</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></div>
</div><div class="wrap note" style="margin-top:20px">&copy; 2026 ADAS Echo. ADAS Echo connects drivers and shops with independent calibration technicians and is not affiliated with, authorized by or endorsed by any vehicle manufacturer. Vehicle, system and company names are trademarks of their respective owners and are used only to describe the vehicles and systems we work on. ADAS Echo may receive a referral fee from calibration partners when we connect you with them. It doesn't change what you pay. Information on this site is general and may contain mistakes or be out of date. Always confirm with your owner's manual, the automaker or a qualified technician. ADAS Echo isn't responsible for errors or for decisions made based on this site.</div></footer>
</body></html>"""
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(doc)
    PAGES.append((path, priority))


def wrap(inner):
    return f'<div class="wrap">{inner}</div>'


def faq_block(faqs):
    items = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faqs)
    schema = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    return f"<h2>Frequently asked questions</h2>{items}", schema


def cards(items):
    return '<div class="grid">' + "".join(f'<a class="card" href="{h}"><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p></a>' for h, t, d in items) + "</div>"


def figure(svg, alt):
    return f'<figure class="figure"><img src="/img/{svg}" alt="{html.escape(alt)}" width="800" height="640" loading="lazy"><figcaption>{html.escape(alt)}</figcaption></figure>'


# ============================================================== build
def build():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "img"))
    for f in os.listdir(os.path.join(ROOT, "src")):
        if f.endswith(".svg") and f != "icon.svg":
            shutil.copy(os.path.join(ROOT, "src", f), os.path.join(OUT, "img", f))
    with open(os.path.join(OUT, "styles.css"), "w") as f:
        f.write(CSS.strip())
    logo_file = LOGO.replace('class="logo-mark" ', 'xmlns="http://www.w3.org/2000/svg" width="40" height="40" ').replace("currentColor", "#0b6bcb")
    with open(os.path.join(OUT, "logo.svg"), "w") as f:
        f.write(logo_file)
    shutil.copy(os.path.join(ROOT, "src", "icon.svg"), os.path.join(OUT, "favicon.svg"))
    for src, dst in (("favicon.ico", "favicon.ico"), ("apple-touch-icon.png", "apple-touch-icon.png"), ("icon-512.png", "icon-512.png")):
        shutil.copy(os.path.join(ROOT, "src", src), os.path.join(OUT, dst))

    # ---------- home
    svc_cards = cards([(f"/services/{s['slug']}/", s["title"], s["desc"]) for s in SERVICES])
    faq_html, faq_schema = faq_block(FAQ_HOME)
    city_cards = cards([(f"/{c['slug']}/", f"ADAS calibration in {c['name']}, {c['state']}", c["note"]) for c in NATIONAL_CITIES] + [("/locations/", "North Carolina", "Chapel Hill, Durham, Raleigh, Cary, Asheville and more.")])
    learn_cards = cards([(f"/guides/{g['slug']}/", g["title"], g["desc"]) for g in GUIDES if g["slug"] in ("adas-calibration-cost", "static-vs-dynamic-calibration", "how-long-does-calibration-take", "adas-statistics", "fmvss-127-explained", "start-adas-calibration-business")])
    home = f"""
<section class="hero"><div class="wrap">
<h1>Find ADAS calibration near you</h1>
<p class="lead">ADAS Echo connects drivers, body shops and glass shops with independent calibration technicians, and explains what your car needs, what it costs and why.</p>
<div class="actions"><a class="btn" href="/book/">Find a technician</a><a class="btn ghost" href="/calibration-checker/">Does my car need calibration?</a></div>
<p class="growbar" style="margin-top:16px;padding:12px 16px;border-radius:8px;background:#fff;border:2px solid var(--accent);max-width:760px"><strong>Run a calibration business?</strong> We help calibration businesses get more shop accounts and calls with Google, SEO, AI search and ads. <a class="btn" style="margin-left:8px" href="/technicians/#get-help">Grow your business</a></p>
</div></section>
{wrap(f'''
<section><h2>How can we help?</h2>
<div class="grid">
<a class="card" href="/technicians/"><h3>I run a calibration business</h3><p>Get marketing help to win more shop accounts and calls, plus guides on pricing, equipment, insurance and selling.</p></a>
<a class="card" href="/calibration-checker/"><h3>I'm a driver</h3><p>A warning light, a new windshield or a recent repair? Check what your car needs, then get connected with a technician near you.</p></a>
<a class="card" href="/body-shops/"><h3>I run a body or glass shop</h3><p>Sublet calibrations to a mobile technician who works in your bay and leaves the OEM procedure, scans and report for the invoice.</p></a>
<a class="card" href="/used-adas-equipment/"><h3>I'm buying or selling equipment</h3><p>Find used calibration frames, targets and scan tools, or sell what you've outgrown.</p></a>
</div><p>Starting out? Read <a href="/guides/start-adas-calibration-business/">how to start a calibration business</a> or see <a href="/used-adas-equipment/prices/">what used equipment sells for</a>.</p><div>
</div></section>
<section><h2>How it works</h2>
<ol class="steps"><li><strong>Tell us about the car and where it is.</strong> The vehicle, what was repaired and your city.</li>
<li><strong>We connect you with a technician nearby,</strong> either a network partner or a highly rated local provider we contact on your behalf, usually within one business day.</li>
<li><strong>The technician calibrates to the automaker's procedure</strong> and provides the OEM procedure, scans and calibration report.</li>
<li><strong>You pay the technician directly.</strong> ADAS Echo may receive a referral fee. It doesn't change what you pay.</li></ol></section>
<section class="cta"><h2>Run a calibration business?</h2><p>Marketing help for calibration businesses: shop and MSO accounts, Google Business Profile, websites, SEO, AI search and Google Ads, plus guides on pricing, insurance and growth.</p><a class="btn" href="/technicians/#get-help">Grow your business</a> <a class="btn ghost" href="/advertise/">Equipment or software company?</a></section>
<section><h2>Find calibration by city</h2>
{city_cards}
</section>
<section><h2>Learn about ADAS calibration</h2>
{learn_cards}
<p><a href="/guides/">All guides</a> &middot; <a href="/warning-lights/">Warning lights</a> &middot; <a href="/makes/">By make</a> &middot; <a href="/news/">News and recalls</a></p></section>
<section><h2>What can be calibrated</h2>{svc_cards}</section>
<section class="content">{faq_html}</section>
{BOOK_CTA}''')}"""
    page("/", "ADAS Echo | Find ADAS Calibration Near You", "Find ADAS calibration technicians near you for windshield cameras, radar, blind spot and 360 cameras. Guides, prices, a calibration checker and used equipment.", home, extra_schema=[faq_schema], priority="1.0")

    # ---------- body shops
    body = wrap(f"""<h1>ADAS calibration for body shops</h1>
<p class="lead">Keep the car in your bay and the calibration on your invoice. A calibration technician from our network brings the equipment, follows the OEM procedure and hands you documentation the insurer accepts.</p>
<h2>How the sublet works</h2>
<ol class="steps"><li>Send the VIN and the repair lines. We match you with a technician who confirms which calibrations the automaker requires.</li>
<li>Write the calibration as a sublet on your estimate with the OEM procedure attached.</li>
<li>The technician schedules for when the repair is done and calibrates at your shop.</li>
<li>You get the reports, bill the insurer and pay the technician directly.</li></ol>
<h2>What you get on every job</h2>{DOCS_LIST}
<h2>What the technician needs from your shop</h2>
<ul><li>A level area with room in front of the car (the technician will check before coming)</li><li>Repairs finished, including alignment if the procedure requires it</li><li>Tires at spec pressure, a reasonable fuel level and the car empty</li></ul>
<h2>Systems covered</h2>
<p>{''.join(f'<a class="pill" href="/services/{s["slug"]}/">{s["title"]}</a>' for s in SERVICES)}</p>
<h2>Guides for shops</h2>
{cards([(f"/guides/{g['slug']}/", g['title'], g['desc']) for g in GUIDES if g['slug'] in ('sublet-calibration-guide','insurance-documentation-checklist','mobile-vs-shop-calibration')])}
{BOOK_CTA}""")
    page("/body-shops/", "Mobile ADAS Calibration for Body Shops", "Sublet ADAS calibration to a mobile calibration technician near you. OEM procedures, pre and post scans and calibration reports on every job.", body, trail=[("For body shops", "/body-shops/")], priority="0.9")

    # ---------- book
    opts = "".join(f"<option>{c}</option>" for c in SITE["area"] + SITE["area_wnc"] + ["Other"])
    body = wrap(f"""<h1>Request a calibration</h1>
<p class="lead">Send the details and we'll usually connect you with a calibration technician near you within one business day.</p>
<form class="book" id="book" onsubmit="return sendReq(event)" novalidate>
<p class="note"><span class="req">*</span> Required</p>
<div class="row"><div><label for="n">Your name <span class="req">*</span></label><input id="n" name="name" autocomplete="name" required></div><div><label for="s">Shop or company</label><input id="s" name="shop" autocomplete="organization"></div></div>
<div class="row"><div><label for="p">Phone <span class="req">*</span></label><input id="p" name="phone" type="tel" autocomplete="tel" required></div><div><label for="e">Email <span class="req">*</span></label><input id="e" name="email" type="email" autocomplete="email" required></div></div>
<div class="row"><div><label for="v">VIN</label><input id="v" name="vin" maxlength="17" placeholder="17 characters"></div><div><label for="y">Year, make, model</label><input id="y" name="vehicle"></div></div>
<div><label for="r">What was repaired? <span class="req">*</span></label><select id="r" name="repair" required><option value="">Choose one</option><option>Windshield replacement</option><option>Front bumper / grille</option><option>Rear bumper / quarter panel</option><option>Side mirror</option><option>Wheel alignment</option><option>Collision, multiple areas</option><option>Warning light / not sure</option></select></div>
<div class="row"><div><label for="c">City and state</label><input id="c" name="city" autocomplete="address-level2" placeholder="e.g. Charlotte, NC"></div><div><label for="w">When is the car ready?</label><input id="w" name="ready" placeholder="e.g. Thursday afternoon"></div></div>
<div><label for="m">Anything else?</label><textarea id="m" name="message" rows="4"></textarea></div>
<div><label class="chk" for="bcons" style="display:flex;gap:8px;align-items:flex-start;font-weight:normal"><input type="checkbox" id="bcons" required style="width:auto;margin-top:4px"> <span>I agree that ADAS Echo can share my name, contact details and vehicle information with calibration providers for this request. I understand that providers are independent businesses and that ADAS Echo doesn't perform or guarantee their work and isn't responsible for the results, and that ADAS Echo may decline any request, as described in the <a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms</a>. <span class="req">*</span></span></label></div>
<input type="text" name="_honey" id="hp" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="sb" type="submit">Send request</button></div>
<p class="note">Some requests are handled by partner technicians. ADAS Echo may earn a referral fee from them. It doesn't change what you pay.</p>
<p class="formmsg" id="fm" role="status" aria-live="polite"></p>
<p class="note">Prefer email? Write to <a href="mailto:{SITE['email']}">{SITE['email']}</a>.</p>
</form>
<script>
function sendReq(e){{e.preventDefault();var f=document.getElementById('book'),m=document.getElementById('fm'),b=document.getElementById('sb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){{return !x.checkValidity()}});
f.querySelectorAll('.invalid').forEach(function(x){{x.classList.remove('invalid')}});
if(bad.length){{bad.forEach(function(x){{x.classList.add('invalid')}});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in your name, phone, a valid email and what was repaired, and tick the consent box.';return false}}
var g=function(i){{return document.getElementById(i).value}};
var d={{consent:(document.getElementById('bcons').checked?'yes':'no'),consent_text:'I agree that ADAS Echo can share my name, contact details and vehicle information with calibration providers for this request. I understand that providers are independent businesses and that ADAS Echo does not perform or guarantee their work and is not responsible for the results, as described in the Privacy Policy and Terms.',consent_version:'v3 (2026-12-22)',consent_page:location.href,consent_time:new Date().toISOString(),name:g('n'),shop:g('s'),phone:g('p'),email:g('e'),vin:g('v'),vehicle:g('y'),repair:g('r'),city:g('c'),ready:g('w'),message:g('m'),_honey:g('hp'),
_subject:'Calibration request - '+(g('y')||g('n')),_replyto:g('e'),_template:'table',_captcha:'false'}};
d._autoresponse='Thanks for your calibration request. We got it, and if we can connect you with a calibration technician near you, we usually reply within one business day. To add anything, email requests@adasecho.com. ADAS Echo';b.disabled=true;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec',{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify(d)}})
.then(function(r){{return r.json().then(function(j){{return [r.ok,j]}})}}).then(function(x){{if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{{method:'book_form'}});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, your request is in. We usually reply within one business day.'}})
.catch(function(){{b.disabled=false;b.textContent='Send request';m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or try again.'}});return false}}
</script>""")
    page("/book/", "Request an ADAS Calibration", "Request ADAS calibration near you. Send the vehicle and what was repaired and we'll usually connect you with a calibration technician within one business day.", body, trail=[("Request a calibration", "/book/")], priority="0.9")

    # ---------- mobile ADAS calibration lead page
    mopts = "".join(f"<option>{c}</option>" for c in SITE["area"] + SITE["area_wnc"] + ["Other"])
    mfaq = faq_block([
        ("What is mobile ADAS calibration?", "A calibration done at your location, usually the body shop, glass shop or alignment shop that repaired the car, instead of driving the car to a dealer."),
        ("Who does the calibration?", "Your request goes to ADAS Echo, and the job is done by a qualified technician in our partner network who covers your area. ADAS Echo may earn a referral fee. It doesn't change what you pay."),
        ("How much does mobile ADAS calibration cost?", "Most single calibrations in North Carolina run about $250 to $500. Mobile service often saves the cost and time of taking the car to a dealer."),
        ("Can drivers request mobile calibration, or only shops?", "Both. Most calibrations are done at the shop that did the repair, so drivers usually get the best result by asking their shop to request it."),
    ])
    body = wrap(f"""<div class="content"><h1>Mobile ADAS calibration near you</h1>
<p class="lead">Need a camera or radar calibrated without taking the car to a dealer? Tell us about the car and we'll connect you with a qualified mobile calibration technician in our network who comes to your shop.</p>
<h2>How it works</h2>
<ol><li>Send the request below with the vehicle, what was repaired and where the car is.</li>
<li>We match it with a technician who serves your area, usually within one business day.</li>
<li>The technician calibrates the car at your location to the automaker's procedure, with pre and post scans and a calibration report.</li></ol>
<p class="note">ADAS Echo connects you with technicians in our partner network. Partners are independent businesses that do the work and bill you directly, and ADAS Echo may earn a referral fee from them. It doesn't change what you pay.</p>
<h2>What can be calibrated on site</h2>
<p>{''.join(f'<a class="pill" href="/services/{sv["slug"]}/">{sv["title"]}</a>' for sv in SERVICES)}</p>
<h2>Good for</h2>
<ul><li><strong>Body shops:</strong> keep the car in your bay and skip the dealer sublet. See <a href="/guides/sublet-calibration-guide/">sublet guide</a>.</li>
<li><strong>Glass shops:</strong> camera calibration after windshield replacement.</li>
<li><strong>Drivers:</strong> a warning light after a repair, or a shop that doesn't calibrate.</li></ul>
<p>Prices: see the <a href="/guides/adas-calibration-cost/">2027 cost guide</a>. Areas: <a href="/locations/">Triangle</a> and <a href="/western-nc/">Western NC</a>.</p></div>
<form class="book" id="mf" onsubmit="return sendMobile(event)" novalidate>
<h2>Request a mobile calibration</h2>
<p class="note"><span class="req">*</span> Required</p>
<div class="row"><div><label for="mn">Your name <span class="req">*</span></label><input id="mn" name="name" autocomplete="name" required></div><div><label for="ms">Shop or company</label><input id="ms" name="shop" autocomplete="organization"></div></div>
<div class="row"><div><label for="mp">Phone <span class="req">*</span></label><input id="mp" name="phone" type="tel" autocomplete="tel" required></div><div><label for="me">Email <span class="req">*</span></label><input id="me" name="email" type="email" autocomplete="email" required></div></div>
<div class="row"><div><label for="mv">Year, make, model</label><input id="mv" name="vehicle"></div><div><label for="mc">City and state</label><input id="mc" name="city" autocomplete="address-level2" placeholder="e.g. Atlanta, GA"></div></div>
<div><label for="mr">What was repaired or what's the warning?</label><textarea id="mr" name="details" rows="3"></textarea></div>
<div><label class="chk" for="mcons" style="display:flex;gap:8px;align-items:flex-start;font-weight:normal"><input type="checkbox" id="mcons" required style="width:auto;margin-top:4px"> <span>I agree that ADAS Echo can share my name, contact details and vehicle information with calibration providers for this request. I understand that providers are independent businesses and that ADAS Echo doesn't perform or guarantee their work and isn't responsible for the results, and that ADAS Echo may decline any request, as described in the <a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms</a>. <span class="req">*</span></span></label></div>
<input type="text" name="_honey" id="mhp" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="msb" type="submit">Request mobile calibration</button></div>
<p class="formmsg" id="mfm" role="status" aria-live="polite"></p>
</form>
{mfaq[0]}
<script>
function sendMobile(e){{e.preventDefault();var f=document.getElementById('mf'),m=document.getElementById('mfm'),b=document.getElementById('msb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){{return !x.checkValidity()}});
f.querySelectorAll('.invalid').forEach(function(x){{x.classList.remove('invalid')}});
if(bad.length){{bad.forEach(function(x){{x.classList.add('invalid')}});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in your name, phone and a valid email, and tick the consent box.';return false}}
var g=function(i){{return document.getElementById(i).value}};
var d={{consent:(document.getElementById('mcons').checked?'yes':'no'),consent_text:'I agree that ADAS Echo can share my name, contact details and vehicle information with calibration providers for this request. I understand that providers are independent businesses and that ADAS Echo does not perform or guarantee their work and is not responsible for the results, as described in the Privacy Policy and Terms.',consent_version:'v3 (2026-12-22)',consent_page:location.href,consent_time:new Date().toISOString(),name:g('mn'),shop:g('ms'),phone:g('mp'),email:g('me'),vehicle:g('mv'),city:g('mc'),details:g('mr'),_honey:g('mhp'),
_subject:'Mobile calibration request - '+(g('mv')||g('mn'))+' ('+g('mc')+')',_replyto:g('me'),_template:'table',_captcha:'false'}};
d._autoresponse='Thanks for your calibration request. We got it, and if we can connect you with a calibration technician near you, we usually reply within one business day. To add anything, email requests@adasecho.com. ADAS Echo';b.disabled=true;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec',{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify(d)}})
.then(function(r){{return r.json().then(function(j){{return [r.ok,j]}})}}).then(function(x){{if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{{method:'mobile_form'}});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, your request is in. We usually reply within one business day.'}})
.catch(function(){{b.disabled=false;b.textContent='Request mobile calibration';m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or try again.'}});return false}}
</script>""")
    page("/mobile-adas-calibration/", "Mobile ADAS Calibration in the Triangle and Western NC", "Request mobile ADAS calibration at your shop in Raleigh, Durham, Chapel Hill, Cary, Asheville and Western NC. We connect you with a qualified technician in our network.", body, trail=[("Mobile ADAS calibration", "/mobile-adas-calibration/")], extra_schema=[mfaq[1]], priority="0.9")

    # ---------- calibration checker
    cmakes = ["Acura","Audi","BMW","Buick","Cadillac","Chevrolet","Chrysler","Dodge","Ford","Genesis","GMC","Honda","Hyundai","Infiniti","Jeep","Kia","Lexus","Lincoln","Mazda","Mercedes-Benz","Nissan","Ram","Subaru","Tesla","Toyota","Volkswagen","Volvo","Other"]
    cyears = [str(y) for y in range(2027, 2011, -1)] + ["2011 or older"]
    repairs = [("ws","Windshield replacement"),("fb","Front bumper, grille or emblem removed or replaced"),("fh","Minor front-end hit"),("rb","Rear bumper removed or replaced"),("rh","Minor rear hit"),
               ("mi","Side mirror replaced"),("al","Wheel alignment"),("su","Suspension work, lift or new tire size"),("ab","Airbag deployment or major collision"),("ba","Battery replaced or disconnected")]
    rbox = "".join(f'<label class="chk"><input type="checkbox" value="{k}"> {v}</label>' for k, v in repairs)
    cfaq = faq_block([
        ("Does every car need calibration after a windshield replacement?", "Most cars with a forward camera behind the windshield do. That includes nearly every car with lane keep assist or automatic emergency braking. Older cars without these systems don't."),
        ("How accurate is this checker?", "It gives the calibrations most commonly required for each repair. Requirements vary by model, year, trim and options, so the only reliable answer comes from the automaker's procedure for the specific VIN."),
        ("Does an alignment really need a calibration?", "Some automakers require a camera or radar calibration after an alignment, and many require a steering angle sensor reset. It depends on the make and model."),
    ])
    body = wrap(f"""<div class="content"><h1>Does My Car Need ADAS Calibration?</h1>
<p class="lead">Pick the vehicle and the repair to see which driver assistance calibrations are most often required. It takes about 30 seconds.</p></div>
<form class="book" id="ck" onsubmit="return runCheck(event)">
<div class="row"><div><label for="cm">Make</label><select id="cm">{"".join(f"<option>{m}</option>" for m in cmakes)}</select></div>
<div><label for="cy">Model year</label><select id="cy">{"".join(f"<option>{y}</option>" for y in cyears)}</select></div></div>
<div><label>What was done to the car? (check all that apply)</label><div class="chks">{rbox}</div></div>
<div><button class="btn" type="submit">Check calibrations</button></div>
<div id="ckout" class="ckout" aria-live="polite"></div>
</form>
<div class="content">
<h2>How the checker works</h2>
<p>Each repair is matched to the sensors it usually disturbs: the windshield camera, front radar, rear blind spot radar, side and 360 cameras, parking sensors and the steering angle sensor. The model year shows how likely the car is to have those systems. Make notes cover well-known automaker requirements.</p>
<p>It's a starting point, not a final answer. Requirements change by model, trim and options, so confirm by VIN before you skip or schedule a calibration.</p>
{cfaq[0]}</div>
<style>.chks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:6px 18px;margin:8px 0 14px}}form.book label.chk{{display:flex;gap:8px;align-items:flex-start;font-weight:400;margin:0}}form.book .chk input{{width:auto;padding:0;margin-top:5px;flex:none}}.ckout{{margin-top:16px}}.ckout ul{{margin:8px 0 12px 20px}}.ckout .res{{border-left:4px solid currentColor;padding:4px 0 4px 14px}}</style>
<script>
var R={{ws:[["Forward camera (windshield camera) calibration","The camera mounts to the windshield, so most automakers require a calibration after replacement."]],
fb:[["Front radar calibration","The radar sits behind the bumper, grille or emblem. Removing or replacing them can change its aim."],["Front camera (360 view) and front parking sensor check","If equipped, sensors and cameras in the bumper or grille may need aiming or a function test."]],
fh:[["Front radar calibration","Even a minor hit can bend the radar bracket or knock the radar out of aim without visible damage."],["Forward camera check","If the hit moved the windshield or its frame, the camera may need calibration too."]],
rb:[["Blind spot radar calibration","The blind spot sensors sit behind the rear bumper corners. Bumper removal, brackets, filler and paint can all affect them."],["Rear camera and rear parking sensor check","Backup and 360 cameras and parking sensors may need aiming or a function test."]],
rh:[["Blind spot radar calibration","A rear hit can bend a sensor bracket or shift a sensor."],["Rear camera and parking sensor check","Check the backup camera image and parking sensors after the repair."]],
mi:[["Side camera (360 view) calibration","If the mirror has a camera, the 360 view system usually needs calibration after replacement."],["Blind spot indicator check","Confirm the mirror's blind spot indicator works."]],
al:[["Steering angle sensor reset","Most cars need it after an alignment."],["Forward camera and front radar check","Some automakers require calibration after an alignment because the sensors use the direction the car tracks as a reference."]],
su:[["Forward camera and front radar calibration","Ride height changes the angle the sensors see the road from."],["Steering angle sensor reset","Usually needed after suspension or steering work."]],
ab:[["Pre and post repair scans","Automakers call for scans after a collision to find every system that needs attention."],["Calibration of any sensor that was removed, replaced or in the damaged area","Cameras, radar and sensors near the impact usually need calibration."]],
ba:[["Steering angle sensor and system initialization","Some cars need a reset after the battery is disconnected."],["Driver assistance check","Warning messages after a battery change often clear with a drive, but some need a scan."]]}};
var M={{Subaru:"Subaru EyeSight uses a stereo camera pair behind the windshield. Subaru calls for EyeSight calibration after windshield replacement and certain other repairs, and recommends specific glass.",
Tesla:"Tesla cameras usually recalibrate themselves during a drive after service, but some repairs call for a service procedure. Check Tesla's guidance for the model.",
Honda:"Honda and Acura often call for a camera aiming check after a windshield replacement, an alignment or suspension work.",Acura:"Acura and Honda often call for a camera aiming check after a windshield replacement, an alignment or suspension work.",
Toyota:"Toyota and Lexus often require a camera calibration after windshield replacement and radar calibration after front bumper or radar work.",Lexus:"Lexus and Toyota often require a camera calibration after windshield replacement and radar calibration after front bumper or radar work.",
Nissan:"Nissan and Infiniti often call for camera and radar calibration after an alignment as well as after glass or bumper work.",Infiniti:"Infiniti and Nissan often call for camera and radar calibration after an alignment as well as after glass or bumper work."}};
function esc(t){{var d=document.createElement('div');d.textContent=t;return d.innerHTML}}
function runCheck(e){{e.preventDefault();var mk=document.getElementById('cm').value,yr=document.getElementById('cy').value,o=document.getElementById('ckout');
var sel=[].slice.call(document.querySelectorAll('#ck input[type=checkbox]:checked')).map(function(x){{return x.value}});
if(!sel.length){{o.innerHTML='<p class="formmsg err">Check at least one repair.</p>';return false}}
var y=parseInt(yr,10)||2011,seen={{}},items=[];sel.forEach(function(k){{R[k].forEach(function(r){{if(!seen[r[0]]){{seen[r[0]]=1;items.push(r)}}}})}});
var lk=y>=2020?'Most '+yr+' vehicles have at least some driver assistance systems, so these calibrations are likely.':(y>=2015?'Many '+yr+' vehicles have driver assistance systems, especially higher trims. Check what this car has.':'Driver assistance systems were less common on '+esc(yr)+' vehicles. If the car has no camera or radar systems, calibration may not be needed.');
var h='<div class="res"><h3>Likely calibrations for a '+esc(yr)+' '+esc(mk)+'</h3><p>'+lk+'</p><ul>'+items.map(function(r){{return '<li><strong>'+r[0]+'.</strong> '+r[1]+'</li>'}}).join('')+'</ul>';
if(M[mk])h+='<p><strong>'+esc(mk)+' note:</strong> '+M[mk]+'</p>';
h+='<p class="note">This is a general guide and may be wrong for a specific car. Confirm with the automaker&#39;s procedure for the VIN.</p><p><a class="btn" href="/book/">Send the VIN and we&#39;ll confirm</a></p></div>';
o.innerHTML=h;if(window.gtag)gtag('event','calibration_check',{{make:mk,year:yr,repairs:sel.join(',')}});return false}}
</script>""")
    page("/calibration-checker/", "Does My Car Need ADAS Calibration? Free Checker", "Free checker: pick your vehicle and the repair to see which ADAS calibrations are usually required after windshield replacement, bumper work, alignment and more.", body, trail=[("Calibration checker", "/calibration-checker/")], extra_schema=[cfaq[1]], priority="0.9")

    # ---------- used ADAS equipment (buy / sell)
    ufaq = faq_block([
        ("How does selling used ADAS equipment through ADAS Echo work?", "Send the details of your calibration equipment with the form. We list it without your contact details and introduce you to buyers who are a match. You and the buyer agree on price, payment and shipping directly."),
        ("Does ADAS Echo inspect or guarantee the equipment?", "No. Equipment is sold as-is by its owner. Buyers should check the condition of the frame and targets and confirm with the manufacturer that the software and registration can be transferred before paying."),
        ("Can ADAS calibration software be transferred to a new owner?", "It depends on the brand and model. Tablets and software are often registered to the original owner or tied to a specific frame, so the seller and buyer should confirm the transfer with the manufacturer or dealer first."),
        ("What should I look for in a used ADAS calibration system?", "A complete set of targets from the same brand, a straight frame, working lasers, a tablet with active software, and records of when it was bought. Mixing brands can cause calibration errors."),
        ("Is there a fee?", "Buyers pay nothing. Sellers pay a finder's fee only if the equipment sells to a buyer we introduced, and we confirm the fee in writing before anything is shared."),
    ])
    def uf(i, label, req=False, typ="text", ac=""):
        r = ' required' if req else ''
        star = ' <span class="req">*</span>' if req else ''
        a = f' autocomplete="{ac}"' if ac else ''
        return f'<div><label for="{i}">{label}{star}</label><input id="{i}" type="{typ}"{a}{r}></div>'
    def usel(i, label, opts, choose=False):
        first = '<option value="">Choose one</option>' if choose else ''
        req = ' required' if choose else ''
        star = ' <span class="req">*</span>' if choose else ''
        return f'<div><label for="{i}">{label}{star}</label><select id="{i}"{req}>{first}{"".join(f"<option>{o}</option>" for o in opts)}</select></div>'
    body = wrap(f"""<div class="content"><h1>Used ADAS Calibration Equipment: Buy or Sell</h1>
<p class="lead">Selling a calibration frame, targets or an ADAS scan tool you no longer use? Looking for a used system to start calibrating without paying full price? Tell us what you have or what you need, and we'll connect you with a match.</p>
<p><a class="btn" href="/sell-adas-equipment/">Sell your equipment</a> <a class="btn" href="/used-adas-equipment/prices/">See used prices</a></p>
<h2>How it works</h2>
<ol><li><strong>Sellers</strong> send the brand, model, what's included and an asking price. We list it without your contact details.</li>
<li><strong>Buyers</strong> tell us what they're looking for, their budget and whether they need a mobile or in-shop system.</li>
<li>When there's a match, we introduce you by email. You agree on price, payment and shipping directly.</li>
<li>Buyers pay nothing. Sellers pay a finder's fee only if it sells, confirmed in writing before listing.</li></ol>
<p class="note">Equipment is sold as-is by its owner. ADAS Echo doesn't inspect, own or warrant listed equipment and doesn't handle payment. Confirm with the manufacturer that software and registration can be transferred before you buy.</p>
<h2>Current listings</h2>
<p>New listings are added as sellers send them. Tell us what you're looking for below and we'll let you know when something matches.</p>
<h2>What sells and what to check</h2>
<ul><li><strong>Mobile kits</strong> (folding frame, forward camera targets, lasers): the most requested, since they fit in an SUV and work at any shop.</li>
<li><strong>All-systems in-shop frames</strong>: camera, radar, blind spot and 360 camera targets on one frame. These need a dedicated bay.</li>
<li><strong>Software and registration:</strong> tablets are often registered to the original owner or tied to one frame. Ask before you buy.</li>
<li><strong>Complete target sets:</strong> missing or mixed-brand targets limit what the system can calibrate.</li>
<li><strong>Condition:</strong> a bent frame, faded targets or weak lasers lead to failed calibrations.</li></ul>
<p>Starting out? See <a href="/guides/start-adas-calibration-business/">how to start an ADAS calibration business</a>, <a href="/guides/static-adas-calibration/">static calibration</a>, <a href="/guides/dynamic-adas-calibration/">dynamic calibration</a> and the <a href="/partners/">partner technician program</a>.</p></div>
<form class="book" id="usf" onsubmit="return sendUsed(event,'s')" novalidate>
<h2>Sell your equipment</h2>
<p class="note"><span class="req">*</span> Required. Photos can be emailed to <a href="mailto:{SITE['email']}">{SITE['email']}</a> after you send this.</p>
<div class="row">{uf('sn','Your name',True,ac='name')}{uf('sc','Shop or company',ac='organization')}</div>
<div class="row">{uf('sp','Phone',True,'tel','tel')}{uf('se','Email',True,'email','email')}</div>
<div class="row">{uf('sm','Brand and model',True)}{uf('sy','Year purchased')}</div>
<div><label for="si">What's included (frame, targets, tablet, lasers)</label><textarea id="si" rows="3"></textarea></div>
<div class="row">{usel('scd','Condition',['Like new','Good','Fair','Needs work'],True)}{usel('ssw','Software transferable?',['Not sure','Yes','No'])}</div>
<div class="row">{uf('sa','Asking price')}{uf('sl','City and state',True)}</div>
<input type="text" id="shp" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="ssb" type="submit">Send equipment details</button></div>
<p class="formmsg" id="sfm" role="status" aria-live="polite"></p>
</form>
<form class="book" id="ubf" onsubmit="return sendUsed(event,'b')" novalidate>
<h2>Looking for equipment</h2>
<p class="note"><span class="req">*</span> Required</p>
<div class="row">{uf('bn','Your name',True,ac='name')}{uf('bc','Shop or company',ac='organization')}</div>
<div class="row">{uf('bp','Phone',True,'tel','tel')}{uf('be','Email',True,'email','email')}</div>
<div class="row">{usel('bt','Type',['Mobile kit','In-shop frame','Targets only','Scan tool or tablet','Not sure'],True)}{uf('bb','Budget')}</div>
<div><label for="bw">What are you looking for? (brands, systems to calibrate)</label><textarea id="bw" rows="3"></textarea></div>
<div class="row">{uf('bl','City and state',True)}<div></div></div>
<input type="text" id="bhp" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="bsb" type="submit">Send what I'm looking for</button></div>
<p class="formmsg" id="bfm" role="status" aria-live="polite"></p>
</form>
{ufaq[0]}
<script>
function sendUsed(e,k){{e.preventDefault();var f=document.getElementById(k=='s'?'usf':'ubf'),m=document.getElementById(k+'fm'),b=document.getElementById(k+'sb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){{return !x.checkValidity()}});
f.querySelectorAll('.invalid').forEach(function(x){{x.classList.remove('invalid')}});
if(bad.length){{bad.forEach(function(x){{x.classList.add('invalid')}});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in the required fields with a valid email.';return false}}
var g=function(i){{return document.getElementById(i).value}},d;
if(k=='s'){{d={{type:'SELLING',name:g('sn'),company:g('sc'),phone:g('sp'),email:g('se'),equipment:g('sm'),year:g('sy'),included:g('si'),condition:g('scd'),software_transferable:g('ssw'),asking:g('sa'),location:g('sl'),_honey:g('shp'),_subject:'Used equipment - SELLING '+g('sm')+' ('+g('sl')+')'}}}}
else{{d={{type:'BUYING',name:g('bn'),company:g('bc'),phone:g('bp'),email:g('be'),looking_for:g('bt'),budget:g('bb'),details:g('bw'),location:g('bl'),_honey:g('bhp'),_subject:'Used equipment - BUYING '+g('bt')+' ('+g('bl')+')'}}}}
d._replyto=d.email;d._template='table';d._captcha='false';
d._autoresponse='Thanks for your used equipment request. We got it, and we’ll get back to you if we find a match. To add anything, email requests@adasecho.com. ADAS Echo';b.disabled=true;var bt=b.textContent;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec',{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify(d)}})
.then(function(r){{return r.json().then(function(j){{return [r.ok,j]}})}}).then(function(x){{if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{{method:k=='s'?'used_sell_form':'used_buy_form'}});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, it’s in. We usually reply within one business day.'}})
.catch(function(){{b.disabled=false;b.textContent=bt;m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or try again.'}});return false}}
</script>""")
    page("/used-adas-equipment/", "Used ADAS Calibration Equipment for Sale: Buy or Sell", "Buy or sell used ADAS calibration equipment: mobile kits, calibration frames, targets and scan tools. Tell us what you have or need and we'll connect you with a match.", body, trail=[("Used ADAS equipment", "/used-adas-equipment/")], extra_schema=[ufaq[1]], priority="0.8")

    # ---------- broker: shared seller form + script
    sell_form = f"""<form class="book" id="usf" onsubmit="return sendUsed(event,'s')" novalidate>
<h2>Tell us what you're selling</h2>
<p class="note"><span class="req">*</span> Required. Photos can be emailed to <a href="mailto:{SITE['email']}">{SITE['email']}</a> after you send this.</p>
<div class="row">{uf('sn','Your name',True,ac='name')}{uf('sc','Shop or company',ac='organization')}</div>
<div class="row">{uf('sp','Phone',True,'tel','tel')}{uf('se','Email',True,'email','email')}</div>
<div class="row">{uf('sm','Brand and model',True)}{uf('sy','Year purchased')}</div>
<div><label for="si">What's included (frame, targets, tablet, lasers)</label><textarea id="si" rows="3"></textarea></div>
<div class="row">{usel('scd','Condition',['Like new','Good','Fair','Needs work'],True)}{usel('ssw','Software transferable?',['Not sure','Yes','No'])}</div>
<div class="row">{uf('sa','Asking price')}{uf('sl','City and state',True)}</div>
<input type="text" id="shp" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="ssb" type="submit">Send equipment details</button></div>
<p class="formmsg" id="sfm" role="status" aria-live="polite"></p>
</form>"""
    used_js = f"""<script>
function sendUsed(e,k){{e.preventDefault();var f=document.getElementById(k=='s'?'usf':'ubf'),m=document.getElementById(k+'fm'),b=document.getElementById(k+'sb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){{return !x.checkValidity()}});
f.querySelectorAll('.invalid').forEach(function(x){{x.classList.remove('invalid')}});
if(bad.length){{bad.forEach(function(x){{x.classList.add('invalid')}});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in the required fields with a valid email.';return false}}
var g=function(i){{return document.getElementById(i).value}},d;
d={{type:'SELLING',name:g('sn'),company:g('sc'),phone:g('sp'),email:g('se'),equipment:g('sm'),year:g('sy'),included:g('si'),condition:g('scd'),software_transferable:g('ssw'),asking:g('sa'),location:g('sl'),_honey:g('shp'),_subject:'Used equipment - SELLING '+g('sm')+' ('+g('sl')+')'}};
d._replyto=d.email;d._template='table';d._captcha='false';
d._autoresponse='Thanks for your used equipment request. We got it, and we’ll get back to you if we find a match. To add anything, email requests@adasecho.com. ADAS Echo';b.disabled=true;var bt=b.textContent;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec',{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify(d)}})
.then(function(r){{return r.json().then(function(j){{return [r.ok,j]}})}}).then(function(x){{if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{{method:'used_sell_form'}});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, it\\'s in. We usually reply within one business day.'}})
.catch(function(){{b.disabled=false;b.textContent=bt;m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or try again.'}});return false}}
</script>"""

    # ---------- sell your ADAS equipment
    sfaq = faq_block([
        ("How do I sell used ADAS calibration equipment?", "Send the brand, model, what's included, condition and an asking price with the form, then email photos. We share the details with buyers who are looking for that kind of system and introduce you by email when there's a match."),
        ("What does it cost to sell through ADAS Echo?", "Nothing to list. Sellers pay a finder's fee only if the equipment sells to a buyer we introduced. We confirm the fee in writing before anything is shared with buyers."),
        ("Why not just sell it on eBay?", "You can. eBay charges most sellers 13.6% of the sale up to $7,500 in this category, and you handle the listing, questions and buyer screening yourself. We do the matching and you only pay if it sells."),
        ("Who pays for shipping or freight?", "The buyer and seller agree on that. Frames and target boards are bulky, so many sales are local pickups or freight on a pallet."),
        ("Can I sell a tablet whose software subscription has expired?", "Usually yes, but it's worth less. Tell us the software status, and confirm with the manufacturer whether the registration can be transferred to the new owner."),
        ("Do you buy equipment yourselves?", "No. ADAS Echo connects sellers and buyers. We don't buy, hold or ship equipment, and we don't handle payment."),
    ])
    body = wrap(f"""<div class="content"><h1>Sell Your Used ADAS Calibration Equipment</h1>
<p class="lead">Upgrading, closing a bay or sitting on a mobile kit you don't use? Tell us what you have. We match it with shops and technicians looking for used ADAS equipment, and you only pay a finder's fee if it sells.</p>
<h2>How it works</h2>
<ol><li><strong>Send the details</strong> with the form below, then email a few photos.</li>
<li><strong>We confirm the finder's fee in writing</strong> before your equipment is shared with anyone. No fee unless it sells.</li>
<li><strong>We share it with matching buyers</strong> without your contact details.</li>
<li><strong>When a buyer is interested, we introduce you by email.</strong> You agree on price, payment and pickup or freight directly.</li></ol>
<h2>What buyers are looking for</h2>
<ul><li><strong>Mobile kits:</strong> folding frames with forward camera targets and lasers that fit in an SUV.</li>
<li><strong>Complete in-shop frames</strong> with camera, radar, blind spot and 360 camera targets.</li>
<li><strong>Target sets</strong> that match the brand of the buyer's frame.</li>
<li><strong>ADAS scan tablets</strong>, especially with active software.</li></ul>
<h2>How to get the best price</h2>
<ul><li><strong>Photograph everything:</strong> the frame, each target, the tablet's software and subscription screen, lasers and cases.</li>
<li><strong>List serial numbers</strong> and the original purchase date. Keep the receipt handy.</li>
<li><strong>Check the software:</strong> ask the manufacturer or dealer whether the registration can transfer to a new owner. A transferable, active subscription adds a lot of value.</li>
<li><strong>Sell it complete:</strong> full target sets from one brand are worth more than mixed or partial sets.</li>
<li><strong>Be honest about condition:</strong> a bent frame, faded targets or weak lasers will come out when the buyer inspects it.</li></ul>
<p>Not sure what it's worth? See <a href="/used-adas-equipment/prices/">used ADAS equipment prices</a>. Looking to buy instead? Go to <a href="/used-adas-equipment/">used ADAS equipment for sale</a>.</p>
<p class="note">ADAS Echo connects sellers and buyers. We don't inspect, own, warrant or ship equipment and don't handle payment. Equipment is sold as-is by its owner.</p></div>
{sell_form}
{sfaq[0]}
{used_js}""")
    page("/sell-adas-equipment/", "Sell Used ADAS Calibration Equipment", "Sell your used ADAS calibration frame, targets, mobile kit or scan tablet. We match it with shops and techs who are buying, and you only pay a finder's fee if it sells.", body, trail=[("Used ADAS equipment", "/used-adas-equipment/"), ("Sell your equipment", "/sell-adas-equipment/")], extra_schema=[sfaq[1]], priority="0.8")

    # ---------- used ADAS equipment price guide
    pfaq = faq_block([
        ("How much is a used Autel MA600 worth?", "In eBay sold listings over roughly the last 90 days, used Autel MA600 frames sold for a median of about $2,199, with most complete kits between about $2,200 and $3,300. Partial kits and accessories sold for less."),
        ("Do big ADAS calibration systems sell used?", "Not often online. We found no sales of Tru-Point, Hunter or Autel IA800 systems in recent eBay sold listings, even though several were listed for $10,000 to more than $24,000. These usually sell through dealers or direct to shops that can see them in person."),
        ("Does software status affect the price?", "Yes. A tablet with an active, transferable subscription is worth more. A year of updates for an Autel MaxiSys Ultra runs about $869 from resellers, so buyers factor that in."),
        ("Where does this data come from?", "We reviewed completed eBay sales of ADAS equipment priced at $300 or more over roughly the last 90 days, as of December 22, 2026. Prices include some bundles and partial kits, so treat them as a rough guide."),
    ])
    rows = [("Autel MaxiSys Ultra scan tablets", "101", "about $3,800", "$690 to $9,999", "Wide range: bundles, models and software status vary."),
            ("Autel MA600 portable frame", "8", "about $2,199", "$385 to $3,299", "Complete kits mostly $2,200 to $3,300."),
            ("Autel ADAS calibration frames (all models)", "21", "about $1,000", "$380 to $5,000", "Includes partial frames and accessories."),
            ("ADAS calibration target sets", "16", "about $750", "$320 to $3,150", "Brand-matched complete sets sell higher."),
            ("Launch X-431 ADAS equipment", "8", "about $676", "$300 to $1,500", "Mostly tools and partial kits."),
            ("Full systems: John Bean Tru-Point, Hunter, Autel IA800", "0", "no recent sales", "listed $10,000 to $24,149", "Listed but not selling online.")]
    tbl = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>" for a, b, c, d, e in rows)
    body = wrap(f"""<div class="content"><h1>Used ADAS Equipment Prices (2026)</h1>
<p class="lead">What used ADAS calibration frames, target sets and scan tablets sell for, based on completed eBay sales over roughly the last 90 days as of December 22, 2026.</p>
<div style="overflow-x:auto"><table><thead><tr><th>Equipment</th><th>Sold</th><th>Median sold price</th><th>Range</th><th>Notes</th></tr></thead><tbody>{tbl}</tbody></table></div>
<p class="note">Rough guide only. Based on eBay sold listings priced at $300 or more. Listings mix complete kits, partial kits and bundles, and prices change. Asking prices on live listings are often much higher than what sells.</p>
<h2>What we noticed</h2>
<ul><li><strong>Portable kits and tablets sell steadily.</strong> Mobile techs and small shops buy them online.</li>
<li><strong>Full in-shop systems don't sell online.</strong> Several were listed for $10,000 to $24,149 with no recent sales. Buyers of big systems usually want to see them, and often want training and support.</li>
<li><strong>Asking prices run high.</strong> For frames and targets, typical asking prices were well above what sold.</li></ul>
<h2>What affects the price</h2>
<ul><li><strong>Software:</strong> an active, transferable subscription adds value. A year of updates for an Autel MaxiSys Ultra costs about $869 from resellers.</li>
<li><strong>Completeness:</strong> full, brand-matched target sets are worth more than partial or mixed sets.</li>
<li><strong>Condition:</strong> straight frames, clean targets and working lasers.</li>
<li><strong>Freight:</strong> frames and boards are bulky, so local buyers can pay more and still save.</li>
<li><strong>Selling costs:</strong> eBay charges most sellers 13.6% of the sale up to $7,500 in this category.</li></ul>
<h2>Buy or sell</h2>
<p><a class="btn" href="/sell-adas-equipment/">Sell your equipment</a> <a class="btn" href="/used-adas-equipment/">Find used equipment</a></p>
<p>Starting a calibration business? See <a href="/guides/start-adas-calibration-business/">how to start an ADAS calibration business</a>, plus <a href="/guides/static-adas-calibration/">static</a> and <a href="/guides/dynamic-adas-calibration/">dynamic calibration</a>.</p>
<h2>Sources</h2>
<ul><li>eBay completed and sold listings for ADAS calibration equipment, reviewed December 22, 2026</li>
<li><a href="https://litcommerce.com/blog/total-ebay-fees-for-selling/" rel="nofollow">LitCommerce, eBay fees for selling (2026)</a></li>
<li><a href="https://www.ebay.com/str/jbtools2023" rel="nofollow">Autel update subscription pricing from an eBay reseller</a></li></ul></div>
{pfaq[0]}""")
    page("/used-adas-equipment/prices/", "Used ADAS Equipment Prices (2026): Frames, Targets and Scan Tools", "What used ADAS calibration equipment sells for: Autel MA600 frames, target sets, MaxiSys Ultra tablets and full systems, from recent eBay sold listings.", body, trail=[("Used ADAS equipment", "/used-adas-equipment/"), ("Prices", "/used-adas-equipment/prices/")], extra_schema=[pfaq[1]], priority="0.7")

    # ---------- partner technicians
    body = wrap(f"""<div class="content"><h1>Become an ADAS Echo partner technician</h1>
<p class="lead">ADAS Echo passes calibration requests from drivers, body shops and glass shops to technicians in each area. The first few requests are free, so you can see if they're worth it. Where we can, we also introduce technicians to body and glass shops that need a calibration partner.</p>
<h2>Who we're looking for</h2>
<ul><li><strong>Mobile ADAS calibration technicians</strong> with your own targets and scan tools</li>
<li><strong>Auto glass shops</strong> that calibrate forward cameras and want collision work too</li>
<li><strong>Mobile mechanics and diagnostic techs</strong> with calibration equipment and OEM software access</li></ul>
<h2>How it works</h2>
<ul><li>We send you requests in your service area with the VIN, what was repaired and the shop's contact.</li>
<li>You confirm, schedule and do the work to the automaker's procedure, with pre and post scans and a calibration report.</li>
<li>You set your price and bill the customer directly. Your first few requests are free. After that, ADAS Echo earns a referral fee only on jobs you take on.</li>
<li>Where we can, we introduce you to body and glass shops in your area that need a calibration partner.</li>
<li>No exclusivity and no fee to join. Take the jobs that fit your schedule.</li></ul>
<h2>What we ask</h2>
<ul><li>Calibrations done to OEM procedures, with documentation the shop can send to the insurer</li>
<li>Garage liability and garagekeepers coverage, with a certificate of insurance on request</li>
<li>Replies to referred requests within one business day</li></ul>
<h2>How we qualify partners</h2>
<p>Shops trust us to send them someone good, so every partner completes these steps before receiving jobs:</p>
<ol><li>A signed partner agreement</li>
<li>A current certificate of insurance (garage liability, garagekeepers and commercial auto), confirmed with your agent</li>
<li>An active business registration in your state and a W-9</li>
<li>Your calibration equipment, scan tools and OEM software access</li>
<li>Training or certifications and years of calibration experience</li>
<li>A sample calibration report from a recent job</li>
<li>A reference from a body shop or glass shop you work with</li></ol>
<p>Your first referred job is followed up with the shop before more are sent.</p>
</div>
<form class="book" id="ptf" onsubmit="return sendPartner(event)" novalidate>
<h2>Apply to be a partner</h2>
<p class="note"><span class="req">*</span> Required</p>
<div class="row"><div><label for="pn">Your name <span class="req">*</span></label><input id="pn" name="name" autocomplete="name" required></div><div><label for="pc">Business name</label><input id="pc" name="business" autocomplete="organization"></div></div>
<div class="row"><div><label for="pp">Phone <span class="req">*</span></label><input id="pp" name="phone" type="tel" autocomplete="tel" required></div><div><label for="pe">Email <span class="req">*</span></label><input id="pe" name="email" type="email" autocomplete="email" required></div></div>
<div><label for="pa">Area you cover <span class="req">*</span></label><input id="pa" name="area" placeholder="e.g. Phoenix and Tempe, AZ, or Durham and Chapel Hill, NC" required></div>
<div class="row"><div><label for="pz">ZIP codes you serve</label><input id="pz" name="zips" placeholder="e.g. 27514, 27516, 27707"></div><div><label for="pi">Can you provide a certificate of insurance? <span class="req">*</span></label><select id="pi" name="coi" required><option value="">Choose one</option><option>Yes</option><option>Not yet</option></select></div></div>
<div><label for="pr">Insurers you already work with</label><input id="pr" name="insurers" placeholder="e.g. State Farm, GEICO, Progressive"></div>
<div><label for="pq">Calibration equipment and scan tools</label><textarea id="pq" name="equipment" rows="3" placeholder="e.g. Autel IA900, OEM software subscriptions"></textarea></div>
<div><label for="px">Certifications and experience</label><textarea id="px" name="certifications" rows="3" placeholder="e.g. I-CAR, ASE, OEM training, years calibrating"></textarea></div>
<input type="text" name="_honey" id="php" style="display:none" tabindex="-1" autocomplete="off">
<div><button class="btn" id="psb" type="submit">Send application</button></div>
<p class="note">Your first few requests are free. After that, ADAS Echo earns a referral fee on jobs you take on.</p>
<p class="formmsg" id="pfm" role="status" aria-live="polite"></p>
<p class="note">Prefer email? Write to <a href="mailto:{SITE['email']}">{SITE['email']}</a>.</p>
</form>
<script>
function sendPartner(e){{e.preventDefault();var f=document.getElementById('ptf'),m=document.getElementById('pfm'),b=document.getElementById('psb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){{return !x.checkValidity()}});
f.querySelectorAll('.invalid').forEach(function(x){{x.classList.remove('invalid')}});
if(bad.length){{bad.forEach(function(x){{x.classList.add('invalid')}});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in your name, phone, a valid email, the area you cover and the insurance question.';return false}}
var g=function(i){{return document.getElementById(i).value}};
var d={{name:g('pn'),business:g('pc'),phone:g('pp'),email:g('pe'),area:g('pa'),zips:g('pz'),certificate_of_insurance:g('pi'),insurers:g('pr'),equipment:g('pq'),certifications:g('px'),_honey:g('php'),
_subject:'Partner technician application - '+(g('pc')||g('pn')),_replyto:g('pe'),_template:'table',_captcha:'false'}};
d._autoresponse='Thanks for applying to the ADAS Echo technician network. We got your details and usually reply within a few business days. Questions? Email requests@adasecho.com. ADAS Echo';b.disabled=true;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec',{{method:'POST',headers:{{'Content-Type':'application/json','Accept':'application/json'}},body:JSON.stringify(d)}})
.then(function(r){{return r.json().then(function(j){{return [r.ok,j]}})}}).then(function(x){{if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{{method:'partner_form'}});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, we got your application and will be in touch within a few business days.'}})
.catch(function(){{b.disabled=false;b.textContent='Send application';m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:{SITE['email']}">{SITE['email']}</a> or try again.'}});return false}}
</script>""")
    page("/partners/", "Become an ADAS Echo Partner Technician", "Calibration technicians, glass shops and mobile mechanics: get ADAS calibration requests in your area, with the first few free. No fee to join.", body, trail=[("Partner technicians", "/partners/")], priority="0.6")

    # ---------- technician section
    import content_grow as _cgp
    page("/advertise/", "Partner With ADAS Echo: Sponsorship and Marketing for ADAS Companies", "For ADAS equipment makers, software companies and training providers: sponsored guides, featured listings, buyer referrals and growth marketing aimed at calibration businesses and shops.",
         wrap(_cgp.ADVERTISE + _cgp.GROW_JS), trail=[("Partner with ADAS Echo", "/advertise/")], priority="0.7")
    from content_tech import TECH_PAGES, render as tech_render
    for tp, tt, td, tb, ts, tpr, tcrumb in TECH_PAGES:
        trail = [("Grow your business", "/technicians/")] + ([] if tp == "/technicians/" else [(tcrumb, tp)])
        page(tp, tt, td, wrap(tech_render(tp, tb, ts)), trail=trail, priority=tpr)

    # ---------- pricing
    body = wrap(f"""<div class="content"><h1>Pricing</h1>
<p class="lead">Calibration is priced per system, because each camera or radar is its own procedure.</p>
<h2>For body shops</h2>
<p>Shops get a set rate per calibration, below what insurers typically pay, so the sublet line leaves your shop a margin. Send a few recent VINs and we'll quote them so you can compare with what you pay now.</p>
<h2>For drivers</h2>
<p>If you're paying directly, we quote by VIN before any work starts. Most single calibrations fall in the same range insurers pay. When the calibration is part of an insurance repair, it's usually billed through the shop.</p>
<h2>What affects the price</h2>
<ul><li>Number of systems on the car that need calibrating</li><li>Static, dynamic or both</li><li>Make-specific steps such as gateway access</li><li>Pre and post scans, when the shop doesn't already have them</li></ul>
<p>More detail: <a href="/guides/adas-calibration-cost/">What ADAS calibration costs in North Carolina</a>.</p>
</div>{BOOK_CTA}""")
    page("/pricing/", "ADAS Calibration Pricing", "How ADAS calibration is priced for Triangle body shops and drivers: per system, quoted by VIN, with a set shop rate.", body, trail=[("Pricing", "/pricing/")], priority="0.8")

    # ---------- insurance
    body = wrap(f"""<div class="content"><h1>Insurance and documentation</h1>
<p class="lead">Calibrations get paid when the paperwork shows the automaker required them and that they were completed.</p>
<h2>What's included with every job</h2>{DOCS_LIST}
<h2>Does insurance cover calibration?</h2>
<p>When the automaker's procedure requires a calibration for the repair, it's normally part of the claim. The shop lists it on the estimate, usually as a sublet, and attaches the OEM procedure.</p>
<h2>Certificate of insurance</h2>
<p>Shops can request a certificate of insurance naming the shop before the first job.</p>
<p>See the full <a href="/guides/insurance-documentation-checklist/">documentation checklist</a>.</p></div>{BOOK_CTA}""")
    page("/insurance/", "ADAS Calibration Insurance and Documentation", "The documents that get ADAS calibrations approved: OEM procedures, pre and post scans, calibration reports and setup photos.", body, trail=[("Insurance and documentation", "/insurance/")], priority="0.8")

    # ---------- how it works
    body = wrap(f"""<div class="content"><h1>How ADAS calibration works</h1>
<p class="lead">Your car's driver assistance systems rely on cameras and radar that have to point exactly where the automaker designed them to. Calibration puts them back.</p>
<h2>The sensors</h2>
<ul><li><strong>Forward camera</strong> at the top of the windshield: lane keeping, sign reading, high beams</li><li><strong>Front radar</strong> behind the bumper or emblem: adaptive cruise, emergency braking</li><li><strong>Rear corner radars</strong>: blind spot and cross-traffic alerts</li><li><strong>Surround cameras</strong>: the 360 top-down view</li><li><strong>Ultrasonic sensors</strong>: parking beeps</li></ul>
{figure("front-radar-location.svg", "Where the front radar sits and what it covers")}
<h2>Why they need calibrating</h2>
<p>Radar sends out radio waves and reads the echo to work out distance, speed and direction. It measures direction relative to where it thinks straight ahead is. One degree off is about 6 feet at 100 yards: enough to brake for the wrong car or miss the right one.</p>
<h2>Static and dynamic</h2>
<p>Static calibration uses targets placed at measured positions while the car sits level. Dynamic calibration uses a scan tool while the car is driven. See <a href="/guides/static-vs-dynamic-calibration/">static vs dynamic</a>.</p>
<h2>How long it takes</h2>
<p>Most single calibrations take 30 minutes to 2 hours. See <a href="/guides/how-long-does-calibration-take/">how long calibration takes</a>.</p></div>{BOOK_CTA}""")
    page("/how-it-works/", "How ADAS Calibration Works", "How ADAS cameras and radar work, why they need calibrating after repairs, and what static and dynamic calibration are.", body, trail=[("How it works", "/how-it-works/")], priority="0.7")

    # ---------- contact
    body = wrap(f"""<div class="content"><h1>Contact</h1>
<p class="lead">The fastest way to get a calibration scheduled is the <a href="/book/">request form</a>.</p>
<p>Email: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p>
<h2>Service areas</h2><p><strong>Triangle:</strong> {''.join(f'<a class="pill" href="/{c["slug"]}/">{c["name"]}</a>' for c in CITIES)}</p><p><strong>Western NC:</strong> {''.join(f'<a class="pill" href="/{c["slug"]}/">{c["name"]}</a>' for c in WNC_CITIES)}</p>
<p>Calibrations are done by independent mobile technicians at your shop.</p></div>""")
    page("/contact/", "Contact ADAS Echo", "Contact ADAS Echo to find an ADAS calibration technician near you.", body, trail=[("Contact", "/contact/")], priority="0.5")

    # ---------- services
    page("/services/", "ADAS Calibration Services", "Windshield camera, front radar, blind spot, 360 camera and parking sensor calibration plus pre and post scans, at your shop.",
         wrap("<h1>ADAS calibration services</h1><p class='lead'>Every service is done to the automaker's procedure for that VIN, with full documentation.</p>" + svc_cards + BOOK_CTA),
         trail=[("Services", "/services/")], priority="0.8")
    for s in SERVICES:
        fig = figure(s["diagram"], f"Where the sensors sit for {s['title'].lower()}") if s["diagram"] else ""
        trig = "".join(f"<li>{t}</li>" for t in s["triggers"])
        others = cards([(f"/services/{o['slug']}/", o["title"], o["desc"]) for o in SERVICES if o is not s][:3])
        body = wrap(f"""<div class="content"><h1>{s['title']}</h1><p class="lead">{s['desc']}</p>
<h2>What it is</h2><p>{s['intro']}</p>{fig}
<h2>Why it needs calibrating</h2><p>{s['why']}</p>
<h2>When it's required</h2><ul>{trig}</ul>
<h2>How it's done</h2><p>{s['method']}</p>
<p>Depending on the vehicle, this is a <a href="/guides/static-adas-calibration/">static calibration</a> with targets, a <a href="/guides/dynamic-adas-calibration/">dynamic calibration</a> on the road, or both.</p>
{s.get('extra','')}
<h2>What you get</h2>{DOCS_LIST}
<h2>Where we do it</h2><p>At your shop in the Triangle ({", ".join(SITE['area'][:-1])} and {SITE['area'][-1]}) and in <a href="/western-nc/">Asheville and Western NC</a>.</p></div>
{(faq_block(s['faq'])[0] if s.get('faq') else '')}<h2>Other services</h2>{others}{BOOK_CTA}""")
        svc_schema = {"@type": "Service", "name": s["title"], "serviceType": "ADAS calibration", "broker": {"@id": U + "/#business"},
                      "areaServed": {"@type": "Country", "name": "United States"}, "description": s["desc"]}
        page(f"/services/{s['slug']}/", f"{s['title']} in the Triangle and Asheville", s["desc"], body,
             trail=[("Services", "/services/"), (s["title"], f"/services/{s['slug']}/")], extra_schema=[svc_schema] + ([faq_block(s["faq"])[1]] if s.get("faq") else []), priority="0.8")

    # ---------- locations
    page("/locations/", "ADAS Calibration by City", "Find ADAS calibration technicians by city: Charlotte, Atlanta, Nashville, Dallas, Houston, Austin, Phoenix, Denver, Tampa, Orlando and North Carolina.",
         wrap("<h1>ADAS calibration by city</h1><p class='lead'>City pages with local calibration technicians, body shops and prices. More cities are being added. Don't see yours? <a href='/book/'>Send a request</a> and we'll find a technician near you.</p><h2>Major cities</h2>" +
              cards([(f"/{c['slug']}/", f"ADAS calibration in {c['name']}, {c['state']}", c["note"]) for c in NATIONAL_CITIES]) + "<h2>The Triangle, NC</h2>" +
              cards([(f"/{c['slug']}/", f"ADAS calibration in {c['name']}", c["note"]) for c in CITIES]) +
              "<h2>Asheville and Western NC</h2>" +
              cards([("/western-nc/", "Western NC overview", "All Western North Carolina service areas in one place.")] + [(f"/{c['slug']}/", f"ADAS calibration in {c['name']}", c["note"]) for c in WNC_CITIES]) + BOOK_CTA),
         trail=[("Areas", "/locations/")], priority="0.7")

    # WNC hub
    wnc_by_county = {}
    for c in WNC_CITIES:
        wnc_by_county.setdefault(c["county"], []).append(c)
    county_html = "".join(f"<h3>{k}</h3><p>" + "".join(f'<a class="pill" href="/{c["slug"]}/">{c["name"]}</a>' for c in v) + "</p>" for k, v in wnc_by_county.items())
    hub = wrap(f"""<div class="content"><h1>ADAS calibration in Asheville and Western NC</h1>
<p class="lead">Mobile camera and radar calibration for body shops, glass shops and alignment shops across Buncombe, Henderson, Haywood, Transylvania and Madison counties.</p>
<p>In the mountains the nearest dealer that can calibrate a given make is often an hour or more away. A mobile technician brings the targets and scan tools to your shop, follows the automaker's procedure for that VIN and leaves you the documentation for the invoice.</p>
<h2>Areas covered</h2>{county_html}
<h2>Calibrations available</h2>
<p>{''.join(f'<a class="pill" href="/services/{s["slug"]}/">{s["title"]}</a>' for s in SERVICES)}</p>
<h2>Why it matters on mountain roads</h2>
<p>Lane keeping, adaptive cruise and emergency braking all depend on a camera or radar aimed where the automaker designed it. On winding two-lane roads and long I-26 and I-40 grades, a sensor that's a degree off can read the wrong lane or the wrong car.</p>
<h2>How to schedule</h2>
<ol class="steps"><li>Send the VIN and what was repaired.</li><li>We match you with a technician who confirms the calibrations the automaker requires.</li><li>The technician sets a date to calibrate at your shop.</li><li>You get the OEM procedure, scans and report for the invoice.</li></ol></div>
<h2>Western NC service areas</h2>{cards([(f"/{c['slug']}/", f"ADAS calibration in {c['name']}", c["note"]) for c in WNC_CITIES])}{BOOK_CTA}""")
    hub_schema = {"@type": "Service", "name": "ADAS calibration in Western North Carolina", "broker": {"@id": U + "/#business"},
                  "areaServed": [{"@type": "City", "name": f"{c['name']}, NC"} for c in WNC_CITIES]}
    page("/western-nc/", "ADAS Calibration in Asheville and Western NC", "Mobile ADAS calibration for body shops in Asheville, Arden, Hendersonville, Weaverville, Waynesville, Brevard and across Western North Carolina.", hub,
         trail=[("Areas", "/locations/"), ("Western NC", "/western-nc/")], extra_schema=[hub_schema], priority="0.8")

    grp_map = {"chapel-hill": "chapel-hill", "carrboro": "chapel-hill", "hillsborough": "chapel-hill", "durham": "durham", "raleigh": "raleigh", "cary": "raleigh", "apex": "raleigh", "asheville": "asheville", "arden": "asheville", "fletcher": "asheville", "weaverville": "asheville", "black-mountain": "asheville", "candler": "asheville", "mars-hill": "asheville", "hendersonville": "hendersonville", "mills-river": "hendersonville", "brevard": "hendersonville", "waynesville": "waynesville"}
    for c in CITIES + WNC_CITIES:
        wnc = c in WNC_CITIES
        grp = grp_map.get(c["slug"])
        shop_link = f'<p>Looking for a body shop? See our directory: <a href="/shops/{grp}/">{SHOPS[grp]["title"]}</a>.</p>' if grp else ""
        if wnc:
            nearby = [o for o in WNC_CITIES if o is not c][:6]
            shop_link += '<h2>Nearby areas</h2><p>' + "".join(f'<a class="pill" href="/{o["slug"]}/">{o["name"]}</a>' for o in nearby) + '<a class="pill" href="/western-nc/">All of Western NC</a></p>'
        city_faq = faq_block([(f"How much does ADAS calibration cost in {c['name']}?", f"Most single calibrations in {c['name']} run about $250 to $500. A windshield camera calibration is typically $250 to $450, front radar $250 to $500, and blind spot radar $200 to $400 per side."),
                              (f"Can the calibration be done at a shop in {c['name']}?", f"Yes. Mobile technicians calibrate at the body shop, glass shop or alignment shop in {c['name']} and the rest of {c['county']}, so the car doesn't have to go to a dealer.")])
        body = wrap(f"""<div class="content"><h1>ADAS calibration in {c['name']}, NC</h1>
<p class="lead">Mobile camera and radar calibration at body shops, glass shops and alignment shops in {c['name']} and the rest of {c['county']}.</p>
<p>{c['note']}</p>
<h2>Calibrations available in {c['name']}</h2>
<p>{''.join(f'<a class="pill" href="/services/{s["slug"]}/">{s["title"]}</a>' for s in SERVICES)}</p>
<h2>Why shops in {c['name']} sublet to a mobile calibrator</h2>
<ul><li>No driving the car to a dealer on {c['roads']}</li><li>The car stays in your bay and the calibration stays on your invoice</li><li>OEM procedure, scans and calibration report included</li></ul>
<h2>Common jobs</h2>
<ul><li>Windshield camera calibration after glass replacement</li><li>Front radar after bumper or grille repair</li><li>Blind spot radar after rear bumper work</li><li>360 cameras after mirror replacement</li></ul>
<h2>ZIP codes covered in {c['name']}</h2><p>{CITY_ZIPS.get(c['slug'], '')}</p>
<h2>ADAS calibration price in {c['name']}</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical cost</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in CITY_PRICE_ROWS)}</tbody></table>
<p class="note">{PRICE_NOTE} {'Western NC prices often sit toward the top of the range because there are fewer local calibrators.' if wnc else ''} See the full <a href="/guides/adas-calibration-cost/">2027 cost guide</a>.</p>
<p>Need it done at your shop? See <a href="/mobile-adas-calibration/">mobile ADAS calibration</a>, or check which calibrations a repair needs with the <a href="/calibration-checker/">calibration checker</a>.</p>
{shop_link}{city_faq[0]}</div>{BOOK_CTA}""")
        ls = {"@type": "Service", "name": f"ADAS calibration in {c['name']}, NC", "broker": {"@id": U + "/#business"},
              "areaServed": {"@type": "City", "name": f"{c['name']}, NC"}}
        trail = [("Areas", "/locations/")] + ([("Western NC", "/western-nc/")] if wnc else []) + [(c["name"], f"/{c['slug']}/")]
        page(f"/{c['slug']}/", f"ADAS Calibration in {c['name']}, NC", f"Mobile ADAS calibration in {c['name']}, NC for body shops and glass shops: windshield cameras, radar, blind spot and 360 cameras, OEM-documented.", body,
             trail=trail, extra_schema=[ls, city_faq[1]], priority="0.8")

    # ---------- national city pages
    def _lst(rows, show_cat=False):
        if not rows:
            return ""
        return '<table class="shops"><thead><tr><th>Business</th><th>Google rating</th><th>Location</th></tr></thead><tbody>' + "".join(
            f'<tr><td>{html.escape(r["name"])}' + (f'<br><span class="note">{html.escape(r["cat"])}</span>' if show_cat and r["cat"] else '') +
            f'</td><td>{r["rating"]} ({r["count"]:,} reviews)</td><td>{html.escape(r["addr"]) if r["addr"] else "Mobile, serves the area"}</td></tr>' for r in rows) + '</tbody></table>'
    for c in NATIONAL_CITIES:
        L = c["listings"]
        full = f"{c['name']}, {c['state']}"
        cfaq = faq_block([(f"How much does ADAS calibration cost in {c['name']}?", f"Most single calibrations in {c['metro']} run about $250 to $500. A windshield camera calibration is typically $250 to $450, front radar $250 to $500, and blind spot radar $200 to $400 per side. Dealers often charge more.")] + c["faqs"] +
                         [("Does ADAS Echo do the calibration?", "No. ADAS Echo connects you with independent calibration technicians and may receive a referral fee. It doesn't change what you pay, and you pay the technician directly.")])
        cal = (f"<h2>Calibration specialists in {c['metro']}</h2><p>Businesses that list ADAS or calibration work, from Google Maps as of {LISTINGS_AS_OF}. Ratings change, so check current reviews.</p>" + _lst(L["adas"], True)) if L["adas"] else ""
        body = wrap(f"""<div class="content"><h1>ADAS calibration in {full}</h1>
<p class="lead">Find a calibration technician for your windshield camera, radar, blind spot or 360 cameras in {c['name']} and the rest of {c['metro']}.</p>
<p>{c['intro']}</p>
<div class="callout"><strong>How ADAS Echo works in {c['name']}:</strong> we don't have a network partner in {c['name']} yet. When you send a request, we contact highly rated local calibration providers, like the ones below, on your behalf and connect you with one that can do the job. You pay the technician directly. <a href="#request">Send a request</a>.</div>
<h2>Areas covered</h2><p>{''.join(f'<span class="pill">{html.escape(a)}</span>' for a in c['areas'])}</p>
{''.join(f'<h2>{h}</h2><p>{t}</p>' for h, t in c['local'])}
<h2>{c['state_name']} insurance and glass rules</h2><p>{c['state_note']}</p>
<h2>Calibrations available in {c['name']}</h2>
<p>{''.join(f'<a class="pill" href="/services/{s["slug"]}/">{s["title"]}</a>' for s in SERVICES)}</p>
{cal}
<h2>Highly rated auto glass shops in {c['metro']}</h2><p>Ask whether they calibrate in-house or send it out, and get the calibration report with your invoice.</p>{_lst(L['glass'])}
<h2>Highly rated collision repair shops in {c['metro']}</h2><p>If the repair touches the bumper, grille, mirrors or windshield, ask who's handling the calibration.</p>{_lst(L['body'])}
<p class="note">Listings are from Google Maps searches as of {LISTINGS_AS_OF} and are included for comparison only. ADAS Echo isn't affiliated with these businesses and doesn't endorse them. If you own one and want it updated or removed, <a href="/contact/">contact us</a>.</p>
<h2>ADAS calibration price in {c['name']}</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical cost</th></tr></thead><tbody>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in CITY_PRICE_ROWS)}</tbody></table>
<p class="note">{NATIONAL_PRICE_NOTE} See the full <a href="/guides/adas-calibration-cost/">2027 cost guide</a>.</p>
<p>Not sure what your car needs? Try the <a href="/calibration-checker/">calibration checker</a>. Calibration technician in {c['name']}? <a href="/partners/">Join the network</a>.</p>
{cfaq[0]}</div><div id="request">{BOOK_CTA}</div>""")
        ls = {"@type": "Service", "name": f"ADAS calibration referrals in {full}", "broker": {"@id": U + "/#business"},
              "areaServed": {"@type": "City", "name": full}}
        page(f"/{c['slug']}/", f"ADAS Calibration in {full} | Find a Technician", f"Find ADAS calibration in {full}: windshield camera, radar, blind spot and 360 cameras. Local specialists, prices and a free referral.", body,
             trail=[("Areas", "/locations/"), (full, f"/{c['slug']}/")], extra_schema=[ls, cfaq[1]], priority="0.8")

    # ---------- after a repair
    page("/after/", "When ADAS Calibration Is Needed After a Repair", "Which repairs require ADAS calibration: windshield replacement, alignment, bumper repair, mirror replacement and collisions.",
         wrap("<h1>Calibration after a repair</h1><p class='lead'>Common repairs that move a camera or radar.</p>" + cards([(f"/after/{a['slug']}/", a["title"], a["desc"]) for a in AFTER]) + BOOK_CTA),
         trail=[("After a repair", "/after/")], priority="0.6")
    for a in AFTER:
        page(f"/after/{a['slug']}/", a["title"], a["desc"], wrap(f"<div class='content'><h1>{a['title']}</h1><p class='lead'>{a['desc']}</p>{a['body']}</div>{BOOK_CTA}"),
             trail=[("After a repair", "/after/"), (a["title"], f"/after/{a['slug']}/")], priority="0.7")

    # ---------- warning lights
    page("/warning-lights/", "ADAS Warning Lights After a Repair", "What common ADAS warning messages mean after a repair, and when calibration fixes them.",
         wrap("<h1>ADAS warning lights</h1><p class='lead'>What the message means and what usually fixes it.</p>" + cards([(f"/warning-lights/{w['slug']}/", w["title"], w["desc"]) for w in WARNINGS]) + BOOK_CTA),
         trail=[("Warning lights", "/warning-lights/")], priority="0.6")
    for w in WARNINGS:
        wfaq = faq_block(w["faq"]) if w.get("faq") else ("", None)
        page(f"/warning-lights/{w['slug']}/", w["title"], w["desc"], wrap(f"<div class='content'><h1>{w.get('h1', w['title'])}</h1><p class='lead'>{w['desc']}</p><p class='note'>Updated {nice_date(WARNING_UPDATED)}</p>{w['body']}{wfaq[0]}{GUIDE_DISCLAIMER}<p>Not sure? <a href='/book/'>Send the vehicle details</a> and we'll connect you with a technician who can confirm what it needs.</p><p class='note'>Message wording varies by model and year. Confirm with your owner's manual or a technician.</p></div>{BOOK_CTA}"),
             trail=[("Warning lights", "/warning-lights/"), (w["title"], f"/warning-lights/{w['slug']}/")], extra_schema=[wfaq[1]] if wfaq[1] else None, priority="0.8")

    # ---------- makes
    page("/makes/", "ADAS Calibration by Make", "ADAS calibration for Toyota, Honda, Subaru, Tesla, Ford, Hyundai and Kia vehicles in the Triangle.",
         wrap("<h1>Calibration by make</h1><p class='lead'>Each automaker names and calibrates its systems differently.</p>" + cards([(f"/makes/{m['slug']}/", m["title"], m["system"][:110] + "...") for m in MAKES]) + BOOK_CTA),
         trail=[("By make", "/makes/")], priority="0.6")
    TM_OWNERS = {
        "toyota-safety-sense": "Toyota and Toyota Safety Sense are trademarks of Toyota Motor Corporation.",
        "honda-sensing": "Honda, Honda Sensing and AcuraWatch are trademarks of Honda Motor Co., Ltd.",
        "subaru-eyesight": "Subaru and EyeSight are trademarks of Subaru Corporation.",
        "tesla": "Tesla and Autopilot are trademarks of Tesla, Inc.",
        "ford": "Ford and Ford Co-Pilot360 are trademarks of Ford Motor Company.",
        "hyundai-kia": "Hyundai, Hyundai SmartSense, Kia and Kia Drive Wise are trademarks of their respective owners.",
    }
    for m in MAKES:
        body = wrap(f"""<div class="content"><h1>{m['title']}</h1><p class="lead">Find a mobile calibration technician for {m['make']} vehicles, at your shop.</p>
<h2>The system</h2><p>{m['system']}</p><h2>What to know</h2><p>{m['notes']}</p>
<h2>When calibration is required</h2><ul><li>Windshield replacement (forward camera)</li><li>Front bumper, grille or radar bracket work (front radar)</li><li>Rear bumper work (blind spot radar, where equipped)</li><li>Alignment, depending on model</li></ul>
<p>The technician confirms the exact procedure by VIN, since requirements vary by model and trim.</p>
{m.get('extra','')}
<p class="note">{TM_OWNERS.get(m['slug'], m['make'])} ADAS Echo connects drivers and shops with independent calibration technicians and is not affiliated with, authorized by or endorsed by {m['make']}.</p></div>{BOOK_CTA}""")
        page(f"/makes/{m['slug']}/", f"{m['title']} in the Triangle and Asheville", f"{m['title']} at your shop in Chapel Hill, Durham, Raleigh, Cary and Asheville, done to the automaker's procedure.", body,
             trail=[("By make", "/makes/"), (m["title"], f"/makes/{m['slug']}/")], priority="0.7")

    # ---------- guides
    page("/guides/", "ADAS Calibration Guides", "Guides for body shops and drivers on ADAS calibration: costs, static vs dynamic, subletting and insurance documentation.",
         wrap("<h1>Guides</h1><p class='lead'>Plain-English answers for shops and drivers.</p>" + cards([(f"/guides/{g['slug']}/", g["title"], g["desc"]) for g in GUIDES])),
         trail=[("Guides", "/guides/")], priority="0.7")
    for g in GUIDES:
        fh, fs = faq_block(g["faq"])
        gpub = GUIDE_UPDATED.get(g["slug"], TODAY) if g["slug"] in ("adas-statistics", "adas-recalls-2026", "tesla-approved-body-shops", "fmvss-127-explained", "ultrasonic-sensors-adas", "dynamic-adas-calibration", "static-adas-calibration", "adas-dtc-codes", "adas-calibration-training-certification", "adas-calibration-billing-insurance-reimbursement", "adas-calibration-liability", "pre-post-repair-scans", "mso-adas-calibration-workflow") else TODAY
        gmod = GUIDE_UPDATED.get(g["slug"], TODAY)
        art = {"@type": "Article", "headline": g["title"], "description": g["desc"], "datePublished": gpub, "dateModified": gmod,
               "author": {"@type": "Organization", "name": SITE["name"], "url": U + "/"}, "publisher": {"@id": U + "/#business"}, "mainEntityOfPage": U + f"/guides/{g['slug']}/"}
        page(f"/guides/{g['slug']}/", g["title"], g["desc"], wrap(f"<div class='content'><h1>{g['title']}</h1><p class='lead'>{g['desc']}</p><p class='note'>Updated {nice_date(gmod)}</p>{g['body']}{fh}{GUIDE_DISCLAIMER}</div>{BOOK_CTA}"),
             trail=[("Guides", "/guides/"), (g["title"], f"/guides/{g['slug']}/")], extra_schema=[art, fs], priority="0.7")

    # ---------- glass partners
    body = wrap(f"""<div class="content"><h1>For glass shops</h1>
<p class="lead">Install the windshield; a calibration technician from our network handles the calibration, including radar and multi-system jobs your equipment doesn't cover.</p>
<h2>How it works</h2><ol class="steps"><li>Send the VIN when you schedule the glass</li><li>We match the job with a technician who confirms the calibration the automaker requires</li><li>The technician calibrates after your install, at your shop or the customer's location when the procedure allows</li><li>You get the report for the customer and the insurer</li></ol>
<h2>Radar and multi-system jobs</h2><p>Many glass shops are set up for the forward camera only. When the car also needs radar, blind spot or 360 calibration, a network technician can take the whole job.</p>
{figure("windshield-camera-location.svg", "Where the forward camera sits")}</div>{BOOK_CTA}""")
    page("/glass-partners/", "ADAS Calibration for Auto Glass Shops", "Calibration partner for Triangle auto glass shops: forward camera after windshield replacement, plus radar and multi-system jobs.", body, trail=[("Glass shop partners", "/glass-partners/")], priority="0.6")

    # ---------- shop directory
    groups = [(k, v) for k, v in SHOPS.items()]
    tri = [(k, v) for k, v in groups if v.get("region") != "wnc"]
    wn = [(k, v) for k, v in groups if v.get("region") == "wnc"]
    page("/shops/", "Body Shop Directory: Triangle and Western NC", "A factual directory of collision repair shops in Chapel Hill, Durham, Raleigh, Asheville, Hendersonville and Waynesville, with public ratings and links.",
         wrap(f"<div class='content'><h1>Body shop directory</h1><p class='lead'>Collision repair shops in the Triangle and Western North Carolina, with their public ratings and links so you can read reviews at the source.</p><p class='note'>Listing here doesn't mean a shop works with ADAS Echo or endorses us. Ratings are as of {AS_OF} and change over time. Shop owners can email {SITE['email']} with corrections. No shop pays to be listed.</p></div>" +
              "<h2>The Triangle</h2>" + cards([(f"/shops/{k}/", v["title"], v["intro"]) for k, v in tri]) +
              "<h2>Asheville and Western NC</h2>" + cards([(f"/shops/{k}/", v["title"], v["intro"]) for k, v in wn])),
         trail=[("Body shop directory", "/shops/")], priority="0.6")
    for k, v in groups:
        rows, items = "", []
        for i, (name, city, addr, kind, rating, count, bbb, pid) in enumerate(v["shops"]):
            g = f"https://www.google.com/maps/search/?api=1&query={html.escape(name).replace(' ', '+')}&query_place_id={pid}"
            rows += f"""<tr><td data-label="Shop"><strong>{html.escape(name)}</strong><br><span class="note">{html.escape(kind)}</span></td><td data-label="Address">{html.escape(addr)}</td>
<td data-label="Google">{rating:.1f} from {count:,} reviews<br><a href="{g}" rel="nofollow noopener" target="_blank">Read on Google</a></td><td data-label="BBB">{html.escape(bbb) if bbb else ('<span class="note">Not listed on pages checked</span>' if v.get("bbb_checked", True) else f'<a href="https://www.bbb.org/search?find_text={html.escape(name).replace(" ", "+")}&find_loc={html.escape(city).replace(" ", "+")}%2C+NC" rel="nofollow noopener" target="_blank">Look up on BBB</a>')}</td></tr>"""
            items.append({"@type": "ListItem", "position": i + 1, "item": {"@type": "AutoBodyShop", "name": name,
                          "address": {"@type": "PostalAddress", "streetAddress": addr.rsplit(",", 1)[0], "addressLocality": city, "addressRegion": "NC", "addressCountry": "US"}}})
        body = wrap(f"""<h1>{v['title']}</h1><p class="lead">{v['intro']}</p>
<p class="note">Ratings from Google Maps{' and BBB' if v.get('bbb_checked', True) else ''} as of {AS_OF}; follow the links for current ratings and full reviews. Listing doesn't mean a shop works with or endorses ADAS Echo. Shop owners can email <a href="mailto:{SITE['email']}">{SITE['email']}</a> with corrections or to be removed. No shop pays to be listed.</p>
<table class="shops"><thead><tr><th>Shop</th><th>Address</th><th>Google rating</th><th>BBB</th></tr></thead><tbody>{rows}</tbody></table>
<h2>Questions to ask any body shop</h2><ul><li>Do you do pre and post repair scans?</li><li>How do you handle ADAS calibration, in-house or sublet?</li><li>Will I get a copy of the calibration report?</li></ul>
<section class="cta"><h2>Are you one of these shops?</h2><p>Technicians in our network calibrate on-site so cars don't leave your bay. Send a VIN and see what we'd quote.</p><a class="btn" href="/body-shops/">Calibration for body shops</a></section>""")
        page(f"/shops/{k}/", v["title"], f"{v['title']}: public Google and BBB ratings with links, as of {AS_OF}.", body,
             trail=[("Body shop directory", "/shops/"), (v["title"], f"/shops/{k}/")], extra_schema=[{"@type": "ItemList", "itemListElement": items}], priority="0.5")


    # ---------- news
    posts = sorted(NEWS, key=lambda p: p["date"], reverse=True)
    def nice(d):
        return _dt.date.fromisoformat(d).strftime("%B %-d, %Y")
    items = "".join(f'<a class="card" href="/news/{p["slug"]}/"><div class="meta"><span class="tag">{p["kind"]}</span>{nice(p["date"])}</div><h3>{html.escape(p["title"])}</h3><p>{html.escape(p["desc"])}</p></a>' for p in posts)
    il = {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{U}/news/{p['slug']}/", "name": p["title"]} for i, p in enumerate(posts)]}
    page("/news/", "ADAS News and Recalls", "ADAS calibration news for body shops and drivers in North Carolina: camera and radar recalls, safety rules, insurance and local updates.",
         wrap(f"<h1>News and recalls</h1><p class='lead'>Recalls involving cameras and radar, safety rules, insurance and local news that affect ADAS calibration. Every story lists its sources.</p><p class='note'><a href='/news/feed.xml'>RSS feed</a></p><div class='grid newslist'>{items}</div>{BOOK_CTA}"),
         trail=[("News", "/news/")], extra_schema=[il], priority="0.8")
    for p in posts:
        src = "".join(f'<li><a href="{html.escape(u)}" target="_blank" rel="noopener">{html.escape(l)}</a></li>' for l, u in p["sources"])
        body = wrap(f"""<article class="content"><h1>{html.escape(p['title'])}</h1>
<div class="meta"><span class="tag">{p['kind']}</span>Published <time datetime="{p['date']}">{nice(p['date'])}</time> by ADAS Echo</div>
<p class="lead">{html.escape(p['desc'])}</p>
{p['body']}
<h2>Sources</h2><ol class="sources">{src}</ol>
{GUIDE_DISCLAIMER}
<p class="note">Spotted an error or an update? Email <a href="mailto:{SITE['email']}">{SITE['email']}</a>.</p></article>
<h2>More news</h2>{cards([(f"/news/{o['slug']}/", o['title'], o['desc']) for o in posts if o is not p][:3])}{BOOK_CTA}""")
        art = {"@type": "NewsArticle", "headline": p["title"][:110], "description": p["desc"], "datePublished": p["date"] + "T09:00:00-05:00",
               "dateModified": p.get("updated", p["date"]) + "T09:00:00-05:00", "image": [U + "/icon-512.png"],
               "author": {"@type": "Organization", "name": SITE["name"], "url": U + "/"}, "publisher": {"@id": U + "/#business"},
               "mainEntityOfPage": U + f"/news/{p['slug']}/", "articleSection": p["kind"],
               "citation": [{"@type": "CreativeWork", "name": l, "url": u} for l, u in p["sources"]]}
        page(f"/news/{p['slug']}/", p["seo_title"], p["desc"], body,
             trail=[("News", "/news/"), (p["title"], f"/news/{p['slug']}/")], extra_schema=[art], priority="0.7")
    rss_items = "".join(f"<item><title>{html.escape(p['title'])}</title><link>{U}/news/{p['slug']}/</link><guid>{U}/news/{p['slug']}/</guid><pubDate>{format_datetime(_dt.datetime.fromisoformat(p['date'] + 'T09:00:00-05:00'))}</pubDate><description>{html.escape(p['desc'])}</description></item>" for p in posts)
    with open(os.path.join(OUT, "news", "feed.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>ADAS Echo News and Recalls</title><link>{U}/news/</link><description>ADAS calibration news, recalls and updates for North Carolina.</description>{rss_items}</channel></rss>')

    # ---------- privacy
    page("/privacy/", "Privacy", "Privacy policy for adasecho.com.", wrap(f"""<div class="content"><h1>Privacy</h1>
<p>This site uses Google Analytics to understand how visitors use it. Google Analytics uses cookies and collects information such as pages viewed, approximate location and device type.</p>
<p>When you send a calibration request, the form delivers it to us by email through FormSubmit, a form delivery service.</p>
<p>With your consent, we share your name, contact details and vehicle information with a partner technician or another calibration provider near you so they can contact you about the job. ADAS Echo may receive a referral fee from the provider. It doesn't change what you pay.</p>
<p>When you send a diesel DPF request, the form delivers it to us by email through FormSubmit. With your consent, we share your name, contact details and vehicle information with an independent diesel repair provider near you so they can contact you about the job. ADAS Echo may receive a referral fee from the provider. It doesn't change what you pay.</p>
<p>When a technician or business owner sends a partner application or a request for help, we use those details to reply and to decide whether we can help.</p>
<p>We keep each request, including your consent and when you gave it, as a record of the referral.</p>
<p>Questions: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p><p class="note">Last updated December 22, 2026.</p></div>"""), trail=[("Privacy", "/privacy/")], priority="0.2")


    # ---------- terms
    page("/terms/", "Terms of Use", "Terms of use for adasecho.com and ADAS Echo referrals.", wrap(f"""<div class="content"><h1>Terms of use</h1>
<h2>What ADAS Echo does</h2>
<p>ADAS Echo connects drivers, body shops and other businesses with independent ADAS calibration technicians and providers, and publishes general information about ADAS calibration. Providers are independent businesses, not employees or agents of ADAS Echo. ADAS Echo doesn't perform, supervise, inspect or guarantee their work.</p>
<p>ADAS Echo also connects drivers and fleets with independent diesel repair providers for diesel particulate filter (DPF) work. The same terms apply to those referrals: providers are independent businesses, and ADAS Echo doesn't perform, supervise, inspect or guarantee their work.</p>
<h2>Requests</h2>
<p>ADAS Echo may decline, ignore or stop working on any request at its sole discretion, for any reason or no reason, without notice. Sending a request doesn't oblige ADAS Echo to reply, refer it or find a provider. Reply times on this site are goals, not promises.</p>
<h2>Your agreement with the provider</h2>
<p>Any agreement for calibration or other work is between you and the provider. Each provider is solely responsible for its services, pricing, scheduling, workmanship, insurance and following the automaker's procedures. ADAS Echo may receive a referral fee from the provider. It doesn't change what you pay.</p>
<h2>No warranty and limits on liability</h2>
<p>This site and ADAS Echo's referrals are provided as is, without warranties of any kind. To the fullest extent the law allows, ADAS Echo isn't liable for any loss, damage, injury or cost arising from work done by a provider, from your dealings with a provider, from your use of this site or from decisions made based on its information. Where liability can't be excluded, ADAS Echo's total liability for any claim is limited to the referral fee it received for your request, if any.</p>
<h2>Information on this site</h2>
<p>Information on this site is general and may contain mistakes or be out of date. Always confirm with your owner's manual, the automaker or a qualified technician.</p>
<h2>Calculators and tools</h2>
<p>Calculators, estimates, price ranges and other tools on this site, including the startup cost, break-even and business valuation tools, give rough, general estimates based on the numbers you enter and simple assumptions. They may be inaccurate, incomplete or out of date. They aren't financial, tax, legal, valuation or business advice and aren't an offer, appraisal or guarantee of any result. ADAS Echo isn't responsible for any decision you make, or any loss you have, from using them. Talk to a qualified professional before you act.</p>
<h2>Used equipment</h2>
<p>Used equipment is sold as is by its owner. ADAS Echo doesn't own, inspect, warrant or ship listed equipment and doesn't handle payment.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of North Carolina.</p>
<p>Questions: <a href="mailto:{SITE['email']}">{SITE['email']}</a></p><p class="note">Last updated December 22, 2026.</p></div>"""), trail=[("Terms", "/terms/")], priority="0.2")

    # ---------- 404, sitemap, robots, headers
    page("/404/", "Page not found", "Page not found.", wrap("<h1>Page not found</h1><p>Try the <a href='/'>home page</a> or <a href='/services/'>services</a>.</p>"), priority="0")
    shutil.move(os.path.join(OUT, "404", "index.html"), os.path.join(OUT, "404.html")); os.rmdir(os.path.join(OUT, "404"))
    PAGES[:] = [p for p in PAGES if p[0] != "/404/"]
    # ---------- DPF test section (hand-written static pages, not linked from ADAS pages)
    _st = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "dpf")
    if os.path.isdir(_st):
        shutil.copytree(_st, os.path.join(OUT, "dpf"), dirs_exist_ok=True)
        PAGES.extend([("/dpf/", "0.6"), ("/dpf/codes/", "0.5"), ("/dpf/clean-or-replace/", "0.5")])
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{U}{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for p, pr in PAGES) + "</urlset>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n")
    print(f"built {len(PAGES)} pages, GA={'on' if GA_ID else 'off'}")


if __name__ == "__main__":
    build()

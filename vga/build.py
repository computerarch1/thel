#!/usr/bin/env python3
"""Builds virusgoingaround.org into ./site"""
import os, json, re, shutil, html
from datetime import date
import data

DOMAIN = "https://virusgoingaround.org"
BRAND = "What's Going Around"
UPDATED = "2026-12-26"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
CATS = ["Very Low", "Low", "Moderate", "High", "Very High"]
NAMES = ["Flu", "COVID-19", "RSV"]
LONG = ["Flu (influenza A)", "COVID-19", "RSV"]
E = html.escape

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def unit(st, co):
    if st == "District of Columbia": return "Washington, DC"
    return f"{co} {'Parish' if st == 'Louisiana' else 'County'}"

def short(st, co):
    if st == "District of Columbia": return "Washington, DC"
    return f"{unit(st, co)}, {data.ABBR[st]}"

def cpath(st, co):
    if st == "District of Columbia": return "/district-of-columbia/washington-dc/"
    return f"/{slug(st)}/{slug(unit(st, co))}/"

def fmtdate(d):
    y, m, dd = map(int, d.split("-"))
    return date(y, m, dd).strftime("%B %-d, %Y")

ROWS = data.rows()
BYSTATE = {}
for r in ROWS: BYSTATE.setdefault(r["state"], []).append(r)
urls = []

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:#1d2430;background:#f7f8fa;line-height:1.55;font-size:17px}
a{color:#0b6e73}a:hover{color:#084f53}
.top{background:#fff;border-bottom:1px solid #e3e6ea}.top .in{max-width:1040px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.logo{font-weight:800;font-size:20px;color:#1d2430;text-decoration:none;letter-spacing:-.3px}.logo span{color:#0b6e73}
.nav a{margin-left:18px;text-decoration:none;font-size:15px;color:#3d4756}.nav a:hover{color:#0b6e73}
main{max-width:1040px;margin:0 auto;padding:28px 20px 48px}
h1{font-size:clamp(28px,4.4vw,42px);line-height:1.15;margin:.2em 0 .35em;letter-spacing:-.6px}
h2{font-size:24px;margin:1.8em 0 .5em;letter-spacing:-.3px}h3{font-size:18px;margin:1.2em 0 .3em}
.lead{font-size:19px;color:#3d4756;max-width:760px}
.crumbs{font-size:14px;color:#6b7482}.crumbs a{color:#6b7482}
.tool{background:#fff;border:1px solid #e3e6ea;border-radius:14px;padding:22px;margin:22px 0;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.pick{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:14px}.pick select{font:inherit;font-size:16px;padding:9px 12px;border:1px solid #c9ced6;border-radius:8px;background:#fff;min-width:200px}
.summary{font-size:22px;font-weight:700;margin:6px 0 4px}.sub{color:#5a6472;font-size:15px}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:16px}
.card{border:1px solid #e3e6ea;border-radius:12px;padding:16px;background:#fcfcfd}.card h3{margin:0 0 6px;font-size:16px;color:#3d4756}
.level{font-size:26px;font-weight:800}.lv0{color:#2e7d32}.lv1{color:#689f38}.lv2{color:#c78a00}.lv3{color:#e65100}.lv4{color:#c62828}
.bar{display:flex;gap:4px;margin:10px 0}.bar span{flex:1;height:8px;border-radius:4px;background:#e6e9ed}
.bar .b0{background:#2e7d32}.bar .b1{background:#7cb342}.bar .b2{background:#f9a825}.bar .b3{background:#ef6c00}.bar .b4{background:#c62828}
.trend{font-size:14px;color:#5a6472}
.share{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}.btn{font:inherit;font-size:15px;border:1px solid #0b6e73;color:#0b6e73;background:#fff;border-radius:8px;padding:8px 14px;cursor:pointer;text-decoration:none}.btn.p{background:#0b6e73;color:#fff}
.note{background:#fff8e6;border:1px solid #f0dca8;border-radius:10px;padding:12px 16px;font-size:15px;margin:18px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:8px 18px;padding:0;list-style:none}.grid li a{text-decoration:none}
.pill{display:inline-block;font-size:12px;font-weight:700;border-radius:20px;padding:1px 8px;margin-left:6px;color:#fff;vertical-align:2px}.p3{background:#ef6c00}.p4{background:#c62828}
details{background:#fff;border:1px solid #e3e6ea;border-radius:10px;padding:12px 16px;margin:10px 0}summary{font-weight:700;cursor:pointer}
table{border-collapse:collapse;width:100%;background:#fff;font-size:15px}th,td{border:1px solid #e3e6ea;padding:9px 11px;text-align:left;vertical-align:top}th{background:#f1f3f5}
pre{white-space:pre-wrap;word-break:break-all;background:#f1f3f5;border-radius:8px;padding:10px;font-size:13px}
footer{border-top:1px solid #e3e6ea;background:#fff;font-size:14px;color:#5a6472}footer .in{max-width:1040px;margin:0 auto;padding:22px 20px}footer a{color:#5a6472;margin-right:14px}
body.embed{background:#fff}body.embed .top,body.embed footer,body.embed .noembed{display:none}body.embed main{padding:8px}body.embed main>:not(#tool){display:none}body.embed .tool{margin:0;border:0;box-shadow:none;padding:6px}
.req{background:#fff;border:1px solid #e3e6ea;border-radius:14px;padding:20px;margin:28px 0}.req h2{margin-top:0}.req form{display:grid;gap:10px;max-width:560px}.req label{font-size:14px;font-weight:600;color:#3d4756}.req input,.req select,.req textarea{font:inherit;font-size:16px;padding:9px 12px;border:1px solid #c9ced6;border-radius:8px;width:100%;background:#fff}.req .ok{font-weight:600;color:#0b6e73}
.credit{display:none;font-size:13px;margin-top:10px}body.embed .credit{display:block}
"""

import hashlib
CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]


def head(title, desc, path, extra=""):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="msvalidate.01" content="5A1E47EEA06EA72D12C96F2F3EBBB049">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{DOMAIN}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{DOMAIN}{path}"><meta property="og:type" content="website"><meta property="og:site_name" content="{BRAND}">
<meta name="twitter:card" content="summary"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/style.css?v={CSSV}"><script async src="https://www.googletagmanager.com/gtm.js?id=GTM-W4LQSC86"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());</script>{extra}
</head><body><header class="top"><div class="in"><a class="logo" href="/">What's <span>Going Around</span></a>
<nav class="nav"><a href="/#places">Places</a><a href="/how-long-contagious/">How long contagious</a><a href="/stomach-bug/">Stomach bug</a><a href="/about/">About the data</a></nav></div></header><main>"""

FOOT = f"""</main><footer><div class="in"><p>{BRAND} shows community virus trends compiled from CDC National Wastewater Surveillance System data. It isn't medical advice and can't tell you whether you or anyone else is sick. Talk to a doctor or your state health department about symptoms. In an emergency, call 911.</p>
<p><a href="/about/">About the data</a><a href="/about/#contact">Contact</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/sitemap.xml">Sitemap</a></p><p>Updated {fmtdate(UPDATED)}.</p></div></footer>"""

def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

def crumbs(items):
    lst = [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + p} for i, (n, p) in enumerate(items)]
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": lst})

def faq_ld(faqs):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in faqs]})

def faq_html(faqs):
    return "".join(f"<details><summary>{E(q)}</summary><p>{a}</p></details>" for q, a in faqs)

def write(path, content):
    fp = os.path.join(OUT, path.strip("/"), "index.html") if path.endswith("/") else os.path.join(OUT, path.lstrip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(content)
    if path.endswith("/"): urls.append(path)

def snapshot_cards(L):
    out = []
    for k in range(3):
        a = L[k]
        if a is None:
            out.append(f'<div class="card"><h3>{LONG[k]}</h3><div class="level" style="color:#999">No data</div><div class="trend">Not reported this week.</div></div>')
        else:
            bar = "".join(f'<span class="{"b%d" % a if i <= a else ""}"></span>' for i in range(5))
            out.append(f'<div class="card"><h3>{LONG[k]}</h3><div class="level lv{a}">{CATS[a]}</div><div class="bar">{bar}</div><div class="trend">Week ending {fmtdate_short(None)}</div></div>')
    return "".join(out)

def fmtdate_short(_):
    return ""

def summary_text(where, L):
    hi = [NAMES[k] for k in range(3) if L[k] is not None and L[k] >= 3]
    if hi:
        return f"{' and '.join(hi)} {'are' if len(hi) > 1 else 'is'} high in {where}."
    if all(x is None for x in L):
        return f"No recent wastewater data for {where}."
    return f"Virus levels are low to moderate in {where}."

def level_sentence(L):
    parts = []
    for k in range(3):
        if L[k] is not None: parts.append(f"{NAMES[k]} {CATS[L[k]].lower()}")
    return ", ".join(parts)

TOOL_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool.js")).read()

STALE_DAYS = 10

def is_stale(week):
    y, m, d = map(int, week.split("-")); u = date(*map(int, UPDATED.split("-")))
    return (u - date(y, m, d)).days > STALE_DAYS

def state_note(st):
    n = getattr(data, "STATE_NOTES", {}).get(st)
    if n and UPDATED <= n["until"]:
        return f'<div class="note stalenote">{E(n["text"])}</div>'
    return ""

def tool_block(st, co, snap):
    """Interactive widget. snap = baked levels for no-JS / fallback."""
    if snap:
        cards = []
        for k in range(3):
            a = snap["L"][k]
            if a is None:
                cards.append(f'<div class="card"><h3>{LONG[k]}</h3><div class="level" style="color:#999">No data</div><div class="trend">Not reported in this sample week.</div></div>')
            else:
                bar = "".join(f'<span class="{"b%d" % a if i <= a else ""}"></span>' for i in range(5))
                cards.append(f'<div class="card"><h3>{LONG[k]}</h3><div class="level lv{a}">{CATS[a]}</div><div class="bar">{bar}</div><div class="trend">Wastewater level</div></div>')
        stale = is_stale(snap["week"])
        summ = summary_text(unit(st, co) + (" in the latest samples" if stale else " this week"), snap["L"])
        sub = f"{short(st, co)} · Samples through {fmtdate(snap['week'])}" + (" · Older data: newest samples available" if stale else "")
        cards = "".join(cards)
    else:
        cards, summ, sub = "", "Loading this week's levels...", ""
    return f"""<section class="tool" id="tool" data-state="{E(st)}" data-county="{E(co)}">
<div class="pick"><select id="st" aria-label="State"></select><select id="co" aria-label="County"></select></div>
<div class="summary" id="summary">{E(summ)}</div><div class="sub" id="sub">{E(sub)}</div>
<div class="cards" id="cards">{cards}</div>
<div class="share noembed"><button class="btn p" id="shareBtn" type="button">Share this</button><button class="btn" id="copyBtn" type="button">Copy link</button><button class="btn" id="embedBtn" type="button">Embed on your site</button></div>
<pre id="embedcode" class="noembed" hidden></pre>
<div class="credit">Wastewater data from CDC NWSS. <a href="{DOMAIN}/" target="_blank" rel="noopener">See more at {BRAND}</a></div>
</section>"""

PAGES = {cpath(r["state"], r["county"]): (r["state"], r["county"]) for r in ROWS}
PAGEMAP_JS = "const PAGES=" + json.dumps({f"{st}|{co}": p for p, (st, co) in PAGES.items()}) + ";"

def script():
    return f"<script>{PAGEMAP_JS}\n{TOOL_JS}</script>"

US_STATES = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado","Connecticut","Delaware","District of Columbia","Florida","Georgia","Hawaii","Idaho","Illinois","Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland","Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana","Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York","North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania","Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah","Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"]
FORM = "https://formsubmit.co/ajax/hello@virusgoingaround.org"

def request_form(st=None):
    opts = "".join(f'<option{" selected" if x == st else ""}>{E(x)}</option>' for x in US_STATES)
    if not st: opts = '<option value="" selected disabled>Pick a state</option>' + opts
    return f"""<section class="req noembed" id="request"><h2>Don't see your county? Request it</h2>
<p class="sub">We add pages for the places people ask for. Please don't include any health details.</p>
<form onsubmit="return vgaReq(event,this)">
<label for="rq-st">State</label><select id="rq-st" name="state" required>{opts}</select>
<label for="rq-co">County or city</label><input id="rq-co" name="county" required maxlength="80" placeholder="e.g. Alamance County">
<label for="rq-em">Email (optional, to hear when it's live)</label><input id="rq-em" name="email" type="email" maxlength="120" placeholder="you@example.com">
<label for="rq-nt">Anything else? (optional)</label><textarea id="rq-nt" name="note" rows="3" maxlength="400" placeholder="Suggestions for the site"></textarea>
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<button class="btn p" type="submit" style="justify-self:start">Send request</button>
<p class="sub" style="margin:0">By sending, you agree to our <a href="/privacy/">Privacy Policy</a>. We only use your email to tell you about the page you asked for.</p>
<p class="ok" hidden></p></form>
<script>async function vgaReq(e,f){{e.preventDefault();const o=f.querySelector('.ok'),d=Object.fromEntries(new FormData(f));if(d._honey)return false;const b=f.querySelector('button');b.disabled=true;
try{{const r=await fetch('{FORM}',{{method:'POST',headers:{{'Content-Type':'application/json',Accept:'application/json'}},body:JSON.stringify({{state:d.state,county:d.county,email:d.email||'',note:d.note||'',page:location.pathname,_subject:'County request: '+d.county+', '+d.state,_template:'table',_captcha:'false'}})}});if(!r.ok)throw 0;
o.textContent='Thanks, we got your request.';f.reset();if(window.gtag)gtag('event','county_request',{{state:d.state}})}}catch(x){{o.textContent="Sorry, that didn't go through. Please try again, or email hello@virusgoingaround.org."}}o.hidden=false;b.disabled=false;return false}}</script></section>"""

def county_faqs(st, co, r):
    u = unit(st, co)
    return [
        (f"What virus is going around in {u} right now?",
         f"In the latest CDC wastewater samples for {u} (week ending {fmtdate(r['week'])}), levels were: {level_sentence(r['L'])}. The tool at the top of this page loads the newest week automatically. Wastewater shows how much virus a community is shedding, so it can show a rise before clinics see it."),
        (f"Is the flu going around in {u}?",
         f"Flu (influenza A) was {CATS[r['L'][0]].lower()} in {u}'s wastewater in the week ending {fmtdate(r['week'])}." if r['L'][0] is not None else f"{u}'s treatment plants didn't report flu in the latest sample week. Check your state health department's flu report."),
        (f"Is COVID going around in {u}?",
         f"COVID-19 was {CATS[r['L'][1]].lower()} in {u}'s wastewater in the week ending {fmtdate(r['week'])}." if r['L'][1] is not None else f"{u}'s treatment plants didn't report COVID-19 in the latest sample week."),
        (f"Is there a stomach bug going around in {u}?",
         "CDC's wastewater dataset used here covers flu, COVID-19 and RSV, not norovirus. Norovirus usually peaks from December through March. See <a href=\"/stomach-bug/\">stomach bug going around</a> for symptoms, how long it's contagious and how to stop it spreading at home."),
        ("How accurate is wastewater data?",
         "It's a community-level signal, not a count of sick people. Levels depend on how many plants report, rainfall, and how much virus people shed. It's best for spotting whether something is rising or falling. It can't tell you whether a specific person is sick."),
    ]

def county_page(r):
    st, co = r["state"], r["county"]
    u, s = unit(st, co), short(st, co)
    path = cpath(st, co)
    title = f"What's Going Around in {s} This Week: Flu, COVID, RSV"
    desc = f"Is flu, COVID or RSV going around in {u}? See this week's wastewater virus levels near {r['cities']} from CDC data, updated weekly."
    faqs = county_faqs(st, co, r)
    others = [x for x in BYSTATE[st] if x is not r]
    near = "".join(f'<li><a href="{cpath(x["state"], x["county"])}">{E(unit(x["state"], x["county"]))}</a> ({E(x["cities"])})</li>' for x in others)
    ds = ld({"@context": "https://schema.org", "@type": "Dataset", "name": f"Wastewater virus levels, {s}",
             "description": f"Weekly wastewater viral activity levels for influenza A, SARS-CoV-2 and RSV in {u}, compiled from CDC NWSS.",
             "spatialCoverage": s, "temporalCoverage": f"{r['week']}/..", "isBasedOn": "https://data.cdc.gov/d/atcp-73re",
             "creator": {"@type": "Organization", "name": BRAND, "url": DOMAIN}, "license": "https://www.usa.gov/government-works"})
    st_path = "/" + slug(st) + "/"
    body = f"""<div class="crumbs noembed"><a href="/">Home</a> › <a href="{st_path}">{E(st)}</a> › {E(u)}</div>
<h1 class="noembed">What's going around in {E(s)} this week</h1>
<p class="lead noembed">Flu, COVID-19 and RSV levels in wastewater from treatment plants serving {E(r['cities'])} and the rest of {E(u)}. New CDC data usually posts on Fridays.</p>
{state_note(st)}{tool_block(st, co, r)}
<div class="noembed">
<div class="note">Wastewater shows what a whole community is shedding, including people with no symptoms. It doesn't say whether you are sick. Talk to a doctor or your state health department about symptoms.</div>
<h2>What the levels mean</h2>
<p>CDC sorts each plant's results into five levels, from Very Low to Very High, compared with that plant's own history. When a virus is High or Very High, a lot of it is spreading locally, and the chance of running into it at work, school or a holiday gathering may be higher. A rising trend can show up in wastewater several days before clinics see more patients.</p>
<h2>Common questions</h2>
{faq_html(faqs)}
<h2>How long is it contagious?</h2>
<p>Quick answers for <a href="/how-long-contagious/#flu">flu</a>, <a href="/how-long-contagious/#covid">COVID-19</a>, <a href="/how-long-contagious/#rsv">RSV</a>, <a href="/how-long-contagious/#norovirus">norovirus</a>, <a href="/how-long-contagious/#strep">strep</a> and <a href="/how-long-contagious/#cold">colds</a>.</p>
{"<h2>Other places in " + E(st) + "</h2><ul class='grid'>" + near + "</ul>" if near else ""}
<p>Don't see your county? <a href="{st_path}#request">Request it</a>.</p>
<p class="sub">Source: <a href="https://data.cdc.gov/d/atcp-73re" rel="nofollow">CDC National Wastewater Surveillance System</a>. Compiled from third-party sources. See <a href="/about/">about the data</a>.</p>
</div>"""
    write(path, head(title, desc, path, crumbs([("Home", "/"), (st, st_path), (u, path)]) + faq_ld(faqs) + ds) + body + FOOT + script() + "</body></html>")

def state_page(st, lst):
    path = "/" + slug(st) + "/"
    title = f"What's Going Around in {st} This Week: Flu, COVID, RSV by County"
    desc = f"See which viruses are going around in {st} this week. Flu, COVID-19 and RSV wastewater levels by county from CDC data."
    items = []
    for r in sorted(lst, key=lambda x: x["county"]):
        mx = max([x for x in r["L"] if x is not None], default=None)
        pill = f'<span class="pill p{mx}">{CATS[mx]}</span>' if mx is not None and mx >= 3 else ""
        items.append(f'<li><a href="{cpath(st, r["county"])}">{E(unit(st, r["county"]))}</a>{pill}<br><span class="sub">{E(r["cities"])}</span></li>')
    body = f"""<div class="crumbs"><a href="/">Home</a> › {E(st)}</div>
<h1>What's going around in {E(st)} this week</h1>
<p class="lead">Pick a county below for its page, or use the tool for any county with a reporting treatment plant in {E(st)}.</p>
{state_note(st)}{tool_block(st, lst[0]['county'], None)}
<h2>County pages</h2><p class="sub">Tags show any virus at High or above in the week ending {fmtdate(data.SNAP_WEEK)}.</p>
<ul class="grid">{''.join(items)}</ul>
<div class="note">Wastewater data covers flu A, COVID-19 and RSV. It doesn't cover strep, norovirus or colds. Talk to a doctor or your state health department about symptoms.</div>
{request_form(st)}"""
    write(path, head(title, desc, path, crumbs([("Home", "/"), (st, path)])) + body + FOOT + script() + "</body></html>")

def home():
    hot = [r for r in ROWS if any(x is not None and x >= 3 for x in r["L"])]
    hot.sort(key=lambda r: -sum(x or 0 for x in r["L"]))
    hot_items = "".join(f'<li><a href="{cpath(r["state"], r["county"])}">{E(short(r["state"], r["county"]))}</a><br><span class="sub">{E(level_sentence(r["L"]))}</span></li>' for r in hot[:12])
    states = "".join(f'<li><a href="/{slug(st)}/">{E(st)}</a> <span class="sub">({len(v)})</span></li>' for st, v in sorted(BYSTATE.items()))
    faqs = [
        ("What virus is going around right now?", f"In CDC wastewater samples for the week ending {fmtdate(data.SNAP_WEEK)}, COVID-19 was High or Very High in many of the places we track, with flu and RSV rising in some areas. Norovirus, the stomach bug, is also in its usual winter season. Use the tool above for your county."),
        ("Where does this data come from?", "From the CDC National Wastewater Surveillance System, which reports weekly virus levels from sewage treatment plants across the US. We group plants by the counties they serve."),
        ("Does this track strep or the stomach bug?", "No. CDC's dataset used here covers flu A, COVID-19 and RSV. Strep is bacterial and isn't part of it. See our <a href=\"/stomach-bug/\">stomach bug page</a> for norovirus."),
        ("Can I put this on my website?", "Yes. Every county page has an Embed button that gives you a small code snippet. It shows the latest levels and links back here."),
    ]
    title = "What's Going Around: Flu, COVID & RSV Levels Near You This Week"
    desc = "Find out what virus is going around in your county this week. Free local flu, COVID-19 and RSV levels from CDC wastewater data, updated weekly."
    site_ld = ld({"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": DOMAIN + "/"})
    body = f"""<h1>What's going around near you this week</h1>
<p class="lead">Local flu, COVID-19 and RSV levels from wastewater, for any US county with a reporting treatment plant. Pick your state and county.</p>
{tool_block("North Carolina", "Orange", None)}
<h2>Where levels are highest</h2><p class="sub">Places we track with a virus at High or above, week ending {fmtdate(data.SNAP_WEEK)}.</p>
<ul class="grid">{hot_items}</ul>
<h2 id="places">Browse by state</h2><ul class="grid">{states}</ul>
<h2>Common questions</h2>{faq_html(faqs)}
{request_form()}"""
    write("/", head(title, desc, "/", site_ld + faq_ld(faqs)) + body + FOOT + script() + "</body></html>")

CDC = {
    "flu": "https://www.cdc.gov/flu/spread/index.html",
    "resp": "https://www.cdc.gov/respiratory-viruses/guidance/index.html",
    "rsv": "https://www.cdc.gov/rsv/causes/index.html",
    "noro": "https://www.cdc.gov/norovirus/about/index.html",
    "noroprev": "https://www.cdc.gov/norovirus/prevention/index.html",
    "strep": "https://www.cdc.gov/group-a-strep/about/strep-throat.html",
    "cold": "https://www.cdc.gov/common-cold/about/index.html",
}

def contagious():
    path = "/how-long-contagious/"
    rows = [
        ("flu", "Flu", "About 1 day before symptoms start until 5 to 7 days after. Most contagious in the first 3 to 4 days. Young children and people with weak immune systems may spread it longer.", CDC["flu"]),
        ("covid", "COVID-19", "Can spread a day or two before symptoms. CDC advises staying home until you've been fever-free for 24 hours without medicine and symptoms are getting better, then taking extra care (masks, distance, hand washing) for the next 5 days.", CDC["resp"]),
        ("rsv", "RSV", "Usually 3 to 8 days. Some infants and people with weak immune systems can spread it for up to 4 weeks, even after symptoms stop.", CDC["rsv"]),
        ("norovirus", "Norovirus (stomach bug)", "Most contagious while sick and for the first few days after feeling better. The virus can stay in stool for 2 weeks or more, so careful hand washing matters after recovery.", CDC["noro"]),
        ("strep", "Strep throat", "Until you've taken antibiotics for at least 12 hours. Without treatment, people can spread it for 2 to 3 weeks.", CDC["strep"]),
        ("cold", "Common cold", "Most contagious in the first 2 to 3 days of symptoms, but you can spread it for up to about 2 weeks.", CDC["cold"]),
    ]
    faqs = [(f"How long is {n.split(' (')[0].lower() if n != 'COVID-19' else 'COVID-19'} contagious?", t) for _, n, t, _ in rows]
    title = "How Long Is the Flu, COVID, RSV or Stomach Bug Contagious?"
    desc = "How long flu, COVID-19, RSV, norovirus, strep throat and colds are contagious, and when it's OK to go back to work or school, from CDC guidance."
    secs = "".join(f'<h2 id="{i}">How long is {E(n)} contagious?</h2><p>{E(t)}</p><p class="sub">Source: <a href="{u}" rel="nofollow">CDC</a></p>' for i, n, t, u in rows)
    table = "".join(f'<tr><td><a href="#{i}">{E(n)}</a></td><td>{E(t)}</td></tr>' for i, n, t, _ in rows)
    body = f"""<div class="crumbs"><a href="/">Home</a> › How long contagious</div>
<h1>How long is it contagious?</h1>
<p class="lead">Quick answers for the illnesses most likely going around this winter, compiled from CDC guidance. Your doctor, school or employer may have their own rules.</p>
<table><tr><th>Illness</th><th>How long it's contagious</th></tr>{table}</table>
{secs}
<div class="note">This is general information, not medical advice. Talk to a doctor or your state health department about symptoms, and get care right away for trouble breathing, chest pain, confusion, signs of dehydration or a high fever in a baby.</div>
<p>See <a href="/">what's going around in your county</a>.</p>"""
    write(path, head(title, desc, path, crumbs([("Home", "/"), ("How long contagious", path)]) + faq_ld(faqs)) + body + FOOT + "</body></html>")

def stomach():
    path = "/stomach-bug/"
    faqs = [
        ("Is there a stomach bug going around?", "Norovirus, the most common cause of the stomach bug, usually peaks from December through March in the US. News reports in December 2026 citing WastewaterSCAN described norovirus rising in wastewater across much of the country."),
        ("What are the symptoms of norovirus?", "Sudden vomiting and diarrhea, often with nausea and stomach cramps. Some people also get a fever, headache or body aches. Symptoms usually start 12 to 48 hours after exposure and last 1 to 3 days."),
        ("How long is the stomach bug contagious?", "You're most contagious while sick and for the first few days after you feel better. The virus can stay in stool for 2 weeks or more."),
        ("Does hand sanitizer kill norovirus?", "Not well. CDC recommends washing hands with soap and water, and cleaning surfaces with a bleach solution or a cleaner registered by the EPA for norovirus."),
        ("When should I get medical care?", "Watch for dehydration: peeing much less, dry mouth and throat, or feeling dizzy when standing. Young children, older adults and people with other health problems are at higher risk. Talk to a doctor or your state health department about symptoms."),
    ]
    title = "Stomach Bug Going Around? Norovirus Symptoms and How Long It's Contagious"
    desc = "Is a stomach bug going around? Norovirus symptoms, how long it lasts, how long it's contagious and how to keep it from spreading at home, from CDC guidance."
    body = f"""<div class="crumbs"><a href="/">Home</a> › Stomach bug</div>
<h1>Is a stomach bug going around?</h1>
<p class="lead">If it's winter and people around you are suddenly vomiting, norovirus is the most likely cause. It spreads fast in homes, schools, offices and on cruise ships.</p>
<div class="note">The CDC wastewater dataset we use covers flu, COVID-19 and RSV, not norovirus. For norovirus in wastewater, see <a href="https://data.wastewaterscan.org/" rel="nofollow">WastewaterSCAN</a>, run by Stanford and Emory.</div>
{faq_html(faqs)}
<h2>How to stop it spreading at home</h2>
<p>Wash hands with soap and water, especially after the bathroom and before handling food. People who are sick shouldn't cook for others while sick and for at least 2 days after symptoms stop. Clean up vomit and diarrhea right away, then disinfect the area. Wash soiled laundry on the longest cycle and machine dry it.</p>
<p class="sub">Sources: <a href="{CDC['noro']}" rel="nofollow">CDC: About norovirus</a>, <a href="{CDC['noroprev']}" rel="nofollow">CDC: Preventing norovirus</a>. Compiled from third-party sources.</p>
<p>See <a href="/">flu, COVID and RSV levels in your county</a> or <a href="/how-long-contagious/">how long other illnesses are contagious</a>.</p>"""
    write(path, head(title, desc, path, crumbs([("Home", "/"), ("Stomach bug", path)]) + faq_ld(faqs)) + body + FOOT + "</body></html>")

def about():
    path = "/about/"
    body = f"""<div class="crumbs"><a href="/">Home</a> › About the data</div>
<h1>About the data</h1>
<p class="lead">{BRAND} turns CDC wastewater data into a simple local answer: what's spreading where you live this week.</p>
<h2>Where it comes from</h2>
<p>Each week, treatment plants send sewage samples to labs that measure flu A, SARS-CoV-2 (the virus that causes COVID-19) and RSV. The CDC National Wastewater Surveillance System publishes the results as a <a href="https://data.cdc.gov/d/atcp-73re" rel="nofollow">public dataset</a> and sorts each plant into a wastewater viral activity level from Very Low to Very High. New data usually posts on Fridays.</p>
<h2>How we turn it into a county level</h2>
<p>Many plants serve more than one county, and some counties have several plants. For each county, we take every plant that lists it, weight each plant's level by the number of people it serves, and round to the nearest level. The trend compares that with the week before.</p>
<h2>Limits</h2>
<p>Wastewater is a community signal, not a diagnosis. Results can shift with rainfall, lab changes and which plants report in a given week. Counties without a reporting plant don't appear. Levels are relative to each plant's own history, so High in one place isn't the same number of virus copies as High somewhere else. The data doesn't cover strep, norovirus, colds or other illnesses.</p>
<h2>Which places have pages</h2>
<p>We started with the metro areas where Google searches for "virus going around" are highest relative to population, plus the largest US metros. The tool on every page works for any county with a reporting plant.</p>
<h2 id="contact">Contact</h2>
<p>Questions, corrections or ideas: <a href="mailto:hello@virusgoingaround.org">hello@virusgoingaround.org</a></p>
<p>Media and press: <a href="mailto:press@virusgoingaround.org">press@virusgoingaround.org</a></p>
<p class="sub">We can't give medical advice. Talk to a doctor or your state health department about symptoms.</p>
<p class="sub">Compiled from third-party sources. {BRAND} isn't affiliated with CDC.</p>"""
    org = ld({"@context": "https://schema.org", "@type": "Organization", "name": BRAND, "url": DOMAIN + "/", "email": "hello@virusgoingaround.org", "contactPoint": [{"@type": "ContactPoint", "contactType": "media relations", "email": "press@virusgoingaround.org"}, {"@type": "ContactPoint", "contactType": "customer support", "email": "hello@virusgoingaround.org"}]})
    write(path, head(f"About the Data | {BRAND}", "How What's Going Around turns CDC wastewater surveillance data into weekly county flu, COVID-19 and RSV levels, and the limits of the data.", path, org) + body + FOOT + "</body></html>")

def privacy():
    path = "/privacy/"
    body = f"""<h1>Privacy</h1><p>Updated {fmtdate(UPDATED)}.</p>
<p>{BRAND} has no accounts and doesn't ask for health information. If you use the county request form, we receive the state and county you enter, plus your email and note if you add them. The form is delivered to us by FormSubmit. We use your email only to tell you about the page you asked for, and we don't sell it. The state and county you pick in the lookup tool stay in your browser and in the page address.</p>
<p>Your browser loads data directly from data.cdc.gov, so CDC's servers see a standard web request. Our host, Cloudflare, keeps standard server logs for security and performance. We use Google Analytics to count visits and see which pages are useful. It uses cookies and collects information such as pages viewed, device type and approximate location. See <a href=\"https://policies.google.com/technologies/partner-sites\" rel=\"nofollow\">how Google uses this data</a>.</p>
<p>We may update this page. Changes take effect when posted.</p>"""
    write(path, head(f"Privacy | {BRAND}", f"Privacy policy for {BRAND}.", path) + body + FOOT + "</body></html>")

def terms():
    path = "/terms/"
    body = f"""<h1>Terms of use</h1><p>Updated {fmtdate(UPDATED)}.</p>
<p>{BRAND} provides general information compiled from third-party sources, mainly CDC wastewater data. It isn't medical advice, diagnosis or treatment, and it can't tell you whether you or anyone else is sick. Check the original sources, which we link on each page, and talk to a doctor or your state health department about any symptoms. In an emergency, call 911.</p>
<p>Data may be delayed, incomplete or wrong. The site is provided as is, without warranties of any kind. To the fullest extent the law allows, we aren't liable for any loss or harm from using it or relying on it.</p>
<p>You may embed the widget and link to any page. Please don't present the data as your own or imply we endorse you.</p>
<p>We may change these terms. Using the site after a change means you accept it.</p>"""
    write(path, head(f"Terms of Use | {BRAND}", f"Terms of use for {BRAND}.", path) + body + FOOT + "</body></html>")

def static():
    k=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"indexnow.key")).read().strip()
    open(os.path.join(OUT, k+".txt"), "w").write(k)
    open(os.path.join(OUT, "style.css"), "w").write(CSS.strip())
    open(os.path.join(OUT, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b6e73"/><circle cx="32" cy="32" r="12" fill="none" stroke="#fff" stroke-width="5"/><g stroke="#fff" stroke-width="5" stroke-linecap="round"><path d="M32 8v8M32 48v8M8 32h8M48 32h8M15 15l6 6M43 43l6 6M15 49l6-6M43 21l6-6"/></g></svg>')
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    open(os.path.join(OUT, "404.html"), "w").write(head(f"Page not found | {BRAND}", "Page not found.", "/404.html") + '<h1>Page not found</h1><p><a href="/">See what\'s going around near you</a>.</p>' + FOOT + "</body></html>")
    open(os.path.join(OUT, "rows.json"), "w").write(json.dumps([[r["state"], r["county"]] for r in ROWS]))
    sm = "".join(f"<url><loc>{DOMAIN}{u}</loc><lastmod>{UPDATED}</lastmod></url>" for u in urls)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
    home()
    for st, lst in BYSTATE.items(): state_page(st, lst)
    for r in ROWS: county_page(r)
    contagious(); stomach(); about(); privacy(); terms(); static()
    print(len(urls), "pages")

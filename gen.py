"""Generate Thel case study roundup pages from roundups_data.py."""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from roundups_data import PAGES
from disclosure import fix as _fix_disc

SITE = os.environ.get("THEL_SITE", "/home/claude/thel")
U = "https://www.thelgrowth.com"
T = os.path.dirname(__file__)
HEAD = open(f"{T}/tpl_head.html").read()
STYLE = open(f"{T}/tpl_style.html").read()
TOP = open(f"{T}/tpl_top.html").read().replace('<a href="/guides/">Guides</a>', '<a href="/case-studies/">Case studies</a><a href="/guides/">Guides</a>')
EXTRA_CSS = "<style>.note{border:1px solid var(--rule);padding:14px 18px;font-size:17px;line-height:1.5;color:var(--ink-soft);margin:0 0 28px}.cs-src{font-size:16px;color:var(--wash);margin:-6px 0 12px}.take{border-left:2px solid var(--ink);padding-left:14px}</style>"
DATE = "2026-12-21"
NICE = "December 21, 2026"
e = html.escape

def page_html(path, title, desc, body, schema):
    return (HEAD + f"<title>{e(title)} | Thel</title>\n" +
        '<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
        f'<link rel="canonical" href="{U}{path}">\n<meta name="description" content="{e(desc)}">\n'
        f'<meta property="og:type" content="article">\n<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n'
        f'<meta property="og:url" content="{U}{path}">\n<meta property="og:image" content="{U}/logo-square.png">\n<meta name="twitter:card" content="summary">\n'
        + STYLE + EXTRA_CSS + '\n<script type="application/ld+json">\n' + json.dumps(schema, indent=1) + "\n</script>\n" + TOP + "\n<main>\n" + body +
        '\n<div class="cta"><a class="call" href="/#contact">Get in touch</a></div>\n</main>\n<footer>Thel LLC &middot; Chapel Hill, North Carolina &middot; <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a></footer>\n</body>\n</html>\n')

def build_page(p):
    path = f"/case-studies/{p['slug']}/"
    n = len(p["cases"])
    rows = "".join(f'<tr><td><a href="#c{i+1}">{e(c["name"])}</a></td><td data-label="Channel">{e(c["channel"])}</td><td data-label="Result">{e(c["headline"])}</td></tr>' for i, c in enumerate(p["cases"]))
    items = ""
    for i, c in enumerate(p["cases"]):
        items += (f'<h2 id="c{i+1}">{i+1}. {e(c["name"])}: {e(c["headline"])}</h2>\n'
                  f'<p class="cs-src">Source: <a href="{e(c["url"])}" rel="nofollow noopener" target="_blank">{e(c["source"])}</a> &middot; {e(c["channel"])}</p>\n'
                  f'<p>{c["what"]}</p>\n<p>{c["result"]}</p>\n<p class="take"><b>What to take from it:</b> {c["take"]}</p>\n')
    faq = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>\n' for q, a in p["faq"])
    srcs = "".join(f'<li><a href="{e(c["url"])}" rel="nofollow noopener" target="_blank">{e(c["source"])}: {e(c["name"])}</a></li>' for c in p["cases"])
    related = "".join(f'<li><a href="/case-studies/{s}/">{e(t)}</a></li>' for s, t in p.get("related", []))
    body = (f'<p class="kicker">Case studies &middot; {e(p["industry"])}</p>\n<h1>{e(p["h1"])}</h1>\n'
            f'<p class="meta">By Jonathan, Thel &middot; Updated <time datetime="{DATE}">{NICE}</time></p>\n'
            '<p class="meta disclosure">Researched and drafted with Claude, Anthropic\'s AI assistant, with every case linked to its original source. Reviewed by Jonathan.</p>\n'
            f'<p class="lede">{p["lede"]}</p>\n'
            f'<p class="note">These are case studies published by other companies, summarized in our own words and linked to the originals. Thel did not do this work, and the results belong to the businesses and partners named. Figures are as each source reported them and haven\'t been independently verified. Results vary by business, budget and market.</p>\n'
            f'<h2>The {n} case studies at a glance</h2>\n<table><thead><tr><th>Business</th><th>Channel</th><th>Result</th></tr></thead><tbody>{rows}</tbody></table>\n'
            + items +
            f'<h2>Patterns across these case studies</h2>\n{p["patterns"]}\n'
            f'<h2>Where to start</h2>\n{p["start"]}\n'
            f'<h2>Frequently asked questions</h2>\n{faq}'
            + (f'<h2>More case study roundups</h2>\n<ul class="sources">{related}<li><a href="/case-studies/">All case study roundups</a></li></ul>\n') +
            f'<h2>Sources</h2>\n<ul class="sources">{srcs}</ul>\n')
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": U + "/#org", "name": "Thel LLC", "url": U + "/", "logo": {"@type": "ImageObject", "url": U + "/logo-square.png"}},
        {"@type": "Article", "@id": U + path + "#article", "headline": p["title"], "description": p["desc"], "datePublished": DATE, "dateModified": DATE,
         "mainEntityOfPage": U + path, "author": {"@type": "Person", "name": "Jonathan", "worksFor": {"@id": U + "/#org"}}, "publisher": {"@id": U + "/#org"},
         "citation": [c["url"] for c in p["cases"]]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": U + "/"},
            {"@type": "ListItem", "position": 2, "name": "Case studies", "item": U + "/case-studies/"},
            {"@type": "ListItem", "position": 3, "name": p["industry"], "item": U + path}]}]}
    os.makedirs(SITE + path, exist_ok=True)
    open(SITE + path + "index.html", "w").write(_fix_disc(page_html(path, p["title"], p["desc"], body, schema)))
    return path

def build_hub():
    path = "/case-studies/"
    cards = "".join(f'<a class="card" href="/case-studies/{p["slug"]}/"><p class="kicker">{e(p["industry"])}</p><h2>{e(p["h1"])}</h2><p>{e(p["desc"])}</p></a>' for p in PAGES)
    body = ('<p class="kicker">Case studies</p>\n<h1>Marketing Case Studies by Industry</h1>\n'
            f'<p class="meta">Updated <time datetime="{DATE}">{NICE}</time></p>\n'
            '<p class="lede">Real, published results from businesses in the industries we work with: what they did in search, ads, SEO, email and AI search, and what it changed. Each roundup links every case to its original source and pulls out what a smaller business can use.</p>\n'
            '<p class="note">These roundups summarize case studies published by other companies. Thel did not do this work. Figures are as each source reported them.</p>\n' + cards)
    schema = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Marketing Case Studies by Industry", "url": U + path,
              "hasPart": [{"@type": "Article", "headline": p["title"], "url": f"{U}/case-studies/{p['slug']}/"} for p in PAGES]}
    os.makedirs(SITE + path, exist_ok=True)
    open(SITE + path + "index.html", "w").write(_fix_disc(page_html(path, "Marketing Case Studies by Industry", "Roundups of real, published marketing case studies by industry, with what each business did, the results and what a smaller business can take from it.", body, schema)))

if __name__ == "__main__":
    for p in PAGES:
        print(build_page(p))
    build_hub()

"""Generate Thel service pages, tools and budget guides from pages2_data.py."""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen import HEAD, STYLE, TOP, EXTRA_CSS, U, SITE
from pages2_data import PAGES2

e = html.escape
DATE = "2026-12-21"
NICE = "December 21, 2026"
FORM_CSS = """<style>
.tool{border:1px solid var(--rule);padding:22px 22px 8px;margin:10px 0 30px}
.tool label{display:block;font-family:var(--brush);font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--ink-soft);margin:0 0 6px}
.tool input,.tool select,.tool textarea{width:100%;font:inherit;font-size:18px;padding:9px 10px;border:1px solid var(--rule);background:#fbf9f4;color:var(--ink);margin:0 0 16px;border-radius:2px}
.tool .row{display:grid;grid-template-columns:1fr 1fr;gap:0 16px}
.tool button{font-family:var(--brush);font-size:13px;letter-spacing:.3em;text-transform:uppercase;background:var(--ink);color:var(--paper);border:0;padding:12px 26px;cursor:pointer;border-radius:2px;margin:0 0 16px}
.out{background:#fbf9f4;border-left:2px solid var(--ink);padding:14px 18px;margin:0 0 18px}
.out p{margin:0 0 8px}.out ol{margin:0 0 8px 20px}.msg{font-size:17px;color:var(--ink-soft)}
@media (max-width:560px){.tool .row{grid-template-columns:1fr}}
</style>"""

def build(p):
    path = p["path"]
    faq = "".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>\n' for q, a in p.get("faq", []))
    srcs = "".join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a></li>' for t, u in p.get("sources", []))
    body = (f'<p class="kicker">{e(p["kicker"])}</p>\n<h1>{e(p["h1"])}</h1>\n'
            f'<p class="meta">By Jonathan, Thel &middot; Updated <time datetime="{DATE}">{NICE}</time></p>\n'
            + (f'<p class="meta disclosure">Researched and drafted with Claude, Anthropic\'s AI assistant, with sources linked throughout.</p>\n' if p.get("disclose", True) else "")
            + f'<p class="lede">{p["lede"]}</p>\n' + p["body"]
            + (f'<h2>Frequently asked questions</h2>\n{faq}' if faq else "")
            + (f'<h2>Sources</h2>\n<ul class="sources">{srcs}</ul>\n' if srcs else ""))
    crumbs = [("Home", U + "/")] + p.get("crumbs", []) + [(p["short"], U + path)]
    graph = [{"@type": "Organization", "@id": U + "/#org", "name": "Thel LLC", "url": U + "/", "logo": {"@type": "ImageObject", "url": U + "/logo-square.png"}},
             {"@type": p.get("schema_type", "Article"), "@id": U + path + "#main", "name" if p.get("schema_type") in ("Service", "WebApplication") else "headline": p["title"],
              "description": p["desc"], "url": U + path, **({"datePublished": DATE, "dateModified": DATE, "author": {"@type": "Person", "name": "Jonathan", "worksFor": {"@id": U + "/#org"}}, "publisher": {"@id": U + "/#org"}} if p.get("schema_type", "Article") == "Article" else {}),
              **({"provider": {"@id": U + "/#org"}, "areaServed": "United States", "serviceType": p["short"]} if p.get("schema_type") == "Service" else {}),
              **({"applicationCategory": "BusinessApplication", "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}} if p.get("schema_type") == "WebApplication" else {})},
             {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}]
    if p.get("faq"):
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    schema = {"@context": "https://schema.org", "@graph": graph}
    page = (HEAD + f"<title>{e(p['title'])} | Thel</title>\n" +
            '<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
            f'<link rel="canonical" href="{U}{path}">\n<meta name="description" content="{e(p["desc"])}">\n'
            f'<meta property="og:type" content="article">\n<meta property="og:title" content="{e(p["title"])}">\n<meta property="og:description" content="{e(p["desc"])}">\n'
            f'<meta property="og:url" content="{U}{path}">\n<meta property="og:image" content="{U}/logo-square.png">\n<meta name="twitter:card" content="summary">\n'
            + STYLE + EXTRA_CSS + FORM_CSS + '\n<script type="application/ld+json">\n' + json.dumps(schema, indent=1) + "\n</script>\n" + TOP + "\n<main>\n" + body +
            '\n<div class="cta"><a class="call" href="/#contact">Get in touch</a></div>\n</main>\n<footer>Thel LLC &middot; Chapel Hill, North Carolina &middot; <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a></footer>\n'
            + p.get("script", "") + '</body>\n</html>\n')
    os.makedirs(SITE + path, exist_ok=True)
    from disclosure import fix as _fix_disc
    open(SITE + path + "index.html", "w").write(_fix_disc(page))
    return path

if __name__ == "__main__":
    for p in PAGES2:
        print(build(p))

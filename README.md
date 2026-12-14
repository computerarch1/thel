# adasecho.com source

Static site generator. `python3 build.py G-B8SKQ9HHPZ` writes the site to `site/`.

- content.py: pages, services, cities (Triangle + WNC), guides
- shops.py: body shop directory (Google ratings shown as text with links, never AggregateRating)
- news.py: news posts. Each needs slug, kind, date, title, seo_title, desc, body (HTML), sources [(label, url)]
- src/: diagrams and icons

Deploy: Cloudflare Pages project `adasecho-site` (direct upload of a zip of `site/`).

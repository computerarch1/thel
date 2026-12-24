# Thel page scripts (backup)

Scripts that generate pages for thelgrowth.com (repo `computerarch1/thel`, branch `main`).
Backed up Dec 23, 2026 after a workspace reset. Restore with:

    git clone --branch thel-tools https://github.com/computerarch1/thel.git thel_tools

## Rule: the live HTML on `main` is the source of truth
Some live pages were edited by hand after their scripts last ran. Before committing anything
a script writes, run it against a copy of the site and check `git diff` shows only the change
you meant:

    cp -r ~/thel /tmp/thelcheck
    THEL_SITE=/tmp/thelcheck python3 <script>.py
    cd /tmp/thelcheck && git diff --stat

## Status (checked Dec 23, 2026)
Rebuild their live pages exactly (safe to run):
- `kant_page.py`: /guides/what-would-kant-think-of-ai/
- `jesus_page.py`: /guides/what-would-jesus-think-of-ai/
- `church_page.py`: /services/church-ai-policy/ (imports the form and sources from jesus_page.py)
- `human_page.py`: /services/human-content-writing/ (Jonathan's own text, verbatim. Never edit INTRO, never add AI copy or the disclosure.)
- `philo_pages.py`: /guides/philosophers-on-ai/ and /guides/what-would-socrates-think-of-ai/
- `gen.py` case study roundups, except the two below

OLDER than live (do NOT run over the whole site; port the live edits first):
- `gen.py`: /case-studies/index.html and /case-studies/veterinary-marketing/ (live has the vet research link and more roundups; vetstudy.py was lost)
- `gen2.py` + `pages2_data.py`: several /services/ pages (ai-search-visibility, google-ads, growth-strategy, seo) and budget guides
- `hire.py` + `hire_data.py`: most /hire/ pages

Lost and not recreated: `vetstudy.py`, `vetstudy_data.py`, `aio.js`.

## Shared pieces
- `tpl_head.html`, `tpl_style.html`, `tpl_top.html`: rebuilt from a live page (they match).
- `disclosure.py`: moves the "Researched and drafted with Claude" line from the top of a page into
  the footer as an italic footnote (* ...). gen.py and gen2.py apply it to every page they write.
- Output folder: `THEL_SITE` env var, default `/home/claude/thel`.

## Writing rules for Thel pages
No em dashes, never "actually", no emojis. No pricing (flat fee, quoted after a call). Keep Jonathan's
last name off Thel pages. Use "may" for predicted outcomes in outreach copy.

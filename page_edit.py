"""Helpers for small edits to live Thel pages (the live HTML is the source of truth).
Use: from page_edit import Page; p = Page("/guides/x/"); p.insert_before(...); p.add_faq(q, a); p.save("2026-12-24")
SITE comes from THEL_SITE (default /home/claude/thel)."""
import os, re, json, html

SITE = os.environ.get("THEL_SITE", "/home/claude/thel")


class Page:
    def __init__(self, path):
        self.f = os.path.join(SITE, path.strip("/"), "index.html")
        self.t = open(self.f).read()

    def _one(self, s):
        n = self.t.count(s)
        if n != 1:
            raise SystemExit(f"{self.f}: anchor found {n} times: {s[:60]!r}")

    def insert_before(self, anchor, new):
        self._one(anchor)
        self.t = self.t.replace(anchor, new + anchor)

    def insert_after(self, anchor, new):
        self._one(anchor)
        self.t = self.t.replace(anchor, anchor + new)

    def replace(self, old, new):
        self._one(old)
        self.t = self.t.replace(old, new)

    def add_faq(self, q, a_html, after_q=None):
        """Adds a visible <details class="faq"> and the FAQPage schema entry.
        Placed after the FAQ whose question is after_q, else at the end of the FAQ list."""
        det = f'<details class="faq"><summary>{html.escape(q)}</summary><p>{a_html}</p></details>\n'
        items = list(re.finditer(r'<details class="faq">.*?</details>\n?', self.t, re.S))
        if not items:
            raise SystemExit("no faq block")
        tgt = items[-1]
        if after_q:
            tgt = next(m for m in items if f"<summary>{html.escape(after_q)}</summary>" in m.group(0))
        self.t = self.t[:tgt.end()] + det + self.t[tgt.end():]
        # schema
        for m in re.finditer(r'(<script type="application/ld\+json">)(.*?)(</script>)', self.t, re.S):
            raw = m.group(2)
            d = json.loads(raw)
            nodes = d.get("@graph", [d]) if isinstance(d, dict) else d
            faq = next((n for n in nodes if n.get("@type") == "FAQPage"), None)
            if not faq:
                continue
            ent = {"@type": "Question", "name": q,
                   "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a_html))}}
            names = [e["name"] for e in faq["mainEntity"]]
            pos = names.index(after_q) + 1 if after_q in names else len(names)
            faq["mainEntity"].insert(pos, ent)
            ind = 1
            out = json.dumps(d, indent=ind, ensure_ascii=False)
            self.t = self.t[:m.start(2)] + "\n" + out + "\n" + self.t[m.end(2):]
            break
        else:
            raise SystemExit("no FAQPage schema")

    def add_source(self, title, url):
        """Appends a <li> to the Sources list (the last <ul> after the Sources h2)."""
        i = self.t.index("<h2>Sources</h2>")
        j = self.t.index("</ul>", i)
        li = f'<li><a href="{url}" rel="nofollow">{html.escape(title)}</a></li>\n'
        self.t = self.t[:j] + li + self.t[j:]

    def save(self, date=None):
        if date:
            self.t = re.sub(r'"dateModified": ?"[0-9-]+"', f'"dateModified": "{date}"', self.t)
        for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', self.t, re.S):
            json.loads(m.group(1))
        if "\u2014" in self.t:
            raise SystemExit("em dash found")
        open(self.f, "w").write(self.t)
        print("saved", self.f)

"""Move the AI disclosure line from the top of a page into the footer, as an italic footnote."""
import re
PAT = re.compile(r'<p class="meta disclosure">([^<]*)</p>\n?')
def fix(page):
    m = PAT.search(page)
    if not m:
        return page
    note = m.group(1)
    page = PAT.sub('', page, count=1)
    i = page.rfind('</footer>')
    if i == -1:
        return page
    return page[:i] + f'<br><em class="disclosure">* {note}</em>' + page[i:]

"""Build the /hire/ series: one page per role plus a hub."""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import U, SITE
from hire_data import ROLES

e = html.escape
BY = {r["slug"]: r for r in ROLES}
BLS_MGR = ("U.S. Bureau of Labor Statistics, Occupational Outlook Handbook: Advertising, Promotions, and Marketing Managers", "https://www.bls.gov/ooh/management/advertising-promotions-and-marketing-managers.htm")
BLS_SPEC = ("U.S. Bureau of Labor Statistics, Occupational Outlook Handbook: Market Research Analysts", "https://www.bls.gov/ooh/business-and-financial/market-research-analysts.htm")
ONET_SPEC = ("O*NET OnLine, national wages for market research analysts and marketing specialists (BLS 2025 data)", "https://www.onetonline.org/link/localwages/13-1161.00")
BLS_ECEC = ("U.S. Bureau of Labor Statistics, compensation costs for private industry workers, June 2026", "https://www.bls.gov/opub/ted/2026/compensation-costs-for-private-industry-workers-averaged-46-89-per-hour-worked-in-june-2026.htm")
WS = ("WordStream by LocaliQ, 2026 search advertising benchmarks", "https://www.wordstream.com/online-advertising-benchmarks")

def cost_block(r):
    j = r["job"]
    if r["family"] == "lead":
        extra = " Expect a CMO to sit toward the top of that range." if r["slug"] == "cmo" else ""
        return (f"<p>The BLS doesn't track the {e(j)} title on its own. Its closest category, marketing managers, had a median salary of <strong>$166,790</strong> in May 2025, with the top 10% earning <strong>$293,610 or more</strong>.{extra}</p>\n"
                "<p>Salary isn't the whole cost. Across private industry, benefits made up 30% of employer compensation costs in June 2026. At that ratio, a $166,790 salary comes to roughly <strong>$238,000 a year</strong> before recruiting, tools, training and the months it takes to hire.</p>\n")
    return (f"<p>The BLS groups {e(j.lower() if j[0].isupper() and j.split()[0] not in ('SEO','CRO','AI','Google') else j)} work under market research analysts and marketing specialists. That group's median salary was <strong>$78,760</strong> in 2025, and the top 10% earned <strong>$155,480 or more</strong>. Experienced specialists who can work without much direction tend to be at the upper end.</p>\n"
            "<p>Benefits add more. Across private industry, benefits made up 30% of employer compensation costs in June 2026, so a $78,760 salary comes to roughly <strong>$112,500 a year</strong> in total cost, before recruiting, tools and training.</p>\n")

def table(r):
    j = e(r["job"])
    rows = [("What you pay", "Salary plus benefits, payroll taxes and tools", "Usually a retainer or a percentage of ad spend", "A flat monthly fee for an agreed scope"),
            ("Time to start", "Often months of recruiting and onboarding", "A few weeks", "Usually days to a couple of weeks"),
            ("Who does the work", f"Your {j}", "Often a mix of senior and junior staff", f"A senior {j} directly"),
            ("Commitment", "Ongoing employment", "Often a 6 to 12 month contract", "Month to month, scaled up or down"),
            ("Best for", "Large, daily workloads", "Big programs that need a team", "Companies that need senior skills, not 40 hours a week")]
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td><td>{d}</td></tr>" for a, b, c, d in rows)
    return (f'<div style="overflow-x:auto"><table style="min-width:600px"><thead><tr><th></th><th>Full-time {j}</th><th>Agency</th><th>Fractional {j}</th></tr></thead><tbody>{body}</tbody></table></div>\n')

def li(xs): return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>\n"
def ol(xs): return "<ol>" + "".join(f"<li>{x}</li>" for x in xs) + "</ol>\n"

def page(r):
    j, a = r["job"], r["article"]
    sl, sp = r["svc"]
    rel = " &middot; ".join(f'<a href="/hire/{s}/">Hire {BY[s]["article"]} {e(BY[s]["job"])}</a>' for s in r["related"])
    body = (
        f"<h2>What {a} {e(j)} does</h2>\n" + li([e(x) for x in r["does"]]) +
        f"<h2>Where {a} {e(j)} fits on a team</h2>\n<p>{e(r['team'])}</p>\n" +
        "<h2>What they're measured on</h2>\n" + li([e(x) for x in r["kpis"]]) +
        f"<h2>What a full-time {e(j)} costs</h2>\n" + cost_block(r) +
        f"<h2>Can you hire a fractional {e(j)}?</h2>\n<p><strong>Yes.</strong> {e(r['frac'])}</p>\n" +
        f"<p>That's how we work at Thel: a flat monthly fee, no long contracts, no markup on ad spend, and your accounts and data stay yours. See our <a href=\"{sp}\">{e(sl)}</a> work, or <a href=\"/#contact\">tell us what you need</a>.</p>\n" +
        f"<h3>Full-time vs agency vs fractional</h3>\n" + table(r) +
        f"<h2>Signs you need {a} {e(j)}</h2>\n" + li([e(x) for x in r["signs"]]) +
        f"<h2>When to hire full-time instead</h2>\n<p>{e(r['ft'])} A fractional {e(j)} can also set things up and help you hire that person when the time comes.</p>\n" +
        f"<h2>What {a} {e(j)} should do in the first 30 days</h2>\n" + ol([e(x) for x in r["first"]]) +
        f"<h2>Questions to ask when hiring {a} {e(j)}</h2>\n" + li([e(x) for x in r["qs"]]) +
        f"<h2>Related roles</h2>\n<p>{rel} &middot; <a href=\"/hire/\">All roles</a></p>\n")
    faq = [(f"Can I hire a fractional or part-time {j}?", f"Yes. A fractional {j} works with you part time for a flat monthly fee, so you get senior skills without a full-time salary and benefits.")] + r["faq"] + \
          [(f"How much does a fractional {j} cost?", f"It depends on the scope and how much time the work needs each month. It's typically far less than a full-time salary plus benefits. <a href=\"/#contact\">Get in touch</a> for a quote.")]
    sources = [BLS_MGR, BLS_ECEC] if r["family"] == "lead" else [BLS_SPEC, ONET_SPEC, BLS_ECEC]
    if r["slug"] == "cro-specialist": sources.append(WS)
    return {"path": f"/hire/{r['slug']}/", "short": f"Hire {a} {j}", "crumbs": [("Hire", U + "/hire/")],
            "kicker": "Hiring guide &middot; " + ("Leadership" if r["family"] == "lead" else "Specialist"),
            "title": f"Hire {a} {j}: What They Do, Cost and Fractional Options",
            "h1": f"Hire {a} {r['full']}",
            "desc": f"What {a} {j} does, where the role fits on a team, what a full-time hire costs and how to hire a fractional {j} instead.",
            "lede": e(r["defn"]) + f" Thinking about hiring one? Here's what the role covers, what it costs full-time, and why a fractional {e(j)} is often the better first step.",
            "body": body, "faq": faq, "faq_html": True, "sources": sources}

def hub():
    def cards(fam):
        return "".join(f'<a class="card" href="/hire/{r["slug"]}/"><p class="kicker">{"Leadership" if fam=="lead" else "Specialist"}</p><h2>Hire {r["article"]} {e(r["job"])}</h2><p>{e(r["defn"].split(". ")[0].rstrip("."))}.</p></a>\n' for r in ROLES if r["family"] == fam)
    body = ("<h2>Leadership roles</h2>\n<p>For companies that need someone to set the plan, own the budget and manage the work.</p>\n" + cards("lead") +
            "<h2>Specialist roles</h2>\n<p>For companies that need a senior hands-on expert in one area.</p>\n" + cards("spec") +
            "<h2>What \"fractional\" means</h2>\n<p>A fractional hire works with you part time on an ongoing basis, usually for a flat monthly fee. You get an experienced person for the hours the work needs, without a full-time salary, benefits or a long recruiting process. It's a common first step before a full-time hire, and a fractional lead can help you make that hire later.</p>\n"
            "<p>Every role in this series can be hired fractionally through Thel. <a href=\"/#contact\">Tell us what you need</a>.</p>\n")
    return {"path": "/hire/", "short": "Hire", "kicker": "Hiring guides",
            "title": "Hire a Marketer: Fractional and Full-Time Marketing Roles Explained",
            "h1": "Hiring a Marketer? Start Here",
            "desc": "Guides to 20 marketing roles, from CMO to SEO specialist: what each does, what a full-time hire costs and how to hire one fractionally.",
            "lede": "Guides to 20 marketing roles: what each one does, where it fits on a team, what a full-time hire costs and how to bring one in fractionally instead.",
            "body": body, "faq": [("Can every marketing role be fractional?", "Most can. Leadership roles and hands-on specialist roles both work well part time when the workload doesn't need 40 hours a week."),
                                  ("Is fractional the same as freelance?", "They overlap. Fractional usually means an ongoing, part-time role inside your team, while freelance can also mean one-off projects.")]}

if __name__ == "__main__":
    for r in ROLES: print(gen2.build(page(r)))
    print(gen2.build(hub()))

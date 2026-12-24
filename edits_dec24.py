"""Dec 24, 2026 edits: Turnitin lawsuit section, Askell pay, AI ethicist pay, prize-tracker links, human page title.
Run with THEL_SITE pointing at a copy first."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from page_edit import Page

D = "2026-12-24"
TRACK = '<a href="/guides/literary-prizes-ai/">2026 literary prize AI tracker</a>'

# 1. Falsely accused: Turnitin lawsuit section + tracker link
p = Page("/guides/falsely-accused-of-using-ai/")
p.insert_before("<h2>Can you sue the person who said it was AI?</h2>", """<h2>Has anyone sued Turnitin?</h2>

<p>Turnitin shows up in the biggest cases, but as evidence, not as the defendant. In Newby v. Adelphi, Turnitin scored the paper as 100% AI and the student won against the university. In Kato v. Palo Alto Unified, a high school essay scored 76% and the family sued the school district. In both, the claim was that the school relied on the score unfairly, not that Turnitin itself broke the law. We found no lawsuit filed against Turnitin itself over a false AI flag as of December 2026.</p>

<p>That fits Turnitin's own position: it tells schools its AI score shouldn't be the sole basis for action, which puts the legal risk on whoever acts on it. If you're thinking about a "Turnitin lawsuit," a claim may be more realistic against the school's decision and process, and your own drafts and version history may be your strongest evidence.</p>

""")
p.replace("A documented writing history is what changed the outcome at the Caine and Commonwealth prizes.</p>",
          f"A documented writing history is what changed the outcome at the Caine and Commonwealth prizes. See our {TRACK} for every 2026 case and each prize's rules.</p>")
p.add_faq("Has anyone sued Turnitin over a false AI flag?",
          "Not that we found as of December 2026. Turnitin scores were central in Newby v. Adelphi (100% AI) and Kato v. Palo Alto Unified (76%), but both lawsuits were against the school, not Turnitin. Turnitin says its score shouldn't be the sole basis for action.",
          after_q="Can I sue an AI detector company if it says my writing is AI?")
p.save(D)

# 2. Who hires AI philosophers: Askell pay
ANTH_MBA = "https://jobs.therundown.ai/jobs/110420856/apply"
ANTH_RS = "https://job-boards.greenhouse.io/anthropic/jobs/4631822008"
p = Page("/guides/who-hires-ai-philosophers/")
p.insert_before("""  <li><b>Large companies:</b> 41%""",
                f"""  <li><b>Anthropic:</b> Anthropic doesn't publish what individual staff like Amanda Askell earn, but its job postings list base ranges. A Model Behavior Architect role listed $280,000 to $425,000 (<a href="{ANTH_MBA}" rel="nofollow">Anthropic posting via The Rundown</a>), and an alignment research posting that includes model welfare work listed $350,000 to $500,000, plus equity (<a href="{ANTH_RS}" rel="nofollow">Anthropic on Greenhouse</a>).</li>
""")
p.add_faq("How much does Amanda Askell make?",
          "Her pay isn't public. For reference, Anthropic's own postings list base salaries of $280,000 to $425,000 for a Model Behavior Architect and $350,000 to $500,000 for an alignment research role that includes model welfare work, plus equity.",
          after_q="Who is Amanda Askell?")
p.add_source("Anthropic, Model Behavior Architect posting (via The Rundown jobs)", ANTH_MBA)
p.add_source("Anthropic, Research Scientist/Engineer, Alignment Science posting (Greenhouse)", ANTH_RS)
p.save(D)

# 3. AI ethics officer: AI ethicist pay
ZIP = "https://www.ziprecruiter.com/Jobs/Ai-Ethicist"
JOBICY = "https://jobicy.com/salaries/usa/ai-ethics-officer"
p = Page("/guides/ai-ethics-officer/")
p.insert_after("""(<a href="https://www.ziprecruiter.com/Jobs/Remote-Ai-Ethics/2" rel="nofollow">ZipRecruiter</a>).</li>
""", f"""  <li><b>AI ethicist:</b> ZipRecruiter put average AI ethicist pay at $61.40 an hour in mid-2026, about $127,700 a year, with most between $53.61 and $68.27 an hour (<a href="{ZIP}" rel="nofollow">ZipRecruiter</a>).</li>
  <li><b>AI ethics officer averages:</b> Jobicy put the US average for AI ethics officers at about $126,500 in July 2026, ranging from about $74,500 for junior roles to $237,900 for senior ones (<a href="{JOBICY}" rel="nofollow">Jobicy</a>).</li>
""")
p.add_faq("How much does an AI ethicist make?",
          "ZipRecruiter put average AI ethicist pay at about $61.40 an hour in mid-2026, or roughly $127,700 a year. The title itself is rare, though: Ladders found only two of 5,613 AI ethics postings used it, so most of this work is paid under governance, risk and responsible AI titles.",
          after_q="How much does an AI ethics officer make?")
p.add_source("ZipRecruiter, AI Ethicist salary (June 2026)", ZIP)
p.add_source("Jobicy, AI Ethics Officer salary in the United States (July 2026)", JOBICY)
p.save(D)

# 4. Detector pages: link the tracker
p = Page("/guides/ai-detectors-trust/")
import re as _re
_m = _re.search(r'flagged their stories \(<a [^>]*>Longreads</a>\)\.', p.t)
p.replace(_m.group(0), _m.group(0) + " Our " + TRACK + " follows every 2026 case.")
p.save(D)

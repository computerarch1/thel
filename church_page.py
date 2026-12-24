"""Build /services/church-ai-policy/ (lead page for church AI policy consulting)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import build
from jesus_page import A, FORM, SCRIPT, BARNA, BARNA_POL, BARNA_PP, PUSHPAY, BARNA_CH, AEN, ERLC
gen2.DATE, gen2.NICE = "2026-12-23", "December 23, 2026"

body = f"""
<p>Your staff is already using AI. The question is whether they're using it the way your church would want. In Barna's research, 94 percent of pastors said churches should have guidance on AI use, but 79 percent said their church has none ({A(BARNA_POL, "Christianity.com, citing Barna")}). Pushpay's summary of its research with Barna puts the share of churches with any kind of AI policy at 5 percent ({A(PUSHPAY, "Pushpay")}).</p>
<p><a class="call" href="#start">Talk to us about your church's AI policy</a></p>

<h2>Why churches need an AI policy now</h2>
<ul>
<li><strong>It's already in use.</strong> Only 13 percent of U.S. pastors say they don't use AI at all, and nearly a quarter use it to write or edit sermons ({A(BARNA, "Barna")}).</li>
<li><strong>Members' data is at stake.</strong> 83 percent of church leaders are concerned about data privacy ({A(BARNA_PP, "Barna")}). Prayer requests, counseling notes, giving records and children's information shouldn't end up in the wrong tool.</li>
<li><strong>Trust and integrity.</strong> About half of church leaders worry about plagiarism or integrity in message preparation ({A(BARNA_PP, "Barna")}). A clear policy tells your congregation what to expect.</li>
<li><strong>Your people want guidance.</strong> A third of practicing Christians want their pastor's guidance on AI, but just 12 percent of pastors feel ready to give it ({A(BARNA_CH, "Barna")}).</li>
</ul>

<h2>What a church AI policy covers</h2>
<ul>
<li><strong>Preaching and teaching:</strong> whether and how staff may use AI for sermons, lessons and devotionals, and when to tell the congregation.</li>
<li><strong>Pastoral care:</strong> where a person must always be involved, including prayer requests, counseling and crisis situations.</li>
<li><strong>Member data and privacy:</strong> what information may and may not go into AI tools, and which tools are approved for it.</li>
<li><strong>Images, voices and media:</strong> rules for AI-generated images, audio and video in worship, promotion and social media, and how they're labeled.</li>
<li><strong>Approved tools and roles:</strong> which tools staff and volunteers may use, who approves new ones and who owns the policy.</li>
<li><strong>Schools and youth ministry:</strong> guidance for students, teachers and families, including AI in schoolwork.</li>
<li><strong>Training and review:</strong> how staff learn the policy and how often it's updated as the tools change.</li>
</ul>

<h2>Why a template isn't enough</h2>
<p>Free church AI policy templates are a fine starting point, and we'll use the good ones. But a template doesn't know which tools your staff uses, what your members' data looks like, or how your tradition thinks about preaching, prayer and pastoral care. Catholic churches may want to build on the Vatican's <em>{A(AEN, "Antiqua et Nova")}</em>; many evangelical churches look to the ERLC's <em>{A(ERLC, "Evangelical Statement of Principles")}</em>. A policy your staff will follow has to fit how they work and what you believe.</p>

<h2>How it works</h2>
<ol>
<li><strong>Listen.</strong> A short call and a quick survey of how your staff and volunteers use AI today.</li>
<li><strong>Review.</strong> We map the tools, the data that goes into them and the risks, from member privacy to sermon integrity.</li>
<li><strong>Draft.</strong> A plain-language policy, usually a few pages, built on your tradition's teaching. Your pastors and elders set the theology; we bring the AI expertise.</li>
<li><strong>Train.</strong> A session for staff and key volunteers, plus a one-page summary they can keep.</li>
<li><strong>Revisit.</strong> An optional check-in as the tools change.</li>
</ol>
<p>It's a flat-fee project, quoted after the first call. We work with churches, Christian schools, ministries and faith-based nonprofits. For the bigger questions, see <a href="/guides/what-would-jesus-think-of-ai/">What would Jesus think of AI?</a> and our <a href="/services/ai-philosopher/">AI ethics and philosophy services</a>.</p>

<h2 id="start">Tell us about your church</h2>
{FORM}
"""

faq = [
    ("What should a church AI policy include?", "Most cover preaching and teaching, pastoral care, member data and privacy, AI-generated images and media, approved tools and who approves them, schools and youth ministry, and staff training and review. Many churches need only a few pages."),
    ("Do churches really need an AI policy?", "Most pastors think so. In a Barna survey of Protestant pastors, 94% said churches should have guidance on AI use, but 79% said their church had none."),
    ("Can our pastors use AI to write sermons?", "That's a decision for your church, and a policy is where to make it. Many churches allow AI for research and brainstorming but not for writing sermons, and some ask pastors to say when AI helped."),
    ("Is there a free church AI policy template?", "Yes, several denominations and church software companies publish templates. They're a good starting point. A tailored policy adds what a template can't: your tools, your data and your tradition's teaching."),
    ("Do you work with Catholic, Protestant and other churches?", "Yes. Your leaders set the theology. We bring the AI side and write a policy that fits your tradition, whether it builds on Antiqua et Nova, the ERLC statement or your own denomination's guidance."),
    ("How much does a church AI policy cost?", "It's a flat-fee project, quoted after a short first call based on your church's size and needs."),
]
sources = [
    ("Christianity.com: Many Churches Lack AI Policies, citing Barna (2026)", BARNA_POL),
    ("Pushpay: 2026 State of Church Technology", PUSHPAY),
    ("Barna: Pastors Are Using AI More Than You Think (2026)", BARNA),
    ("Barna: How Church Leaders Are Using AI and What Concerns Them Most", BARNA_PP),
    ("Barna: Practicing Christians Are Adopting AI Rapidly", BARNA_CH),
    ("Vatican: Antiqua et Nova (2025)", AEN),
    ("ERLC: Artificial Intelligence: An Evangelical Statement of Principles (2019)", ERLC),
]
p = dict(path="/services/church-ai-policy/", short="Church AI Policy",
         title="Church AI Policy Consulting for Churches, Schools and Ministries",
         h1="Church AI Policy Consulting", kicker="Services · AI policy",
         desc="Help writing a church AI policy that fits your beliefs: sermons and teaching, pastoral care, member data and privacy, AI images and media, approved tools and staff training. Flat fee.",
         lede="An AI policy for your church, Christian school or ministry, built on your tradition's teaching and how your staff really works.",
         body=body, faq=faq, sources=sources, schema_type="Service", crumbs=[("Services", gen2.U + "/services/")], script=SCRIPT)
f = gen2.SITE + build(p) + "index.html"
t = open(f).read().replace('<div class="cta"><a class="call" href="/#contact">Get in touch</a></div>\n', '')
open(f, "w").write(t); print(f)

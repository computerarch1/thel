PAGES2 = []
SVC = [("Services", "https://www.thelgrowth.com/#contact")]
GUIDES = [("Guides", "https://www.thelgrowth.com/guides/")]
TOOLS = [("Tools", "https://www.thelgrowth.com/guides/")]

# ---- benchmark figures used across pages (WordStream by LocaliQ 2026 reports)
G_CPC, G_CVR, G_CPL = 5.42, 0.0818, 66.69
FB_CPL, FB_CPC = 27.39, 0.60
WS_G = ("WordStream by LocaliQ, 2026 search advertising benchmarks", "https://www.wordstream.com/online-advertising-benchmarks")
WS_FB = ("WordStream by LocaliQ, Facebook ads benchmarks 2026", "https://www.wordstream.com/blog/facebook-ads-benchmarks-2026")
AH_SEO = ("Ahrefs, SEO pricing survey of 439 SEO providers", "https://ahrefs.com/blog/seo-pricing/")
AH_AFF = ("Ahrefs, affordable SEO services", "https://ahrefs.com/blog/affordable-seo-services")
WS_FEE = ("WordStream, PPC agency pricing", "https://www.wordstream.com/blog/ws/2015/07/15/ppc-agency-pricing")
SEJ_FEE = ("Search Engine Journal, how much should PPC management cost", "https://www.searchenginejournal.com/ask-a-ppc-how-much-should-ppc-management-cost/539354/")
DR_FEE = ("DesignRush, PPC agency pricing", "https://www.designrush.com/agency/paid-media-pay-per-click/pricing")
G_PMAX = ("Google Ads Help, retailer best practices for Performance Max", "https://support.google.com/google-ads/answer/11546049?hl=en")
BE_AI = ("Search Engine Journal, BrightEdge research on Google AI Overviews and ChatGPT brand citations", "https://www.searchenginejournal.com/research-shows-how-to-optimize-for-google-aio-and-chatgpt/554829/")
AH_AI = ("Ahrefs, AI brand visibility correlations across 75,000 brands", "https://ahrefs.com/blog/ai-brand-visibility-correlations")
SEL_AI = ("Search Engine Land, ranking in Google doesn't guarantee visibility in ChatGPT", "https://searchengineland.com/seo-vs-geo-study-461891")

def n(x): return f"{x:,.0f}"

def gads_rows(budgets):
    r = ""
    for b in budgets:
        clicks = b / G_CPC
        leads = clicks * G_CVR
        r += f"<tr><td>${n(b)} a month</td><td data-label='Clicks'>about {n(clicks)}</td><td data-label='Leads'>about {leads:.0f}</td></tr>"
    return "<table><thead><tr><th>Ad spend</th><th>Clicks at $5.42</th><th>Leads at 8.18%</th></tr></thead><tbody>" + r + "</tbody></table>"

def fb_rows(budgets):
    r = "".join(f"<tr><td>${n(b)} a month</td><td data-label='Leads'>about {b / FB_CPL:.0f}</td><td data-label='Link clicks'>about {n(b / FB_CPC)}</td></tr>" for b in budgets)
    return "<table><thead><tr><th>Ad spend</th><th>Leads at $27.39 each</th><th>Or clicks at $0.60 each</th></tr></thead><tbody>" + r + "</tbody></table>"

CONTACT_LINK = '<a href="/#contact">get in touch</a>'

# =====================================================================
# SERVICE PAGES
# =====================================================================
PAGES2.append(dict(path="/services/ai-search-visibility/", short="AI search visibility", schema_type="Service", crumbs=SVC, disclose=False,
kicker="Service · AI search visibility",
title="AI Search Visibility: Get Your Business Named in ChatGPT, Gemini and Google AI Overviews",
h1="AI Search Visibility: Get Your Business Named in ChatGPT, Gemini and AI Overviews",
desc="Thel helps businesses get named and cited when customers ask ChatGPT, Gemini, Perplexity, Claude, Copilot and Google's AI Overviews for recommendations.",
lede="More customers now ask an AI assistant who to hire or what to buy, and they often go with one of the few names it gives. We find out where you stand in those answers and close the gaps so your business is the one named.",
body="""
<h2>What AI search visibility means</h2>
<p>When someone asks ChatGPT for the best vet in town, or asks Google for a 3PL that handles food storage, the answer usually names a handful of businesses. Being one of those names is AI search visibility. It works differently from ranking on page one: different AI tools often name different businesses for the same question, and ranking well on Google doesn't guarantee a mention in ChatGPT.</p>
<h2>What we do</h2>
<ol class="steps">
<li><b>Visibility check.</b> We ask ChatGPT, Gemini, Perplexity, Claude, Copilot and Google the questions your customers ask, in your market, and record who gets named and what's said about you.</li>
<li><b>Gap analysis.</b> We compare you with the businesses that are named: what pages they have, where they're mentioned around the web, what their reviews and listings say.</li>
<li><b>Fix the foundations.</b> Clear pages that answer real customer questions, accurate business listings, structured data, and service and location pages AI tools can read and quote.</li>
<li><b>Earn mentions.</b> Get your business named on the sites AI tools trust: industry directories, local news, roundups, partner sites and review platforms.</li>
<li><b>Track it monthly.</b> Re-run the same questions across each AI tool and report what changed.</li>
</ol>
<h2>Who it's for</h2>
<p>Local businesses where customers ask for recommendations (practices, clinics, contractors, charters and restaurants), ecommerce brands whose products get compared, and B2B companies whose buyers ask AI for vendor shortlists.</p>
<h2>See it in practice</h2>
<p>Our <a href="/case-studies/ai-search-visibility/">AI search visibility case studies</a> roundup collects published results from brands that grew in ChatGPT and AI Overviews, and every <a href="/case-studies/">industry roundup</a> ends with what AI visibility looks like in that field. To see where you stand now, try the free <a href="/tools/ai-visibility-check/">AI visibility check</a>.</p>
<h2>How we work</h2>
<p>Flat fee, no long contracts, and your accounts and content stay yours. AI search sits alongside SEO, so we usually pair it with <a href="/services/seo/">SEO</a> and, where it helps, <a href="/services/content/">content written in your voice</a>.</p>
""",
faq=[("Can you guarantee my business will appear in ChatGPT?", "No one can. AI answers change by question, tool and over time. What we can do is close the gaps that keep you out of answers and track the results each month."),
("Is AI search visibility the same as SEO?", "They overlap, but they're not the same. Strong SEO helps, yet research shows only partial overlap between Google rankings and ChatGPT answers, so AI visibility needs its own checks and fixes."),
("How long does it take?", "Listing and page fixes can show up within weeks. Earning mentions across the web takes longer, usually a few months."),
("Which AI tools do you track?", "ChatGPT, Gemini, Perplexity, Claude, Copilot and Google's AI Overviews and AI Mode.")],
sources=[BE_AI, AH_AI, SEL_AI]))

PAGES2.append(dict(path="/services/google-ads/", short="Google Ads management", schema_type="Service", crumbs=SVC, disclose=False,
kicker="Service · Google Ads",
title="Google Ads Management: Flat Fee, No Markup on Ad Spend",
h1="Google Ads Management That Pays for Itself",
desc="Flat-fee Google and Microsoft Ads management for small and growing businesses: search, Performance Max, Shopping and Local Services Ads, with tracking that ties spend to real leads and sales.",
lede="Most small Google Ads accounts lose money in the same few places: no conversion tracking, broad keywords and one campaign trying to do everything. We fix those first, then grow what works.",
body="""
<h2>What's included</h2>
<ul class="steps">
<li><b>Tracking first.</b> Calls, forms, bookings and sales tracked in Google Ads and GA4, so bidding works toward real leads and you can see cost per lead.</li>
<li><b>Account structure.</b> Campaigns organized by service, product line or location, each with its own budget and message.</li>
<li><b>The right campaign types.</b> Search, Performance Max, Shopping, Local Services Ads and Microsoft Ads where they fit your business.</li>
<li><b>Landing pages.</b> Each ad goes to a page about that exact service or product, not your home page.</li>
<li><b>Waste control.</b> Negative keywords, location and schedule settings, and regular search term reviews.</li>
<li><b>Plain reporting.</b> Monthly report on spend, leads, cost per lead and what we changed.</li>
</ul>
<h2>Terms</h2>
<p>Flat monthly fee. No markup on ad spend: you pay Google directly. The account is created in your name and stays yours if we part ways.</p>
<h2>Small budgets welcome</h2>
<p>A well-tracked account can do a lot on a small budget. See <a href="/guides/google-ads-small-budget/">what $300, $500, $1,000 and more a month gets you in Google Ads</a>, or estimate your own numbers with the <a href="/tools/google-ads-budget-calculator/">Google Ads budget calculator</a>.</p>
<h2>See it in practice</h2>
<p>Our <a href="/case-studies/">case study roundups</a> collect published Google Ads results by industry, from a vet clinic that grew leads about 80% on roughly $300 a month to dealers that cut cost per lead with vehicle listing ads.</p>
""",
faq=[("Do you charge a percentage of ad spend?", "No. We charge a flat monthly fee, and your ad spend goes straight to Google with no markup."),
("Who owns the Google Ads account?", "You do. The account is in your name, and you keep full access and history if we stop working together."),
("What's the minimum ad budget?", "There isn't a strict minimum, but with very small budgets we'll tell you honestly whether management fees make sense or a one-time setup is the better buy."),
("Do you manage Microsoft Ads and Local Services Ads too?", "Yes, where they fit. Microsoft Ads often brings cheaper clicks, and Local Services Ads suit many local service businesses.")],
sources=[WS_G]))

PAGES2.append(dict(path="/services/seo/", short="SEO", schema_type="Service", crumbs=SVC, disclose=False,
kicker="Service · SEO",
title="SEO for Google and the AI Answers Built on Top of It",
h1="SEO for Google and the AI Answers Built on Top of It",
desc="SEO for small and growing businesses: technical fixes, local SEO, service and location pages, and content that ranks on Google and gets cited in AI answers.",
lede="Google search is still where most customers start, and its AI Overviews now answer many questions before anyone clicks. We build SEO that wins both: pages that rank, and content clear enough for AI to quote.",
body="""
<h2>What's included</h2>
<ul class="steps">
<li><b>Technical health.</b> Speed, indexing, structured data and site structure, so Google can crawl and understand every page.</li>
<li><b>Local SEO.</b> Google Business Profile, listings, reviews and location pages for every area you serve.</li>
<li><b>Pages that convert.</b> A page for each service, product line or location, built around what customers search and with a clear next step.</li>
<li><b>Content.</b> Answers to the real questions customers ask, in your voice. 100% human-written, AI-assisted or a mix, your choice. See <a href="/services/content/">content</a>.</li>
<li><b>Links and mentions.</b> Earned mentions from industry, local and partner sites, which help both rankings and AI visibility.</li>
<li><b>Reporting on leads.</b> Search Console, GA4 and lead tracking, reported as calls, forms and sales, not only traffic.</li>
</ul>
<h2>SEO and AI search together</h2>
<p>The same work that helps you rank often helps you get named in AI answers, but not always. We check both. See <a href="/services/ai-search-visibility/">AI search visibility</a>.</p>
<h2>Small budgets</h2>
<p>See <a href="/guides/seo-small-budget/">what SEO looks like at $300, $500, $1,000 and more a month</a>, and what to avoid at the cheap end.</p>
<h2>See it in practice</h2>
<p>Our <a href="/case-studies/">industry case study roundups</a> collect published SEO results, from boat tour companies whose organic bookings grew more than 3,000% to 3PLs that won local warehouse searches.</p>
""",
faq=[("How long does SEO take to work?", "Technical and local fixes can show results within weeks. Content and links usually take three to six months to build steady traffic, longer in competitive markets."),
("Do you guarantee rankings?", "No. No one controls Google's rankings, and guarantees are a red flag. We commit to the work and report the results honestly."),
("Is local SEO different from regular SEO?", "Yes. Local SEO focuses on your Google Business Profile, reviews, listings and location pages, which decide who shows up in the map results."),
("Will SEO help with ChatGPT and AI Overviews?", "Often, yes. Clear, well-structured pages and mentions on trusted sites help both. We also check AI answers directly.")],
sources=[AH_SEO]))

PAGES2.append(dict(path="/services/growth-strategy/", short="Growth strategy", schema_type="Service", crumbs=SVC, disclose=False,
kicker="Service · Growth strategy",
title="Growth Strategy: Your Fractional CMO for Attribution, Spend and New Revenue",
h1="Growth Strategy: A Fractional CMO for the Whole Business",
desc="Fractional CMO and growth strategy for small and mid-size businesses: fixing attribution, cutting wasted spend, launching new revenue programs and opening new channels and markets.",
lede="Sometimes the problem isn't one channel. It's not knowing which marketing works, paying for things that don't, or having no clear next move. We act as your CMO to sort that out and build the plan.",
body="""
<h2>What we do</h2>
<ul class="steps">
<li><b>Fix attribution.</b> Find out where customers come from by connecting ads, website, calls and your CRM, so decisions rest on real numbers.</li>
<li><b>Cut wasted spend.</b> Audit every channel, tool and vendor, then stop or fix what isn't paying back.</li>
<li><b>Launch new revenue programs.</b> Repeat purchase and win-back email, referral and partner programs, new offers and pricing tests.</li>
<li><b>Open new channels and markets.</b> Test the next channel or region with a small budget and clear success criteria before scaling.</li>
<li><b>Improve conversion.</b> Website, landing page, quote and checkout fixes that turn more existing traffic into customers.</li>
<li><b>Manage the plan.</b> Monthly priorities, vendor coordination and a short report on what moved.</li>
</ul>
<h2>Who it's for</h2>
<p>Owners and leadership teams without a full-time marketing leader, or with a small team that needs direction. Our background is 12+ years growing national and regional brands in automotive, restaurants, pet products and outdoor living, and we work across healthcare, travel, real estate, B2B SaaS and ecommerce.</p>
<h2>How it starts</h2>
<p>Usually with a short audit: where leads and sales come from today, what each channel costs, and the three to five changes most likely to pay back first. From there, we execute ourselves (<a href="/services/google-ads/">Google Ads</a>, <a href="/services/seo/">SEO</a>, <a href="/services/ai-search-visibility/">AI search</a>, email) or manage the people who do.</p>
""",
faq=[("What is a fractional CMO?", "A part-time chief marketing officer who sets strategy, manages the plan and vendors, and reports to leadership, without the cost of a full-time executive."),
("Do you also do the hands-on work?", "Yes. We can run Google Ads, SEO, AI search visibility and email ourselves, or direct an existing team or vendors."),
("How do you measure success?", "In leads, sales, revenue and cost per customer, agreed up front and reported monthly.")],
sources=[]))

# =====================================================================
# TOOLS
# =====================================================================
AI_CHECK_SCRIPT = r"""<script>
function aiPrompts(e){e.preventDefault();var b=document.getElementById('ab').value.trim(),c=document.getElementById('ac').value.trim(),l=document.getElementById('al').value.trim(),o=document.getElementById('aout');
if(!c||!l){o.innerHTML='<p class="msg">Add what you do and where.</p>';return false}
var q=['What is the best '+c+' in '+l+'?','Who are the top-rated '+c+'s near '+l+'?','I need a '+c+' in '+l+'. Who do you recommend and why?','Which '+c+' in '+l+' has the best reviews?','What should I look for when choosing a '+c+' in '+l+'?'];
if(b){q.push('What do you know about '+b+' in '+l+'?');q.push('How does '+b+' compare with other '+c+'s in '+l+'?')}
var esc=function(t){var d=document.createElement('div');d.textContent=t;return d.innerHTML};
o.innerHTML='<div class="out"><p><b>Ask each of these in ChatGPT, Gemini, Perplexity, Claude, Copilot and Google (AI Overviews or AI Mode):</b></p><ol>'+q.map(function(x){return '<li>'+esc(x)+'</li>'}).join('')+'</ol><p>For each tool, note: Are you named? Where in the list? What is said about you? Which competitors are named, and what sources does the answer cite?</p><p>Use a private or logged-out window so past chats don&#39;t skew results.</p></div>';
if(window.gtag)gtag('event','ai_visibility_prompts');return false}
function aiSend(e){e.preventDefault();var f=document.getElementById('af'),m=document.getElementById('afm'),g=function(i){return document.getElementById(i).value.trim()};
if(!g('fn')||!/^\S+@\S+\.\S+$/.test(g('fe'))||!g('fb')){m.textContent='Please add your name, a valid email and your business.';return false}
var d={name:g('fn'),email:g('fe'),business:g('fb'),website:g('fw'),category:document.getElementById('ac').value,location:document.getElementById('al').value,_honey:g('fh'),_subject:'AI visibility check request - '+g('fb'),_replyto:g('fe'),_template:'table',_captcha:'false'};
m.textContent='Sending...';
fetch('https://formsubmit.co/ajax/6f9c3cdb6d1944369bbd2023478cf137',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)}).then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;f.reset();m.textContent='Thanks. We will run the check and email you the results within two business days.';if(window.gtag)gtag('event','generate_lead',{method:'ai_visibility_check'})}).catch(function(){m.innerHTML='Something went wrong. Please email <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a>.'});return false}
</script>"""

PAGES2.append(dict(path="/tools/ai-visibility-check/", short="AI visibility check", schema_type="WebApplication", crumbs=[], disclose=False,
kicker="Free tool · AI search",
title="Free AI Visibility Check: Does ChatGPT Recommend Your Business?",
h1="Free AI Visibility Check: Does ChatGPT Recommend Your Business?",
desc="A free tool that gives you the exact questions to ask ChatGPT, Gemini, Perplexity and Google to see whether they recommend your business, plus a free full check run for you.",
lede="Customers now ask AI assistants who to hire. Enter what you do and where, and we'll give you the exact questions to ask each AI tool. Or have us run the full check and send you the results.",
body="""
<form class="tool" onsubmit="return aiPrompts(event)">
<div class="row"><div><label for="ac">What you do</label><input id="ac" placeholder="e.g. veterinarian, roofer, 3PL"></div><div><label for="al">Where</label><input id="al" placeholder="e.g. Raleigh, NC"></div></div>
<label for="ab">Business name (optional)</label><input id="ab" placeholder="Your business name">
<button type="submit">Get my questions</button>
</form>
<div id="aout" aria-live="polite"></div>
<h2>What to look for</h2>
<ul class="steps">
<li><b>Are you named at all?</b> Many businesses with strong Google rankings don't appear in AI answers.</li>
<li><b>Does it differ by tool?</b> Different AI tools often name different businesses for the same question, so check each one.</li>
<li><b>What's said about you?</b> Old hours, wrong services or a stale description usually trace back to listings or pages that need fixing.</li>
<li><b>Which sources get cited?</b> The sites AI tools cite for your competitors are the ones worth getting mentioned on.</li>
</ul>
<h2>Have us run the full check, free</h2>
<p>We'll run your customers' questions across ChatGPT, Gemini, Perplexity, Claude, Copilot and Google, compare you with the businesses that are named, and email you a short summary with the first fixes to make.</p>
<form class="tool" id="af" onsubmit="return aiSend(event)" novalidate>
<div class="row"><div><label for="fn">Your name</label><input id="fn" autocomplete="name"></div><div><label for="fe">Email</label><input id="fe" type="email" autocomplete="email"></div></div>
<div class="row"><div><label for="fb">Business</label><input id="fb" autocomplete="organization"></div><div><label for="fw">Website</label><input id="fw" type="url" placeholder="https://"></div></div>
<input type="text" id="fh" style="display:none" tabindex="-1" autocomplete="off">
<button type="submit">Request my free check</button>
<p class="msg" id="afm" role="status" aria-live="polite"></p>
</form>
<p>Want to see what's worked for others? Read the <a href="/case-studies/ai-search-visibility/">AI search visibility case studies</a> or learn about our <a href="/services/ai-search-visibility/">AI search visibility service</a>.</p>
""",
faq=[("Is the AI visibility check really free?", "Yes. The questions tool is free to use, and the full check we run for you is free with no obligation."),
("Why do ChatGPT and Google give different answers?", "Each tool uses different sources and methods. Research has found they often name different brands for the same question, so it's worth checking each."),
("How can I improve how AI tools describe my business?", "Keep listings accurate, publish clear pages that answer customer questions, earn reviews, and get mentioned on sites AI tools trust.")],
sources=[BE_AI, AH_AI], script=AI_CHECK_SCRIPT))

CALC_SCRIPT = r"""<script>
function calc(){var g=function(i){return parseFloat(document.getElementById(i).value)||0};
var b=g('cb'),cpc=g('cc'),cvr=g('cv')/100,close=g('cl')/100,val=g('ca');
var clicks=cpc>0?b/cpc:0,leads=clicks*cvr,cust=leads*close,rev=cust*val;
var f=function(x,d){return x.toLocaleString('en-US',{maximumFractionDigits:d||0})};
var o=document.getElementById('cout');
o.innerHTML='<div class="out"><p><b>About '+f(clicks)+' clicks</b> a month</p><p><b>About '+f(leads,1)+' leads</b> a month'+(leads>0?' at roughly $'+f(b/leads)+' per lead':'')+'</p><p><b>About '+f(cust,1)+' new customers</b> a month'+(cust>0?' at roughly $'+f(b/cust)+' each':'')+'</p><p><b>About $'+f(rev)+' in revenue</b>'+(b>0?', or $'+f(rev/b,2)+' back for every $1 in ad spend':'')+'</p></div>';
if(window.gtag)gtag('event','ads_calculator_use',{budget:b})}
document.addEventListener('input',function(e){if(e.target.closest&&e.target.closest('#calcf'))calc()});
document.addEventListener('DOMContentLoaded',calc);
</script>"""

PAGES2.append(dict(path="/tools/google-ads-budget-calculator/", short="Google Ads budget calculator", schema_type="WebApplication", crumbs=[], disclose=False,
kicker="Free tool · Google Ads",
title="Google Ads Budget Calculator: Clicks, Leads and Revenue From Your Budget",
h1="Google Ads Budget Calculator",
desc="Estimate how many clicks, leads and customers a monthly Google Ads budget can bring, using 2026 industry averages or your own numbers.",
lede="Enter your monthly budget and see roughly how many clicks, leads and customers it can buy. The defaults use 2026 cross-industry averages, so swap in your own numbers if you have them.",
body="""
<form class="tool" id="calcf" onsubmit="calc();return false">
<div class="row"><div><label for="cb">Monthly ad budget ($)</label><input id="cb" type="number" min="0" step="50" value="500"></div><div><label for="cc">Average cost per click ($)</label><input id="cc" type="number" min="0" step="0.01" value="5.42"></div></div>
<div class="row"><div><label for="cv">Click to lead rate (%)</label><input id="cv" type="number" min="0" max="100" step="0.1" value="8.18"></div><div><label for="cl">Lead to customer rate (%)</label><input id="cl" type="number" min="0" max="100" step="1" value="25"></div></div>
<label for="ca">Average revenue per new customer ($)</label><input id="ca" type="number" min="0" step="10" value="500">
<button type="submit">Calculate</button>
</form>
<div id="cout" aria-live="polite"></div>
<h2>Where the defaults come from</h2>
<p>The default cost per click ($5.42) and conversion rate (8.18%) are cross-industry averages from WordStream by LocaliQ's 2026 benchmarks, based on more than 13,000 U.S. search campaigns from April 2025 to March 2026. Their average cost per lead was $66.69. Costs vary widely by industry: legal services pay far more per click than arts and entertainment. The lead-to-customer rate and revenue per customer are placeholders, so use your own.</p>
<h2>How to use the result</h2>
<ul class="steps">
<li><b>Work backward from customers.</b> If you need 10 new customers a month and close 25% of leads, you need about 40 leads.</li>
<li><b>Check the payback.</b> If revenue per $1 of spend is under 1, the numbers only work with repeat business or higher close rates.</li>
<li><b>Fix conversion first.</b> Raising the click-to-lead rate is often cheaper than buying more clicks.</li>
</ul>
<p>See what different budgets get you in our <a href="/guides/google-ads-small-budget/">Google Ads small budget guide</a>, or let us <a href="/services/google-ads/">manage your Google Ads</a>.</p>
""",
faq=[("How accurate is this calculator?", "It's an estimate based on averages. Real results depend on your industry, location, competition, landing page and how well the account is set up."),
("What's a good cost per click?", "It depends on the industry. The 2026 cross-industry average was $5.42, but some industries pay well under $2 and legal services pay far more."),
("What's a good conversion rate for Google Ads?", "The 2026 cross-industry average was 8.18%. Accounts with tight keywords and focused landing pages often do better.")],
sources=[WS_G], script=CALC_SCRIPT))

# =====================================================================
# BUDGET GUIDES
# =====================================================================
LEVELS = [300, 500, 1000, 2500, 5000]

PAGES2.append(dict(path="/guides/small-business-marketing-budget/", short="Small business marketing budget", crumbs=GUIDES,
kicker="Guide · Marketing budgets",
title="Small Business Marketing Budget: What $300, $500, $1,000, $2,500 and $5,000 a Month Gets You",
h1="Small Business Marketing Budget: What $300 to $5,000 a Month Gets You",
desc="What a small business can realistically get from $300, $500, $1,000, $2,500 and $5,000 a month in marketing, which channel to start with at each level, and where the money goes.",
lede="The right first move depends on budget. Here's what each monthly level realistically buys, using 2026 ad benchmarks and SEO pricing surveys, and where we'd put the money first.",
body=f"""
<table><thead><tr><th>Monthly budget</th><th>Best first move</th><th>Realistic result</th></tr></thead><tbody>
<tr><td><a href="#b300">$300</a></td><td data-label="Best first move">Google Business Profile, reviews, tracking, a small search campaign</td><td data-label="Realistic result">A few leads a month from ads, plus a stronger local presence</td></tr>
<tr><td><a href="#b500">$500</a></td><td data-label="Best first move">One focused Google Ads campaign or Facebook lead ads</td><td data-label="Realistic result">Roughly 7 Google leads or 18 Facebook leads at average costs</td></tr>
<tr><td><a href="#b1000">$1,000</a></td><td data-label="Best first move">Search ads plus basic local SEO</td><td data-label="Realistic result">Around 15 Google leads, plus SEO groundwork</td></tr>
<tr><td><a href="#b2500">$2,500</a></td><td data-label="Best first move">Managed ads plus ongoing SEO or email</td><td data-label="Realistic result">A steady lead flow and a second channel</td></tr>
<tr><td><a href="#b5000">$5,000</a></td><td data-label="Best first move">Multi-channel: search, social, SEO and email</td><td data-label="Realistic result">Room to test, scale winners and build long-term traffic</td></tr>
</tbody></table>
<p>Lead estimates use WordStream by LocaliQ's 2026 averages: $66.69 per Google Ads lead and $27.39 per Facebook lead. Your industry may be higher or lower.</p>

<h2 id="b300">What $300 a month gets you</h2>
<p>At $300, every dollar has to count. Start with the free and nearly free things that make all other marketing work: a complete Google Business Profile, a steady flow of reviews, call and form tracking, and a clear website page for your main service. Then a small Google search campaign on your most profitable service in your own area, which at average costs buys about 55 clicks and roughly 4 leads a month.</p>
<p>At this level, paying an agency a monthly management fee rarely makes sense, since many agencies' minimum fees are higher than the budget itself. A one-time setup, or doing it yourself with a good structure, is usually the better buy.</p>

<h2 id="b500">What $500 a month gets you</h2>
<p>Enough for one focused paid channel. On Google, about 92 clicks and roughly 7 leads at average costs. On Facebook and Instagram lead ads, roughly 18 leads at the 2026 average, though Facebook leads are often earlier in the buying process. Pick the one that matches how your customers shop: Google if they search when they need you, social if they need to discover you.</p>
<p>See <a href="/guides/google-ads-small-budget/">Google Ads on a small budget</a> and <a href="/guides/facebook-instagram-ads-small-budget/">Facebook and Instagram ads on a small budget</a>.</p>

<h2 id="b1000">What $1,000 a month gets you</h2>
<p>About 185 Google clicks and 15 leads at average costs, or a smaller ad budget plus basic local SEO. In the Ahrefs survey of 439 SEO providers, local SEO averaged about $1,557 a month, and the most common monthly retainer was $501 to $1,000, so $1,000 buys a starter SEO effort, not a full program. A sensible split is most of it on ads for leads now, and some on SEO and reviews that lower costs later.</p>

<h2 id="b2500">What $2,500 a month gets you</h2>
<p>This is where professional management starts to pay for itself. Around $1,500 to $2,000 in ad spend with management, or ads plus ongoing SEO. At average costs, $2,500 in pure ad spend buys about 460 Google clicks and roughly 38 leads. Add email to past customers here, since it's the cheapest repeat revenue most businesses have.</p>

<h2 id="b5000">What $5,000 a month gets you</h2>
<p>Room for a real multi-channel program: search ads, social ads, SEO and email, with budget to test and move money to what works. At average costs, $5,000 on Google alone buys about 920 clicks and roughly 75 leads. At this level, attribution matters most, because knowing which channel produced each customer is what lets you scale the right one.</p>

<h2>Where to start, whatever the budget</h2>
<ol class="steps">
<li>Set up call and form tracking.</li>
<li>Complete your Google Business Profile and ask every happy customer for a review.</li>
<li>Make sure each main service has its own clear page.</li>
<li>Check whether ChatGPT and Google's AI answers name you, with the free <a href="/tools/ai-visibility-check/">AI visibility check</a>.</li>
<li>Then spend on the one channel that matches how your customers buy.</li>
</ol>
<p>Estimate your own numbers with the <a href="/tools/google-ads-budget-calculator/">Google Ads budget calculator</a>, see real results by industry in our <a href="/case-studies/">case study roundups</a>, or read about <a href="/guides/hiring-marketing-agency-small-budget/">hiring an agency on a small budget</a>.</p>
""",
faq=[("How much should a small business spend on marketing?", "There's no single right number. What matters is what each dollar can return. Even $300 a month can work if it starts with tracking, reviews and one focused channel."),
("Is $500 a month enough for marketing?", "Yes, for one focused channel. At 2026 average costs, $500 buys roughly 7 Google Ads leads or about 18 Facebook leads a month."),
("Should I spend on SEO or ads first?", "Ads bring leads now, while SEO builds over months. With a small budget, most businesses start with ads and local SEO basics, then add more SEO as budget grows.")],
sources=[WS_G, WS_FB, AH_SEO, DR_FEE]))

PAGES2.append(dict(path="/guides/google-ads-small-budget/", short="Google Ads on a small budget", crumbs=GUIDES,
kicker="Guide · Google Ads",
title="Google Ads on a Small Budget: What $300, $500, $1,000 and More a Month Gets You",
h1="Google Ads on a Small Budget: What $300 to $5,000 a Month Gets You",
desc="How far a small Google Ads budget goes in 2026: expected clicks and leads at $300, $500, $1,000, $2,500 and $5,000 a month, ad spend vs management fees, and how to make a small budget work.",
lede="Small Google Ads budgets can work, but there's less room for waste. Here's what each budget buys at 2026 average costs, how much management usually costs, and the setup that gets the most from a small account.",
body=f"""
<h2>What each budget buys at average costs</h2>
<p>WordStream by LocaliQ's 2026 benchmarks, from more than 13,000 U.S. search campaigns, put the average cost per click at $5.42, the average conversion rate at 8.18% and the average cost per lead at $66.69.</p>
{gads_rows([300, 500, 1000, 2500, 5000])}
<p>Your industry may be very different, so try your own numbers in the <a href="/tools/google-ads-budget-calculator/">Google Ads budget calculator</a>.</p>

<h2 id="b300">Google Ads with $300 a month</h2>
<p>About 55 clicks a month, so you can't cover many keywords. Pick your single most profitable service, target only your own service area, and use exact and phrase match keywords. Conversion tracking is essential: a vet clinic in one published case grew tracked leads about 80% on roughly $300 a month mainly by fixing tracking and letting automated bidding learn (see our <a href="/case-studies/veterinary-marketing/">veterinary case studies</a>).</p>

<h2 id="b500">Google Ads with $500 a month</h2>
<p>About 92 clicks and roughly 7 leads at average costs. Enough for one service or product line done well. Add a call extension and a landing page for that exact service. If you're a local service business, also check whether Google Local Services Ads are available in your category, since you pay per lead rather than per click.</p>

<h2 id="b1000">Google Ads with $1,000 a month</h2>
<p>About 185 clicks and roughly 15 leads. Room for two or three campaigns, such as one per main service, plus a small branded campaign to protect your name. Ecommerce stores can run Shopping or Performance Max at this level; Google reports that advertisers moving from Standard Shopping to Performance Max saw 25% more conversion value on average.</p>

<h2 id="b2500">Google Ads with $2,500 a month</h2>
<p>About 460 clicks and roughly 38 leads. Enough data for automated bidding to work well and for regular testing of ads and landing pages. Professional management usually pays for itself here.</p>

<h2 id="b5000">Google Ads with $5,000 a month</h2>
<p>About 920 clicks and roughly 75 leads. Room for search, Performance Max, remarketing and Microsoft Ads, with budget to test new keywords and locations.</p>

<h2>Ad spend vs management fees</h2>
<p>Ad spend goes to Google. A management fee pays whoever runs the account. Industry sources put typical agency fees at about 10% to 20% of ad spend, often with a monthly minimum; one agency directory lists minimum fees around $750 a month. Hybrid models pair a flat fee of roughly $500 to $2,500 with a smaller percentage. At $300 to $500 a month in spend, a minimum fee can cost more than the ads, so a one-time setup or a low flat fee usually makes more sense. Watch for markups on ad spend, and make sure the account is in your name.</p>

<h2>How to make a small budget work</h2>
<ol class="steps">
<li><b>Track calls and forms</b> before spending a dollar.</li>
<li><b>Go narrow:</b> one service, your real service area, the hours you can answer the phone.</li>
<li><b>Use specific keywords</b> and review search terms weekly to add negatives.</li>
<li><b>Send each ad to a matching page,</b> not your home page.</li>
<li><b>Give it time:</b> automated bidding needs a few weeks of conversion data.</li>
</ol>
<p>Want help? See our <a href="/services/google-ads/">Google Ads management</a>, flat fee with no markup on ad spend.</p>
""",
faq=[("Is $300 a month enough for Google Ads?", "It can be, if you target one profitable service in your own area and track conversions. At 2026 average costs it buys about 55 clicks and roughly 4 leads a month."),
("How many leads will $500 a month in Google Ads get me?", "At 2026 average costs of $5.42 per click and an 8.18% conversion rate, about 7 leads a month. Your industry may be higher or lower."),
("How much do agencies charge to manage Google Ads?", "Commonly 10% to 20% of ad spend with a monthly minimum, or a flat fee. At very small budgets, minimum fees can exceed the ad spend itself.")],
sources=[WS_G, G_PMAX, WS_FEE, SEJ_FEE, DR_FEE]))

PAGES2.append(dict(path="/guides/seo-small-budget/", short="SEO on a small budget", crumbs=GUIDES,
kicker="Guide · SEO",
title="SEO on a Small Budget: What $300, $500, $1,000 and More a Month Gets You",
h1="SEO on a Small Budget: What $300 to $5,000 a Month Gets You",
desc="What SEO costs and what you can realistically get at $300, $500, $1,000, $2,500 and $5,000 a month, based on a survey of 439 SEO providers, plus red flags at the cheap end.",
lede="SEO prices range from a few hundred dollars to tens of thousands a month. Here's what's realistic at each level, based on Ahrefs' survey of 439 SEO providers, and what to watch out for when the price looks too good.",
body="""
<h2>What SEO costs</h2>
<p>In Ahrefs' survey of 439 SEO providers, SEO averaged $2,917 a month and local SEO about $1,557 a month. The most common monthly retainer was $501 to $1,000, and the most common hourly rate was $100 to $150. Agencies charged more than freelancers on average ($3,209 vs about $1,349 a month). In the U.S., Ahrefs puts the median monthly retainer at $1,501 to $2,000.</p>

<h2 id="b300">SEO with $300 a month</h2>
<p>Not enough for an ongoing program, but enough for the work that matters most for a local business: a complete Google Business Profile, a review request routine, accurate listings, and fixing the biggest technical issues. Many owners can do much of this themselves with a one-time setup and a checklist.</p>

<h2 id="b500">SEO with $500 a month</h2>
<p>A small local SEO effort: Google Business Profile management, review responses, listing cleanup and one improved or new page a month. Realistic for a single-location service business in a market that isn't highly competitive.</p>

<h2 id="b1000">SEO with $1,000 a month</h2>
<p>A solid starter program for a local business: technical fixes, a page for each main service and location, regular content and local link building. Expect steady improvement over three to six months rather than quick jumps.</p>

<h2 id="b2500">SEO with $2,500 a month</h2>
<p>Close to the survey average. Enough for a full program: technical work, regular content, earned mentions and links, conversion improvements and reporting tied to leads. Usually the level where multi-location businesses and ecommerce stores see real compounding growth.</p>

<h2 id="b5000">SEO with $5,000 a month</h2>
<p>A competitive program: more content, digital PR for links and mentions, and AI search visibility work alongside traditional SEO. Suits competitive markets, ecommerce catalogs and B2B companies with long buying cycles.</p>

<h2>Red flags at the cheap end</h2>
<ul class="steps">
<li><b>Guaranteed rankings.</b> No one controls Google's results.</li>
<li><b>Link packages.</b> Hundreds of links for a low price usually means low-quality or spam links that can hurt you.</li>
<li><b>No access or reporting.</b> You should own your Google Business Profile, Search Console and analytics.</li>
<li><b>Traffic-only reports.</b> Good SEO is reported in leads and sales, not only visits.</li>
<li><b>Mass AI content.</b> Hundreds of thin pages rarely help and can drag the whole site down.</li>
</ul>
<h2>SEO and AI search</h2>
<p>More customers now get answers from Google's AI Overviews and ChatGPT before clicking anything. Clear, well-structured pages and mentions on trusted sites help both. See our <a href="/services/seo/">SEO service</a> and <a href="/services/ai-search-visibility/">AI search visibility</a>, and real results in our <a href="/case-studies/">industry case study roundups</a>.</p>
""",
faq=[("How much does SEO cost per month?", "In Ahrefs' survey of 439 providers, SEO averaged $2,917 a month and local SEO about $1,557. The most common retainer was $501 to $1,000 a month."),
("Is $500 a month enough for SEO?", "For a single-location local business in a market that isn't very competitive, it can cover the basics: Google profile, reviews, listings and a page a month."),
("How long does SEO take on a small budget?", "Usually three to six months for steady improvement, longer in competitive markets.")],
sources=[AH_SEO, AH_AFF]))

PAGES2.append(dict(path="/guides/facebook-instagram-ads-small-budget/", short="Facebook and Instagram ads on a small budget", crumbs=GUIDES,
kicker="Guide · Social ads",
title="Facebook and Instagram Ads on a Small Budget: What $300, $500, $1,000 and More Gets You",
h1="Facebook and Instagram Ads on a Small Budget",
desc="How far a small Facebook and Instagram ads budget goes in 2026: expected leads and clicks at $300, $500, $1,000, $2,500 and $5,000 a month, and when social ads beat search ads.",
lede="Social ads are cheaper per lead than search ads on average, but the people you reach are earlier in their decision. Here's what each budget buys at 2026 average costs and when social is the right place to start.",
body=f"""
<h2>What each budget buys at average costs</h2>
<p>WordStream by LocaliQ's 2026 Facebook ads benchmarks put the average cost per lead for lead campaigns at $27.39 and the average cost per click for traffic campaigns at $0.60. For comparison, their 2026 Google Ads average was $66.69 per lead.</p>
{fb_rows([300, 500, 1000, 2500, 5000])}

<h2 id="b300">Facebook and Instagram ads with $300 a month</h2>
<p>Roughly 11 leads at average costs. Enough to test one offer to one local audience. Use a simple instant form or a landing page with one clear action, and call leads back the same day, because social leads cool fast.</p>
<h2 id="b500">With $500 a month</h2>
<p>Roughly 18 leads. Room for two ad versions to test images, video or offers. A specific offer for one named service or product usually beats a general brand message; one med spa in our <a href="/case-studies/med-spa-marketing/">med spa case studies</a> drew leads for about $14 to $32 each with treatment-specific Botox offers.</p>
<h2 id="b1000">With $1,000 a month</h2>
<p>Roughly 37 leads. Add retargeting to people who visited your site or engaged with your posts, and refresh creative every few weeks.</p>
<h2 id="b2500">With $2,500 a month</h2>
<p>Roughly 91 leads. Enough to run prospecting and retargeting together, test audiences, and connect your customer list so you don't pay to reach people who already buy.</p>
<h2 id="b5000">With $5,000 a month</h2>
<p>Roughly 180 leads. Room for video, multiple offers and steady creative testing, plus a proper follow-up system so leads turn into customers.</p>

<h2>Social ads vs Google Ads</h2>
<ul class="steps">
<li><b>Google</b> reaches people already searching for what you sell. Higher cost per lead, usually higher intent.</li>
<li><b>Facebook and Instagram</b> reach people before they search. Lower cost per lead, but more follow-up needed.</li>
<li><b>Visual products and treatments</b> (med spas, food, pets, outdoor gear, real estate) tend to do well on social.</li>
<li><b>Urgent needs</b> (emergency repairs, legal help, towing) belong on search.</li>
</ul>
<p>Not sure which fits? See the <a href="/guides/small-business-marketing-budget/">small business marketing budget guide</a> or <a href="/#contact">get in touch</a>.</p>
""",
faq=[("Is $300 a month enough for Facebook ads?", "Yes, for testing one offer to one local audience. At the 2026 average cost per lead of $27.39, it buys roughly 11 leads."),
("Are Facebook ads cheaper than Google Ads?", "Per lead, usually yes. The 2026 averages were $27.39 per Facebook lead and $66.69 per Google Ads lead, but Facebook leads are often earlier in the buying process."),
("What works best on Facebook and Instagram for small businesses?", "A specific offer for one service or product, clear images or short video, and fast follow-up on every lead.")],
sources=[WS_FB, WS_G]))

PAGES2.append(dict(path="/guides/hiring-marketing-agency-small-budget/", short="Hiring a marketing agency on a small budget", crumbs=GUIDES,
kicker="Guide · Hiring help",
title="Hiring a Marketing Agency on a Small Budget: Costs, Pricing Models and Red Flags",
h1="Hiring a Marketing Agency on a Small Budget",
desc="What marketing agencies and freelancers charge at small budgets, how flat fee, percentage of spend and hybrid pricing compare, and the red flags to avoid.",
lede="With a small budget, the agency's fee can eat most of what you spend. Here's what agencies and freelancers typically charge, how the pricing models compare, and how to tell whether hiring help makes sense yet.",
body="""
<h2>What agencies and freelancers charge</h2>
<ul class="steps">
<li><b>Paid ads management:</b> commonly 10% to 20% of ad spend, often with a monthly minimum. One agency directory lists a $750 monthly minimum and a $1,000 setup fee as typical. Hybrid models pair a flat fee of roughly $500 to $2,500 with a smaller percentage.</li>
<li><b>SEO:</b> in Ahrefs' survey of 439 providers, agencies averaged $3,209 a month and freelancers about $1,349. The most common retainer was $501 to $1,000 a month.</li>
<li><b>Hourly:</b> the most common SEO hourly rate in the same survey was $100 to $150.</li>
</ul>

<h2>Flat fee vs percentage of spend</h2>
<table><thead><tr><th>Model</th><th>How it works</th><th>Watch for</th></tr></thead><tbody>
<tr><td>Flat fee</td><td data-label="How it works">Same monthly fee regardless of spend</td><td data-label="Watch for">What's included as spend grows</td></tr>
<tr><td>Percent of spend</td><td data-label="How it works">Fee rises with your ad budget</td><td data-label="Watch for">An incentive to raise spend, and high minimums</td></tr>
<tr><td>Hybrid</td><td data-label="How it works">Base fee plus a smaller percentage</td><td data-label="Watch for">Fees that add up at higher spend</td></tr>
<tr><td>Hourly or project</td><td data-label="How it works">Pay for a setup, audit or fixed scope</td><td data-label="Watch for">Who maintains it afterward</td></tr>
</tbody></table>

<h2 id="b300">At $300 to $500 a month</h2>
<p>A monthly management minimum can be larger than your ad budget. Better buys: a one-time setup with tracking, a training session, or a low flat fee for a narrow scope. Spend most of the money on the work itself.</p>
<h2 id="b1000">At $1,000 a month</h2>
<p>A freelancer or small agency on a flat fee for one channel. Ask exactly what's done each month.</p>
<h2 id="b2500">At $2,500 a month and up</h2>
<p>Full management of one or two channels, with reporting tied to leads and sales, starts to make clear financial sense.</p>

<h2>Red flags</h2>
<ul class="steps">
<li><b>The account isn't in your name.</b> You should own your ads, analytics, Google profile and website.</li>
<li><b>Markup on ad spend</b> that isn't disclosed.</li>
<li><b>Long contracts</b> with no exit before results.</li>
<li><b>Guarantees</b> of rankings or specific lead numbers.</li>
<li><b>Reports with no leads or sales,</b> only impressions and clicks.</li>
</ul>

<h2>Questions to ask before hiring</h2>
<ol class="steps">
<li>Will the accounts be in my name?</li>
<li>Is there any markup on ad spend?</li>
<li>What exactly happens each month?</li>
<li>How will you track leads and sales?</li>
<li>What happens if I want to leave?</li>
</ol>
<p>How we work: flat fee, no markup on ad spend, and your accounts stay yours. See <a href="/services/google-ads/">Google Ads</a>, <a href="/services/seo/">SEO</a>, <a href="/services/ai-search-visibility/">AI search visibility</a> and <a href="/services/growth-strategy/">growth strategy</a>, or the <a href="/guides/small-business-marketing-budget/">small business marketing budget guide</a>.</p>
""",
faq=[("How much does a marketing agency cost for a small business?", "For paid ads, commonly 10% to 20% of ad spend with a monthly minimum, often around $750. For SEO, Ahrefs' survey found agencies averaging $3,209 a month and freelancers about $1,349."),
("Is it worth hiring an agency with a $500 budget?", "Usually not for ongoing management, because minimum fees can exceed the budget. A one-time setup or narrow flat-fee help is often the better buy."),
("Should I choose a freelancer or an agency?", "Freelancers usually cost less and suit one channel. Agencies cover more channels and capacity at a higher price.")],
sources=[WS_FEE, SEJ_FEE, DR_FEE, AH_SEO]))

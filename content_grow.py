"""Dec 24, 2026: grow-your-business hub, marketing services, lead form at the top of every business page, vendor page."""
FS = "https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec"
EMAIL = "requests@adasecho.com"


def _a(href, label):
    return f'<a href="{href}" target="_blank" rel="noopener nofollow">{label}</a>'


NEEDS = ["More body shop and MSO accounts", "More glass shop work", "Google Business Profile and reviews", "A new or better website",
         "SEO and showing up in AI search", "Google Ads", "Getting on insurer or network vendor lists", "Content, guides and email to shops",
         "Not sure yet"]
VENDOR_NEEDS = ["Sponsored guides or content", "Featured listing on equipment or training pages", "Referrals of equipment or training buyers",
                "Growth marketing for our company (SEO, AI search, content, ads)", "Co-marketing or research", "Something else"]

GROW_JS = """<script>
function sendGrow(e,p){e.preventDefault();var f=document.getElementById(p+'f'),m=document.getElementById(p+'m'),b=document.getElementById(p+'b');
f.querySelectorAll('.invalid').forEach(function(x){x.classList.remove('invalid')});
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){return !x.checkValidity()});
if(bad.length){bad.forEach(function(x){x.classList.add('invalid')});bad[0].focus();m.className='formmsg err';m.textContent='Please fill in the required fields and tick the consent box.';return false}
var g=function(i){var el=document.getElementById(p+i);return el?el.value:''},needs=[].slice.call(f.querySelectorAll('input[name='+p+'need]:checked')).map(function(x){return x.value}).join(', ');
var kind=f.getAttribute('data-kind');
var d={request_type:kind,name:g('n'),business:g('c'),role:g('r'),phone:g('p'),email:g('e'),area:g('a'),website:g('w'),wants_help_with:needs,message:g('t'),consent:'yes',consent_text:document.getElementById(p+'ct').textContent.replace('*','').trim(),consent_version:'grow v1 (2026-12-24)',consent_page:location.href,consent_time:new Date().toISOString(),_honey:g('h'),_subject:kind+' - '+(g('c')||g('n')),_replyto:g('e'),_template:'table',_captcha:'false'};
d._autoresponse='Thanks for reaching out to ADAS Echo. We got your message and usually reply within a few business days. Questions? Email EMAIL.';
b.disabled=true;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('FSURL',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{method:kind});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, we got it. We usually reply within a few business days.'})
.catch(function(){b.disabled=false;b.textContent='Send';m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:EMAIL">EMAIL</a> or try again.'});return false}
</script>""".replace("FSURL", FS).replace("EMAIL", EMAIL)


def grow_form(p="g", heading="Get help growing your calibration business",
              intro="Tell us about your business and what you want more of. We help calibration businesses with marketing: shop and MSO accounts, Google Business Profile, websites, SEO, AI search and Google Ads.",
              vendor=False):
    needs = VENDOR_NEEDS if vendor else NEEDS
    kind = "Vendor partnership" if vendor else "Growth marketing"
    boxes = "".join(f'<label class="chk"><input type="checkbox" name="{p}need" value="{n}" style="width:auto"> {n}</label>' for n in needs)
    biz_label = "Company" if vendor else "Business name"
    biz_req = " required" if vendor else ""
    biz_star = ' <span class="req">*</span>' if vendor else ""
    third = (f'<div><label for="{p}r">Your role</label><input id="{p}r" placeholder="e.g. Marketing manager"></div>' if vendor
             else f'<div><label for="{p}a">City and state</label><input id="{p}a" placeholder="e.g. Raleigh, NC"></div>')
    return f"""<div class="growbox" id="get-help" style="border:2px solid var(--accent);border-radius:10px;padding:18px 20px;margin:18px 0 26px;background:var(--soft)">
<h2 style="margin-top:0">{heading}</h2><p>{intro}</p>
<form class="book" id="{p}f" data-kind="{kind}" onsubmit="return sendGrow(event,'{p}')" novalidate>
<div class="row"><div><label for="{p}n">Your name <span class="req">*</span></label><input id="{p}n" autocomplete="name" required></div><div><label for="{p}c">{biz_label}{biz_star}</label><input id="{p}c" autocomplete="organization"{biz_req}></div></div>
<div class="row"><div><label for="{p}e">Email <span class="req">*</span></label><input id="{p}e" type="email" autocomplete="email" required></div><div><label for="{p}p">Phone</label><input id="{p}p" type="tel" autocomplete="tel"></div></div>
<div class="row">{third}<div><label for="{p}w">Website</label><input id="{p}w" placeholder="e.g. yourbusiness.com"></div></div>
<fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;margin-bottom:6px">What do you want help with?</legend>{boxes}</fieldset>
<div><label for="{p}t">Anything else?</label><textarea id="{p}t" rows="3"></textarea></div>
<div><label class="chk" style="display:flex;gap:8px;align-items:flex-start;font-weight:normal"><input type="checkbox" required style="width:auto;margin-top:4px"> <span id="{p}ct">I agree that ADAS Echo can contact me about this request, as described in the <a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms</a>. <span class="req">*</span></span></label></div>
<input type="text" id="{p}h" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><button class="btn" id="{p}b" type="submit">Send</button></div>
<p class="formmsg" id="{p}m" role="status" aria-live="polite"></p>
</form></div>"""


TECH_CTA = """<section class="cta"><h2>Want more calibration work?</h2><p>We help calibration businesses grow with shop and MSO account outreach, Google Business Profile, websites, SEO, AI search and Google Ads.</p><a class="btn" href="#get-help">Tell us what you need</a> <a class="btn ghost" href="/technicians/marketing/">Read the marketing guide</a></section>"""

# ------------------------------------------------------------------ hub
HUB = """<div class="content"><h1>Grow your ADAS calibration business</h1>
<p class="lead">Marketing help, guides and tools for mobile calibration technicians, calibration centers and glass and collision shops that calibrate, from your first shop account to selling the business.</p>
</div>
<section><h2>Marketing help for calibration businesses</h2><div class="grid">
<a class="card" href="/technicians/get-shop-accounts/"><h3>Shop and MSO accounts</h3><p>Find the body shops, glass shops and multi-shop operators near you that sublet calibration, and turn one job into a regular account.</p></a>
<a class="card" href="/technicians/marketing/"><h3>Google profile, website and ads</h3><p>Show up when shops and drivers search for calibration in your area, and turn those searches into calls.</p></a>
<a class="card" href="/technicians/seo-ai-search/"><h3>SEO and AI search</h3><p>Rank for the services and cities you cover, and get named when people ask ChatGPT, Gemini or Google's AI for a calibration shop.</p></a>
<a class="card" href="/technicians/insurer-network-vendor-lists/"><h3>Insurer and network vendor lists</h3><p>How glass claims networks, MSOs and insurers pick calibration vendors, and what to have ready.</p></a>
</div></section>
<section><h2>Start</h2><div class="grid">
<a class="card" href="/technicians/startup-costs/"><h3>What it costs to start</h3><p>Equipment, software, training, insurance and a van, with a break-even calculator.</p></a>
<a class="card" href="/guides/start-adas-calibration-business/"><h3>How to start a calibration business</h3><p>Business models, training, equipment and OEM procedures, step by step.</p></a>
<a class="card" href="/guides/adas-calibration-training-certification/"><h3>Training and certification</h3><p>What's required by state and which programs to take.</p></a>
</div></section>
<section><h2>Run and grow</h2><div class="grid">
<a class="card" href="/technicians/pricing/"><h3>How to price calibration work</h3><p>Typical rates by system, scans, trip charges and billing through the shop.</p></a>
<a class="card" href="/guides/adas-calibration-liability/"><h3>Liability and insurance</h3><p>The lawsuits so far, what insurance a calibration business carries and the records that protect you.</p></a>
<a class="card" href="/technicians/second-van/"><h3>When to add a second van</h3><p>The signs you're ready, what a second kit costs and how to hire.</p></a>
<a class="card" href="/used-adas-equipment/"><h3>Buy or upgrade equipment</h3><p>Find used calibration equipment or list what you've outgrown.</p></a>
</div></section>
<section><h2>Sell</h2><div class="grid">
<a class="card" href="/technicians/sell-your-business/"><h3>How to sell your calibration business</h3><p>Who buys, what they pay for and how to get ready.</p></a>
<a class="card" href="/technicians/valuation-calculator/"><h3>Business valuation calculator</h3><p>A rough value range from your earnings, accounts and how much depends on you.</p></a>
</div></section>
<section><h2>Equipment, software or training company?</h2><p>Reach calibration businesses and shops researching equipment, software and training. <a href="/advertise/">Partner with ADAS Echo</a>.</p></section>
""" + TECH_CTA

# ------------------------------------------------------------------ marketing guide
GBP_GUIDE = "https://support.google.com/business/answer/3038177"
GBP_AREA = "https://support.google.com/business/answer/9157481?hl=en"
GBP_PLAY = "https://services.google.com/fh/files/helpcenter/official_gbp_best_practices_playbook_2026.pdf"
CCC_2026 = "https://www.collisionrepairmag.com/business/article/15838021/ccc-insurance-repair-claims-drop-calibration-work-surges-in-2026"
DISPATCH = "https://dispatchadas.com/resources/how-to-start-a-mobile-adas-calibration-business"
RDN_SURVEY = "https://www.repairerdrivennews.com/2025/08/21/a-majority-of-collision-repair-facilities-are-subletting-calibrations-survey-finds/"

MARKETING = f"""<div class="content"><h1>ADAS calibration marketing: how to get more shop accounts and calls</h1>
<p class="lead">A practical marketing plan for mobile calibration technicians and calibration centers: who buys calibration, how they find you, and what to do first.</p>
STAGENAV
<h2>Who buys calibration</h2>
<p>The market is growing. CCC found calibration on 29.9% of U.S. repairable estimates in the first quarter of 2026. {_a(CCC_2026, "Collision Repair Magazine")} Most shops don't have the floor space, equipment or trained staff to do it in-house, which is the gap mobile providers fill. {_a(DISPATCH, "Dispatch ADAS")} A 2025 survey found only 13% of collision shops did calibrations fully in-house. {_a(RDN_SURVEY, "Repairer Driven News")}</p>
<table><thead><tr><th>Buyer</th><th>What they want</th><th>How they find you</th></tr></thead><tbody>
<tr><td>Independent body shops</td><td>Fast turnaround, the OEM procedure followed, a report for the insurer</td><td>A referral, a visit, Google</td></tr>
<tr><td>Multi-shop operators (MSOs)</td><td>The same process and report at every location, insurance certificates, volume pricing</td><td>Regional managers, vendor onboarding</td></tr>
<tr><td>Glass shops</td><td>Same-day camera calibration after windshield jobs</td><td>Glass shop owners and installers you know</td></tr>
<tr><td>Dealers and independent mechanics</td><td>Overflow work and makes they can't calibrate</td><td>Service managers, referrals</td></tr>
<tr><td>Fleets</td><td>Scheduled calibration and records for every vehicle</td><td>Fleet managers, local fleet maintenance vendors</td></tr>
<tr><td>Drivers</td><td>Someone who can fix a warning light or calibrate after a new windshield</td><td>Google searches like "ADAS calibration near me"</td></tr>
</tbody></table>
<p>Shop accounts are where steady revenue usually comes from. Driver searches fill the gaps. See <a href="/technicians/get-shop-accounts/">how to win shop accounts</a>.</p>

<h2>1. Google Business Profile</h2>
<p>This is often the first thing a shop or driver sees. Google's rules that matter most for calibration businesses:</p>
<ul>
<li><strong>Mobile only?</strong> If you don't serve customers at your address, remove it and set a service area instead. {_a(GBP_AREA, "Google")}</li>
<li><strong>Service area limits.</strong> You can set up to 20 service areas by city or ZIP code, and the overall area shouldn't extend more than about two hours' drive from your base. {_a(GBP_AREA, "Google")}</li>
<li><strong>Categories.</strong> You may add up to 10 categories, one primary and nine secondary. {_a(GBP_PLAY, "Google")} Google says to use the fewest categories that describe your core business. {_a(GBP_GUIDE, "Google")}</li>
<li><strong>Name.</strong> Use your real business name as it appears on your van and invoices. Adding keywords may get a profile suspended.</li>
</ul>
<p>Then list each system you calibrate as a service, add real photos of your setups and vans, answer every review, and post updates. Ask every happy shop owner for a review. Reviews from shops count for a lot with other shops.</p>

<h2>2. A website that works for shops and drivers</h2>
<ul>
<li>One page per service: windshield camera, front radar, blind spot, 360 cameras, pre- and post-scans.</li>
<li>One page per city or county you cover, with real details about that area.</li>
<li>A page for body shops: how to book, turnaround, the documents you leave and a sample calibration report.</li>
<li>Your training, equipment and certificate of insurance, ready to download or request.</li>
<li>A request form that asks for the VIN, what was repaired and the shop's address.</li>
<li>Click-to-call on every page, and call tracking so you know which pages bring calls.</li>
</ul>

<h2>3. SEO and AI search</h2>
<p>Shops and drivers search by service and city, and more of them now ask AI assistants. See our full guide to <a href="/technicians/seo-ai-search/">SEO and AI search for calibration businesses</a>.</p>

<h2>4. Google Ads</h2>
<p>Searches like "ADAS calibration near me" and "windshield calibration" come from people who need the work now. A tight local campaign may bring in calls while your SEO builds:</p>
<ul>
<li>Target only your service area and only the hours you answer the phone.</li>
<li>Use exact and phrase match on service terms, and add negative keywords like "training," "jobs," "course," "for sale" and "software."</li>
<li>Send ads to the matching service page, not your home page.</li>
<li>Track calls and form fills as conversions, and look at search terms every week.</li>
</ul>

<h2>5. Shop outreach</h2>
<p>The most direct way to grow: visit, call and email the shops near you. Bring a sample report, your insurance certificate and a one-page price sheet. Follow up after the first job. Our <a href="/technicians/get-shop-accounts/">shop accounts guide</a> walks through it, and <a href="/technicians/insurer-network-vendor-lists/">insurer and network vendor lists</a> covers MSOs and glass networks.</p>

<h2>6. Proof that builds trust</h2>
<ul>
<li>A sample calibration report with a pass result (remove customer details).</li>
<li>Training certificates. See <a href="/guides/adas-calibration-training-certification/">training and certification</a>.</li>
<li>Your certificate of insurance. See <a href="/guides/adas-calibration-liability/">liability and insurance</a>.</li>
<li>Short write-ups of real jobs: the vehicle, the repair, what was calibrated and how long it took.</li>
</ul>

<h2>What to do first</h2>
<ol>
<li>Clean up your Google Business Profile.</li>
<li>Make sure your website has service pages, a body shop page and a request form.</li>
<li>List 30 shops within an hour of you, and start visiting.</li>
<li>Start a small, local Google Ads campaign if you need calls now.</li>
<li>Ask every shop and driver for a review.</li>
</ol>
</div>""" + TECH_CTA

# ------------------------------------------------------------------ SEO and AI search
SEO = """<div class="content"><h1>SEO and AI search for ADAS calibration businesses</h1>
<p class="lead">How calibration businesses show up when shops and drivers search Google, and when they ask AI assistants like ChatGPT, Gemini or Google's AI Overviews for a calibration shop.</p>
STAGENAV
<h2>What people search for</h2>
<p>From our own search data across the calibration market, most searches fall into a few groups:</p>
<table><thead><tr><th>Search type</th><th>Examples</th><th>Who</th></tr></thead><tbody>
<tr><td>Near me and city</td><td>"ADAS calibration near me," "windshield calibration Houston," "ADAS calibration Raleigh"</td><td>Drivers and shops ready to book</td></tr>
<tr><td>Cost</td><td>"ADAS calibration cost," "ADAS calibration price"</td><td>Drivers comparing options</td></tr>
<tr><td>Service</td><td>"static ADAS calibration," "mobile ADAS calibration," "blind spot sensor calibration after repair"</td><td>Shops and drivers who know what they need</td></tr>
<tr><td>Warning lights</td><td>"pre-collision system malfunction," "lane keep assist unavailable"</td><td>Drivers with a problem today</td></tr>
<tr><td>Shop questions</td><td>"sublet ADAS calibration," "ADAS calibration billing codes," "pre and post repair scan"</td><td>Body shop owners and estimators</td></tr>
</tbody></table>
<p>The near-me, city and service searches are where calls come from. Questions about cost, warning lights and shop topics build trust and get you cited.</p>

<h2>Local SEO basics</h2>
<ul>
<li><strong>Google Business Profile.</strong> Accurate service area, categories, services, photos and steady reviews. See our <a href="/technicians/marketing/">marketing guide</a>.</li>
<li><strong>Service pages.</strong> One page per system you calibrate, with the makes you cover, how long it takes and what you leave the shop.</li>
<li><strong>City pages.</strong> One page per city or county you serve, with real local details: the shops you work with, drive times, common vehicles. Thin pages that only swap the city name may not rank and may hurt the rest of the site.</li>
<li><strong>Consistent name, phone and address</strong> everywhere your business is listed.</li>
<li><strong>Links from your community.</strong> Shops you work with, local business groups, equipment and training providers.</li>
</ul>

<h2>Content that wins shop trust</h2>
<p>Shop owners and estimators search for answers to billing, documentation and liability questions. A few strong guides on those topics show you know the work, give shops a reason to remember you and may earn links. Good topics: how to sublet calibration to you, what's in your calibration report, which repairs trigger calibration on common makes, and how to bill it.</p>

<h2>Showing up in AI search</h2>
<p>When someone asks an AI assistant for a calibration shop, it pulls from what it can find and trust about you online. What may help:</p>
<ul>
<li><strong>Say clearly what you do and where</strong> on your site, in plain sentences an assistant can quote: "We calibrate windshield cameras, front radar and blind spot sensors at body shops in Wake, Durham and Orange counties."</li>
<li><strong>Answer common questions on your own pages,</strong> such as cost ranges, how long it takes and what you need from the shop.</li>
<li><strong>Be listed and reviewed in the places assistants read:</strong> Google, Bing, Yelp, industry directories and local news.</li>
<li><strong>Use structured data</strong> (LocalBusiness and Service schema) so your name, area and services are machine-readable.</li>
<li><strong>Make sure your site can be crawled</strong> and loads fast, with no important text locked in images.</li>
</ul>
<p>AI search is changing quickly, so measure it: ask the main assistants who does calibration in your area every month and note whether you're named.</p>

<h2>How to measure it</h2>
<ul>
<li>Google Search Console for the searches that show your pages, and Bing Webmaster Tools for Bing and Copilot.</li>
<li>Google Business Profile insights for calls, direction requests and website clicks.</li>
<li>Call tracking and form tracking in Google Analytics, so you know which pages bring work.</li>
</ul>
</div>""" + TECH_CTA

# ------------------------------------------------------------------ insurer / network vendor lists
TPA_LIST = "https://www.deltakits.com/wise-crack/173-insurance-billing-101-getting-set-up-to-bill-insurance-companies-for-windshield-repair/"
SF_SWITCH = "https://glassbytes.com/2025/03/state-farm-officially-switches-claims-administrator-will-job-rotation-change/"
LYNX_EVAL = "https://theglasstruth.com/blog/state-farm-lynx-safelite-claims-transition"
SF_COUNT = "https://glassbytes.com/2025/10/disputed-data-in-lynx-v-state-farm-suit-outdated-safelite-says/"
MSO_CONS = "https://adasdepot.com/blog/ma-trends-in-adas-calibration-and-how-to-capitalize-on-them/"
KPMG = "https://corporatefinance.kpmg.com/kpmg-us/content/dam/kpmg/corporatefinance/pdfs/2025/from-niche-to-necessity-the-rise-of-adas-calibration-in-the-us.pdf"
FENDER = "https://www.fenderbender.com/running-a-shop/operations/article/33029933/a-deep-dive-into-mso-adas-calibration-work"

NETWORKS = f"""<div class="content"><h1>How to get your calibration business on insurer and network vendor lists</h1>
<p class="lead">Who decides which calibration vendor gets the work on glass and collision claims, how glass claims networks and multi-shop operators choose vendors, and what to have ready.</p>
STAGENAV
<h2>Who picks the calibration vendor?</h2>
<p>It depends on the kind of claim:</p>
<table><thead><tr><th>Work</th><th>Who usually chooses</th><th>Your route in</th></tr></thead><tbody>
<tr><td>Windshield and glass claims</td><td>The insurer's glass claims administrator and the glass shop</td><td>Partner with glass shops in those networks, or join as a glass and calibration provider</td></tr>
<tr><td>Collision repairs</td><td>The body shop, which sublets the calibration</td><td>Shop and MSO accounts</td></tr>
<tr><td>Multi-shop operators</td><td>Regional or corporate operations and vendor management</td><td>Vendor onboarding with insurance, process and reporting standards</td></tr>
<tr><td>Fleets</td><td>The fleet manager or its maintenance provider</td><td>Direct sales or through the fleet's glass and repair vendors</td></tr>
</tbody></table>

<h2>Glass claims networks</h2>
<p>Most insurers subcontract auto glass claims to third-party administrators. When a customer calls about a glass claim, they're transferred to that administrator. The administrators have included Harmon Solutions Group, Gerber National, LYNX Services and Safelite Solutions. {_a(TPA_LIST, "Delta Kits")}</p>
<p>These relationships change. State Farm moved its glass claims administration from LYNX Services to Safelite Solutions on July 1, 2025. {_a(SF_SWITCH, "glassBYTEs")} State Farm's glass network alone was described in court filings as about 4,000 repair and replacement shops. {_a(SF_COUNT, "glassBYTEs")}</p>
<p>LYNX says its network evaluates contracted providers on service, cycle time, customer satisfaction and price. {_a(LYNX_EVAL, "The Glass Truth")} If you calibrate and also replace glass, joining these networks may be worth it. If you only calibrate, the faster route is usually partnering with glass shops that are already in them.</p>

<h2>Multi-shop operators</h2>
<p>Collision repair has consolidated. Many independent shops have sold to MSOs such as Caliber, Gerber, Crash Champions, Classic Collision and Joe Hudson's. {_a(MSO_CONS, "ADAS Depot")} Some MSOs run their own calibration operations, such as Caliber's Protech, {_a(KPMG, "KPMG")} so check before you pitch. Others sublet, and they tend to want vendors who can prove each step: that the manufacturer procedure was looked up and the right targets were used and placed properly. {_a(FENDER, "FenderBender")}</p>
<p>What an MSO vendor packet often includes:</p>
<ul>
<li>Certificate of insurance with the limits they ask for, often naming them as additional insured</li>
<li>W-9 and business registration</li>
<li>Training and certification records for each technician</li>
<li>Your equipment list and the makes and systems you cover</li>
<li>A sample calibration report and your process from booking to report</li>
<li>Turnaround and coverage area by location</li>
<li>Pricing by system, and how you bill (per job, per system, trip charges)</li>
</ul>
<p>Start with one location's manager. A good record at one store may be your best case for the region.</p>

<h2>"Preferred vendor" claims</h2>
<p>Some calibration companies say they're a preferred vendor with major insurers. Before you claim it, or rely on someone else's claim, ask what it means in writing: a signed agreement, an approved pricing schedule or simply having been paid before. Saying it without the paperwork may cost you a shop's trust, or worse.</p>

<h2>What helps on every list</h2>
<ul>
<li>Follow the OEM procedure for each VIN and document it every time.</li>
<li>Keep insurance current and send certificates without being asked.</li>
<li>Answer the phone and show up when you say you will. Cycle time is what shops and networks track.</li>
<li>Make your invoices easy to attach to the estimate: system, method, VIN and pass result. See <a href="/guides/adas-calibration-billing-insurance-reimbursement/">billing and reimbursement</a>.</li>
</ul>
</div>""" + TECH_CTA

GROW_PAGES = [
    ("/technicians/seo-ai-search/", "SEO and AI Search for ADAS Calibration Businesses", "How ADAS calibration businesses show up in Google and in AI assistants: what people search for, local SEO, content for shops and how to get named in AI search.", SEO, None, "0.7", "SEO and AI search"),
    ("/technicians/insurer-network-vendor-lists/", "How to Get on Insurer and Network Vendor Lists for ADAS Calibration", "How glass claims administrators, multi-shop operators and insurers choose ADAS calibration vendors, and what to have ready to get on their lists.", NETWORKS, None, "0.7", "Vendor lists"),
]

# ------------------------------------------------------------------ vendor page
ADVERTISE = f"""<div class="content"><h1>Partner with ADAS Echo</h1>
<p class="lead">For ADAS equipment makers, software companies, training providers and distributors who want to reach calibration businesses, body shops and glass shops.</p>
{grow_form("v", "Tell us what you have in mind", "Sponsorship, featured listings, buyer referrals or growth marketing for your company. Tell us a little about it and we'll get back to you.", vendor=True)}
<h2>Who reads ADAS Echo</h2>
<p>ADAS Echo publishes plain-English guides on calibration, repair procedures and running a calibration business. Readers include:</p>
<ul>
<li>Mobile calibration technicians and calibration center owners researching equipment, software, training, pricing and insurance</li>
<li>Body shop and MSO owners, managers and estimators looking up billing, scans, workflow and liability</li>
<li>Glass shops adding camera calibration</li>
<li>People starting a calibration business and comparing startup costs</li>
<li>Drivers with a warning light or a new windshield</li>
</ul>

<h2>Ways to work together</h2>
<div class="grid">
<div class="card"><h3>Sponsored guides</h3><p>A guide on a topic your buyers search for, clearly labeled as sponsored, written to be useful first.</p></div>
<div class="card"><h3>Featured listings</h3><p>A featured spot on our equipment, used equipment, training or startup cost pages.</p></div>
<div class="card"><h3>Buyer referrals</h3><p>Readers asking about equipment or training can be connected with you.</p></div>
<div class="card"><h3>Growth marketing</h3><p>Help with your own SEO, AI search visibility, content and ads aimed at calibration businesses and shops.</p></div>
</div>

<h2>How we keep it honest</h2>
<ul>
<li>Sponsored content and featured listings are always labeled.</li>
<li>Our comparisons and guides aren't for sale. A sponsor doesn't change what we say about its products or its competitors.</li>
<li>We disclose any referral fee or business relationship on the page it affects.</li>
</ul>
</div>"""

"""Technician section (Dec 23, 2026): pages for ADAS calibration business owners, from starting out to selling."""

FS = "https://formsubmit.co/ajax/773b7b1d6625880dd2ae1a2cdd4aa6ec"
EMAIL = "requests@adasecho.com"

TOOL_NOTE = ("<div class='callout'><strong>Estimates only.</strong> This tool gives a rough, general estimate based on the numbers you enter "
             "and simple assumptions. It may be inaccurate or out of date and isn't financial, tax, legal or valuation advice. "
             "ADAS Echo isn't responsible for decisions made using it. Talk to an accountant, attorney or business broker before you act. "
             "See our <a href='/terms/'>Terms</a>.</div>")


def sources(items):
    return "<h2>Sources</h2><ol class='sources'>" + "".join(f"<li><a href='{u}'>{t}</a></li>" for t, u in items) + "</ol>"


def stage_nav(current):
    steps = [("/technicians/startup-costs/", "Start"), ("/technicians/pricing/", "Price"), ("/technicians/get-shop-accounts/", "Get work"),
             ("/technicians/marketing/", "Grow"), ("/technicians/second-van/", "Expand"), ("/technicians/sell-your-business/", "Sell")]
    return "<p>" + " ".join(f"<a class='pill' href='{u}'>{'&#9679; ' if u == current else ''}{t}</a>" for u, t in steps) + "</p>"


TECH_CTA = """<section class="cta"><h2>Run a calibration business?</h2><p>Get calibration requests in your area, with the first few free, and help growing your business.</p><a class="btn" href="/technicians/marketing/#help">Tell us what you need</a> <a class="btn ghost" href="/partners/">Join the network</a></section>"""

# ---------------------------------------------------------------- hub
HUB = """<div class="content"><h1>Grow your ADAS calibration business</h1>
<p class="lead">Guides, tools and calibration requests for technicians and calibration business owners, from buying your first targets to selling the business.</p>
</div>
<section><h2>Start</h2><div class="grid">
<a class="card" href="/technicians/startup-costs/"><h3>What it costs to start</h3><p>Equipment, software, training, insurance and a van, with a break-even calculator.</p></a>
<a class="card" href="/guides/start-adas-calibration-business/"><h3>How to start a calibration business</h3><p>Business models, training, equipment and OEM procedures, step by step.</p></a>
<a class="card" href="/used-adas-equipment/prices/"><h3>Used equipment prices</h3><p>What used frames, targets and tablets sell for, so you don't overpay.</p></a>
</div></section>
<section><h2>Get work</h2><div class="grid">
<a class="card" href="/partners/"><h3>Get calibration requests</h3><p>We pass driver and shop requests to technicians in each area. The first few are free.</p></a>
<a class="card" href="/technicians/get-shop-accounts/"><h3>Win body and glass shop accounts</h3><p>Who to call, what shops care about and how to turn one job into a regular account.</p></a>
<a class="card" href="/technicians/pricing/"><h3>How to price calibration work</h3><p>Typical rates by system, scans, trip charges and billing through the shop.</p></a>
</div></section>
<section><h2>Grow</h2><div class="grid">
<a class="card" href="/technicians/marketing/"><h3>Marketing a calibration business</h3><p>Google Business Profile, a simple website, reviews and local ads. Ask us for help.</p></a>
<a class="card" href="/technicians/second-van/"><h3>When to add a second van</h3><p>The signs you're ready, what a second kit costs and how to hire.</p></a>
<a class="card" href="/used-adas-equipment/"><h3>Buy or upgrade equipment</h3><p>Find used calibration equipment or list what you've outgrown.</p></a>
</div></section>
<section><h2>Sell</h2><div class="grid">
<a class="card" href="/technicians/sell-your-business/"><h3>How to sell your calibration business</h3><p>Who buys, what they pay for and how to get ready.</p></a>
<a class="card" href="/technicians/valuation-calculator/"><h3>Business valuation calculator</h3><p>A rough value range from your earnings, accounts and how much depends on you.</p></a>
<a class="card" href="/sell-adas-equipment/"><h3>Sell your equipment</h3><p>Closing or downsizing? List your frames, targets and tools.</p></a>
</div></section>
""" + TECH_CTA

# ---------------------------------------------------------------- startup costs
STARTUP = """<div class="content"><h1>How much does it cost to start an ADAS calibration business?</h1>
<p class="lead">A lean mobile start with used equipment can come in around $10,000 to $25,000. A typical new mobile setup runs about $35,000 to $75,000 all in, and a fixed calibration bay costs more.</p>
STAGENAV
<h2>Three ways to start</h2>
<table class="shops"><thead><tr><th>Setup</th><th>Rough startup cost</th><th>What you get</th></tr></thead><tbody>
<tr><td data-label="Setup">Lean mobile, used kit</td><td data-label="Rough startup cost">$10,000 to $25,000</td><td data-label="What you get">A used frame and targets, a used tablet with software, a vehicle you already own. Camera and radar jobs first.</td></tr>
<tr><td data-label="Setup">Typical mobile, new equipment</td><td data-label="Rough startup cost">$35,000 to $75,000</td><td data-label="What you get">A new mobile calibration package, scan tool, van, insurance and training.</td></tr>
<tr><td data-label="Setup">Fixed bay or hybrid</td><td data-label="Rough startup cost">$75,000 and up, plus rent</td><td data-label="What you get">A level, well-lit bay for full static setups, plus a mobile kit for shop visits.</td></tr>
</tbody></table>
<p class="note">ADAS Echo estimates from published 2026 figures and recent used-equipment sales. Your cost depends on the brands you buy, the systems you cover and your market.</p>
<h2>What goes into the budget</h2>
<table class="shops"><thead><tr><th>Item</th><th>What to expect</th></tr></thead><tbody>
<tr><td data-label="Item">Calibration frame, targets and radar tools</td><td data-label="What to expect">A 2026 buying guide puts calibration equipment at about $3,000 to $33,000 depending on coverage. Used Autel MA600 frames recently sold on eBay for a median of about $2,199.</td></tr>
<tr><td data-label="Item">Scan tool or tablet with software</td><td data-label="What to expect">Used Autel Ultra-class tablets sold for a median of about $3,800 in recent eBay sales. Budget for annual software updates, and check that a used tablet's registration can transfer.</td></tr>
<tr><td data-label="Item">OEM service information</td><td data-label="What to expect">The automaker's procedure decides what a calibration requires. Many makes sell short-term or annual access. One seat of GM's factory software and service information was reported at about $4,328 a year.</td></tr>
<tr><td data-label="Item">Training</td><td data-label="What to expect">I-CAR and equipment makers offer ADAS courses. Shops and insurers increasingly ask who trained you, so keep the certificates.</td></tr>
<tr><td data-label="Item">Insurance</td><td data-label="What to expect">Garage liability, garagekeepers and commercial auto. Get quotes before you buy equipment, since body shops will ask for a certificate.</td></tr>
<tr><td data-label="Item">Vehicle</td><td data-label="What to expect">A cargo van or truck that fits your frame and targets. The IRS 2026 business mileage rate of 72.5 cents per mile is a fair way to budget running costs.</td></tr>
<tr><td data-label="Item">Working capital</td><td data-label="What to expect">Body shops often pay on net terms, so keep a few months of costs in the bank while accounts ramp up.</td></tr>
</tbody></table>
<h2>Ongoing costs</h2>
<p>A 2026 MOTOR analysis of shops running calibration in-house found an average initial equipment investment of $55,494, ongoing equipment and tooling costs of $18,775 a year, and software subscriptions of $2,375 a month. A lean mobile operator usually spends less than a full in-house program, but software and updates are a real monthly cost, not a one-time purchase.</p>
<h2>Renting or subscribing instead of buying</h2>
<p>Some equipment makers now offer calibration equipment by monthly subscription instead of a large upfront purchase. Burke Porter's program, for example, says it fits operators doing at least one calibration a day. It can lower your startup cost while you build volume.</p>
<h2 id="breakeven">Break-even calculator</h2>
TOOLNOTE
<form class="book" id="be" onsubmit="return false">
<div class="row"><div><label for="be1">Startup cost ($)</label><input id="be1" type="number" min="0" value="40000"></div><div><label for="be2">Monthly fixed costs ($)</label><input id="be2" type="number" min="0" value="3500"><p class="note">Software, insurance, van payment, phone, marketing</p></div></div>
<div class="row"><div><label for="be3">Average price per job ($)</label><input id="be3" type="number" min="0" value="325"></div><div><label for="be4">Direct cost per job ($)</label><input id="be4" type="number" min="0" value="40"><p class="note">Fuel, mileage, consumables</p></div></div>
<div class="row"><div><label for="be5">Jobs per month you expect</label><input id="be5" type="number" min="0" value="40"></div><div></div></div>
<div class="callout" id="beout" aria-live="polite"></div>
</form>
<script>
(function(){function n(i){var v=parseFloat(document.getElementById(i).value);return isNaN(v)||v<0?0:v}
function f(x){return '$'+Math.round(x).toLocaleString('en-US')}
function run(){var s=n('be1'),fx=n('be2'),p=n('be3'),c=n('be4'),j=n('be5'),m=p-c,o=document.getElementById('beout');
if(m<=0){o.innerHTML='Your price per job needs to be higher than your direct cost per job.';return}
var cover=Math.ceil(fx/m),profit=j*m-fx,pay=profit>0?Math.ceil(s/profit):0;
o.innerHTML='<strong>'+cover+' jobs a month</strong> cover your fixed costs.<br>At '+j+' jobs a month you would keep about <strong>'+f(profit)+'</strong> a month before taxes and your own pay'+(profit>0?', which pays back the startup cost in about <strong>'+pay+' months</strong>.':', so you would not pay back the startup cost at that volume.')}
['be1','be2','be3','be4','be5'].forEach(function(i){document.getElementById(i).addEventListener('input',run)});run()})();
</script>
SOURCES
</div>"""
STARTUP_SOURCES = [("ADAS calibration equipment buying guide 2026, Best Buy Auto Equipment", "https://bestbuyautoequipment.com/adas-calibration-equipment-buying-guide-2026/"),
                   ("Sublet, invest or both? MOTOR, March 2026", "https://www.motor.com/2026/03/adas-calibration-sublet-vs-in-house/"),
                   ("Subscription-based ADAS calibration model, BodyShop Business", "https://www.bodyshopbusiness.com/?p=227034"),
                   ("Factory software and service information costs, iFixit", "https://www.ifixit.com/News/120368/its-time-we-demand-the-right-to-repair-our-cars"),
                   ("Used ADAS equipment prices, ADAS Echo", "https://adasecho.com/used-adas-equipment/prices/")]

# ---------------------------------------------------------------- pricing
PRICING = """<div class="content"><h1>How to price ADAS calibration work</h1>
<p class="lead">Most single calibrations sell for about $250 to $500. Price by system, charge for scans, and make sure the price covers your travel and setup time.</p>
STAGENAV
<h2>Typical rates by system</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical price</th></tr></thead><tbody>
<tr><td data-label="Job">Windshield camera calibration</td><td data-label="Typical price">$250 to $450</td></tr>
<tr><td data-label="Job">Front radar calibration</td><td data-label="Typical price">$250 to $500</td></tr>
<tr><td data-label="Job">Blind spot radar (per side)</td><td data-label="Typical price">$200 to $400</td></tr>
<tr><td data-label="Job">360 / surround cameras</td><td data-label="Typical price">$300 to $600</td></tr>
<tr><td data-label="Job">Pre and post repair scans</td><td data-label="Typical price">$100 to $150 combined</td></tr>
</tbody></table>
<p class="note">ADAS Echo's 2026 to 2027 estimates. See the full <a href="/guides/adas-calibration-cost/">calibration cost guide</a> for what drivers and shops see.</p>
<h2>How to set your prices</h2>
<ol class="steps"><li><strong>Start from your costs.</strong> Use the <a href="/technicians/startup-costs/#breakeven">break-even calculator</a> to see how many jobs a month cover your fixed costs.</li>
<li><strong>Price each system separately.</strong> A front-end hit can need the camera, the radar and a steering angle reset. List each one so the shop can bill the insurer line by line.</li>
<li><strong>Charge for scans.</strong> Pre and post scans take time and software, and they're part of the documentation the insurer expects.</li>
<li><strong>Cover travel.</strong> Set a service radius and add a trip charge outside it, or build travel into a minimum ticket.</li>
<li><strong>Price the setup, not just the minutes.</strong> Static calibrations need a level floor, measured target placement and sometimes a second visit. That time is part of the job.</li>
<li><strong>Offer shop pricing.</strong> Regular body and glass shop accounts are worth a modest discount in exchange for steady volume.</li></ol>
<h2>Billing through the shop</h2>
<p>Most calibration work is sublet. The shop adds your calibration as a line on its estimate, attaches the OEM procedure and your reports, and bills the insurer. Make your invoice easy to attach: VIN, systems calibrated, procedure used, pre and post scan results and the calibration report.</p>
<h2>Common pricing mistakes</h2>
<ul class="checks"><li>One flat price for every car, which loses money on complex jobs</li><li>No charge for a return visit when the shop's floor or lighting wasn't ready</li><li>Forgetting software and update costs when setting rates</li><li>Waiting on payment with no terms in writing</li></ul>
</div>"""

# ---------------------------------------------------------------- shop accounts
ACCOUNTS = """<div class="content"><h1>How to win body shop and glass shop accounts</h1>
<p class="lead">Most calibration work comes from shops that sublet it. A handful of steady accounts is worth more than any amount of one-off driver work.</p>
STAGENAV
<h2>Who to call</h2>
<ul><li><strong>Independent body shops</strong> without their own calibration equipment</li>
<li><strong>Auto glass shops</strong> that calibrate cameras but not radar or multi-system jobs</li>
<li><strong>Alignment and tire shops</strong>, since many automakers call for a calibration or reset after an alignment</li>
<li><strong>Used car dealers and smaller franchise dealers</strong> that send calibrations out</li>
<li><strong>Fleet managers</strong> with windshield and front-end repairs across many vehicles</li></ul>
<h2>What shops care about</h2>
<ol class="steps"><li><strong>Documentation the insurer accepts.</strong> OEM procedure, pre and post scans, calibration report and setup photos.</li>
<li><strong>Speed.</strong> A car waiting on calibration is a car taking up a bay. Fast replies and same-day or next-day visits win accounts.</li>
<li><strong>Getting it right.</strong> A comeback costs the shop time and reputation. Show your training and your process.</li>
<li><strong>Insurance.</strong> Have your certificate ready before the first visit.</li>
<li><strong>Easy billing.</strong> Clear invoices they can attach to the estimate.</li></ol>
<h2>A simple plan for your first five accounts</h2>
<ol class="steps"><li>List 30 shops within your service radius, starting with the ones without calibration equipment.</li>
<li>Visit in person with a one-page sheet: systems you cover, your rates, your response time and a sample report.</li>
<li>Offer to take the next job they're stuck on, at your normal rate, so they can see your work.</li>
<li>Follow up within a week. Most accounts come from the second or third contact.</li>
<li>After each job, ask who else they know who sublets calibration.</li></ol>
<h2>Let us introduce you</h2>
<p>ADAS Echo talks with drivers and shops looking for calibration across the country. Where we can, we introduce technicians to body and glass shops in their area. <a href="/partners/">Join the network</a> and tell us where you work.</p>
</div>"""

# ---------------------------------------------------------------- marketing
MARKETING = """<div class="content"><h1>Marketing an ADAS calibration business</h1>
<p class="lead">Most calibration businesses grow from a few shop accounts, a Google Business Profile people can find, and a simple website that shows what you do and where.</p>
STAGENAV
<h2>1. Google Business Profile</h2>
<p>This is where shops and drivers find you when they search for calibration near them. Pick the closest primary category, set your service area, list each system you calibrate as a service, and add real photos of your setups. Ask every happy shop and driver for a review.</p>
<h2>2. A simple website</h2>
<p>One page per service (windshield camera, front radar, blind spot, 360 cameras) and one page per city or county you cover. Show your response time, the documentation you provide and how to book. A request form that collects the VIN and what was repaired saves a phone call.</p>
<h2>3. Reviews and proof</h2>
<p>Shops pick calibrators they trust. Keep a sample calibration report, your training certificates and your certificate of insurance ready to send. Reviews from body shop owners count for a lot.</p>
<h2>4. Local search ads</h2>
<p>Searches like "ADAS calibration near me" and "windshield calibration" come from people who need the work now. A small, tightly targeted search budget in your service area can bring in driver and shop work while you build accounts.</p>
<h2>5. Directories and referrals</h2>
<p>List your business with ADAS Echo and other directories your customers use, and keep in touch with glass and body shops that send you work.</p>
<h2 id="help">Want help growing?</h2>
<p>Tell us what you need, whether that's more shop accounts, more driver requests, help with your Google profile, a website or ads. We'll get back to you if we can help.</p>
<form class="book" id="tgf" onsubmit="return sendTech(event)" novalidate>
<p class="note"><span class="req">*</span> Required</p>
<div class="row"><div><label for="tn">Your name <span class="req">*</span></label><input id="tn" autocomplete="name" required></div><div><label for="tc">Business name</label><input id="tc" autocomplete="organization"></div></div>
<div class="row"><div><label for="tp">Phone</label><input id="tp" type="tel" autocomplete="tel"></div><div><label for="te">Email <span class="req">*</span></label><input id="te" type="email" autocomplete="email" required></div></div>
<div class="row"><div><label for="ta">City and state <span class="req">*</span></label><input id="ta" required placeholder="e.g. Tempe, AZ"></div><div><label for="tw">Website, if you have one</label><input id="tw" placeholder="e.g. yourbusiness.com"></div></div>
<fieldset style="border:0;padding:0;margin:0"><legend style="font-weight:600;margin-bottom:6px">What do you want help with?</legend>
<label class="chk"><input type="checkbox" name="need" value="More body and glass shop accounts" style="width:auto"> More body and glass shop accounts</label>
<label class="chk"><input type="checkbox" name="need" value="More driver requests" style="width:auto"> More driver requests</label>
<label class="chk"><input type="checkbox" name="need" value="Google Business Profile and reviews" style="width:auto"> Google Business Profile and reviews</label>
<label class="chk"><input type="checkbox" name="need" value="A website" style="width:auto"> A website</label>
<label class="chk"><input type="checkbox" name="need" value="Search ads" style="width:auto"> Search ads</label>
<label class="chk"><input type="checkbox" name="need" value="Buying or selling equipment" style="width:auto"> Buying or selling equipment</label>
<label class="chk"><input type="checkbox" name="need" value="Selling my business" style="width:auto"> Selling my business</label></fieldset>
<div><label for="tm">Anything else?</label><textarea id="tm" rows="3"></textarea></div>
<div><label class="chk" for="tcons" style="display:flex;gap:8px;align-items:flex-start;font-weight:normal"><input type="checkbox" id="tcons" required style="width:auto;margin-top:4px"> <span id="tctext">I agree that ADAS Echo can contact me about this request. I understand that ADAS Echo may decline any request, as described in the <a href="/privacy/">Privacy Policy</a> and <a href="/terms/">Terms</a>. <span class="req">*</span></span></label></div>
<input type="text" id="thp" style="display:none" tabindex="-1" autocomplete="off" aria-hidden="true">
<div><button class="btn" id="tsb" type="submit">Send</button></div>
<p class="formmsg" id="tfm" role="status" aria-live="polite"></p>
</form>
<script>
function sendTech(e){e.preventDefault();var f=document.getElementById('tgf'),m=document.getElementById('tfm'),b=document.getElementById('tsb');
f.querySelectorAll('.invalid').forEach(function(x){x.classList.remove('invalid')});
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){return !x.checkValidity()});
if(bad.length){bad.forEach(function(x){x.classList.add('invalid')});bad[0].focus();m.className='formmsg err';m.textContent='Please add your name, a valid email and your city, and tick the consent box.';return false}
var g=function(i){return document.getElementById(i).value},needs=[].slice.call(f.querySelectorAll('input[name=need]:checked')).map(function(x){return x.value}).join(', ');
var d={request_type:'Technician growth',name:g('tn'),business:g('tc'),phone:g('tp'),email:g('te'),area:g('ta'),website:g('tw'),wants_help_with:needs,message:g('tm'),consent:'yes',consent_text:document.getElementById('tctext').textContent.replace('*','').trim(),consent_version:'tech v1 (2026-12-23)',consent_page:location.href,consent_time:new Date().toISOString(),_honey:g('thp'),_subject:'Technician growth request - '+(g('tc')||g('tn')),_replyto:g('te'),_template:'table',_captcha:'false'};
d._autoresponse='Thanks for telling us what you need. We got it, and if we can help, we usually reply within a few business days. Questions? Email requests@adasecho.com. ADAS Echo';b.disabled=true;b.textContent='Sending...';m.className='formmsg';m.textContent='';
fetch('FSURL',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;
if(window.gtag)gtag('event','generate_lead',{method:'tech_growth_form'});f.reset();b.textContent='Sent';m.className='formmsg ok';m.textContent='Thanks, we got it. We usually reply within a few business days.'})
.catch(function(){b.disabled=false;b.textContent='Send';m.className='formmsg err';m.innerHTML='Something went wrong. Please email <a href="mailto:EMAIL">EMAIL</a> or try again.'});return false}
</script>
</div>""".replace("FSURL", FS).replace("EMAIL", EMAIL)

# ---------------------------------------------------------------- second van
SECOND_VAN = """<div class="content"><h1>When to add a second calibration van</h1>
<p class="lead">Add capacity when you're regularly turning work away or making shops wait, not just when you have a good month.</p>
STAGENAV
<h2>Signs you're ready</h2>
<ul class="checks"><li>You're booked out more than a day or two most weeks</li><li>Shops have started sending jobs to someone else because you couldn't get there</li><li>You have enough steady accounts to keep a second technician busy part of the week</li><li>Your books show a steady profit after paying yourself</li></ul>
<h2>What a second setup costs</h2>
<p>A second kit doesn't have to be new. Used frames and targets can cut the cost a lot. See <a href="/used-adas-equipment/prices/">used equipment prices</a> and the <a href="/technicians/startup-costs/">startup cost guide</a>. Remember the ongoing costs too: another software license, insurance on another vehicle and another driver.</p>
<h2>Hiring a technician</h2>
<ol class="steps"><li><strong>Hire for care, train for calibration.</strong> A careful glass or alignment tech can learn calibration faster than a fast tech can learn to be careful.</li>
<li><strong>Budget for training time.</strong> Plan for courses and several weeks riding along before they work alone.</li>
<li><strong>Write your process down.</strong> Setup checklists and documentation standards keep quality the same on both vans.</li>
<li><strong>Split by area or by system.</strong> Give each van a territory, or keep the complex jobs on the senior van.</li></ol>
<h2>Why it matters later</h2>
<p>A business that runs without the owner on every job is worth more when you sell. See <a href="/technicians/sell-your-business/">how to sell a calibration business</a>.</p>
</div>"""

# ---------------------------------------------------------------- sell
SELL = """<div class="content"><h1>How to sell an ADAS calibration business</h1>
<p class="lead">Small service businesses usually sell for a multiple of the owner's earnings. Steady shop accounts, trained technicians and clean records are what push the price up.</p>
STAGENAV
<h2>How buyers value it</h2>
<p>Small owner-run businesses are usually valued on seller's discretionary earnings (SDE): profit plus what the owner pays themselves, plus one-time and personal costs run through the business. Buyers multiply SDE by a number that reflects how risky and transferable the business is.</p>
<p>For comparison, single-location independent auto repair shops with less than $250,000 in SDE changed hands at about 2.0 to 3.0 times SDE from 2024 through mid-2026. BizBuySell's auto repair and service sales show an average earnings multiple of 2.82. A mobile calibration business that depends heavily on its owner often lands at the lower end, or below.</p>
<p>Try the <a href="/technicians/valuation-calculator/">valuation calculator</a> for a rough range.</p>
<h2>Who buys calibration businesses</h2>
<ul><li><strong>Auto glass companies</strong> that want calibration in-house</li><li><strong>Collision repair groups</strong> that sublet a lot of calibration work</li><li><strong>Other calibration businesses</strong> expanding into your area</li><li><strong>Technicians</strong> who want to start with accounts already in place</li></ul>
<h2>What raises the price</h2>
<ul class="checks"><li>Many active shop accounts, with no single customer making up most of revenue</li><li>Trained technicians who can run jobs without you</li><li>Written procedures and complete job records</li><li>Equipment that's current, with software and registrations that can transfer</li><li>Clean books for at least two to three years</li></ul>
<h2>Getting ready to sell</h2>
<ol class="steps"><li>Get your books in order with an accountant and calculate your SDE.</li><li>List your shop accounts and how much each one sends you.</li><li>Make an equipment list with ages, software status and whether registrations transfer.</li><li>Reduce how much depends on you: train someone, write things down, introduce them to your accounts.</li><li>Talk to a business broker and an attorney before you sign anything with a buyer.</li></ol>
<h2>Selling the equipment instead</h2>
<p>If the business mostly depends on you, the equipment may be worth more on its own. See <a href="/sell-adas-equipment/">sell your ADAS equipment</a>.</p>
SOURCES
</div>"""
SELL_SOURCES = [("Auto repair and mechanic shop M&A multiples report 2026, CT Acquisitions", "https://www.ctacquisitions.com/guides/auto-repair-mechanic-shop-ma-multiples-2026/"),
                ("Auto repair and service valuation benchmarks, BizBuySell", "https://www.bizbuysell.com/learning-center/valuation-benchmarks/auto-repair-and-service/")]

# ---------------------------------------------------------------- calculator
CALC = """<div class="content"><h1>ADAS calibration business valuation calculator</h1>
<p class="lead">A rough value range for a small calibration business, based on your earnings and a few things buyers look at.</p>
STAGENAV
TOOLNOTE
<form class="book" id="vc" onsubmit="return false">
<h2>Your numbers (last 12 months)</h2>
<div class="row"><div><label for="v1">Revenue ($)</label><input id="v1" type="number" min="0" value="250000"></div><div><label for="v2">Net profit on your books ($)</label><input id="v2" type="number" value="60000"></div></div>
<div class="row"><div><label for="v3">What you paid yourself ($)</label><input id="v3" type="number" min="0" value="60000"><p class="note">Salary or draws, if not already in net profit</p></div><div><label for="v4">Add-backs ($)</label><input id="v4" type="number" min="0" value="10000"><p class="note">Depreciation, interest, one-time and personal costs run through the business</p></div></div>
<div class="row"><div><label for="v5">Resale value of your equipment ($)</label><input id="v5" type="number" min="0" value="20000"></div><div><label for="v6">Active body and glass shop accounts</label><input id="v6" type="number" min="0" value="8"></div></div>
<h2>How the business runs</h2>
<div class="row"><div><label for="v7">Who does the calibrations?</label><select id="v7"><option value="owner">Mostly me</option><option value="mixed">Me and at least one trained tech</option><option value="team">My techs, without me on most jobs</option></select></div>
<div><label for="v8">Share of revenue from your biggest customer</label><select id="v8"><option value="low">Under 20%</option><option value="mid">20% to 40%</option><option value="high">Over 40%</option></select></div></div>
<div class="row"><div><label for="v9">Years in business</label><select id="v9"><option value="new">Under 2</option><option value="mid" selected>2 to 4</option><option value="old">5 or more</option></select></div>
<div><label for="v10">Revenue trend</label><select id="v10"><option value="up">Growing</option><option value="flat" selected>About flat</option><option value="down">Shrinking</option></select></div></div>
<div class="callout" id="vout" aria-live="polite"></div>
</form>
<script>
(function(){function n(i){var v=parseFloat(document.getElementById(i).value);return isNaN(v)?0:v}function s(i){return document.getElementById(i).value}
function f(x){return '$'+(Math.round(x/1000)*1000).toLocaleString('en-US')}
function run(){var sde=n('v2')+Math.max(0,n('v3'))+Math.max(0,n('v4')),eq=Math.max(0,n('v5')),acc=n('v6'),adj=0,notes=[];
var w={owner:-0.4,mixed:0,team:0.3}[s('v7')];adj+=w;if(w<0)notes.push('depends mostly on you (-0.4)');if(w>0)notes.push('runs without you on most jobs (+0.3)');
var c={low:0,mid:-0.2,high:-0.4}[s('v8')];adj+=c;if(c<0)notes.push('customer concentration ('+c+')');
if(acc>=10){adj+=0.3;notes.push('10 or more shop accounts (+0.3)')}else if(acc<3){adj-=0.3;notes.push('fewer than 3 shop accounts (-0.3)')}
var y={new:-0.3,mid:0,old:0.2}[s('v9')];adj+=y;if(y)notes.push((y>0?'5+ years':'under 2 years')+' ('+(y>0?'+':'')+y+')');
var t={up:0.2,flat:0,down:-0.4}[s('v10')];adj+=t;if(t)notes.push((t>0?'growing':'shrinking')+' revenue ('+(t>0?'+':'')+t+')');
var cap=function(x){return Math.min(3.5,x)},lo=cap(Math.max(0.5,1.5+adj)),mid=cap(Math.max(0.75,2.25+adj)),hi=cap(Math.max(1,3.0+adj)),o=document.getElementById('vout');
if(sde<=0){o.innerHTML='Your earnings come out at zero or below. A buyer would likely pay for the equipment only, around <strong>'+f(eq)+'</strong> if that resale value holds.';return}
var L=Math.max(sde*lo,eq),M=Math.max(sde*mid,eq),H=Math.max(sde*hi,eq);
o.innerHTML='Seller\\'s discretionary earnings (SDE): <strong>'+f(sde)+'</strong><br>Rough value range: <strong>'+f(L)+' to '+f(H)+'</strong>, middle estimate about <strong>'+f(M)+'</strong>.<br><span class="note">Multiples used: '+lo.toFixed(2)+'x, '+mid.toFixed(2)+'x and '+hi.toFixed(2)+'x SDE'+(notes.length?', adjusted for: '+notes.join('; '):'')+'. The range never drops below your equipment resale value.</span>'+(n('v1')>0?'<br><span class="note">Cross-check: at 0.64x revenue, the average for auto repair and service businesses sold on BizBuySell, your revenue points to about '+f(n('v1')*0.64)+'.</span>':'')}
['v1','v2','v3','v4','v5','v6','v7','v8','v9','v10'].forEach(function(i){var e=document.getElementById(i);e.addEventListener('input',run);e.addEventListener('change',run)});run()})();
</script>
<h2>How this calculator works</h2>
<ol class="steps"><li>It adds your net profit, what you paid yourself and your add-backs to get seller's discretionary earnings (SDE).</li>
<li>It starts from a range of 1.5x to 3.0x SDE. That's a little below what small independent auto repair shops have sold for, because mobile calibration businesses often depend more on the owner.</li>
<li>It moves the multiples up or down for owner dependence, customer concentration, number of shop accounts, years in business and revenue trend, and caps them at 3.5x.</li>
<li>It never shows a value below the resale value of your equipment, since you could sell that on its own.</li>
<li>It shows a revenue cross-check at 0.64x revenue, the average revenue multiple for auto repair and service businesses sold on BizBuySell.</li></ol>
<p>Real offers depend on your books, your market, the buyer, how the deal is paid and much more. Use this as a starting point for a conversation with an accountant or business broker, not as a price.</p>
<p>See <a href="/technicians/sell-your-business/">how to sell a calibration business</a>.</p>
SOURCES
</div>"""

TECH_PAGES = [
    ("/technicians/", "For ADAS Calibration Technicians: Start, Grow and Sell", "Guides, tools and calibration requests for ADAS calibration technicians and business owners, from startup costs to selling the business.", HUB, None, "0.8", "For technicians"),
    ("/technicians/startup-costs/", "How Much Does It Cost to Start an ADAS Calibration Business?", "ADAS calibration business startup costs: equipment, software, training, insurance and a van, with a break-even calculator.", STARTUP, STARTUP_SOURCES, "0.8", "Startup costs"),
    ("/technicians/pricing/", "How to Price ADAS Calibration Work", "Typical ADAS calibration rates by system, how to set your prices, trip charges and billing through the shop.", PRICING, None, "0.7", "Pricing your work"),
    ("/technicians/get-shop-accounts/", "How to Win Body Shop and Glass Shop Calibration Accounts", "Who to call, what body and glass shops care about and a simple plan to win your first calibration accounts.", ACCOUNTS, None, "0.7", "Shop accounts"),
    ("/technicians/marketing/", "Marketing an ADAS Calibration Business", "How calibration businesses grow: Google Business Profile, a simple website, reviews and local search ads. Ask ADAS Echo for help.", MARKETING, None, "0.7", "Marketing"),
    ("/technicians/second-van/", "When to Add a Second ADAS Calibration Van", "Signs you're ready to add a second calibration van or technician, what it costs and how to hire.", SECOND_VAN, None, "0.6", "Second van"),
    ("/technicians/sell-your-business/", "How to Sell an ADAS Calibration Business", "How calibration businesses are valued, who buys them, what raises the price and how to get ready to sell.", SELL, SELL_SOURCES, "0.7", "Sell your business"),
    ("/technicians/valuation-calculator/", "ADAS Calibration Business Valuation Calculator", "Estimate a rough value range for your ADAS calibration business from your earnings, shop accounts and owner dependence.", CALC, SELL_SOURCES, "0.7", "Valuation calculator"),
]


def render(path, body, srcs):
    return body.replace("STAGENAV", stage_nav(path)).replace("TOOLNOTE", TOOL_NOTE).replace("SOURCES", sources(srcs) if srcs else "")

# ---- Dec 24: grow hub, deeper marketing guide, new pages, growth form at the top of every business page
import re as _re
import content_grow as _cg
_over = {"/technicians/": _cg.HUB, "/technicians/marketing/": _cg.MARKETING}
TECH_PAGES = [(p, ("Grow Your ADAS Calibration Business: Marketing, Shop Accounts and Tools" if p == "/technicians/" else
                   "ADAS Calibration Marketing: How to Get More Shop Accounts and Calls" if p == "/technicians/marketing/" else t),
               ("Marketing help, guides and tools for ADAS calibration businesses: shop and MSO accounts, Google Business Profile, websites, SEO, AI search, ads, pricing and selling the business." if p == "/technicians/" else
                "A practical marketing plan for ADAS calibration businesses: who buys calibration, Google Business Profile rules, websites, SEO, AI search, Google Ads and shop outreach." if p == "/technicians/marketing/" else d),
               _over.get(p, b), s, pr, (("Grow your business") if p == "/technicians/" else c)) for p, t, d, b, s, pr, c in TECH_PAGES]
TECH_PAGES[5:5] = _cg.GROW_PAGES
_render_old = render


def render(path, body, srcs):
    body = _render_old(path, body.replace(TECH_CTA, _cg.TECH_CTA), srcs)
    m = _re.search(r'<p class="lead">.*?</p>', body, _re.S)
    form = _cg.grow_form("g")
    body = body[:m.end()] + form + body[m.end():] if m else form + body
    return body + _cg.GROW_JS

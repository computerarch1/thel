"""Heritage brand case study roundup + old-world marketing service page (Dec 26, 2026).

Writes:
  /case-studies/heritage-brand-marketing/index.html  (via gen.build_page)
  /services/old-world-marketing/index.html           (built from the growth-strategy page shell)
Does NOT touch the case study hub or sitemap; those are edited by hand.
"""
import os, re, sys, json, html
sys.path.insert(0, os.path.dirname(__file__))
import gen

SITE = os.environ.get("THEL_SITE", "/home/claude/thel")
gen.SITE = SITE
U = "https://www.thelgrowth.com"
DATE, NICE = "2026-12-26", "December 26, 2026"
gen.DATE, gen.NICE = DATE, NICE

ROUNDUP = dict(
slug="heritage-brand-marketing",
industry="Heritage and heirloom brands",
title="Heritage Brand Marketing Case Studies: 7 Real Results for Products Built to Last",
h1="Heritage Brand Marketing Case Studies: 7 Real Results for Products Built to Last",
desc="Seven published case studies from heritage and heirloom brands, including outfitters, watchmakers, leather goods, knives, custom furniture and timber frames, covering email, SMS, SEO and websites.",
lede="Brands that sell things built to last don't win on price. They win on value, lifetime use and a story worth passing down. These seven published case studies show heritage and heirloom brands, from a 1897 outfitter to a timber frame builder, growing revenue with email, SMS, SEO and better websites.",
cases=[
dict(name="Filson", channel="Email and SMS", headline="29% of ecommerce revenue from email and SMS",
 source="Klaviyo", url="https://klaviyo.com/customers/case-studies/filson",
 what="Filson has made outdoor apparel, bags and accessories since 1897, first for pioneers, hunters and explorers of the Pacific Northwest. The brand moved its text messaging onto the same platform as email to build a more personal experience at scale.",
 result="In 2024, 29% of ecommerce revenue came from email and SMS through Klaviyo. SMS revenue grew 3.5x year over year from its first month, and the brand added more than 65,000 new SMS subscribers.",
 take="A century of heritage still needs a direct line to the customer. Owned channels turn a famous name into repeat sales."),
dict(name="Shinola", channel="Email and SMS", headline="48% more revenue per email recipient during the holidays",
 source="Klaviyo", url="https://www.klaviyo.com/customers/case-studies/shinola-bfcm",
 what="Shinola makes handcrafted watches in America, built to last generations, and has grown into leather goods, jewelry and home goods. Working with Zettler Digital, it focused promotional and brand emails on its most engaged customers.",
 result="During Black Friday and Cyber Monday, email and SMS revenue rose 27% year over year, revenue per email recipient rose 48% and revenue from automated flows rose 40%.",
 take="Luxury buyers don't need more email. They need email sent to the right people, which earns better inbox placement and more revenue per send."),
dict(name="Braun B\u00fcffel", channel="Email automation", headline="18% higher average order value",
 source="Klaviyo", url="https://www.klaviyo.com/sg/customers/case-studies/braun-buffel-bonia-group",
 what="Braun B\u00fcffel is a premium leather goods brand with close to 140 years of history, and digital commerce has become its main growth engine. Automated welcome, win-back and post-purchase upsell flows took over the routine work so the team could focus on strategy.",
 result="In the first quarter of 2026, email-attributed revenue grew 29% year over year and average order value grew 18%.",
 take="Post-purchase flows fit heritage goods well. The customer who bought the bag is the best prospect for the belt."),
dict(name="New West KnifeWorks", channel="Email segmentation", headline="49% of email revenue from repeat buyers",
 source="Klaviyo", url="https://www.klaviyo.com/au/customers/case-studies/new-west-knifeworks",
 what="The luxury knife brand used purchase-history segments to treat its best customers more like clients of a fine shop, while still selling a single paring knife to a first-time buyer.",
 result="In the first six months, email revenue grew 21% year over year, and 49% of it came from repeat buyers.",
 take="Clienteling isn't only for boutiques. Knowing who your best collectors are, and writing to them differently, pays."),
dict(name="Chervin Furniture & Design", channel="SEO and paid search", headline="54% average yearly traffic growth",
 source="Redefine Web", url="https://redefineweb.com/case-studies/details/chervin-furniture/",
 what="Chervin has designed, built and installed custom cabinetry and furniture to order for more than 30 years, from three showrooms in Ontario. It had relied on social media alone, and its online results didn't match its reputation. The agency replaced that with an SEO and paid search plan and a 12-month content calendar.",
 result="Across 2023 and 2024, keyword rankings grew 2.3x and website traffic grew an average of 54% a year.",
 take="A strong local name doesn't show up in search on its own. Made-to-order makers need pages for the things buyers search for."),
dict(name="Legacy Timber Frames", channel="Website and SEO", headline="6x more organic search traffic",
 source="Mannix Marketing", url="https://mannixmarketing.com/case-studies/legacy-timber-frames",
 what="The timber frame building company replaced its website with a custom, mobile-friendly site built to show its work.",
 result="Organic search traffic rose six-fold, page views rose 45% and bounce rate fell 20%.",
 take="For a timber framer, the website is the showroom. Buyers spend months researching before they ever call."),
dict(name="Child Craft", channel="SEO", headline="Monthly visits from 12.8K to 46.3K",
 source="AIOSEO", url="https://aioseo.com/trends/child-craft-seo-case-study/",
 what="Child Craft has made children's furniture since 1954. It reorganized its site around the categories shoppers use, cleaned up its URLs, targeted non-branded searches and earned more links.",
 result="Monthly organic visits grew from about 12,800 to about 46,300, up 261% year over year.",
 take="Heritage ranks for your own name. Non-branded searches like 'solid wood crib' are where new families find you."),
],
patterns="""<ul class="steps">
<li><b>Heritage sells, but only to people who find you.</b> The furniture and timber frame cases grew by showing up for searches that don't include the brand name.</li>
<li><b>Past buyers are the best customers.</b> Repeat buyers, VIP segments and post-purchase flows drove much of the email revenue.</li>
<li><b>Grow the order, not the discount.</b> Better targeting and upsells raised revenue per send and average order value.</li>
<li><b>The website is the showroom.</b> High-ticket, long-consideration buyers judge the craft by the site before they call.</li>
</ul>""",
start="""<p>For a maker of things built to last, a sensible order is: build pages around the materials and methods buyers search for, set up email to past buyers (care, anniversaries, referrals, new pieces), track quotes and showroom visits, then add search ads for your highest-ticket pieces. More buyers also ask ChatGPT or Google's AI who makes the best solid wood table or timber frame home, so check whether those answers name you. See our <a href="/services/old-world-marketing/">old-world marketing</a> (with a short contact form) and <a href="/services/ai-search-visibility/">AI search visibility</a> work.</p>""",
faq=[
("Does email work for products people only buy once?", "Yes. Braun B\u00fcffel grew average order value 18% with post-purchase flows, and New West KnifeWorks got 49% of its email revenue from repeat buyers. Care tips, add-ons and referrals keep a once-in-a-lifetime purchase earning."),
("Should heritage brands discount to grow?", "Most of the gains in these cases came from better targeting, automated flows and search visibility rather than deeper discounts."),
("How can a small custom maker compete in search?", "Chervin grew traffic an average of 54% a year with an SEO and paid search plan, and Legacy Timber Frames grew organic traffic six-fold with a new website. Pages built around what buyers search are the starting point."),
],
related=[("ecommerce-email-sms", "Ecommerce email and SMS case studies"), ("outdoor-sporting-goods-marketing", "Outdoor and sporting goods case studies"), ("luxury-real-estate-marketing", "Luxury real estate case studies")],
)

SERVICE_TITLE = "Old-World Marketing for Makers of Things Built to Last"
SERVICE_DESC = "Marketing for makers of natural-material goods, from solid wood furniture and timber frame homes to stone, iron, leather, wool, shou sugi ban and traditional game boards. We sell value, lifetime use and heritage, not price."

SERVICE_MAIN = """<main>
<p class="kicker">Service &middot; Old-world marketing</p>
<h1>Old-World Marketing for Makers of Things Built to Last</h1>
<p class="meta">By Jonathan, Thel &middot; Updated <time datetime="2026-12-26">December 26, 2026</time></p>
<p class="lede">Solid wood, stone, iron, leather, wool. If you make tables, beds, homes, playsets, toys, tools or game boards from natural materials, you aren't selling a product. You're selling decades of use, a story worth passing down and a price that makes sense once it's spread over a lifetime. We market it that way.</p>

<h2>Who it's for</h2>
<ul class="steps">
<li>Furniture makers and live-edge slab shops: tables, beds, chairs, cabinetry</li>
<li>Timber frame, log and post-and-beam home builders</li>
<li>Cedar and solid wood playsets, swing sets, picnic tables and tree houses</li>
<li>Natural toys, cribs and children's furniture, with no plastics or chemical finishes</li>
<li>Blacksmiths, forged hardware, knives and heirloom tools</li>
<li>Stone: soapstone sinks, stone tables, hearths and counters</li>
<li>Leather and wool goods</li>
<li>Specialty crafts like shou sugi ban (yakisugi) siding and traditional game boards such as shogi ban and go boards</li>
</ul>

<h2>Four ideas we build everything around</h2>
<p><b>Value, not price.</b> A $4,800 table that lasts fifty years costs less than a $900 table replaced every seven. We show the math, plainly, where buyers make the decision.</p>
<p><b>Lifetime use.</b> Care guides, refinishing, repairs and warranties prove the piece is meant to last, and give you reasons to stay in touch for years.</p>
<p><b>Heritage.</b> The maker, the method and where the material came from. Hand-cut joinery, wood from a named forest, a forge that's been running since 1984. Specifics earn trust that adjectives can't.</p>
<p><b>Vintage luxury.</b> Patina, scarcity, waitlists, signed and dated pieces. Buyers of heirloom goods research like luxury buyers, so the experience has to feel that way from the first search.</p>

<h2>What we do</h2>
<ul class="steps">
<li><b>Show up for the words buyers use.</b> SEO for searches like "solid walnut dining table," "made in USA crib," "hand-cut timber frame," "yakisugi siding" or "kaya shogi board."</li>
<li><b>Get named in AI answers.</b> More buyers ask ChatGPT or Google's AI who makes the best one. We check whether you're named and work to fix it. See <a href="/services/ai-search-visibility/">AI search visibility</a>.</li>
<li><b>Pages that sell the craft.</b> Maker and process pages, material guides, care and lifetime pages, and cost-of-ownership comparisons, in your voice.</li>
<li><b>Search and Shopping ads for high-ticket pieces,</b> with tracking on quotes, calls and showroom visits so every dollar can be judged by sales.</li>
<li><b>Email to past buyers.</b> Care reminders, anniversary notes, referral asks and first looks at new pieces. One good customer list can be worth more than a year of ads.</li>
<li><b>Waitlists and commissions.</b> Build demand before a release, so a small shop's output sells before it's finished.</li>
</ul>

<h2>A worked example: a $4,800 walnut dining table</h2>
<p class="note">Illustrative numbers to show the approach, not a client result.</p>
<ol class="steps">
<li><b>The product page leads with the wood and the joinery,</b> not a discount. Where the walnut grew, how long it dried, why the joints won't loosen.</li>
<li><b>A cost-of-ownership block.</b> $4,800 over fifty years is about $96 a year. A $900 table replaced every seven years costs about $129 a year, and ends up in a landfill seven times.</li>
<li><b>Search and Shopping ads</b> on phrases like "solid walnut dining table" and "made in USA dining table," measured by quotes and orders, not clicks.</li>
<li><b>An AI answer check</b> for "best handmade dining table maker" in your region, and pages that answer the questions those tools pull from.</li>
<li><b>After the sale:</b> a care email at six months, a photo request on the first anniversary, a refinishing offer at year five and a referral ask along the way. A signed, dated card goes in the drawer for whoever inherits it.</li>
</ol>

<h2>Our background</h2>
<p>12+ years growing national and regional brands, including a premium grill brand and a musical instrument retailer, both selling products people keep for decades, along with national pet products and outdoor brands. We like working with people who still make things by hand.</p>
<p>See what has worked for others in our <a href="/case-studies/heritage-brand-marketing/">heritage brand case study roundup</a>.</p>

<h2>Frequently asked questions</h2>
<details class="faq"><summary>Isn't my craft too niche for marketing?</summary><p>Niche searches are small, but the people making them know exactly what they want and often have the budget for it. A few strong pages and a place in AI answers can be enough to own a niche.</p></details>
<details class="faq"><summary>Do you work with one-person shops?</summary><p>The best fit is a shop with a showroom, an online store, a crew or a waitlist, where a few more sales a month clearly pays for the work.</p></details>
<details class="faq"><summary>Do you write the copy with AI?</summary><p>Your choice. We offer <a href="/services/human-content-writing/">100% human-written</a> content, AI-assisted content or a mix, always built on your real story and methods.</p></details>
<details class="faq"><summary>How do you charge?</summary><p>A flat fee, quoted after a short call once we understand your shop and goals.</p></details>

<h2 id="contact">Tell us about your shop</h2>
<form class="tool" id="ow" onsubmit="return owSend(event)" novalidate>
<p class="msg">* Required</p>
<div class="row"><div><label for="own">Name *</label><input id="own" name="name" autocomplete="name" required></div>
<div><label for="owe">Email *</label><input id="owe" name="email" type="email" autocomplete="email" required></div></div>
<div class="row"><div><label for="owp">Phone *</label><input id="owp" name="phone" type="tel" autocomplete="tel" required></div>
<div><label for="owc">Shop or company</label><input id="owc" name="company" autocomplete="organization"></div></div>
<label for="oww">Website</label><input id="oww" name="website" type="url" placeholder="https://">
<label for="owm">What do you make, and what would you like more of?</label><textarea id="owm" name="message" rows="4"></textarea>
<input type="text" id="owh" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<button id="owb" type="submit">Send</button>
<p class="msg" id="owmsg" role="status" aria-live="polite"></p>
</form>
<p>Or <a href="https://calendly.com/thelagency">book a call</a>.</p>
<script>
function owSend(e){e.preventDefault();var f=document.getElementById('ow'),m=document.getElementById('owmsg'),b=document.getElementById('owb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){return !x.checkValidity()});
if(bad.length){bad[0].focus();m.textContent='Please add your name, a valid email and a phone number.';return false}
var g=function(i){return document.getElementById(i).value};
var d={name:g('own'),email:g('owe'),phone:g('owp'),company:g('owc'),website:g('oww'),message:g('owm'),page:'Old-world marketing',_honey:g('owh'),_subject:'Thel inquiry (old-world) - '+g('own'),_replyto:g('owe'),_template:'table',_captcha:'false'};
b.disabled=true;b.textContent='Sending';m.textContent='';
fetch('https://formsubmit.co/ajax/6f9c3cdb6d1944369bbd2023478cf137',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;
(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',method:'old_world_form'});f.reset();b.textContent='Sent';m.textContent='Thank you. We will be in touch within one business day.'})
.catch(function(){b.disabled=false;b.textContent='Send';m.innerHTML='Something went wrong. Please email <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a>.'});return false}
</script>
</main>"""

FAQ_SCHEMA = [
("Isn't my craft too niche for marketing?", "Niche searches are small, but the people making them know exactly what they want and often have the budget for it. A few strong pages and a place in AI answers can be enough to own a niche."),
("Do you work with one-person shops?", "The best fit is a shop with a showroom, an online store, a crew or a waitlist, where a few more sales a month clearly pays for the work."),
("Do you write the copy with AI?", "Your choice. We offer 100% human-written content, AI-assisted content or a mix, always built on your real story and methods."),
("How do you charge?", "A flat fee, quoted after a short call once we understand your shop and goals."),
]

def build_service():
    shell = open(f"{SITE}/services/growth-strategy/index.html").read()
    path = "/services/old-world-marketing/"
    e = html.escape
    s = re.sub(r"<title>.*?</title>", f"<title>{e(SERVICE_TITLE)} | Thel</title>", shell, flags=re.S)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{U}{path}">', s)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(SERVICE_DESC)}">', s)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(SERVICE_TITLE)}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(SERVICE_DESC)}">', s)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{U}{path}">', s)
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": U + "/#org", "name": "Thel LLC", "url": U + "/", "logo": {"@type": "ImageObject", "url": U + "/logo-square.png"}},
        {"@type": "Service", "@id": U + path + "#service", "name": "Old-world marketing", "serviceType": "Marketing for makers of natural-material, heirloom goods",
         "description": SERVICE_DESC, "provider": {"@id": U + "/#org"}, "areaServed": "US", "url": U + path},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_SCHEMA]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": U + "/"},
            {"@type": "ListItem", "position": 2, "name": "Services", "item": U + "/#services"},
            {"@type": "ListItem", "position": 3, "name": "Old-world marketing", "item": U + path}]}]}
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: '<script type="application/ld+json">\n' + json.dumps(schema, indent=1) + "\n</script>", s, count=1, flags=re.S)
    s = re.sub(r"<main>.*?</main>", lambda m: SERVICE_MAIN, s, flags=re.S)
    os.makedirs(SITE + path, exist_ok=True)
    open(SITE + path + "index.html", "w").write(s)
    return path

if __name__ == "__main__":
    print(gen.build_page(ROUNDUP))
    print(build_service())

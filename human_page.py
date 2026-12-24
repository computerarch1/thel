"""Build /services/human-content-writing/ from Jonathan's own text (verbatim, no AI copy, no disclosure)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import build
gen2.DATE, gen2.NICE = "2026-12-23", "December 23, 2026"

# Jonathan's text, verbatim. Do not edit.
INTRO = ("If you are looking for human content writing services, then you have come to the right place where a real human (me - Jonathan) has typed out every single letter that your eyes this very moment are scanning. I have written content for blogs, ad copy, magazines, and newspapers. Below will include links to samples of my writing. However, it\u2019s not just me that you can hire for human writing services, as there are a number of other human writers I routinely subcontract for bigger projects, or if you have a style or genre preference, one of my colleagues may be a better fit. Fill out the contact form with your needs, with a line or two behind why you prefer a human for this job.")

SAMPLES = sys.argv[1:] or [
    "Room at the inn for education - Family Business Magazine|https://familybusinessmagazine.com/succession/business-leadership/room-inn-education-0",
    "River time: A placid day paddling the French Broad - Mountain Xpress|https://mountainx.com/living/river-time-a-placid-day-paddling-the-french-broad/",
    "From Clingman's Dome to the Outer Banks: Thru-hiker forages the Mountains-to-Sea Trail - Mountain Xpress|https://mountainx.com/living/thru-hiker_foraging_solo_across_the_mst_by_jonathan_poston/",
    "Working elm: A day harvesting slippery elm's medicinal bark - Mountain Xpress|https://mountainx.com/living/working_elm_a_day_harvesting_slippery_elms_medicinal_bark/",
    "Q&A with Ray Russell, founder of Ray's Weather Center - Mountain Xpress|https://mountainx.com/news/qa-with-ray-russell-founder-of-rays-weather-center/",
]
samples = "<ul>" + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{gen2.e(t)}</a></li>' for t, u in (s.split("|", 1) for s in SAMPLES)) + "</ul>\n"

FORM = """<form class="contact tool" id="hc" onsubmit="return hcSend(event)" novalidate>
<label for="hn">Name *</label><input id="hn" name="name" autocomplete="name" required>
<label for="he">Email *</label><input id="he" name="email" type="email" autocomplete="email" required>
<label for="hp">Phone</label><input id="hp" name="phone" type="tel" autocomplete="tel">
<label for="hm">Your needs *</label><textarea id="hm" name="message" rows="6" required></textarea>
<input type="text" id="hhp" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<button id="hb" type="submit">Send</button>
<p class="msg" id="hmsg" role="status" aria-live="polite"></p>
</form>
"""
SCRIPT = """<script>
function hcSend(e){e.preventDefault();var f=document.getElementById('hc'),m=document.getElementById('hmsg'),b=document.getElementById('hb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){return !x.checkValidity()});
if(bad.length){bad[0].focus();m.textContent='Please add your name, a valid email and your needs.';return false}
var g=function(i){return document.getElementById(i).value};
var d={name:g('hn'),email:g('he'),phone:g('hp'),message:g('hm'),_honey:g('hhp'),_subject:'Human writing inquiry - '+g('hn'),_replyto:g('he'),_template:'table',_captcha:'false'};
b.disabled=true;b.textContent='Sending';m.textContent='';
fetch('https://formsubmit.co/ajax/6f9c3cdb6d1944369bbd2023478cf137',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;
(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',method:'human_writing_form'});f.reset();b.textContent='Sent';m.textContent='Thank you. I will be in touch within one business day.'})
.catch(function(){b.disabled=false;b.textContent='Send';m.innerHTML='Something went wrong. Please email <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a>.'});return false}
</script>
"""
p = dict(path="/services/human-content-writing/", short="Human Content Writing",
         title="Human Content Writer and Writing Services", h1="Human Content Writing Services",
         kicker="Services", desc="Human content writing services from Jonathan at Thel: blogs, ad copy, magazines and newspapers, plus a network of human writers for bigger projects.",
         lede=gen2.e(INTRO), body="<h2>Samples</h2>\n" + samples + '<h2 id="contact">Contact</h2>\n' + FORM,
         disclose=False, schema_type="Service", crumbs=[("Services", gen2.U + "/services/")], script=SCRIPT)
f = gen2.SITE + build(p) + "index.html"
t = open(f).read().replace('<div class="cta"><a class="call" href="/#contact">Get in touch</a></div>\n', '')
open(f, "w").write(t)
print(f)

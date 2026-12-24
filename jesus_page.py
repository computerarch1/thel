"""Build /guides/what-would-jesus-think-of-ai/ (Bible + church teaching on AI, church AI policy CTA)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import build
gen2.DATE, gen2.NICE = "2026-12-23", "December 23, 2026"

def A(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

WEB = "https://ebible.org/web/"
AEN = "https://www.vatican.va/roman_curia/congregations/cfaith/documents/rc_ddf_doc_20250128_antiqua-et-nova_en.html"
MH = "https://www.usccb.org/news/2026/first-encyclical-pope-leo-urges-world-disarm-ai-amid-increased-reliance"
MH2 = "https://www.cbsnews.com/news/pope-leo-ai-encyclical-artificial-intelligence/"
ERLC = "https://erlc.com/policy-content/artificial-intelligence-an-evangelical-statement-of-principles/"
ERLC_BP = "https://www.baptistpress.com/?p=214829"
BARNA = "https://www.barna.com/research/pastors-using-ai/"
BARNA_POL = "https://www.christianity.com/wiki/current-events/many-churches-lack-ai-policies-despite-pastoral-support.html"
BARNA_PP = "https://www.barna.com/research/church-leaders-ai-usage-concerns/"
PUSHPAY = "https://pushpay.com/?p=19180"
BARNA_CH = "https://www.barna.com/research/christians-adopting-ai-rapidly/"

FORM = """<form class="contact tool" id="cp" onsubmit="return cpSend(event)" novalidate>
<label for="cn">Name *</label><input id="cn" name="name" autocomplete="name" required>
<label for="ce">Email *</label><input id="ce" name="email" type="email" autocomplete="email" required>
<label for="co">Church, school or ministry</label><input id="co" name="organization" autocomplete="organization">
<label for="cm">How does your team use AI today, and what worries you? *</label><textarea id="cm" name="message" rows="5" required></textarea>
<input type="text" id="chp" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<button id="cb" type="submit">Send</button>
<p class="msg" id="cmsg" role="status" aria-live="polite"></p>
</form>
"""
SCRIPT = """<script>
function cpSend(e){e.preventDefault();var f=document.getElementById('cp'),m=document.getElementById('cmsg'),b=document.getElementById('cb');
var bad=[].slice.call(f.querySelectorAll('[required]')).filter(function(x){return !x.checkValidity()});
if(bad.length){bad[0].focus();m.textContent='Please add your name, a valid email and a line about your needs.';return false}
var g=function(i){return document.getElementById(i).value};
var d={name:g('cn'),email:g('ce'),organization:g('co'),message:g('cm'),_honey:g('chp'),_subject:'Church AI policy inquiry - '+g('cn'),_replyto:g('ce'),_template:'table',_captcha:'false'};
b.disabled=true;b.textContent='Sending';m.textContent='';
fetch('https://formsubmit.co/ajax/6f9c3cdb6d1944369bbd2023478cf137',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json().then(function(j){return [r.ok,j]})}).then(function(x){if(!x[0]||String(x[1].success)==='false')throw 0;
(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',method:'church_ai_policy_form'});f.reset();b.textContent='Sent';m.textContent='Thank you. We will be in touch within one business day.'})
.catch(function(){b.disabled=false;b.textContent='Send';m.innerHTML='Something went wrong. Please email <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a>.'});return false}
</script>
"""

body = f"""
<div class="out"><p><strong>Short answer:</strong> The Bible never mentions artificial intelligence, so no one can say for certain what Jesus would think of it. What Christians do is apply his teaching: every person bears God's image, truth matters, the powerful should serve, and tools exist for people, not the other way around. Read that way, AI is neither holy nor evil. It's a tool that can serve people well or be used to deceive, exploit or replace them, and the people using it stay responsible for which one it does.</p></div>

<p>This guide sets out what the Bible says that bears on AI, what Jesus taught that Christians apply to it, and what the Catholic Church and evangelical leaders have said. It describes these traditions in their own words rather than arguing for one reading. Scripture quotes are from the public-domain {A(WEB, "World English Bible")}.</p>

<h2>What the Bible says that bears on AI</h2>
<ul>
<li><strong>Human dignity.</strong> "God created man in his own image" (Genesis 1:27). This is the starting point for nearly every Christian statement on AI: people have a worth no machine or dataset gives or takes away.</li>
<li><strong>Work and stewardship.</strong> In Genesis 2:15, people are placed in the garden to work it and keep it. Many Christians read human skill, technology included, as part of that calling.</li>
<li><strong>Truthfulness.</strong> "You shall not give false testimony against your neighbor" (Exodus 20:16). Deepfakes, fake reviews and AI posing as a person all run into this command.</li>
<li><strong>Pride and power.</strong> The Tower of Babel (Genesis 11) is the Bible's best-known story of a technical achievement built to make a name for its builders. Pope Leo XIV has compared the AI race to it.</li>
<li><strong>Discernment.</strong> "Test all things, and hold firmly that which is good" (1 Thessalonians 5:21). A common Christian posture toward new technology: not panic, not blind trust.</li>
</ul>

<h2>What Jesus taught, applied to AI</h2>
<h3>People over systems</h3>
<p>When Jesus was challenged for healing on the Sabbath, he answered: "The Sabbath was made for man, not man for the Sabbath" (Mark 2:27). Christians often apply this to technology. A tool, a rule or a system exists to serve people. When people start serving the system, as data to harvest or attention to capture, something has gone wrong.</p>
<h3>Serving, not ruling</h3>
<p>Jesus said he "came not to be served, but to serve" (Matthew 20:28) and told his followers that greatness means serving others. The question this raises about AI isn't how powerful it is, but whom it serves: the person using it, or someone profiting from them.</p>
<h3>Loving your neighbor</h3>
<p>"Whatever you desire for men to do to you, you shall also do to them" (Matthew 7:12). Would you want your words used to train a system without your knowledge? A chatbot answering you while pretending to be a person? The golden rule gives a plain test for most everyday AI decisions.</p>
<h3>No one can serve two masters</h3>
<p>Jesus warned that "no one can serve two masters" (Matthew 6:24). Pastors raise this when people come to lean on AI for comfort, advice or answers they once sought in prayer, scripture and community. Barna's research found a third of practicing Christians want their pastor's guidance on AI, though just 12 percent of pastors feel ready to give it ({A(BARNA_CH, "Barna")}).</p>
<h3>Truth</h3>
<p>"You will know the truth, and the truth will make you free" (John 8:32). For many Christians, the line on AI is honesty: say when something is AI-made, and never use it to deceive.</p>

<h2>What churches have said about AI</h2>
<h3>The Catholic Church</h3>
<p>In January 2025, two Vatican offices published <em>{A(AEN, "Antiqua et Nova")}</em>, a note on the relationship between artificial intelligence and human intelligence. It grounds human intelligence in being made in God's image and calls for AI to be developed and used in ways that uphold human dignity. It flags concerns about truth in public life, work, relationships and autonomous weapons.</p>
<p>In May 2026, Pope Leo XIV issued his first encyclical, <em>Magnifica Humanitas</em>, focused largely on AI. He warned it could make civilization "less human," hollowing out work, concentrating wealth and reducing people to data, and said AI "needs to be disarmed" ({A(MH, "Catholic News Service")}, {A(MH2, "CBS News")}). He chose his papal name partly in honor of Leo XIII, whose 1891 encyclical guided the Church through the Industrial Revolution.</p>
<h3>Evangelical leaders</h3>
<p>In 2019, the Southern Baptist Convention's Ethics and Religious Liberty Commission released <em>{A(ERLC, "Artificial Intelligence: An Evangelical Statement of Principles")}</em>, signed by dozens of evangelical leaders. It sets out 12 articles on topics from medicine and work to data, warfare and public policy. It affirms that AI can serve human flourishing and denies that people can or should hand their moral accountability to AI ({A(ERLC_BP, "Baptist Press")}).</p>
<h3>Where they agree</h3>
<ul>
<li>People bear God's image, and AI doesn't.</li>
<li>Humans stay morally responsible for what AI does.</li>
<li>AI should serve human flourishing, especially the poor and vulnerable, not concentrate power.</li>
<li>Truth matters: AI shouldn't be used to deceive.</li>
<li>Christians shouldn't fear technology, but should use it with wisdom and care.</li>
</ul>
<p>Christians still disagree on specifics, like whether AI belongs in sermon writing, prayer apps or counseling, and different traditions and congregations land in different places.</p>

<div class="out"><p><strong>Leading a church, school or ministry?</strong> In Barna's research, 94 percent of pastors said churches should have guidance on AI, yet most have none. Thel helps churches write AI policies that fit their beliefs and their people. <a href="/services/church-ai-policy/">See church AI policy consulting</a>.</p></div>

<p>For what history's philosophers might make of AI, see <a href="/guides/what-would-socrates-think-of-ai/">What Would Socrates Think of AI?</a> and <a href="/guides/what-would-kant-think-of-ai/">What Would Kant Think of AI?</a></p>
"""

faq = [
    ("What does the Bible say about AI?", "The Bible doesn't mention artificial intelligence. Christians apply its broader teaching: every person is made in God's image (Genesis 1:27), truthfulness matters (Exodus 20:16), people are called to work and steward creation (Genesis 2:15), and new things should be tested and the good kept (1 Thessalonians 5:21)."),
    ("What would Jesus think of AI?", "No one can say for certain. Christians who apply his teaching tend to focus on whom AI serves, whether it deceives, and whether it treats people as ends or as data. His saying that the Sabbath was made for people, not people for the Sabbath, is often applied to technology: tools exist to serve people."),
    ("Is using AI a sin?", "Most Christian leaders and statements, Catholic and evangelical, treat AI as a tool that isn't sinful in itself. What matters is how it's used: deception, exploitation or handing moral responsibility to a machine are the concerns they raise."),
    ("What has the Pope said about AI?", "Pope Leo XIV's first encyclical, Magnifica Humanitas (May 2026), focuses largely on AI. He warned it could make civilization less human and said AI needs to be disarmed. In 2025, the Vatican published Antiqua et Nova, a note on AI and human intelligence."),
    ("Should pastors use AI to write sermons?", "Churches disagree. Barna found nearly a quarter of pastors use AI to write or edit sermons, while many church leaders worry about authenticity and plagiarism. Many churches decide this in an AI policy, often allowing research help but not AI-written sermons, and saying whether to disclose it."),
    ("Does my church need an AI policy?", "Most pastors think so: in a Barna survey, 94% said churches should have guidance on AI, but 79% said their church had none. See our guide to church AI policy consulting for what one should cover."),
]

sources = [
    ("World English Bible (public domain)", WEB),
    ("Vatican: Antiqua et Nova, Note on the Relationship Between Artificial Intelligence and Human Intelligence (2025)", AEN),
    ("Catholic News Service via USCCB: Pope Leo urges world to disarm AI (2026)", MH),
    ("CBS News: Pope Leo XIV encyclical on AI (2026)", MH2),
    ("ERLC: Artificial Intelligence: An Evangelical Statement of Principles (2019)", ERLC),
    ("Baptist Press on the ERLC statement", ERLC_BP),
    ("Barna: Pastors Are Using AI More Than You Think (2026)", BARNA),
    ("Christianity.com: Many Churches Lack AI Policies, citing Barna (2026)", BARNA_POL),
    ("Barna: How Church Leaders Are Using AI and What Concerns Them Most", BARNA_PP),
    ("Pushpay: 2026 State of Church Technology", PUSHPAY),
    ("Barna: Practicing Christians Are Adopting AI Rapidly", BARNA_CH),
]

p = dict(path="/guides/what-would-jesus-think-of-ai/", short="What Would Jesus Think of AI?",
         title="What Would Jesus Think of AI? What the Bible and the Church Say About AI",
         h1="What Would Jesus Think of AI?", kicker="Guides · Faith and AI",
         desc="What the Bible says that bears on artificial intelligence, what Jesus taught that Christians apply to AI, what the Pope and evangelical leaders have said, and how churches can write an AI policy.",
         lede="What the Bible says, what Jesus taught and what the churches have said, plus the practical question most churches now face.",
         body=body, faq=faq, sources=sources, crumbs=[("Guides", gen2.U + "/guides/")], )
print(build(p))

"""Build /guides/what-would-kant-think-of-ai/."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import build
gen2.DATE, gen2.NICE = "2026-12-23", "December 23, 2026"

def A(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

TIME = "https://time.com/6309281/immanuel-kant-ai-essay/"
KU = "https://philosophy.ku.edu/news/article/ai-can-imitate-morality-without-actually-possessing-it-new-philosophy-study-finds"
BOOK = "https://library.oapen.org/bitstream/handle/20.500.12657/57223/9783110706611.pdf?sequence=1"
BRIS = "https://research-information.bris.ac.uk/en/publications/the-formula-of-humanity-and-ai-use/"
ARXIV = "https://arxiv.org/pdf/2311.05227"
MACHINE = "https://mitpressbookstore.mit.edu/book/9781350563209"
NYT = "https://www.nytimes.com/2026/05/16/opinion/ai-liberal-arts.html"
GW = "https://www.gutenberg.org/ebooks/5682"
CPR = "https://www.gutenberg.org/ebooks/4280"

body = f"""
<div class="out"><p><strong>Short answer:</strong> Kant would likely say today's AI doesn't think or choose in his sense, so it can't be a moral agent or be blamed. He'd care most about how people use it: whether it treats anyone merely as a means, as data, attention or labor for someone else. He probably wouldn't fear it taking over, because on his view rule-following, however complex, isn't the same as the free, self-directed reason that makes a person a person.</p></div>

<p>Immanuel Kant (1724-1804) never saw a computer, but two of his big questions sit right under today's AI debates: what it takes to know and think, and what it takes to act morally. This page goes deeper on Kant than the short section in our <a href="/guides/what-would-socrates-think-of-ai/">What Would Socrates Think of AI?</a> guide, using his own books and the philosophers applying them to AI now.</p>

<h2>Could AI think? Kant's theory of knowledge</h2>
<p>In the <em>Critique of Pure Reason</em> (1781), Kant argued that knowledge needs two things working together: raw input from the senses and concepts the mind actively applies to it. In the 1855 Meiklejohn translation: "Thoughts without content are void; intuitions without conceptions, blind." The mind isn't a passive container. It organizes experience through its own activity, which Kant called spontaneity.</p>
<p>A large language model has a kind of content, billions of words, and a kind of structure, the patterns it learned. But it has no senses, no experience of the world and, on Kant's account, none of the self-directed activity that turns input into understanding. Writing in Time, Johns Hopkins philosopher William Egginton argues that Kant doesn't rule out machines with those abilities, but says they won't get there just by following ever more complex instructions or crunching more data. An AI picking the most likely next word isn't choosing, Egginton writes, and can't feel regret ({A(TIME, "Time, 2023")}).</p>
<p>Not every Kant scholar draws the line in the same place. In the essay collection <em>Kant and Artificial Intelligence</em>, edited by Hyeongjoo Kim and Dieter Schönecker, one chapter notes that neuroscientists and cognitive scientists have borrowed Kant's idea of spontaneity to describe how brains generate their own activity, and asks whether something similar could ever be built ({A(BOOK, "De Gruyter, 2022, free on OAPEN")}).</p>

<h2>Could AI be a moral agent? Autonomy</h2>
<p>For Kant, an action has moral worth only when a rational being gives itself the moral law and acts from duty. He called this autonomy. Acting on rules handed down by someone else, or on desires and rewards, is heteronomy, and it carries no moral worth even when the outcome is good.</p>
<p>That's a hard test for AI. A model trained to follow its developers' rules, and rewarded for answers people rate well, is close to the textbook case of heteronomy. A 2025 University of Kansas study by philosopher Sanwoolu concedes that AI systems are nonmoral agents in Kant's sense, but argues they can still be built to behave in line with Kantian principles: AI can imitate morality without having it ({A(KU, "University of Kansas, 2025")}). The practical upshot: when an AI does something wrong, Kant would hold the people who built and deployed it responsible, not the system.</p>

<h2>Can AI follow the categorical imperative?</h2>
<p>Kant's best-known test for a rule of action is the formula of universal law. In the 1873 Abbott translation of the <em>Groundwork of the Metaphysics of Morals</em>: "Act only on that maxim whereby thou canst at the same time will that it should become a universal law." If everyone acting on your rule would make the rule self-defeating, like lying when it suits you, the rule fails.</p>
<p>Some researchers see this as a usable framework for alignment: write an AI system's rules as maxims and test whether they could hold as universal laws ({A(KU, "University of Kansas")}). Others use Kantian ethics to ground fairness rules for algorithms ({A(ARXIV, "Kantian Deontology Meets AI Alignment, arXiv")}). Critics answer that Kant's rules are too rigid and ignore context. Sanwoolu's reply is that Kant leaves room for practical judgment in applying them. The catch, for Kant, is that a machine can apply a maxim without ever willing it, which is the part that makes an action moral.</p>

<h2>How Kant would judge the way we use AI</h2>
<p>The formula of humanity is where Kant speaks most directly to AI today. In Abbott's translation: "So act as to treat humanity, whether in thine own person or in that of any other, in every case as an end withal, never as means only." Things have a price; persons have dignity.</p>
<p>Applied to AI, that raises questions Kant would likely ask of any company using it:</p>
<ul>
<li><strong>Data.</strong> Were people's writing, photos or records used to train or run the system with their informed consent, or just taken?</li>
<li><strong>Deception.</strong> Does the customer know they're talking to a chatbot? Persuading someone with a fake human, or a fake review, uses them merely as a means.</li>
<li><strong>Attention.</strong> Is the system built to serve the user, or to keep them scrolling for someone else's benefit?</li>
<li><strong>Labor.</strong> Are the people labeling data, moderating content or being replaced treated as ends, or as costs?</li>
<li><strong>Your own use.</strong> Kant applied the formula to yourself too. Handing your judgment, or your own thinking, to a tool may treat your own reason as a mere means.</li>
</ul>
<p>Philosophers are already applying the formula of humanity to how people use chatbots ({A(BRIS, "University of Bristol")}).</p>

<h2>Would Kant fear AI?</h2>
<p>Probably not in the science-fiction sense. Egginton argues that from a Kantian view, the fear of machines deciding for themselves comes from assuming there's no real difference between humans and machines ({A(TIME, "Time")}). If thinking and choosing need something rule-following can't supply, a faster rule-follower isn't a rival mind.</p>
<p>What Kant might worry about instead is people giving up their own reason. His 1784 essay "What Is Enlightenment?" calls enlightenment humanity's way out of a self-imposed immaturity: the habit of letting someone else, a book, a pastor, a doctor, do your thinking. An AI that answers every question may be the most convenient guardian yet.</p>

<h2>What this means if you use AI at work</h2>
<ul>
<li>Keep the moral decision with a person. AI can draft, sort and suggest, but someone has to own the call and the consequences.</li>
<li>Tell people when they're dealing with AI, and don't use AI to fake people, voices or reviews.</li>
<li>Treat customer data as something people trusted you with, not raw material.</li>
<li>Use AI to support thinking, not to replace it, including your own.</li>
</ul>

<h2>Further reading</h2>
<ul>
<li>Hyeongjoo Kim and Dieter Schönecker, eds., <em>Kant and Artificial Intelligence</em> (De Gruyter, 2022). Free to read on {A(BOOK, "OAPEN")}.</li>
<li><em>{A(MACHINE, "Kant Machine: Critical Philosophy After AI")}</em>, on what Kant's critique of rationalism and empiricism means for intelligent machines.</li>
<li>William Egginton, {A(TIME, "Why Kant Wouldn't Fear AI")}, Time.</li>
<li>Maureen Dowd, {A(NYT, "What A.I. Kant Do")}, New York Times, May 2026, on AI and the liberal arts.</li>
<li>Kant's own <em>{A(GW, "Fundamental Principles of the Metaphysic of Morals")}</em> (the Groundwork) and <em>{A(CPR, "Critique of Pure Reason")}</em>, free on Project Gutenberg.</li>
</ul>
<p>For 10 other thinkers, from Socrates to Turing, see <a href="/guides/what-would-socrates-think-of-ai/">What Would Socrates Think of AI?</a> and <a href="/guides/philosophers-on-ai/">what today's philosophers say about AI</a>.</p>
"""

faq = [
    ("What would Kant say about AI?", "He would likely say current AI doesn't think or choose in his sense, because it follows rules and patterns it didn't give itself. So it can't be a moral agent. His main concern would be whether people use AI in ways that treat others merely as a means, through data use without consent, deception or exploiting attention and labor."),
    ("Could AI ever be a moral agent according to Kant?", "Not as AI works today. Kant ties moral worth to autonomy: a rational being giving itself the moral law and acting from duty. A system following rules set by its developers is heteronomous. Kant doesn't say a machine with real autonomy is impossible, but scholars generally agree today's systems don't have it."),
    ("Can the categorical imperative be used to align AI?", "Some researchers propose it: write an AI's rules as maxims and test whether each could hold as a universal law. Critics say Kant's rules are too rigid for messy situations. Even supporters concede the AI isn't being moral itself. It's following a Kantian rulebook its builders chose."),
    ("Is Kant AI a company?", "Yes, Kant AI is also the name of a software company. This guide is about the philosopher Immanuel Kant and what his ideas mean for artificial intelligence."),
    ("Who wrote Kant and Artificial Intelligence?", "It's an essay collection edited by Hyeongjoo Kim and Dieter Schönecker, published by De Gruyter in 2022 and free to read on OAPEN."),
]

sources = [
    ("William Egginton, Why Kant Wouldn't Fear AI, Time (2023)", TIME),
    ("University of Kansas: philosophy study on AI and Kantian morality (2025)", KU),
    ("Kim and Schönecker, eds., Kant and Artificial Intelligence (De Gruyter, 2022), OAPEN", BOOK),
    ("Kantian Deontology Meets AI Alignment (arXiv)", ARXIV),
    ("University of Bristol: The formula of humanity and AI use", BRIS),
    ("Kant Machine: Critical Philosophy After AI", MACHINE),
    ("Maureen Dowd, What A.I. Kant Do, New York Times (2026)", NYT),
    ("Kant, Fundamental Principles of the Metaphysic of Morals (Groundwork), trans. Abbott (Project Gutenberg)", GW),
    ("Kant, Critique of Pure Reason, trans. Meiklejohn (Project Gutenberg)", CPR),
]

p = dict(path="/guides/what-would-kant-think-of-ai/", short="What Would Kant Think of AI?",
         title="What Would Kant Think of AI? Autonomy, Ethics and the Categorical Imperative",
         h1="What Would Kant Think of AI?", kicker="Guides · Philosophy and AI",
         desc="What Immanuel Kant's philosophy says about AI: whether machines can think or be moral agents, the categorical imperative and AI alignment, and how to use AI without treating people as mere means.",
         lede="Kant's answer, drawn from his own books and the philosophers applying them to AI today.",
         body=body, faq=faq, sources=sources, crumbs=[("Guides", gen2.U + "/guides/")])
print(build(p))

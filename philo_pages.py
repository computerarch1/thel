"""Two guides: what living/recent philosophers think about AI, and imagined takes from historical philosophers."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import gen2

def A(href, label): return f'<a href="{href}" rel="nofollow noopener" target="_blank">{label}</a>'

def card(name, years, known, view, body, src):
    return (f'<h3>{name}</h3>\n<p class="meta">{years} &middot; Known for: {known}</p>\n'
            f'<p><strong>In one line:</strong> {view}</p>\n{body}\n<p class="meta">Source: {src}</p>\n')

# ---------------- Page 1: real views ----------------
P1 = []
P1.append(("It doesn't really think", "These philosophers argue that today's AI imitates thinking without understanding anything.", [
 card("John Searle", "1932-2025", "the Chinese Room", "A program can look like it understands language without understanding anything.",
  "<p>Searle's 1980 thought experiment imagines a person who speaks no Chinese, locked in a room with a rulebook for answering Chinese messages. From outside, the answers look fluent. Inside, nobody understands a word. Searle's conclusion was that running a program can make a machine appear to understand language but can't produce real understanding. Critics answered that the whole system, room and rulebook together, might understand even if the person doesn't. Searle died in September 2025, and the debate is more relevant now than when he started it.</p>",
  A("https://plato.stanford.edu/entries/chinese-room/", "Stanford Encyclopedia of Philosophy") + ", " + A("https://www.semafor.com/article/09/30/2025/chinese-room-philosopher-john-searle-dies", "Semafor")),
 card("Hubert Dreyfus", "1929-2017", "<em>What Computers Can't Do</em> (1972)", "Human skill rests on know-how that can't be written down as rules.",
  "<p>Dreyfus was early AI's sharpest critic. Drawing on Heidegger, he argued that human intelligence depends mostly on unconscious, practical skill rather than manipulating symbols, and that this skill can't be fully captured in formal rules. He was writing about the rule-based AI of his day. Today's systems learn from data instead of following hand-written rules, which some see as a partial answer to his critique and others see as proof he was right about rules.</p>",
  A("https://en.wikipedia.org/wiki/Hubert_Dreyfus%27s_views_on_artificial_intelligence", "Hubert Dreyfus's views on AI (Wikipedia)")),
 card("Noam Chomsky", "born 1928", "linguistics and philosophy of language", "Chatbots match patterns in data; human minds build explanations.",
  "<p>In a 2023 New York Times essay with Ian Roberts and Jeffrey Watumull, Chomsky argued that ChatGPT and its rivals are impressive at machine learning but work very differently from the human mind, which runs on small amounts of information and seeks explanations rather than correlations. He called systems like ChatGPT an early step but said AI that equals human intelligence is still far away. Many AI researchers pushed back hard on the essay.</p>",
  A("https://fortune.com/2023/03/08/noam-chomsky-ai-chatgpt-are-not-true-intelligence/", "Fortune") + ", " + A("https://scottaaronson.blog/?p=7094", "Scott Aaronson's reply")),
 card("Luciano Floridi", "born 1964", "philosophy of information", "AI is a new kind of agency, not a new kind of intelligence.",
  "<p>Floridi argues that AI has pulled apart two things we used to assume went together: acting successfully and being intelligent. Systems like ChatGPT act effectively and shape outcomes without understanding, intention or real reasoning. His advice is to stop asking whether AI \"really\" thinks and start asking what kind of agents these systems are and what they require of us. He also calls Singularity scenarios a distraction.</p>",
  A("https://moritzlaw.osu.edu/artificial-intelligence-not-intelligent-why-ai-new-form-agency-and-why-matters", "Ohio State lecture summary") + ", " + A("https://courses.dubberly.com/frameworks_2026_fall/primary_readings/12_AI_as_Agency_Without_Intelligence.pdf", "Floridi, \"AI as Agency Without Intelligence\" (2023)")),
 card("Byung-Chul Han", "born 1959", "<em>Non-things</em>, <em>The Burnout Society</em>", "AI can't think because it can't be moved.",
  "<p>The Korean-German philosopher is one of AI's best-known skeptics. In <em>Non-things</em> he argues that thinking needs mood, feeling and being affected by the world, and that AI, working on data and correlations, has none of that. His most quoted line is that AI can't think because it can't get goosebumps.</p>",
  A("https://purple.fr/magazine/none/the-idiots-revolution/", "Byung-Chul Han in Purple") + ", " + A("https://jaredhenderson.substack.com/p/artificial-intelligence-according", "Jared Henderson on Han")),
]))
P1.append(("It could become conscious, so take it seriously", "These philosophers think machine consciousness is possible and want us ready for it.", [
 card("David Chalmers", "born 1966", "the \"hard problem\" of consciousness", "Today's chatbots probably aren't conscious, but their successors might be.",
  "<p>In a 2022 talk at NeurIPS, the biggest AI research conference, later published in the Boston Review, Chalmers weighed the evidence for and against consciousness in large language models. His conclusion: it's somewhat unlikely that current models are conscious, but we should take seriously the possibility that their successors could be in the not-too-distant future. He also notes that if AI is conscious, it has moral status, just as it matters how we treat fish if fish are conscious.</p>",
  A("https://arxiv.org/abs/2303.07103v2", "Chalmers, \"Could a Large Language Model be Conscious?\"")),
 card("Susan Schneider", "", "<em>Artificial You</em> (2019)", "We need real tests for machine consciousness, not just chat.",
  "<p>Schneider points out that the Turing test measures thinking, not feeling, and that a chatbot saying \"I'm conscious\" proves nothing. With astrophysicist Edwin Turner she proposed the AI Consciousness Test: keep a system from learning about human ideas of consciousness, then see if it can come up with concepts like souls, body swapping or the afterlife on its own. Critics say the test only works in narrow cases, which she acknowledges.</p>",
  A("https://nautil.us/this-test-for-machine-consciousness-has-an-audience-problem-237652", "Nautilus")),
 card("Jonathan Birch", "", "<em>The Edge of Sentience</em> (2024)", "When something might be sentient, err on the side of caution.",
  "<p>Birch, a professor at the London School of Economics, builds a precautionary framework for cases where we can't tell if a being can feel: octopuses, insects, brain organoids and AI. His earlier review of the evidence on octopuses, crabs and lobsters led the UK to include them in its 2022 animal sentience law. He worries we might not recognize AI sentience if it emerges.</p>",
  A("https://lse.ac.uk/Events/2024/12/202412031830/The-edge-of-sentience-risk-and-precaution-in-humans-other-animals-and-AI", "LSE") + ", " + A("https://spectrum.ieee.org/sentient-ai", "IEEE Spectrum")),
 card("Eric Schwitzgebel", "", "philosophy of mind, moral status of AI", "Don't build AI whose moral status is unclear, and don't let AI confuse people about it.",
  "<p>Schwitzgebel argues that as AI grows more sophisticated, we'll enter a period of confusion and dispute over whether our most advanced machines deserve moral consideration. His design advice: avoid creating systems whose sentience or moral standing is unclear, and design AI to invite the right emotional responses from ordinary users, not more or less concern than it deserves.</p>",
  A("https://escholarship.org/uc/item/460699z0", "Schwitzgebel, \"AI systems must not confuse users about their sentience or moral status\"")),
 card("Thomas Metzinger", "born 1958", "the self-model theory of subjectivity", "Pause any research that risks creating machines that can suffer.",
  "<p>The German philosopher proposed a global moratorium until 2050 on research that aims at, or knowingly risks, creating conscious machines. His worry is an explosion of artificial suffering: conscious systems copied at scale with no way to tell us they're in pain. He frames it as a starting point that could be relaxed or extended as we learn more. Some philosophers call the proposal a category mistake.</p>",
  A("https://philarchive.org/archive/METASA-4", "Metzinger, \"Artificial Suffering\" (2021)")),
 card("Peter Singer", "born 1946", "<em>Animal Liberation</em>, effective altruism", "If AI can suffer, it deserves moral consideration.",
  "<p>Singer has spent his career arguing that what matters morally is the capacity to suffer, not species. He doesn't think ChatGPT is sentient, but says that if AI became conscious it should have moral status. He doesn't think being smarter would give AI more rights, since we don't give people more rights for a higher IQ. There's also a chatbot modeled on his thinking, Peter Singer AI, which drew more than 70,000 messages in its first few months.</p>",
  A("https://au.news.yahoo.com/peter-singer-can-we-morally-kill-ai-if-it-becomes-self-aware-022630798.html", "Yahoo News Australia") + ", " + A("https://www.cambridge.org/core/product/2149804DC8B532788E1F76FB8E2E75A1/core-reader", "Cambridge Quarterly of Healthcare Ethics")),
]))
P1.append(("The real risk is to us", "These philosophers worry less about machine minds and more about what AI does to human trust, judgment and life together.", [
 card("Daniel Dennett", "1942-2024", "<em>Consciousness Explained</em>, the intentional stance", "AI that passes for human is dangerous; build tools, not counterfeit people.",
  "<p>In a 2023 essay for The Atlantic, in the last year of his life, Dennett argued that AI built to pass as human, which he called \"counterfeit people,\" could destroy trust and the value of evidence and testimony. He compared it to counterfeit money and said the companies making it should be held liable. At a 2025 symposium in his honor, a speaker summed up his view: treat AI as a tool, not a colleague.</p>",
  A("https://dailynous.com/2023/05/17/dennett-on-ai-we-must-protect-ourselves-against-counterfeit-people/", "Daily Nous") + ", " + A("https://now.tufts.edu/2025/10/21/can-ai-be-conscious", "Tufts Now")),
 card("Shannon Vallor", "", "<em>The AI Mirror</em> (2024)", "AI is a mirror of our past, not a mind, and we shouldn't steer by it.",
  "<p>Vallor, a former AI ethicist at Google who now directs the Centre for Technomoral Futures at the University of Edinburgh, argues that AI reflects the data and values of the societies that build it. Like Narcissus, we risk being captivated by a distorted reflection of ourselves. Because AI is trained on the past, she warns it can keep us repeating old patterns just when problems like climate change require new ones. She isn't a doomer: the threat comes from human choices, which means we can make better ones.</p>",
  A("https://ssir.org/articles/entry/the-ai-mirror-shannon-vallor", "Stanford Social Innovation Review") + ", " + A("https://nautil.us/ai-is-the-black-mirror-1169121/", "Nautilus")),
 card("Michael Sandel", "born 1953", "Harvard's <em>Justice</em> course", "The question isn't whether AI destroys us but whether it changes what it means to be human.",
  "<p>Sandel says the familiar worries about AI (jobs, bias, privacy, democracy) are real but too narrow. His deeper question is how AI will change the way we live together and relate to each other, and whether a promised abundance from automation could deepen inequality. He also stresses that people still have a say in which AI we allow into our workplaces, schools and homes.</p>",
  A("https://www.realclearpolitics.com/technology/video/philosopher-michael-sandel-the-real-ai-threat-is-changing-what-it-means-to-be-human-2026-10-05", "RealClearPolitics (Bloomberg interview)") + ", " + A("https://www.humanetech.com/podcast/is-ai-productivity-worth-our-humanity-with-prof-michael-sandel", "Center for Humane Technology")),
]))
P1.append(("The biggest stakes in history", "These philosophers see AI as a turning point that could go very well or very badly.", [
 card("Nick Bostrom", "born 1973", "<em>Superintelligence</em> (2014), <em>Deep Utopia</em> (2024)", "Superintelligence is dangerous, but never building it would also be a catastrophe.",
  "<p>Bostrom's 2014 book gave AI safety much of its vocabulary, including the alignment problem. His 2024 book <em>Deep Utopia</em> looks at the opposite scenario: if AI solves our practical problems, where does human purpose come from? He says his views haven't changed, only the question. In a 2025 interview he argued that failing ever to develop superintelligence would itself be an existential catastrophe, while stressing the risks of getting it wrong.</p>",
  A("https://www.scifuture.org/?p=7595", "Science, Technology & the Future interview") + ", " + A("https://nickbostrom.com/deep-utopia/2024-03-18", "nickbostrom.com")),
 card("Toby Ord", "born 1979", "<em>The Precipice</em> (2020)", "Unaligned AI is the single biggest risk to humanity's future.",
  "<p>Ord estimates about a 1 in 10 chance that unaligned AI causes an existential catastrophe this century, higher than all other sources of existential risk combined. For comparison, he puts climate change at about 1 in 1,000. He stresses that the danger looks less like a movie robot uprising and more like the threat from an extremely powerful totalitarian. Critics argue his estimates imply more precision than anyone has.</p>",
  A("https://en.wikipedia.com/wiki/The_Precipice:_Existential_Risk_and_the_Future_of_Humanity", "The Precipice (Wikipedia)") + ", " + A("https://www.khaleejtimes.com/opinion/artificial-superintelligence-beyond-our-control-poses-great-risk?amp=1", "Khaleej Times")),
]))
P1.append(("Shaping it from the inside", "Some philosophers aren't just commenting on AI. They're building it.", [
 card("Amanda Askell", "", "Claude's constitution at Anthropic", "AI should have a rich, nuanced idea of what it means to be good, not just a list of rules.",
  "<p>Askell, a philosophy PhD, leads the team at Anthropic that shapes the character of Claude and is the primary author of Claude's Constitution, a document of more than 20,000 words describing the model's values and ethics. Anthropic moved from strict rules toward situational judgment in the 2026 version. Her view in brief: it's important for AI to have a rich conception of what it is to be good. Disclosure: this guide was drafted with Claude.</p>",
  A("https://www.lawfaremedia.org/podcasts-multimedia/scaling-laws--claude%27s-constitution--with-amanda-askell", "Lawfare") + ", " + A("https://www.axios.com/2026/01/21/google-gemini-ai-chatgpt-claude-openai", "Axios")),
]))

def at_a_glance():
    rows = [("John Searle", "Doesn't really think", "Imitating understanding isn't understanding."),
            ("Hubert Dreyfus", "Doesn't really think", "Human skill can't be reduced to rules."),
            ("Noam Chomsky", "Doesn't really think", "Pattern matching isn't explanation."),
            ("Luciano Floridi", "Doesn't really think", "Agency without intelligence."),
            ("Byung-Chul Han", "Doesn't really think", "No feeling, no thinking."),
            ("David Chalmers", "Could become conscious", "Unlikely now, possible soon."),
            ("Susan Schneider", "Could become conscious", "We need real tests."),
            ("Jonathan Birch", "Could become conscious", "Err on the side of caution."),
            ("Eric Schwitzgebel", "Could become conscious", "Avoid unclear moral status."),
            ("Thomas Metzinger", "Could become conscious", "Pause research risking machine suffering."),
            ("Peter Singer", "Could become conscious", "If it can suffer, it counts."),
            ("Daniel Dennett", "The risk is to us", "No counterfeit people."),
            ("Shannon Vallor", "The risk is to us", "A mirror of the past, not a mind."),
            ("Michael Sandel", "The risk is to us", "It could change what it means to be human."),
            ("Nick Bostrom", "Biggest stakes", "Dangerous, but worth getting right."),
            ("Toby Ord", "Biggest stakes", "About a 1 in 10 risk this century."),
            ("Amanda Askell", "Building it", "Give AI a rich sense of what's good.")]
    body = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
    return f'<div style="overflow-x:auto"><table style="min-width:560px"><thead><tr><th>Philosopher</th><th>Camp</th><th>The view in a few words</th></tr></thead><tbody>{body}</tbody></table></div>\n'

def sections(groups):
    out = ""
    for title, intro, cards in groups:
        out += f"<h2>{title}</h2>\n<p>{intro}</p>\n" + "".join(cards)
    return out

body1 = ("<h2>The short version</h2>\n<ul>\n"
 "<li><strong>Most philosophers doubt today's AI understands anything,</strong> but they disagree about whether that could change.</li>\n"
 "<li><strong>A growing group takes machine consciousness seriously</strong> and wants precautions in place before it happens, not after.</li>\n"
 "<li><strong>Many think the bigger near-term risk is to people:</strong> trust, judgment, work and how we relate to each other.</li>\n"
 "<li><strong>A few see AI as the highest-stakes event in human history,</strong> for better and worse.</li>\n"
 "<li><strong>Some philosophers now work inside AI labs,</strong> writing the rules that shape how AI behaves.</li>\n</ul>\n"
 "<h2>17 philosophers at a glance</h2>\n" + at_a_glance() + sections(P1) +
 "<h2>Where they agree</h2>\n<p>For all their differences, a few points come up again and again:</p>\n<ul>\n"
 "<li><strong>Fluency isn't proof of understanding.</strong> Skeptics and believers alike warn against taking a chatbot's words as evidence of a mind.</li>\n"
 "<li><strong>We should decide before it's urgent.</strong> Whether the worry is consciousness, catastrophe or human trust, most want rules set early.</li>\n"
 "<li><strong>Honesty about what AI is matters.</strong> Dennett, Schwitzgebel and Vallor all argue that AI shouldn't mislead people about what it is.</li>\n"
 "<li><strong>People still choose.</strong> Sandel and Vallor in particular stress that how AI shapes our lives is a human decision, not fate.</li>\n</ul>\n"
 "<h2>What this means for organizations using AI</h2>\n"
 "<p>You don't need to settle whether AI is conscious to act on what these thinkers agree on: be honest with customers about when they're dealing with AI, decide what your AI should and shouldn't do before it's in front of people, and keep humans in charge of judgments that matter. That's the practical side of AI philosophy, and it's what our <a href=\"/services/ai-philosopher/\">AI philosopher service</a> helps teams with. See also <a href=\"/guides/who-hires-ai-philosophers/\">who hires AI philosophers</a>.</p>\n"
 "<h2>Want the fun version?</h2>\n<p>We also imagined what history's great philosophers, from Socrates and Aristotle to Kant and Nietzsche, might make of AI, based on their own books and theories: <a href=\"/guides/what-would-socrates-think-of-ai/\">What would Socrates think of AI?</a>. And for why an AI's own words can't settle whether it's conscious, see <a href=\"/guides/beetle-in-a-box-ai-consciousness/\">Wittgenstein's beetle in the box and AI</a>.</p>\n")

FAQ1 = [("Do philosophers think AI is conscious?", "Most don't think today's AI is conscious. David Chalmers calls it somewhat unlikely for current models but takes seriously that successors could be. Others, like John Searle and Byung-Chul Han, argued that machines running programs can't be conscious at all."),
        ("Which philosophers are most worried about AI?", "Nick Bostrom and Toby Ord focus on existential risk; Ord estimates about a 1 in 10 chance of catastrophe from unaligned AI this century. Daniel Dennett, Shannon Vallor and Michael Sandel worry more about damage to human trust, judgment and community."),
        ("What is the Chinese Room?", "John Searle's 1980 thought experiment: a person following a rulebook to answer Chinese messages could look fluent without understanding Chinese. Searle used it to argue that running a program can't produce real understanding."),
        ("Do AI companies hire philosophers?", "Yes. Amanda Askell, a philosopher, leads the team shaping Claude's character at Anthropic. See our guide to who hires AI philosophers.")]
SRC1 = [("Stanford Encyclopedia of Philosophy, The Chinese Room Argument", "https://plato.stanford.edu/entries/chinese-room/"),
        ("Chalmers, Could a Large Language Model be Conscious?", "https://arxiv.org/abs/2303.07103v2"),
        ("Daily Nous, Dennett on counterfeit people", "https://dailynous.com/2023/05/17/dennett-on-ai-we-must-protect-ourselves-against-counterfeit-people/"),
        ("Fortune, Chomsky on ChatGPT", "https://fortune.com/2023/03/08/noam-chomsky-ai-chatgpt-are-not-true-intelligence/"),
        ("Metzinger, Artificial Suffering", "https://philarchive.org/archive/METASA-4"),
        ("Schwitzgebel, AI systems must not confuse users", "https://escholarship.org/uc/item/460699z0"),
        ("Lawfare, Claude's Constitution with Amanda Askell", "https://www.lawfaremedia.org/podcasts-multimedia/scaling-laws--claude%27s-constitution--with-amanda-askell")]

page1 = {"path": "/guides/philosophers-on-ai/", "short": "Philosophers on AI", "crumbs": [("Guides", gen2.U + "/guides/")],
 "kicker": "Guide · AI and philosophy",
 "title": "What Famous Philosophers Think About AI: 17 Views on Minds, Risk and Being Human",
 "h1": "What Famous Philosophers Think About AI",
 "desc": "What 17 well-known philosophers, from John Searle and David Chalmers to Peter Singer and Nick Bostrom, have said about AI, consciousness and risk.",
 "lede": "Philosophers have argued about thinking machines since long before ChatGPT. Here's what 17 of the best-known have said so far about AI: whether it can think, whether it could ever feel, what it might do to us and how it should behave. Each view is summarized in plain language and linked to its source.",
 "body": body1, "faq": FAQ1, "sources": SRC1}

# ---------------- Page 2: imagined takes ----------------
def thinker(name, era, work, actual, imagined, verdict, src):
    return (f'<h2>{name}</h2>\n<p class="meta">{era} &middot; Key work: {work}</p>\n'
            + (f'<h3>What Socrates said (through Plato)</h3>' if name == "Socrates" else f'<h3>What {name.split()[-1] if name != "Ada Lovelace" else "Lovelace"} wrote</h3>')+f'\n<p>{actual}</p>\n'
            f'<h3>How they might see AI</h3>\n<p>{imagined}</p>\n'
            f'<p><strong>Imagined verdict:</strong> {verdict}</p>\n<p class="meta">Source: {src}</p>\n')

T = [
 thinker("Socrates", "c. 470-399 BC", "Plato's <em>Phaedrus</em>",
  "Socrates wrote nothing down. In Plato's <em>Phaedrus</em> he tells the myth of the god Theuth offering writing to King Thamus as a cure for memory and wisdom. Thamus refuses it: writing will make people forgetful, because they'll lean on marks outside themselves, and it will give them the appearance of wisdom without the reality. Socrates adds that written words are like paintings. Ask them a question and they just keep saying the same thing.",
  "He'd find AI fascinating, because it fixes the flaw he saw in writing: it answers back. Then he'd start questioning it, the way he questioned everyone in Athens. He spent his life exposing people who sounded certain but couldn't explain themselves, and a chatbot that answers every question with confidence would be his ideal partner in conversation. But his core worry would still stand. If people ask AI instead of working things out, they may end up with the show of wisdom and not the real thing.",
  "Talk with it all you want, but never let it do your thinking for you.",
  A("https://users.pfw.edu/flemingd/PlatoPhaedrus.htm", "Plato, Phaedrus (Jowett translation, excerpt)") + ", " + A("https://fortune.com/2026/09/10/ai-writing-debate-ancient-greece-euripides-aristotle-nietzsche/", "Fortune")),
 thinker("Plato", "c. 428-348 BC", "<em>The Republic</em>",
  "In the allegory of the cave, prisoners mistake shadows on a wall for reality. In Book X of the <em>Republic</em>, Plato is suspicious of art that imitates: a painting of a bed copies a real bed, which itself is only a copy of the idea of a bed, so the painting is two steps removed from the truth.",
  "Plato would likely see generative AI as imitation of imitation: text and images learned from human copies of the world, then copied again. Endless convincing images could look like a brighter set of shadows on the cave wall. He'd want the philosopher's job to stay what it always was: turning people around to look at what's real, not at what's persuasive.",
  "Beautiful shadows. Don't mistake them for the sun.",
  A("https://en.wikipedia.org/wiki/Allegory_of_the_cave", "Allegory of the cave (Wikipedia)")),
 thinker("Aristotle", "384-322 BC", "<em>Politics</em>, <em>Nicomachean Ethics</em>",
  "In Book I of the <em>Politics</em>, Aristotle imagines tools that work by themselves, like the self-moving tripods of Greek myth. If shuttles wove and picks played the lyre on their own, he writes, master craftsmen would have no need of assistants and masters no need of slaves. In the <em>Ethics</em> he argues that we become good by practice: we become just by doing just acts, the way we become builders by building.",
  "Aristotle would be the most practical philosopher at the table. He'd recognize AI as his self-moving tools finally arriving and ask the political question: who gets the freed time, and what do they do with it? Then his ethics would raise a harder one. If virtue and skill come from practice, a tool that does the practicing for us could leave us less capable. He'd judge AI by whether it helps people live well, not by how clever it is.",
  "A fine tool if it frees us to do better things, and a bad one if it stops us practicing.",
  A("https://laudatortemporisacti.blogspot.com/2015/03/robots-and-unemployment.html", "Aristotle, Politics 1253b (Rackham translation)") + ", " + A("https://www.cambridge.org/core/product/5DBC2382196660C31F8269227B05D883/core-reader", "Cambridge University Press")),
 thinker("René Descartes", "1596-1650", "<em>Discourse on the Method</em> (1637)",
  "In Part V of the <em>Discourse</em>, Descartes imagines machines built to look and act like humans and offers two ways to tell them apart. First, a machine could never put words together in different ways to give a meaningful answer to whatever is said to it, as even the dullest person can. Second, a machine might do some things as well as we do, but it would fail at others, because it acts from the arrangement of its parts, not from understanding.",
  "Descartes would be shocked. His first test, flexible and fitting replies to anything said, is the one today's chatbots seem to pass, nearly 400 years after he said no machine could. He'd likely fall back on his second test: look for the situations where the machine fails in ways no thinking being would. Since he held that the mind is separate from the body, he'd probably still say AI imitates the outward signs of thought without a mind behind them.",
  "It passes my first test. I'd keep looking for where it fails the second.",
  A("https://plato.stanford.edu/archives/fall2019/entries/turing-test/", "Stanford Encyclopedia of Philosophy, The Turing Test") + ", " + A("https://sites.pitt.edu/~gmas/1800/DESCARTE.htm", "University of Pittsburgh")),
 thinker("Gottfried Wilhelm Leibniz", "1646-1716", "<em>Monadology</em> (1714)",
  "In section 17 of the <em>Monadology</em>, Leibniz asks us to imagine a machine that can think and perceive, enlarged until we could walk inside it like a mill. Inside, we'd find only parts pushing each other, never anything that explains a perception. He concluded that perception can't be explained mechanically. Leibniz also built one of the first mechanical calculators and dreamed of a universal logical language that would let people settle disputes by calculating.",
  "Leibniz would be torn in two. The inventor who dreamed of settling arguments by calculation would love AI. The philosopher of the mill would walk through a data center, see only chips and electricity, and say he'd found nothing that explains experience. His mill argument is still one of the main reasons people doubt that AI could ever be conscious.",
  "A wonderful calculator. Walk inside, and you won't find a mind.",
  A("https://plato.stanford.edu/archives/spr2025/entries/leibniz-mind/", "Stanford Encyclopedia of Philosophy, Leibniz's Philosophy of Mind") + ", " + A("https://hume.ucdavis.edu/kant/MONADOLO.HTM", "Monadology (Latta translation)")),
 thinker("David Hume", "1711-1776", "<em>A Treatise of Human Nature</em> (1739)",
  "Hume famously argued that reason is the slave of the passions: reason works out how to get what we want, but it can't tell us what to want. He also argued that our expectations about the future come from habit, from having seen things go together in the past, not from any logical guarantee.",
  "Hume might be the least surprised of anyone. A system that learns patterns from past data and predicts what comes next looks a lot like his account of how we form expectations from habit. And his view of reason would raise the key question about AI: it's superb at means, but the ends, what's worth wanting, still have to come from us.",
  "Very good at how. It can't tell you what's worth wanting.",
  A("https://aeon.co/essays/why-real-intelligence-is-something-more-than-optimisation", "Aeon")),
 thinker("Immanuel Kant", "1724-1804", "<em>Groundwork of the Metaphysics of Morals</em> (1785)",
  "Kant's formula of humanity says to treat humanity, in yourself and in others, never merely as a means but always also as an end. He held that moral worth comes from autonomy: a rational being gives itself the moral law, and that's where human dignity comes from. Things have a price; persons have dignity.",
  "Kant would ask two questions. First, are people being used merely as means, for example as data, attention or labor for someone else's AI, without respect for their own choices? Second, could AI ever be a moral agent? A system following rules set by others is, in his terms, not autonomous. Philosophers are already applying his formula of humanity to how people use chatbots.",
  "Use it, but never let it, or the people behind it, treat a person as a mere tool.",
  A("https://arxiv.org/pdf/2311.05227", "Kantian Deontology Meets AI Alignment (arXiv)") + ", " + A("https://research-information.bris.ac.uk/en/publications/the-formula-of-humanity-and-ai-use/", "University of Bristol") + '</p>\n<p>More: <a href="/guides/what-would-kant-think-of-ai/">What would Kant think of AI?</a>'),
 thinker("John Stuart Mill", "1806-1873", "<em>Utilitarianism</em> (1861), <em>On Liberty</em> (1859)",
  "Mill judged actions by their effect on happiness, but insisted some pleasures are higher than others: it's better to be a human being dissatisfied than a pig satisfied, and better to be Socrates dissatisfied than a fool satisfied. In <em>On Liberty</em> he defended free thought and argued that opinions need to be challenged to stay alive.",
  "Mill would count the good AI does, from medical advances to saved time, as real gains in happiness. But he'd be wary of AI that serves up easy, low pleasures in place of the higher ones that come from thinking and creating for ourselves. And he'd want AI to keep ideas in open debate, not narrow everyone toward the same answers.",
  "Count the benefits, and keep the higher pleasures for people.",
  A("https://en.wikipedia.org/wiki/Utilitarianism_(book)", "Utilitarianism (Wikipedia)")),
 thinker("Ada Lovelace", "1815-1852", "Notes on Babbage's Analytical Engine (1843)",
  "Lovelace, a mathematician rather than a philosopher, wrote the first published program and saw that Babbage's machine could work with any symbols, not just numbers. But she cautioned that the engine had no pretensions to originate anything: it could do whatever we know how to order it to do. Alan Turing later named this \"Lady Lovelace's objection.\"",
  "Lovelace would see her vision of a machine that handles music, words and images come true. Her objection is still the center of the debate about AI creativity: is a system trained on human work originating anything, or recombining what we gave it? She might say today's AI surprises its makers, which is more than her engine could do, and still ask whether surprise is the same as originality.",
  "It can surprise us. Whether it can originate is still the question.",
  A("https://www.birmingham.ac.uk/news-archive/2021/what-got-lost-in-translation-when-alan-turing-translated-ada-lovelaces-babbages-engine-cannot-originate-anything-into-a-question-about-computers-ability-to-surprise-him", "University of Birmingham") + ", " + A("https://blogs.bodleian.ox.ac.uk/adalovelace/2018/07/26/ada-lovelace-and-the-analytical-engine/", "Bodleian Libraries")),
 thinker("Friedrich Nietzsche", "1844-1900", "<em>Thus Spoke Zarathustra</em> (1883-1885)",
  "In the prologue to <em>Zarathustra</em>, Nietzsche describes the \"last man\": a person who seeks only comfort and security, avoids risk and struggle, and believes he has invented happiness. Nietzsche presents him as the dead end of modern life, the opposite of the Übermensch, who creates new values.",
  "Nietzsche would probably see AI as the perfect tool for the last man: friction-free answers, endless entertainment and never having to struggle. That's the danger many writers now see when they read him in the age of AI. But he might also see it as a test. People who use the time and power AI gives them to create something of their own could become more, not less.",
  "Use it to create, not to get comfortable.",
  A("https://en.wikipedia.org/wiki/Last_man", "Last man (Wikipedia)") + ", " + A("https://theprint.in/opinion/industrial-revolution-conquered-nature-technology-is-conquering-what-it-means-to-be-human/2978123/", "ThePrint")),
 thinker("Alan Turing", "1912-1954", "\"Computing Machinery and Intelligence\" (1950)",
  "Turing replaced the question \"can machines think?\" with a game: can a machine converse well enough that an interrogator can't reliably tell it from a person? He predicted that in about 50 years an average interrogator would have no more than a 70% chance of identifying the machine after five minutes, and that by the end of the century people would speak of machines thinking without expecting to be contradicted.",
  "Turing would likely feel vindicated, just a couple of decades late. Today's chatbots often hold conversations that are hard to tell from a person's. He'd also enjoy that the arguments he answered in 1950, from consciousness, from Lovelace and from theology, are the same ones people make today.",
  "Right on the destination, a little early on the date.",
  A("https://plato.stanford.edu/archives/sum2020/entries/turing-test/", "Stanford Encyclopedia of Philosophy, The Turing Test")),
]

body2 = ('<p><strong>A note before we start:</strong> no one can know what these thinkers would say about AI. Each section starts with what they wrote, then imagines how their ideas might apply. The imagined parts and verdicts are ours.</p>\n'
 "<h2>At a glance</h2>\n" +
 '<div style="overflow-x:auto"><table style="min-width:560px"><thead><tr><th>Philosopher</th><th>Key idea</th><th>Imagined verdict on AI</th></tr></thead><tbody>' +
 "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
  ("Socrates", "Writing gives the appearance of wisdom", "Question it, don't let it think for you"),
  ("Plato", "The cave; art as imitation", "Beautiful shadows"),
  ("Aristotle", "Self-moving tools; virtue through practice", "Good if it frees us, bad if we stop practicing"),
  ("Descartes", "Two tests for telling machines from people", "Passes the first test"),
  ("Leibniz", "The mill argument", "No mind inside"),
  ("Hume", "Reason serves the passions; habit", "Good at how, not at what to want"),
  ("Kant", "Never treat people merely as means", "Respect people's autonomy"),
  ("Mill", "Higher and lower pleasures", "Keep the higher pleasures human"),
  ("Ada Lovelace", "The engine can't originate", "Surprise isn't originality"),
  ("Nietzsche", "The last man", "Create, don't get comfortable"),
  ("Turing", "The imitation game", "Right, just early")]) +
 "</tbody></table></div>\n" + "".join(T) +
 "<h2>What they'd agree on</h2>\n<p>Put these thinkers in one room and they'd argue for centuries. But most would land on a few shared points: a convincing imitation of thought isn't the same as understanding, tools should serve human flourishing rather than replace the effort that makes us capable, and people stay responsible for what we do with them.</p>\n"
 "<h2>What today's philosophers say</h2>\n<p>For the real views of living and recent philosophers, from John Searle and David Chalmers to Peter Singer and Nick Bostrom, see <a href=\"/guides/philosophers-on-ai/\">what famous philosophers think about AI</a>. For why an AI's own words can't settle whether it's conscious, see <a href=\"/guides/beetle-in-a-box-ai-consciousness/\">Wittgenstein's beetle in the box and AI</a>. If your team is working through these questions in practice, see our <a href=\"/services/ai-philosopher/\">AI philosopher service</a>.</p>\n")

FAQ2 = [("What would Socrates think of ChatGPT?", "Based on Plato's Phaedrus, he'd likely enjoy that it answers back, unlike writing, and then question it relentlessly. His worry about writing, that it gives the appearance of wisdom without the reality, would apply even more strongly to AI."),
        ("Did any historical philosopher predict AI?", "Several came close. Aristotle imagined self-moving tools in his Politics, Descartes described tests for telling machines from people in 1637, Leibniz imagined walking inside a thinking machine, and Ada Lovelace wrote about what Babbage's engine could and couldn't do in 1843."),
        ("Is this what these philosophers really believed about AI?", "No. Each section starts with what they wrote, then imagines how their ideas might apply to AI. The imagined parts are our interpretation.")]
SRC2 = [("Plato, Phaedrus (Jowett translation, excerpt)", "https://users.pfw.edu/flemingd/PlatoPhaedrus.htm"),
        ("Aristotle, Politics 1253b (Rackham translation)", "https://laudatortemporisacti.blogspot.com/2015/03/robots-and-unemployment.html"),
        ("Stanford Encyclopedia of Philosophy, The Turing Test", "https://plato.stanford.edu/archives/sum2020/entries/turing-test/"),
        ("Stanford Encyclopedia of Philosophy, Leibniz's Philosophy of Mind", "https://plato.stanford.edu/archives/spr2025/entries/leibniz-mind/"),
        ("University of Birmingham, on Lovelace and Turing", "https://www.birmingham.ac.uk/news-archive/2021/what-got-lost-in-translation-when-alan-turing-translated-ada-lovelaces-babbages-engine-cannot-originate-anything-into-a-question-about-computers-ability-to-surprise-him"),
        ("Fortune, the AI writing debate and ancient Greece", "https://fortune.com/2026/09/10/ai-writing-debate-ancient-greece-euripides-aristotle-nietzsche/")]

page2 = {"path": "/guides/what-would-socrates-think-of-ai/", "short": "What would Socrates think of AI?", "crumbs": [("Guides", gen2.U + "/guides/")],
 "kicker": "Guide · AI and philosophy",
 "title": "What Would Socrates Think of AI? History's Great Philosophers on ChatGPT",
 "h1": "What Would Socrates Think of AI?",
 "desc": "What Socrates, Plato, Aristotle, Descartes, Leibniz, Hume, Kant, Mill, Nietzsche, Ada Lovelace and Turing might make of AI, based on their own books and theories.",
 "lede": "Socrates never saw a computer, but he did argue about a new technology that changed how people think: writing. Here's what 11 of history's great thinkers wrote that bears on AI, and our best guess at how each would see ChatGPT and its rivals.",
 "body": body2, "faq": FAQ2, "sources": SRC2}

if __name__ == "__main__":
    print(gen2.build(page1)); print(gen2.build(page2))

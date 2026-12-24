"""Build /guides/literary-prizes-ai/ (2026 literary prize AI allegations tracker). States only what's documented. Never says anyone used AI."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import gen2
from gen2 import build
gen2.DATE, gen2.NICE = "2026-12-24", "December 24, 2026"

def A(u, t):
    return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'

# Sources (all checked Dec 24, 2026)
CW_FOUND = "https://commonwealthfoundation.com/?p=40382"
CW_BRITTLE = "https://brittlepaper.com/2026/06/commonwealth-short-story-prize-clears-regional-winners-of-ai-use-following-month-long-review/"
CW_TOI = "https://www.inkl.com/news/ai-storm-engulfs-commonwealth-fiction-prize-after-winners-accused-of-using-bots"
CW_WIN = "https://scroll.in/article/1093955/scroll_in"
CW_RI = "https://repeatingislands.com/?p=4130"
CW_DELAY = "https://www.monitor.co.ug/uganda/lifestyle/reviews-profiles/commonwealth-short-story-prize-delayed-amid-ai-writing-controversy-5626606"
GON_PT = "https://www.plagiarismtoday.com/2026/09/28/author-dropped-from-literary-prize-over-ai-allegations/"
GON_DEX = "https://www.dexerto.com/entertainment/bestselling-novel-removed-from-frances-biggest-literary-prize-over-claims-ai-wrote-it-3413217/"
GON_TNW = "https://thenextweb.com/news/goncourt-drops-orelien-novel-ai-claims"
GON_AFP = "https://macaubusiness.com/frances-top-literary-prize-winner-touts-using-ai/"
CAINE_AP = "https://ny1.com/nyc/all-boroughs/ap-top-news/2026/11/12/caine-prize-clears-zimbabwean-author-of-ai-writing-allegations-and-adds-new-rules"
CAINE_CNN = "https://keyt.com/news/national-world/cnn-world/2026/11/29/an-impossible-argument-to-win-what-its-like-to-be-told-ai-wrote-your-story/"
CAINE_NATION = "https://nation.africa/kenya/life-and-style/-not-ai-caine-prize-2026-winner-will-not-lose-his-sh1-7m-prize-after-probe-5668250"
CAINE_BBC = "https://clubofmozambique.com/news/zimbabwean-author-denies-using-ai-to-write-award-winning-story/"
CBC_CP = "https://lethbridgeherald.com/entertainment/entertainment-news/2026/12/04/cbc-literary-prize-dispute-sparks-another-debate-over-ai-allegations/"
CBC_HUB = "https://thehub.ca/2026/12/11/pangram-the-pitiless-cbcs-ai-controversy-reveals-the-real-problem-with-canlit/"
CBC_ORIG = "https://originality.ai/blog/winning-cbc-pen-entries-study"
CBC_IH = "https://www.insidehook.com/tech/case-against-pangram-ai-detection-software-works"
RC = "https://unidivers.fr/gab-bacon-volant-poeme-ia-francis-ouellette-radio-canada/"
PANG_FP = "https://pasqualepillitteri.it/en/news/42195/pangram-ai-detector-errors-ceo"
IDEALENS = "https://arxiv.org/pdf/2610.06778"

body = f"""
<div class="out"><p><strong>Short answer:</strong> In 2026, winning entries at the Commonwealth Short Story Prize, the Caine Prize and the CBC Literary Prizes were publicly accused of being AI-written, mostly after people ran them through the detector Pangram. France's Prix Goncourt dropped a novel from its longlist over AI and plagiarism claims. The Commonwealth and Caine winners were cleared by reviews of their drafts and kept their awards. The CBC winners deny using AI. This page tracks each case, what each prize's rules now say, and what detectors can and can't show. It doesn't claim that anyone used AI unless they said so themselves.</p></div>

<h2>The 2026 cases at a glance</h2>
<table><thead><tr><th>Prize</th><th>What was alleged</th><th>Writer's response</th><th>Outcome so far</th></tr></thead><tbody>
<tr><td data-label="Prize">Commonwealth Short Story Prize (May to July)</td><td data-label="Alleged">Online critics said Jamir Nazir's regional winner "The Serpent in the Grove" and other winning stories were AI-written</td><td data-label="Response">Accused writers provided drafts and notes for review</td><td data-label="Outcome">Cleared June 22. Nazir won the overall prize June 30</td></tr>
<tr><td data-label="Prize">Prix Goncourt (September)</td><td data-label="Alleged">An X account ran passages of Thélyson Orélien's novel through Pangram and said it was almost entirely AI. Plagiarism claims followed</td><td data-label="Response">Denies using AI</td><td data-label="Outcome">Removed from the longlist September 25</td></tr>
<tr><td data-label="Prize">Caine Prize for African Writing (October to November)</td><td data-label="Alleged">The Atlantic reported Pangram flagged almost all of Simbarashe Kundizeza's "The Blue Fighter"</td><td data-label="Response">Denies using AI</td><td data-label="Outcome">Cleared November 12. Award stands</td></tr>
<tr><td data-label="Prize">CBC Literary Prizes (December)</td><td data-label="Alleged">Pangram results raised by the Discordia Review flagged Larah Luna's "A Season of Crows" and Adam Keith Johnston's "The Hydrangea"</td><td data-label="Response">Both deny using AI</td><td data-label="Outcome">CBC defends its jury process. No finding announced</td></tr>
<tr><td data-label="Prize">Prix de poésie Radio-Canada (December)</td><td data-label="Alleged">A writer revealed that a finalist poet didn't exist</td><td data-label="Response">He said he made the poem with ChatGPT</td><td data-label="Outcome">Admitted hoax. Prize money not paid</td></tr>
</tbody></table>

<h2>Commonwealth Short Story Prize</h2>
<p>Jamir Nazir of Trinidad and Tobago won the Caribbean regional prize on May 14. Within days, critics online, including Wharton professor Ethan Mollick, said the story looked AI-generated ({A(CW_TOI, "Times of India via inkl")}). Accusations spread to other regional winners.</p>
<p>The Commonwealth Foundation reviewed the cases for a month and, on June 22, cleared all the regional winners. Its statement said every winning story had been read by at least seven people ({A(CW_BRITTLE, "Brittle Paper")}; {A(CW_FOUND, "Commonwealth Foundation")}). The review looked at writers' drafts, timestamped documents, notes and outlines ({A(CW_RI, "Repeating Islands, citing The Daily Star")}). Nazir won the overall prize on June 30 ({A(CW_WIN, "Scroll")}).</p>
<p>The fallout continued. Granta ended its long partnership to publish the prize's winners ({A(CW_RI, "Repeating Islands")}), and the Foundation delayed the 2027 prize to January 2027 to review its rules ({A(CW_DELAY, "Daily Monitor")}).</p>

<h2>Prix Goncourt</h2>
<p>On September 21, the same day Thélyson Orélien's novel <em>C'était ça ou mourir</em> won the Prix du Roman Fnac, an anonymous X account called Balance ton Claude posted Pangram results saying the book was AI-generated ({A(GON_PT, "Plagiarism Today")}). Plagiarism claims about his earlier work followed. On September 25, the Académie Goncourt removed the novel from its 16-title longlist, citing analyses from researchers and journalists it considered credible ({A(GON_DEX, "Dexerto")}).</p>
<p>Orélien denies using AI and has called the allegation racially motivated ({A(GON_TNW, "The Next Web")}). He said he wrote the first draft in 2019, and French media reported other detectors scored the book as human-written ({A(GON_PT, "Plagiarism Today")}).</p>
<p>The prize ended the year with another twist. The 2026 winner, Philippe Jaenada, told France Inter he used AI three times while writing his novel, including slipping in one sentence written by ChatGPT to play with the reader and for technical research ({A(GON_AFP, "AFP via Macau Business")}).</p>

<h2>Caine Prize for African Writing</h2>
<p>Zimbabwean writer Simbarashe Kundizeza won the $10,000 Caine Prize in October for "The Blue Fighter." Days later, The Atlantic published an article by Vauhini Vara reporting that Pangram flagged almost the entire story as AI-generated ({A(CAINE_CNN, "CNN")}). Kundizeza denied it, saying the story reflected his family's life during Zimbabwe's economic turmoil ({A(CAINE_AP, "AP")}). The prize's chair, Ellah Wakatama, told the BBC she was shocked the magazine didn't wait for an investigation ({A(CAINE_BBC, "BBC via Club of Mozambique")}).</p>
<p>The Caine Prize cleared him on November 12. Its review examined draft metadata and his emails from the time he wrote the story, and it didn't use Pangram or other detectors ({A(CAINE_CNN, "CNN")}). The prize said detection tools alone aren't a reliable basis for deciding authorship, and it is adding a mandatory AI declaration for publishers and shortlisted writers from the 2027 cycle ({A(CAINE_NATION, "Daily Nation")}).</p>
<p>Several of the year's accusations targeted Black and African writers, and some publishers and writers have raised concerns about bias in who gets scrutinized ({A(CAINE_BBC, "BBC via Club of Mozambique")}).</p>

<h2>CBC Literary Prizes</h2>
<p>Larah Luna won the 2026 CBC Short Story Prize in May for "A Season of Crows," and Adam Keith Johnston won the CBC Poetry Prize on November 26 for "The Hydrangea." AI researcher Jenna Russell ran both through Pangram, which flagged them as AI-written, and the Discordia Review published the results ({A(CBC_HUB, "The Hub")}). Originality.ai later scored the story as 97% likely AI and the poem as 88% likely AI ({A(CBC_ORIG, "Originality.ai")}).</p>
<p>Both writers deny it. Luna told The Canadian Press she wrote the story herself, without AI, and Johnston said his poem came from grief over his mother's death ({A(CBC_CP, "The Canadian Press")}). CBC has defended what it calls a rigorous, two-tiered jury process ({A(CBC_HUB, "The Hub")}). After the criticism, Pangram's CEO offered a bounty on X for any confirmed false positive ({A(CBC_IH, "InsideHook")}). No finding against either writer has been announced.</p>

<h2>Prix de poésie Radio-Canada</h2>
<p>A different kind of case. On December 17, Montreal writer Francis Ouellette revealed in the Discordia Review that "Gab Bacon-Volant," an Innu poet among the five finalists, didn't exist. He said he created the poet, her photo and most of the poem with ChatGPT. Radio-Canada said the prize money won't be paid, and Innu writers criticized him for using a First Nations identity to make his point ({A(RC, "Unidivers")}).</p>

<h2>What each prize's rules say now</h2>
<table><thead><tr><th>Prize</th><th>AI rule</th></tr></thead><tbody>
<tr><td data-label="Prize">CBC Literary Prizes</td><td data-label="Rule">Rules bar AI-generated text, each shortlisted work is read by at least five established writers, and finalists sign a waiver confirming they used no AI tools ({A(CBC_CP, "The Canadian Press")})</td></tr>
<tr><td data-label="Prize">Caine Prize</td><td data-label="Rule">Mandatory AI declaration for publishers and shortlisted writers from the 2027 cycle ({A(CAINE_NATION, "Daily Nation")})</td></tr>
<tr><td data-label="Prize">Commonwealth Short Story Prize</td><td data-label="Rule">2027 prize delayed to January 2027 while rules are reviewed ({A(CW_DELAY, "Daily Monitor")})</td></tr>
<tr><td data-label="Prize">Prix Goncourt</td><td data-label="Rule">Says the prize honors literature written by people, and removed a book over AI claims ({A(GON_DEX, "Dexerto")})</td></tr>
</tbody></table>

<h2>What AI detectors can and can't show</h2>
<p>Nearly every case started with a Pangram score. Pangram is among the most accurate detectors on long prose, with about 1 false positive per 10,000 documents overall. But its error rate is higher on short passages and highest on poetry, about 1 in 1,300 poems by its own model card ({A(PANG_FP, "Pasquale Pillitteri, citing Pangram")}). It also measures whether the words look AI-written, not whose ideas they are. In the IdeaLens study, when people wrote stories from AI-generated plans, Pangram flagged 8% of them, while an idea-level detector flagged 68% ({A(IDEALENS, "IdeaLens, arXiv")}).</p>
<p>That's why the Caine and Commonwealth prizes relied on drafts, metadata and interviews instead of a score. For a side-by-side look at the tools, see <a href="/guides/ai-content-detectors/">Pangram vs. StoryScope vs. IdeaLens</a> and <a href="/guides/ai-detectors-trust/">why good writing gets flagged</a>.</p>

<h2>If you're a writer entering prizes</h2>
<ul>
<li>Keep your drafts, notes and version history. In these cases, process evidence carried more weight than any score.</li>
<li>Read each prize's AI rules and any declaration you sign. They now differ a lot.</li>
<li>If you use any AI tool, even for research or editing, check whether the prize allows it before you enter.</li>
<li>If you're accused, see <a href="/guides/falsely-accused-of-using-ai/">what to do if you're falsely accused of using AI</a>.</li>
</ul>
"""

faq = [
    ("Which literary prizes had AI allegations in 2026?", "The Commonwealth Short Story Prize, the Caine Prize for African Writing, the CBC Literary Prizes and France's Prix Goncourt all faced public AI allegations in 2026. A Radio-Canada poetry prize also shortlisted a poet whose creator later said he made the poem with ChatGPT."),
    ("What happened with the CBC Literary Prize and AI?", "In December 2026, Pangram results published by the Discordia Review flagged the winning short story by Larah Luna and the winning poem by Adam Keith Johnston as AI-written. Both writers deny using AI, CBC has defended its jury process, and no finding has been announced."),
    ("Was the Caine Prize winner cleared of using AI?", "Yes. After The Atlantic reported that Pangram flagged Simbarashe Kundizeza's winning story, the Caine Prize reviewed his draft metadata and emails without using detectors, and cleared him on November 12, 2026. His award stands."),
    ("Did the Commonwealth Short Story Prize winner use AI?", "The Commonwealth Foundation reviewed the allegations for a month and said on June 22, 2026 that it had cleared all the regional winners. Jamir Nazir's story went on to win the overall prize."),
    ("Why was a novel removed from the Prix Goncourt longlist?", "The Académie Goncourt removed Thélyson Orélien's novel in September 2026 after Pangram-based AI claims and separate plagiarism claims about his earlier work. Orélien denies using AI."),
    ("Is Pangram accurate on poetry?", "Pangram is very accurate on long prose, but its false positive rate is higher on short text and highest on poetry, about 1 in 1,300 poems by its own model card. A score alone isn't proof of who wrote something."),
    ("Do literary prizes allow AI?", "Most now bar AI-generated entries. CBC requires finalists to sign a waiver confirming they used no AI tools, and the Caine Prize is adding a mandatory AI declaration from 2027."),
]
sources = [
    ("Commonwealth Foundation: 2026 Commonwealth Short Story Prize update (June 22)", CW_FOUND),
    ("Brittle Paper: Commonwealth prize clears regional winners after month-long review", CW_BRITTLE),
    ("Times of India via inkl: AI storm engulfs Commonwealth fiction prize", CW_TOI),
    ("Scroll: Jamir Nazir wins the 2026 Commonwealth Short Story Prize", CW_WIN),
    ("Repeating Islands: Nazir wins 2026 Commonwealth prize following AI review", CW_RI),
    ("Daily Monitor: Commonwealth Short Story Prize delayed amid AI controversy", CW_DELAY),
    ("Plagiarism Today: Author dropped from literary prize over AI allegations", GON_PT),
    ("Dexerto: Goncourt drops novel over AI and plagiarism claims", GON_DEX),
    ("The Next Web: Goncourt prize drops a novel over claims AI wrote it", GON_TNW),
    ("AFP via Macau Business: France's top literary prize winner touts using AI", GON_AFP),
    ("AP via NY1: Caine Prize clears Zimbabwean author and adds new rules", CAINE_AP),
    ("CNN via KEYT: What it's like to be told AI wrote your story", CAINE_CNN),
    ("Daily Nation: Caine Prize 2026 winner will not lose his prize after probe", CAINE_NATION),
    ("BBC via Club of Mozambique: Zimbabwean author denies using AI", CAINE_BBC),
    ("The Canadian Press: CBC literary prize dispute sparks another debate over AI allegations", CBC_CP),
    ("The Hub: Pangram the pitiless (commentary)", CBC_HUB),
    ("Originality.ai: Likely AI writing in 2026 winning entries from CBC and PEN Canada", CBC_ORIG),
    ("InsideHook: A case against Pangram", CBC_IH),
    ("Unidivers: Gab Bacon-Volant and the Radio-Canada poetry prize (French)", RC),
    ("Pasquale Pillitteri: Pangram's error rates by text type", PANG_FP),
    ("IdeaLens: Detecting AI Ideas in Long-form Writing (arXiv)", IDEALENS),
]
p = dict(path="/guides/literary-prizes-ai/", short="Literary Prizes and AI",
         title="Literary Prizes and AI in 2026: Cases, Rules and Detectors",
         h1="Literary Prizes and AI in 2026: The Cases, the Rules and the Detectors", kicker="Guides · AI detection",
         desc="A tracker of 2026 literary prize AI allegations: the Commonwealth, Caine, CBC, Goncourt and Radio-Canada cases, each prize's AI rules, the writers' responses and what Pangram scores can and can't prove.",
         lede="What happened at each prize, how the writers responded, and why a detector score settled none of it.",
         body=body, faq=faq, sources=sources, crumbs=[("Guides", gen2.U + "/guides/")])
print(build(p))

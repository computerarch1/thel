#!/usr/bin/env python3
"""Build publiclectures.net/chemistry-jobs/triangle-nc/ (chemistry jobs in the Triangle)."""
import os, re, json, html

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
OUT = os.path.join(SITE, "chemistry-jobs", "triangle-nc")
URL = "https://publiclectures.net/chemistry-jobs/triangle-nc/"
CHECKED = "December 26, 2026"
CHECKED_ISO = "2026-12-26"

# BLS OEWS May 2025, SOC 19-2031 Chemists
BLS = {"Durham-Chapel Hill": (1140, 95490, 81580), "Raleigh-Cary": (740, 91560, 84150)}
emp = sum(v[0] for v in BLS.values())
avg = round(sum(v[0] * v[1] for v in BLS.values()) / emp, -2)

# type: U = university, I = industry. acc = degrees the posting asks for.
J = [
 ("UNC Chapel Hill","U","Academic Clinical Chemist","Pathology and Laboratory Medicine","Chapel Hill","2026-11-03",["PhD"],"","https://unc.peopleadmin.com/postings/330550"),
 ("UNC Chapel Hill","U","Assistant/Associate Professor, Pharmacoengineering","Biomedical Engineering, with affiliated appointments in Pharmacy or Chemistry","Chapel Hill","2026-11-18",["PhD"],"","https://unc.peopleadmin.com/postings/330300"),
 ("UNC Chapel Hill","U","Assistant Professor","Environmental Sciences and Engineering (PhD in environmental engineering or a related field such as chemistry)","Chapel Hill","2026-11-13",["PhD"],"","https://unc.peopleadmin.com/postings/330111"),
 ("UNC Chapel Hill","U","Assistant Professor, Chemical Biology and Medicinal Chemistry","Eshelman School of Pharmacy","Chapel Hill","2026-08-13",["PhD"],"$101,803 - $203,607","https://unc.peopleadmin.com/postings/329798"),
 ("UNC Chapel Hill","U","Eshelman Distinguished Postdoctoral Fellowship in Pharmaceutical Sciences","Eshelman School of Pharmacy","Chapel Hill","2026-12-02",["PhD"],"$75,000","https://unc.peopleadmin.com/postings/329546"),
 ("UNC Chapel Hill","U","Postdoctoral Research Associate, Zhang Lab","Chemical Biology and Medicinal Chemistry","Chapel Hill","2026-11-06",["PhD"],"$58,000 - $65,000","https://unc.peopleadmin.com/postings/328386"),
 ("UNC Chapel Hill","U","Postdoctoral Research Associate, Wang Lab","Center for Integrative Chemical Biology and Drug Discovery","Chapel Hill","2026-09-25",["PhD"],"$58,000 - $65,000","https://unc.peopleadmin.com/postings/326043"),
 ("UNC Chapel Hill","U","Postdoctoral Research Associate, Bachelder Lab","Pharmacoengineering and Molecular Pharmaceutics","Chapel Hill","2026-08-31",["PhD"],"","https://unc.peopleadmin.com/postings/324752"),
 ("UNC Chapel Hill","U","Postdoctoral Research Associate","Department of Chemistry","Chapel Hill","2026-07-21",["PhD"],"","https://unc.peopleadmin.com/postings/322774"),
 ("NC State","U","Assistant Professor","Textile Engineering, Chemistry and Science","Raleigh","2026-12-17",["PhD"],"","https://jobs.ncsu.edu/postings/238644"),
 ("NC State","U","Postdoctoral Research Scholar, Zhang Lab","Molecular Biomedical Sciences","Raleigh","2026-09-17",["PhD"],"$60,000 - $70,000","https://jobs.ncsu.edu/postings/235112"),
 ("NC State","U","Postdoctoral Research Scholar","Chemical and Biomolecular Engineering","Raleigh","2026-08-28",["PhD"],"$61,000 - $64,000","https://jobs.ncsu.edu/postings/234320"),
 ("Duke University","U","Postdoctoral Associate","Department of Biochemistry","Durham","2026-12-24",["PhD"],"","https://careers.duke.edu/job/Durham-Postdoctoral-Associate-NC-27710/1453800300/"),
 ("Duke University","U","Research Technician II","Nicholas School of the Environment","Durham","2026-12-02",["BS"],"$20.65 - $29.43 an hour","https://careers.duke.edu/job/Durham-Research-Technician-II-NC-27710/1455096900/"),
 ("Duke University","U","Research Technician II","Hematologic Malignancies and Cellular Therapy","Durham","2026-11-29",["BS"],"$20.65 - $29.43 an hour","https://careers.duke.edu/job/Durham-Research-Technician-II-NC-27710/1406267000/"),
 ("Duke University","U","Research Technician II, Franks Lab","Department of Neurobiology","Durham","2026-12-18",["BS"],"$20.65 - $29.43 an hour","https://careers.duke.edu/job/Durham-Research-Technician-II%2C-Franks-Lab-NC-27710/1459814600/"),
 ("Eurofins","I","Materials Science Analyst, TEM","BS or MS in materials science, chemistry, physics or related; evening shift","Raleigh","2026-12-18",["BS","MS"],"","https://jobs.smartrecruiters.com/Eurofins/744000167810749-materials-science-analyst-tem"),
 ("Eurofins","I","QC Associate, TOC Testing Group Leader (Fri-Mon)","Bachelor's in a scientific field; TOC and conductivity testing","Holly Springs","2026-12-02",["BS"],"","https://jobs.smartrecruiters.com/Eurofins/744000164897610"),
 ("Eurofins","I","QC Associate, TOC Testing Group Leader (Weekends)","Bachelor's in a scientific field; TOC and conductivity testing","Holly Springs","2026-11-18",["BS"],"","https://jobs.smartrecruiters.com/Eurofins/744000162385460"),
 ("Eurofins","I","QC Associate, Water Quality Testing (Weekends)","Bachelor's in a scientific field; TOC and conductivity testing preferred","Holly Springs","2026-12-01",["BS"],"","https://jobs.smartrecruiters.com/Eurofins/744000164554849"),
]
jobs = [dict(co=a, ty=b, t=c, d=d, c=e, p=f, acc=g, s=h, u=i) for a, b, c, d, e, f, g, h, i in J]
jobs.sort(key=lambda x: x["p"], reverse=True)
n = len(jobs)
n_emp = len({j["co"] for j in jobs})
n_phd = sum("PhD" in j["acc"] for j in jobs)
n_pay = sum(bool(j["s"]) for j in jobs)

title = "Chemistry Jobs in the Triangle: Durham, Chapel Hill and Raleigh"
desc = f"{n} open chemistry jobs in Durham, Chapel Hill and Raleigh, from PhD faculty and postdoc roles to bachelor's lab jobs, with salary where posted. Average chemist pay in the Triangle is about ${avg:,.0f}."

style = re.search(r"<style>(.*?)</style>", open(os.path.join(SITE, "about", "index.html")).read(), re.S).group(1)
style += """
.stats{flex-wrap:wrap}.job{display:grid;grid-template-columns:88px minmax(0,1fr) auto;gap:16px;padding:14px 0;border-bottom:1px solid var(--pl);align-items:start}
.job h3{margin:0;font-size:18px;line-height:1.3;font-weight:500}.job h3 a{text-decoration:none}.job h3 a:hover{text-decoration:underline}
.deg{display:inline-block;font-size:12px;font-weight:700;padding:1px 8px;border-radius:3px;margin-right:6px;background:var(--ink);color:var(--bg)}
.pay{font-weight:700;font-size:15px;white-space:nowrap;text-align:right}.pay small{display:block;font-weight:400;color:var(--mut);font-size:12px}
.go{display:inline-block;margin-top:6px;font-size:14px;font-weight:700}
.grp{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.grp b{font-size:13px;color:var(--mut);margin-right:2px}
.blsbox{border:1px solid var(--pl);border-radius:12px;padding:16px 18px;margin:22px 0 0;font-size:15px}.blsbox b{font-size:16px}
@media(max-width:640px){.job{grid-template-columns:64px minmax(0,1fr)}.pay{grid-column:2;text-align:left}}
"""

data = json.dumps(jobs, ensure_ascii=False)
ld = [
 {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "url": URL, "description": desc, "dateModified": CHECKED_ISO},
 {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
   {"@type": "ListItem", "position": 1, "name": "Public Lectures", "item": "https://publiclectures.net/"},
   {"@type": "ListItem", "position": 2, "name": "Triangle, NC", "item": "https://publiclectures.net/triangle-nc/"},
   {"@type": "ListItem", "position": 3, "name": "Chemistry jobs", "item": URL}]},
 {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
   {"@type": "Question", "name": "How much do chemists make in the Triangle?", "acceptedAnswer": {"@type": "Answer", "text": f"Chemists in the Durham-Chapel Hill and Raleigh-Cary metro areas average about ${avg:,.0f} a year, according to the U.S. Bureau of Labor Statistics (May 2025). The average is ${BLS['Durham-Chapel Hill'][1]:,} in Durham-Chapel Hill and ${BLS['Raleigh-Cary'][1]:,} in Raleigh-Cary."}},
   {"@type": "Question", "name": "How many chemists work in the Triangle?", "acceptedAnswer": {"@type": "Answer", "text": f"About {emp:,} chemists work in the Durham-Chapel Hill and Raleigh-Cary metro areas combined, according to the Bureau of Labor Statistics (May 2025)."}},
   {"@type": "Question", "name": "Where do these job listings come from?", "acceptedAnswer": {"@type": "Answer", "text": "Each listing comes from the employer's own careers site or university job board, and links to the official posting. We check them weekly and remove closed postings."}}]},
]
lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)

page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{URL}"><meta property="og:type" content="website">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><meta name="msvalidate.01" content="5A1E47EEA06EA72D12C96F2F3EBBB049">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;700&display=swap" rel="stylesheet"><style>{style}</style>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-6T0C1PSDCT"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','G-6T0C1PSDCT');</script>{lds}</head><body>
<div class="top"><div class="wrap"><a href="/"><b>Public Lectures</b></a><nav><a href="/triangle-nc/">Triangle talks</a><a href="/#cities">Cities</a><a href="/about/">About</a></nav></div></div>
<header><div class="wrap"><div><p style="margin:0 0 6px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;font-size:13px">Chemistry jobs · Triangle, NC</p>
<h1>Chemistry jobs in the <span>Triangle</span></h1>
<p class="lede">Open chemistry roles in Durham, Chapel Hill and Raleigh, from PhD faculty and postdoc positions to bachelor's-level lab jobs. Every listing links to the employer's official posting.</p></div>
<div class="stats"><div><b>{n}</b><small>open jobs</small></div><div><b>${avg/1000:,.0f}K</b><small>average chemist pay*</small></div><div><b>{emp:,}</b><small>chemists employed*</small></div></div></div>
<div class="wrap"><p class="note" style="margin:0;padding:0 0 18px">Checked {CHECKED}. Hiring is slow over the holidays, and companies post many lab roles in January, so check back. *Source: U.S. Bureau of Labor Statistics, May 2025, Durham-Chapel Hill and Raleigh-Cary metro areas.</p></div></header>
<div class="bar"><div class="wrap">
<div class="grp" role="group" aria-label="Degree"><b>Degree</b><button class="c" data-d="all" aria-pressed="true">All</button><button class="c" data-d="PhD" aria-pressed="false">PhD</button><button class="c" data-d="MS" aria-pressed="false">Master's</button><button class="c" data-d="BS" aria-pressed="false">Bachelor's</button></div>
<div class="grp" role="group" aria-label="Employer type"><b>Type</b><button class="c" data-t="all" aria-pressed="true">All</button><button class="c" data-t="U" aria-pressed="false">University</button><button class="c" data-t="I" aria-pressed="false">Industry</button></div>
<label class="t"><input type="checkbox" id="pay"> Pay listed</label>
<label for="q" style="position:absolute;left:-9999px">Search jobs</label><input id="q" type="search" placeholder="Search title, employer or lab">
</div></div>
<main><div class="wrap"><p id="count" class="note" aria-live="polite"></p><div id="list"></div>
<div class="blsbox"><b>What chemists earn in the Triangle</b><br>Chemists average ${BLS['Durham-Chapel Hill'][1]:,} a year in Durham-Chapel Hill (median ${BLS['Durham-Chapel Hill'][2]:,}) and ${BLS['Raleigh-Cary'][1]:,} in Raleigh-Cary (median ${BLS['Raleigh-Cary'][2]:,}), about ${avg:,.0f} combined across {emp:,} jobs. Postdoc salaries posted here run about $58,000 to $75,000, and research technician roles list $20.65 to $29.43 an hour. Source: U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025.</div>
<form class="sign" onsubmit="return plSign(event,this)"><div class="t"><b>Get new Triangle chemistry jobs by email</b><p style="font-size:14px;color:var(--mut)">One short email a week with new postings. Unsubscribe anytime.</p></div>
<label for="se" style="position:absolute;left:-9999px">Email</label><input id="se" name="email" type="email" required placeholder="you@example.com" autocomplete="email"><input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off"><button type="submit">Sign up</button><p class="ok" hidden style="flex-basis:100%;font-weight:700"></p></form>
<div class="prose"><h2>About these listings</h2>
<details><summary>Where do the jobs come from?</summary><p>From employers' own careers sites and the job boards at Duke, UNC Chapel Hill and NC State. We include roles that ask for a chemistry degree or chemistry lab work, check them weekly and remove postings that close. Always confirm details on the official posting.</p></details>
<details><summary>What does the degree filter mean?</summary><p>It shows the degree each posting asks for. Many bachelor's-level roles also suit candidates with a master's, and some postdoc roles accept candidates who are close to finishing a PhD. Check the posting for the exact requirements.</p></details>
<details><summary>My company is hiring chemists in the Triangle. Can you list it?</summary><p>Yes. Email <a href="mailto:hello@thelgrowth.com">hello@thelgrowth.com</a> with a link to the posting on your careers site.</p></details>
</div></div></main>
<script>const J={data};
const st={{d:'all',t:'all'}};const fmt=s=>new Date(s+'T12:00').toLocaleDateString('en-US',{{month:'short',day:'numeric'}});
const esc=s=>s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]));
function draw(){{const q=document.getElementById('q').value.toLowerCase(),pay=document.getElementById('pay').checked;
const r=J.filter(j=>(st.d==='all'||j.acc.includes(st.d))&&(st.t==='all'||j.ty===st.t)&&(!pay||j.s)&&(!q||(j.t+' '+j.co+' '+j.d+' '+j.c).toLowerCase().includes(q)));
document.getElementById('count').textContent=r.length+(r.length===1?' job':' jobs')+' shown';
document.getElementById('list').innerHTML=r.length?r.map(j=>`<div class="job"><div class="dt"><b>${{fmt(j.p).split(' ')[1]}}</b><span>${{fmt(j.p).split(' ')[0]}} · posted</span></div><div><h3><a href="${{j.u}}" target="_blank" rel="noopener" data-co="${{esc(j.co)}}">${{esc(j.t)}}</a></h3><div class="meta">${{j.acc.map(d=>`<span class="deg">${{d==='BS'?"Bachelor's":d==='MS'?"Master's":'PhD'}}</span>`).join('')}}<b>${{esc(j.co)}}</b> · ${{esc(j.c)}} · ${{esc(j.d)}}</div><a class="go" href="${{j.u}}" target="_blank" rel="noopener" data-co="${{esc(j.co)}}">View official posting</a></div><div class="pay">${{j.s?esc(j.s):'Pay not listed'}}<small>${{j.ty==='U'?'University':'Industry'}}</small></div></div>`).join(''):'<p class="empty">No jobs match these filters right now.</p>';}}
document.querySelectorAll('button[data-d]').forEach(b=>b.onclick=()=>{{st.d=b.dataset.d;document.querySelectorAll('button[data-d]').forEach(x=>x.setAttribute('aria-pressed',x===b));draw();}});
document.querySelectorAll('button[data-t]').forEach(b=>b.onclick=()=>{{st.t=b.dataset.t;document.querySelectorAll('button[data-t]').forEach(x=>x.setAttribute('aria-pressed',x===b));draw();}});
document.getElementById('q').oninput=draw;document.getElementById('pay').onchange=draw;
document.getElementById('list').addEventListener('click',e=>{{const a=e.target.closest('a[data-co]');if(a&&window.gtag)gtag('event','job_click',{{employer:a.dataset.co}});}});draw();
async function plSign(e,f){{e.preventDefault();const o=f.querySelector('.ok'),d=Object.fromEntries(new FormData(f));if(d._honey)return false;
try{{const r=await fetch('https://formsubmit.co/ajax/hello@thelgrowth.com',{{method:'POST',headers:{{'Content-Type':'application/json',Accept:'application/json'}},body:JSON.stringify({{email:d.email,page:location.pathname,_subject:'Public Lectures chemistry jobs signup',_captcha:'false'}})}});if(!r.ok)throw 0;o.textContent="You're signed up. Look for the first email soon.";f.querySelectorAll('input,button').forEach(i=>i.disabled=true);if(window.gtag)gtag('event','generate_lead',{{method:'chem_jobs_newsletter'}})}}catch(x){{o.textContent="Sorry, that didn't go through. Please try again."}}o.hidden=false;return false}}</script>
<footer><div class="wrap"><div><h2>Free talks in the Triangle</h2><p>Chemistry seminars, book talks and public lectures at Duke, UNC and NC State. <a href="/triangle-nc/">See this week's talks</a>.</p></div>
<div><h2>More cities</h2><p>We list free public lectures in college towns across the U.S. <a href="/#cities">See all cities</a>.</p></div></div>
<div class="wrap" style="padding-bottom:28px"><p class="disc"><em>Disclaimer: Job listings are compiled from third-party sources, mainly employers' public careers sites, and can close or change at any time. We make no guarantee that they are accurate, complete or current. Always check the official posting before applying. Public Lectures is an independent site and is not affiliated with any employer or university listed.</em></p></div></footer></body></html>"""

os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, "index.html"), "w").write(page)
print(n, "jobs", n_emp, "employers", n_phd, "PhD", n_pay, "with pay", "avg", avg, "emp", emp)

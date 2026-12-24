"""Dec 23, 2026: ADAS calibration training and certification guide."""

def _a(href, label):
    return f'<a href="{href}" target="_blank" rel="noopener nofollow">{label}</a>'

ASE = "https://ase.com/?p=2677"
ASE_NEW = "https://www.fleetmaintenance.com/in-the-bay/diagnostic-and-repair/article/55378351/national-institute-for-automotive-service-excellence-ase-ase-developing-new-adas-calibration-technician-credential"
RDN_L4 = "https://www.repairerdrivennews.com/2023/09/29/ase-touts-adas-certification-as-business-opp-for-repair-centers-offers-virtual-recerts/"
ICAR = "https://info.i-car.com/adas/adas-courses"
ICAR_STATIC = "https://info.i-car.com/press-room/2022/i-car-opens-registration-for-new-static-adas-calib"
ICAR_ROLE = "https://www.repairerdrivennews.com/2022/04/27/i-car-creates-adas-technician-role-in-response-to-growth-complexity-of-technology/"
AUTEL = "https://autel.us/autel-academy/"
AUTEL_ACC = "https://www.vehicleservicepros.com/industry-news/service-repair/article/55366456/national-institute-for-automotive-service-excellence-ase-autel-us-adas-training-program-earns-ase-and-i-car-accreditation"
AUTEL_PRICE = "https://autel.us/?p=58192"
HUNTER = "https://www.hunter.com/sema2021/adas-training/"
HUNTER_U = "https://www.autosuccessonline.com/hunter-university-training/"
BOSCH = "https://boschdiagnostics.com/node/1913629"
CARADAS = "https://www.autobodynews.com/news/car-adas-solutions-calibration-tech-certification-program-recognized-by-i-car"
AGSC = "https://collisionweek.com/2022/12/16/auto-glass-safety-standard-updated-include-revisions-calibration-adas-equipped-vehicles/"
AGSC_TECH = "https://www.onetonline.org/link/certinfo/11702-A"
TRIAD = "https://www.triad-ds.com/adas-calibration-after-windshield-replacement-law/"
VA = "https://glassbytes.com/2026/07/state-adas-law-takes-effect/"
CA = "https://www.autobodynews.com/news/california-enacts-motor-vehicle-glass-act"
IL = "https://www.autobodynews.com/regionalnewsalias/midwest-regional-news/illinois-house-committee-advances-motor-vehicle-glass-bill-requiring-adas-calibration-disclosure"
AZFL = "https://adasline.com/adas-calibration-after-windshield-replacement/"

TRAINING_GUIDE = {
    "slug": "adas-calibration-training-certification",
    "kw": "adas calibration training",
    "title": "ADAS Calibration Training and Certification: What's Required and Which Programs to Take",
    "desc": "Is ADAS calibration certification required? State-by-state rules, the main certifications (ASE L4, I-CAR, AGSC) and training programs from Autel, Hunter, Bosch and Car ADAS Solutions compared.",
    "body": f"""
<div class="callout"><p><strong>Short answer:</strong> In our research we found no U.S. state that licenses ADAS calibration technicians or requires a specific certification to do the work. What is required is following the vehicle maker's calibration procedure, and a growing number of states now make glass shops tell customers whether calibration is needed and whether it worked. Certification is voluntary, but body shops, insurers and customers increasingly ask for it, so it's worth having.</p></div>

<h2>Is ADAS calibration certification required?</h2>
<p>No federal law licenses calibration technicians, and there's no single U.S. law that requires calibration on every vehicle in every state. The vehicle maker's repair procedure decides when calibration is needed. State laws add rules on disclosure, documentation and billing, mostly for auto glass work. {_a(TRIAD, "Triad Diagnostic Solutions")}</p>
<p>So certification is a business requirement, not a legal one. It shows up in places like these:</p>
<ul>
<li><strong>Body shops subletting work</strong> want proof your techs are trained before they send cars.</li>
<li><strong>Insurers and repair networks</strong> look for recognized training when they approve vendors and pay calibration lines.</li>
<li><strong>I-CAR Gold Class shops</strong> will need ADAS courses as part of their 2027 Gold Class requirements, so the shops you work with care about it. {_a(ICAR, "I-CAR")}</li>
<li><strong>Liability.</strong> If a calibration is ever questioned, training records and documentation are your best defense.</li>
</ul>

<h2>State ADAS calibration laws</h2>
<p>These laws mainly cover auto glass shops. None of them license technicians. Most require telling the customer whether the car has ADAS, whether calibration is needed and whether it succeeded. This is a snapshot from public sources as of December 2026, not legal advice. Check the statute in your state before relying on it.</p>
<table><thead><tr><th>State</th><th>What it requires</th></tr></thead><tbody>
<tr><td>Arizona</td><td>The glass shop must say whether calibration is required, and if it fails or isn't done, tell you and your insurer where to go (A.R.S. 20-463.02). {_a(AZFL, "ADAS Line")}</td></tr>
<tr><td>Florida</td><td>Written or electronic notice of whether calibration is required (Fla. Stat. 559.920). {_a(AZFL, "ADAS Line")}</td></tr>
<tr><td>Virginia</td><td>Since July 1, 2026, glass shops must say whether the car has ADAS, whether recalibration is needed and whether they'll do it, then confirm in writing whether it succeeded. {_a(VA, "glassBYTEs")}</td></tr>
<tr><td>California</td><td>The Motor Vehicle Glass Act (signed September 2026) requires glass shops to tell customers whether recalibration is needed and report the result in writing, and lets policyholders choose their glass and calibration shop. {_a(CA, "Autobody News")}</td></tr>
<tr><td>New York, Utah, Kentucky</td><td>Disclosure rules on whether calibration is required and whether it was completed, per a 2026 state-by-state summary. {_a(TRIAD, "Triad Diagnostic Solutions")}</td></tr>
<tr><td>Illinois</td><td>HB 4373, advancing in 2026, would require ADAS disclosure before windshield work and written calibration results after. {_a(IL, "Autobody News")}</td></tr>
<tr><td>South Carolina</td><td>S. 767 was pending in committee as of October 2026. {_a(TRIAD, "Triad Diagnostic Solutions")}</td></tr>
</tbody></table>
<p>The pattern: states are adding paperwork, not licenses. Whatever training you take, learn to document every calibration, including pre- and post-scans and a pass or fail result.</p>

<h2>The main certifications</h2>
<table><thead><tr><th>Credential</th><th>Who runs it</th><th>What it takes</th><th>Best for</th></tr></thead><tbody>
<tr><td>ASE L4 ADAS Specialist</td><td>ASE</td><td>Pass the L4 test (50 questions, two hours) and show three years of relevant hands-on experience, or an approved mix of training and experience. {_a(ASE, "ASE")} {_a(RDN_L4, "Repairer Driven News")}</td><td>Experienced mechanical and diagnostic techs who want the most widely recognized name.</td></tr>
<tr><td>I-CAR ADAS Technician (Platinum)</td><td>I-CAR</td><td>A role-based path of online courses plus hands-on training. The Static ADAS Calibration course is three days at I-CAR's technical center, after 11 online prerequisites. {_a(ICAR_STATIC, "I-CAR")} {_a(ICAR_ROLE, "Repairer Driven News")}</td><td>Collision repair techs and shops that work with insurers and Gold Class programs.</td></tr>
<tr><td>AGSC auto glass certification</td><td>Auto Glass Safety Council</td><td>Technician certification tests, built around the ANSI-approved AGRSS glass replacement standard, which now includes calibration on ADAS vehicles. {_a(AGSC_TECH, "O*NET")} {_a(AGSC, "CollisionWeek")}</td><td>Auto glass technicians and glass shops.</td></tr>
<tr><td>New ASE calibration credential</td><td>ASE</td><td>In development: a general calibration technician credential for glass, collision, alignment and tire techs, calibration centers and mobile providers. {_a(ASE_NEW, "Fleet Maintenance")}</td><td>Worth watching if you run a mobile or standalone calibration business.</td></tr>
</tbody></table>

<h2>Hands-on training programs</h2>
<p>Certifications prove what you know. Hands-on courses are where you learn it. The main options:</p>
<table><thead><tr><th>Program</th><th>Format</th><th>Notes</th></tr></thead><tbody>
<tr><td>I-CAR ADAS courses</td><td>Online courses (about an hour each) plus multi-day hands-on courses</td><td>Online courses include ADAS operation and service, front camera and radar calibration, blind spot and parking assist, and tool-specific courses for Autel and Bosch kits. {_a(ICAR, "I-CAR")}</td></tr>
<tr><td>Autel Academy</td><td>2-day or 3-day in-person</td><td>The 3-day course adds I-CAR credits and Autel ADAS Level 1 Certification. The program earned ASE and I-CAR accreditation in March 2026. A 2-day California session in December 2025 was listed at $1,295. {_a(AUTEL, "Autel")} {_a(AUTEL_ACC, "Vehicle Service Pros")} {_a(AUTEL_PRICE, "Autel")}</td></tr>
<tr><td>Hunter Engineering</td><td>Hands-on classes plus free online courses</td><td>Classes are led by ASE-certified trainers and cover static fixtures and post-alignment calibration. Hunter University collects dozens of free online courses. {_a(HUNTER, "Hunter")} {_a(HUNTER_U, "AutoSuccess")}</td></tr>
<tr><td>Bosch</td><td>Full-day hands-on workshop</td><td>Covers fault diagnosis, repair strategy and calibration methods, including common causes of calibration failure. {_a(BOSCH, "Bosch")}</td></tr>
<tr><td>Car ADAS Solutions</td><td>80-hour hands-on certification program</td><td>Uses I-CAR online courses as prerequisites and counts toward I-CAR Platinum and Gold Class. Training facility in McDonough, Georgia. {_a(CARADAS, "Autobody News")}</td></tr>
</tbody></table>

<h2>Which training is best?</h2>
<p>There's no independent ranking of ADAS training programs, so be wary of any site that claims one. Judge programs on these instead:</p>
<ul>
<li><strong>Accreditation.</strong> ASE-accredited training and I-CAR credit are the two marks shops and insurers recognize.</li>
<li><strong>Hands-on hours.</strong> Calibration is a physical skill: floor setup, target placement, ride height, alignment. More time on real vehicles beats more slides.</li>
<li><strong>Brand-neutral or tool-specific.</strong> I-CAR and ASE teach the principles. Equipment makers teach their own tools well. If you've bought a kit, take that maker's course too.</li>
<li><strong>Documentation.</strong> Make sure the course covers pre- and post-scans and calibration reports, since that's what states and insurers now ask for.</li>
</ul>

<h2>Suggested paths by role</h2>
<table><thead><tr><th>You are</th><th>A sensible path</th></tr></thead><tbody>
<tr><td>Starting a mobile calibration business</td><td>Your equipment maker's hands-on course, then I-CAR's calibration courses, then ASE L4 once you have the experience.</td></tr>
<tr><td>Collision shop bringing calibration in-house</td><td>I-CAR ADAS courses toward the ADAS Technician role, plus the equipment maker's course for your kit.</td></tr>
<tr><td>Auto glass technician</td><td>AGSC certification plus front camera calibration training from I-CAR or your equipment maker.</td></tr>
<tr><td>Alignment or tire shop</td><td>Hunter or your alignment equipment maker's ADAS course, since alignment changes often trigger calibration.</td></tr>
</tbody></table>
<p>Starting out? See <a href="/guides/start-adas-calibration-business/">how to start an ADAS calibration business</a>, <a href="/guides/mobile-vs-shop-calibration/">mobile vs. shop calibration</a> and <a href="/guides/insurance-documentation-checklist/">the insurance documentation checklist</a>.</p>
""",
    "faq": [
        ("Do you need a license to do ADAS calibration?", "We found no U.S. state that licenses ADAS calibration technicians. States that regulate calibration, such as Arizona, Florida, Virginia and California, focus on telling customers whether calibration is needed and documenting the result, mostly for auto glass shops."),
        ("Is ADAS calibration certification required?", "Not by law. But body shops, insurers and repair networks increasingly expect recognized training, such as ASE L4, I-CAR ADAS courses or an accredited equipment maker program, before they send work or pay calibration lines."),
        ("What is the ASE L4 certification?", "ASE's ADAS Specialist certification. You pass a 50-question, two-hour test and show three years of relevant hands-on experience, or an approved mix of training and experience."),
        ("How long does ADAS calibration training take?", "It ranges from one-hour online courses to a full-day workshop, two- or three-day hands-on courses from I-CAR and Autel, and an 80-hour program from Car ADAS Solutions."),
        ("How much does ADAS calibration training cost?", "Prices vary by program and location. As one example, Autel listed a 2-day California ADAS course at $1,295 in December 2025. Hunter offers dozens of free online courses."),
        ("What is the best ADAS calibration training?", "There's no independent ranking. Look for ASE accreditation or I-CAR credit, plenty of hands-on time on real vehicles, coverage of documentation, and a course from the maker of the equipment you use."),
    ],
}

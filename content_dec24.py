"""Dec 24, 2026: billing/reimbursement, liability, pre/post scans, MSO workflow guides;
FMVSS 127 test procedure section; pre-collision FAQs; guide disclaimer."""

def _a(href, label):
    return f'<a href="{href}" target="_blank" rel="noopener nofollow">{label}</a>'

GUIDE_DISCLAIMER = (
    "<div class='note disclaimer' style='margin-top:28px;padding:14px 16px;border:1px solid var(--line);border-radius:8px;background:var(--soft)'>"
    "<strong>Disclaimer:</strong> This page is general information, not professional advice. ADAS Echo makes no guarantee that it is accurate, "
    "complete or current, and accepts no liability for any loss or decision based on it. Repair procedures, insurer rules, laws and prices change "
    "and vary by vehicle and location. Please do your own research and confirm with the vehicle maker's repair information, your insurer or a "
    "qualified expert before acting on anything here.</div>"
)

# Sources
CCC_BP = "https://help.cccis.com/static/ccc_one/training/CCCDiagnosticsBestPractices.pdf"
CCC_2022 = "https://www.claimsjournal.com/news/national/2022/04/07/309736.htm"
CCC_2026 = "https://www.collisionrepairmag.com/business/article/15838021/ccc-insurance-repair-claims-drop-calibration-work-surges-in-2026"
REVV_REIMB = "https://www.revvhq.com/blog/insurance-reimbursement-and-adas-calibration-what-to-expect"
REVV_JE = "https://www.revvhq.com/blog/post-john-eagle-how-adas-compliance-helps-prevent-lawsuits-2"
RDN_SURVEY = "https://www.repairerdrivennews.com/2025/08/21/a-majority-of-collision-repair-facilities-are-subletting-calibrations-survey-finds/"
BERLIS = "https://berlisbody.com/dallas-body-shop-ordered-to-pay-31-5-million-for-not-following-oem-procedures/"
RDN_JE = "https://www.repairerdrivennews.com/2017/08/01/1m-body-shop-negligence-case-highlights-absurdity-of-resistance-to-oem-procedures/"
PANEL_JE = "https://paneldesk.com/guides/oem-repair-procedures-scans-adas"
CRM_STUDY = "https://www.collisionrepairmag.com/technology/adas/article/15755819/mindful"
RDN_STUDY = "https://www.repairerdrivennews.com/2025/07/17/new-research-why-proper-post-collision-adas-calibrations-and-regular-maintenance-of-systems-are-essential-for-safety/"
FORD_PS = "https://rts.i-car.com/images/pdf/oem-info/ford/statements/34781.pdf"
GM_PS = "https://www.gmparts.com/content/dam/gmparts/na/us/en/index/trade-professionals/position-statements/02-pdfs/pre-and-post-collision-diagnostic-scans.pdf"
HONDA_PS = "https://carbuddycalibration.com/oem-position-statements-adas-calibration/"
ICAR_RTS = "https://rts.i-car.com/crn-2338.html"
BSB_SUBLET = "https://www.bodyshopbusiness.com/simplifying-the-adas-opportunity/"
AUTOSPHERE = "https://autosphere.ca/collision/2025/02/07/the-adas-advantage/"
FMVSS_CFR = "https://www.law.cornell.edu/cfr/text/49/571.127"
OXTS = "https://www.oxts.com/?p=15267"

BILLING_GUIDE = {
    "slug": "adas-calibration-billing-insurance-reimbursement",
    "kw": "adas calibration billing",
    "title": "ADAS Calibration Billing and Insurance Reimbursement: A Guide for Body Shops",
    "desc": "How to bill ADAS calibration on a collision estimate: labor vs. sublet lines, why there's no universal billing code, the documents insurers ask for, and how to handle short pays and denials.",
    "body": f"""
<div class="callout"><p><strong>Short answer:</strong> There's no single billing code for ADAS calibration. It goes on the estimate as its own line, written as labor if your shop does it or as a sublet if a calibration partner, mobile tech or dealer does it. Insurers usually pay when the vehicle maker's procedure calls for the calibration after a covered repair, and the file proves it was required and completed.</p></div>

<h2>Is there a billing code for ADAS calibration?</h2>
<p>Not a universal one. Calibration is billed as an operation line inside the estimating system your shop and the insurer use, such as CCC, Mitchell or Audatex. In CCC's estimating, the standard diagnostic operation lines come from the MOTOR database and are set up as sublet operations by default. CCC's best practice is to use those standard lines rather than manual entries, to choose a Repair (labor) operation when your own techs do the work, and a Sublet amount when a third party does it. {_a(CCC_BP, "CCC")}</p>
<p>So when someone asks for "the ADAS billing code," what they usually need is the right operation line, a clear description of the system calibrated, and the documents that back it up.</p>

<h2>Labor line or sublet line?</h2>
<table><thead><tr><th>Who does the calibration</th><th>How it's usually written</th><th>What to attach</th></tr></thead><tbody>
<tr><td>Your own technician</td><td>Labor hours on its own line, by system (for example, front camera, front radar, blind spot)</td><td>Calibration report from your tool, OEM procedure, pre- and post-scan</td></tr>
<tr><td>Mobile tech or calibration center</td><td>Sublet line at the vendor's invoice amount, plus any markup your shop's policy and the insurer allow</td><td>Vendor invoice, the vendor's calibration report, OEM procedure, scans</td></tr>
<tr><td>Dealer</td><td>Sublet line, often with transport or towing on a separate line</td><td>Dealer repair order showing the calibration and the result</td></tr>
</tbody></table>
<p>Line descriptions matter. A CCC report found more than 12,000 different ways that dealer calibration lines had been described on estimates, with charges ranging from $46 for transport to more than $12,000 for a dealer sublet and calibration. {_a(CCC_2022, "Claims Journal")} Plain, specific wording such as "Static calibration, front camera, per OEM procedure" may get fewer questions than a vague "ADAS."</p>

<h2>How common calibration lines are now</h2>
<p>CCC's 2026 mid-year Crash Course found calibration on 29.9% of U.S. repairable estimates in the first quarter of 2026. {_a(CCC_2026, "Collision Repair Magazine")} With nearly a third of estimates carrying a calibration, insurers review these lines closely, and a missing document may delay payment.</p>

<h2>What insurers usually want to see</h2>
<ul>
<li><strong>The OEM procedure or position statement</strong> showing calibration is required after this repair (windshield, bumper, mirror, alignment, sensor removal and so on).</li>
<li><strong>A pre-repair scan</strong> showing the vehicle's condition before work started.</li>
<li><strong>The calibration report</strong> with the VIN, date, system, procedure type (static or dynamic) and a pass result.</li>
<li><strong>A post-repair scan</strong> showing no remaining trouble codes.</li>
<li><strong>The sublet invoice</strong> if a partner did the work.</li>
</ul>
<p>Our <a href="/guides/insurance-documentation-checklist/">insurance documentation checklist</a> goes through each item.</p>

<h2>Short pays and denials</h2>
<p>Pushback is common. In a Revv survey, 77% of shops said they face insurance pushback on ADAS work at least sometimes. Revv's advice for a denial is to send the OEM documentation that requires the calibration for the repair performed. {_a(REVV_REIMB, "Revv")}</p>
<p>Common reasons for a short pay or denial, and what may help:</p>
<table><thead><tr><th>Reason given</th><th>What may help</th></tr></thead><tbody>
<tr><td>"Calibration not required"</td><td>Attach the OEM procedure or position statement for that VIN and repair.</td></tr>
<tr><td>"Not related to the loss"</td><td>Show the pre-scan and photos tying the sensor or its mounting area to the damage or repair.</td></tr>
<tr><td>Sublet markup not paid</td><td>Policies vary by insurer. Show the vendor invoice and markup as separate lines, and know your DRP agreement terms.</td></tr>
<tr><td>Rate or hours questioned</td><td>Show the calibration report and, for sublet, the vendor's itemized invoice by system.</td></tr>
<tr><td>Missing proof of completion</td><td>Send the calibration report with a pass result and the post-scan.</td></tr>
</tbody></table>

<h2>Customer-pay calibrations</h2>
<p>When there's no claim, the same documentation still helps. It shows the customer what was done, supports your price and protects your shop if the vehicle has a problem later. See <a href="/guides/adas-calibration-liability/">who's liable if a calibration is skipped or done wrong</a>.</p>

<h2>Where ADAS Echo fits</h2>
<p>If you sublet calibration, independent technicians in our network provide an itemized invoice and a calibration report you can attach to the file. See <a href="/guides/sublet-calibration-guide/">how subletting works</a> or <a href="/body-shops/">set up calibration for your shop</a>.</p>
""",
    "faq": [
        ("Is there a billing code for ADAS calibration?", "There's no universal code. Calibration is billed as an operation line in the estimating system, such as CCC, Mitchell or Audatex. In CCC, the standard diagnostic lines come from the MOTOR database, written as labor when your shop does the work and as a sublet when a third party does."),
        ("Should ADAS calibration be a labor line or a sublet?", "Labor if your own technician does it, sublet if a mobile tech, calibration center or dealer does it. Either way, put it on its own line and attach the calibration report."),
        ("Does insurance reimburse ADAS calibration?", "Usually, when the vehicle maker's procedure calls for calibration after a covered repair and the file shows it was required and completed. Insurer rules vary, so check your policy or DRP agreement."),
        ("Why was my ADAS calibration short-paid?", "Common reasons include no OEM procedure attached, no proof the sensor was affected by the loss, an unpaid sublet markup or missing proof the calibration passed. Sending the procedure, scans and calibration report may resolve many of these."),
        ("Do insurers pay sublet markup on calibration?", "It varies by insurer and by DRP agreement. Showing the vendor invoice and your markup as separate, visible lines may make the review easier."),
    ],
}

REVV_COUNT = "https://www.autobodynews.com/news/preventing-common-adas-failures-can-save-shops-millions-in-liability-costs-analyst-says"
RDN_COOPER = "https://www.repairerdrivennews.com/2025/08/20/litigation-from-missed-or-improper-calibrations-rising-nationwide/"
GEICO_RICO = "https://collisionweek.com/tag/recalibration/page/7/"
CBC_ASH = "https://www.cbc.ca/lite/story/1.4715817"
IIHS_SURVEY = "https://www.aftermarketnews.com/?p=222031"
RDN_GLASS = "https://www.repairerdrivennews.com/2020/02/03/some-shops-relying-on-glass-industry-for-adas-alerts-agsc-safelite-share-perspective/"
REPAIRIFY = "https://www.premiermountaininsurance.com/auto-repair-shop-insurance-littleton/"
ODP_INS = "https://www.odpequipment.com/blog/optimized-distribution-partners-blog-1/is-adas-calibration-right-for-your-shop-8"
FL_INS = "https://coveredbyguzman.com/industries/mobile-mechanics/"
NAIC_CO = "https://www.wickedfile.com/blogs/auto-repair-shop-insurance"

LIABILITY_GUIDE = {
    "slug": "adas-calibration-liability",
    "kw": "adas calibration liability",
    "title": "ADAS Calibration Liability and Lawsuits: Who's Responsible When a Calibration Goes Wrong",
    "desc": "Who may be liable when an ADAS calibration is skipped or done wrong: the lawsuits so far, what it means for body shops, glass shops and calibration businesses, what car owners can do, and what insurance a calibration business carries.",
    "body": f"""
<div class="callout"><p><strong>Short answer:</strong> Lawsuits over missed or bad ADAS calibrations are rising, though most appear to settle out of public view. The vehicle maker's repair procedure has become the yardstick: if it called for calibration and the calibration was skipped or done wrong, the shop that repaired the car may be held responsible, even if it sent the calibration to someone else. The calibration provider may share that responsibility, and the driver's own attention still matters. Good records are the best protection for any business, and asking for those records is the best step for any car owner.</p></div>

<h2>Are there lawsuits over ADAS calibration?</h2>
<p>Yes, and the number is growing. A director at Revv, which sells ADAS calibration software, said calibration-related lawsuits grew from three in 2018 to 61 in 2024, and that a missed calibration may cost a shop more than $1 million in legal bills or settlements. {_a(REVV_COUNT, "Autobody News")} Revv has a reason to stress the risk, but it's the only count we found.</p>
<p>A few cases have been described in public:</p>
<ul>
<li><strong>A dealer repair and a paralyzed driver.</strong> Product liability attorney Rebekah Cooper said her first ADAS case involved a Nissan repaired at an authorized dealer after a minor collision. Its forward collision warning needed recalibration, the warning didn't work in a later crash, and a woman was left quadriplegic. Her firm found in discovery that Nissan's documentation required calibration. Cooper says these lawsuits are increasing nationwide. {_a(RDN_COOPER, "Repairer Driven News")}</li>
<li><strong>Billing for calibrations that weren't done.</strong> In 2019 GEICO filed a racketeering lawsuit against an Arizona glass shop, alleging it forged customer signatures and charged for ADAS recalibrations it didn't perform. {_a(GEICO_RICO, "CollisionWeek")}</li>
<li><strong>A camera steering toward traffic.</strong> In 2018 a Newfoundland driver told CBC his car steered toward oncoming traffic after a windshield replacement, and an automotive expert said the camera hadn't been recalibrated. {_a(CBC_ASH, "CBC News")} That was a complaint, not a court ruling, but it shows the kind of failure lawsuits are built on.</li>
</ul>
<p>We found no landmark public jury verdict over a calibration alone. The case the industry cites most, below, was about a roof.</p>

<h2>The John Eagle case: why repair procedures became the standard</h2>
<p>In 2012 John Eagle Collision Center in Dallas repaired hail damage on a 2010 Honda Fit and bonded the new roof with adhesive instead of the welds Honda's procedure called for. The couple who later bought the car were badly hurt in a crash. {_a(PANEL_JE, "PanelDesk")} In 2017 a Texas jury awarded them $42 million and found the shop's repair responsible for much of the severity of the crash. {_a(RDN_STUDY, "Repairer Driven News")} The shop's share was about $31.5 million, the other driver was found 25% responsible, and the shop later settled. {_a(PANEL_JE, "PanelDesk")}</p>
<p>Calibration is part of the maker's procedures too. A 2025 study by Ascential Technologies found an uncalibrated vehicle didn't brake at all and hit the target in every test, and it pointed to John Eagle as a warning for shops that skip calibrations. {_a(CRM_STUDY, "Collision Repair Magazine")}</p>

<h2>Who may be liable?</h2>
<table><thead><tr><th>Who</th><th>When they may be responsible</th></tr></thead><tbody>
<tr><td>Body shop</td><td>It repaired the car and returned it to the customer, so it's often treated as the general contractor, even when it sublets the glass or calibration. {_a(RDN_GLASS, "Repairer Driven News")}</td></tr>
<tr><td>Glass shop</td><td>It replaced the windshield and didn't calibrate, didn't tell the customer, or calibrated it wrong. Auto Glass Safety Council members must tell the customer when calibration may be required. {_a(RDN_GLASS, "Repairer Driven News")}</td></tr>
<tr><td>Calibration business or mobile tech</td><td>It did the calibration and didn't follow the procedure, worked in the wrong conditions, or reported a pass that wasn't real.</td></tr>
<tr><td>Dealer</td><td>Same as any repairer. The Cooper case above involved an authorized dealer.</td></tr>
<tr><td>Vehicle maker</td><td>Usually only when the system itself is defective, not when a repair was done wrong.</td></tr>
<tr><td>Driver</td><td>These systems assist the driver, so the driver's own attention and choices are still part of who's at fault in a crash.</td></tr>
</tbody></table>
<p>Who pays in a real case depends on the facts, the contracts between the businesses and your state's law.</p>

<h2>For car owners</h2>
<h3>How do I know my car was calibrated?</h3>
<p>Ask the shop for the calibration report. It should list your VIN, the date, the system (for example, front camera), whether it was static or dynamic, and a pass result. A clean dashboard isn't proof: many systems don't warn you when they're slightly misaimed. Our <a href="/calibration-checker/">calibration checker</a> shows which repairs usually need calibration.</p>
<h3>What if my safety features act strangely after a repair?</h3>
<p>You're not alone. In an IIHS survey, about two-thirds of owners whose repairs involved a windshield replacement, and nearly three-quarters of those with crash repairs, said they had issues with the technology afterward. {_a(IIHS_SURVEY, "Aftermarket News")} If lane keeping pulls, braking alerts come too early or late, or a warning light appears:</p>
<ul>
<li>Stop relying on the system and drive as if it's off.</li>
<li>Go back to the shop that did the work and ask for the calibration report.</li>
<li>Get a second opinion from a calibration technician or dealer if the shop can't show one.</li>
<li>Keep every invoice, report, photo and message.</li>
</ul>
<h3>Can I sue if a calibration was skipped?</h3>
<p>People have. Whether you have a claim depends on what was done, what went wrong, whether you were hurt or had a loss, and your state's law. If you were in a crash and think a missed or bad calibration played a part, talk to a lawyer and keep the car and all repair paperwork before anything is changed.</p>

<h2>For body shops</h2>
<h3>Does subletting the calibration protect me?</h3>
<p>Not necessarily. Repair industry voices say subletting doesn't move the responsibility: Repairify's CEO said in 2026 that the sublet concept doesn't absolve shops. {_a(REPAIRIFY, "Premier Mountain Insurance, citing a trade interview")} Pick calibration partners who follow the maker's procedure and give you a report for every job.</p>
<h3>What if the customer declines calibration?</h3>
<p>A customer saying no may not remove your duty to identify the requirement and document the recommendation. {_a(REVV_JE, "Revv")} Show the procedure, explain which systems may not work as designed, and get a signed, dated decline that names them. Ask your attorney and insurer how to word it for your state.</p>
<p>For the day-to-day process, see our <a href="/guides/mso-adas-calibration-workflow/">calibration workflow guide</a>.</p>

<h2>For calibration businesses</h2>
<h3>What insurance does a calibration business need?</h3>
<p>Most mobile techs and calibration centers look at a mix of these:</p>
<ul>
<li><strong>General or garage liability with products-completed operations.</strong> Completed operations covers injury or damage from work after you've finished it, which is the core calibration risk. {_a(NAIC_CO, "WickedFile, citing the NAIC")}</li>
<li><strong>Garagekeepers</strong> for customers' cars in your care, including during a dynamic calibration drive.</li>
<li><strong>Commercial auto</strong> for your van.</li>
<li><strong>Tools and equipment coverage</strong> (inland marine) for your frame, targets and scan tools.</li>
<li><strong>An umbrella policy</strong> if body shops or fleets ask for higher limits.</li>
</ul>
<h3>How much does it cost?</h3>
<p>Very roughly, many calibration businesses may pay in the neighborhood of $5,000 a year for the extra coverage calibration work brings, but quotes vary widely. One equipment supplier puts the added insurance for calibration at about $2,000 to $8,000 a year, depending on limits and claims history. {_a(ODP_INS, "ODP")} One Florida agency has quoted garage liability for mobile mechanics at $900 to $9,500 a year. {_a(FL_INS, "Covered by Guzman")} Your services, limits, driving record and state decide where you land, so get quotes from agents who write auto service businesses.</p>
<h3>What protects a calibration business most?</h3>
<ul>
<li>Follow the maker's procedure for the VIN every time, including alignment, ride height and floor or target setup.</li>
<li>Never report a pass that the tool didn't give you.</li>
<li>Say no, or send the car to a dealer, when you can't meet the procedure's conditions.</li>
<li>Give the shop a report for every job, and keep your own copy.</li>
<li>Keep training records. See <a href="/guides/adas-calibration-training-certification/">ADAS calibration training and certification</a>.</li>
</ul>

<h2>The records that protect everyone</h2>
<table><thead><tr><th>Record</th><th>Why it matters</th></tr></thead><tbody>
<tr><td>OEM procedure or position statement</td><td>Shows the calibration was required for this repair on this VIN</td></tr>
<tr><td>Pre-repair scan</td><td>Shows the condition of the systems before work started</td></tr>
<tr><td>Calibration report</td><td>VIN, date, technician, system, static or dynamic, pass result</td></tr>
<tr><td>Setup records</td><td>Alignment, ride height, tire pressure and floor or target setup, if the procedure requires them</td></tr>
<tr><td>Post-repair scan</td><td>Shows no remaining trouble codes at delivery</td></tr>
<tr><td>Sublet invoice and vendor's report</td><td>Shows who did the work and what they did</td></tr>
<tr><td>Signed decline, if any</td><td>Shows the customer was told and chose not to proceed</td></tr>
</tbody></table>
<p>More: <a href="/guides/pre-post-repair-scans/">pre- and post-repair scans</a>, the <a href="/guides/insurance-documentation-checklist/">documentation checklist</a> and <a href="/guides/adas-calibration-billing-insurance-reimbursement/">billing and reimbursement</a>. Independent technicians in our network provide a report with every job and a certificate of insurance on request. See <a href="/insurance/">insurance and documentation</a>.</p>
""",
    "faq": [
        ("Are there lawsuits over ADAS calibration?", "Yes. One industry count put calibration-related lawsuits at 61 in 2024, up from three in 2018, and attorneys say they're increasing. Most appear to settle, so few details are public."),
        ("Who is liable if an ADAS calibration is skipped?", "The shop that repaired the car may be held responsible if the vehicle maker's procedure called for calibration and it wasn't done. A glass shop, calibration provider or dealer may share responsibility for its own work. It depends on the facts and your state's law."),
        ("Is a body shop still liable if it sublets ADAS calibration?", "It may be. Industry voices say subletting doesn't remove the repairing shop's responsibility, since the body shop is often treated as the general contractor on the repair."),
        ("Can I sue if my car's safety features didn't work after a windshield replacement?", "People have filed such claims. Whether you have one depends on what happened, your losses and your state's law. Keep the car and all paperwork and talk to a lawyer."),
        ("How do I know if my car was calibrated after a repair?", "Ask the shop for the calibration report. It should show your VIN, the date, the system, the method and a pass result. No warning light doesn't prove the system is aimed correctly."),
        ("What insurance does an ADAS calibration business need?", "Usually general or garage liability with products-completed operations, garagekeepers for customers' cars, commercial auto, tools and equipment coverage, and sometimes an umbrella."),
        ("How much does insurance cost for an ADAS calibration business?", "Quotes vary widely. Very roughly, many may pay around $5,000 a year for the coverage calibration adds. One equipment supplier puts it at about $2,000 to $8,000 a year depending on limits and claims history."),
        ("What was the John Eagle case?", "Seebachan v. John Eagle Collision Center. A Dallas shop bonded a Honda Fit's roof with adhesive instead of the welds Honda called for. In 2017 a jury awarded $42 million, with the shop's share about $31.5 million, and the shop later settled. It made OEM procedures the standard repairs are measured against."),
    ],
}

SCANS_GUIDE = {
    "slug": "pre-post-repair-scans",
    "kw": "pre and post repair scan",
    "title": "Pre- and Post-Repair Scans in Collision Repair: When They're Required and What They Show",
    "desc": "What pre-repair and post-repair diagnostic scans are, what Ford, GM and Honda position statements require, how scans relate to ADAS calibration, and how they're billed and documented.",
    "body": f"""
<div class="callout"><p><strong>Short answer:</strong> A pre-repair scan reads the vehicle's computers for trouble codes before work starts. A post-repair scan checks that nothing is left over and no new faults were added. Several vehicle makers, including Ford, GM and Honda, publish position statements that require or call for both scans after a collision. Scans tell you what's wrong. Calibration is the separate step that re-aims a sensor.</p></div>

<h2>Pre-scan vs. post-scan</h2>
<table><thead><tr><th></th><th>Pre-repair scan</th><th>Post-repair scan</th></tr></thead><tbody>
<tr><td>When</td><td>At estimate or teardown, before repairs</td><td>After all repairs, before delivery</td></tr>
<tr><td>Purpose</td><td>Find trouble codes, including ones with no warning light, so they're on the estimate</td><td>Confirm faults are fixed and no new ones were introduced</td></tr>
<tr><td>Shows</td><td>The baseline condition of safety and driver-assist systems</td><td>The condition at delivery</td></tr>
</tbody></table>

<h2>What the vehicle makers say</h2>
<ul>
<li><strong>Ford and Lincoln:</strong> all Ford vehicles from model year 1996 on that are in a collision beyond minor outer-panel cosmetic damage require both pre- and post-repair diagnostic scans. Ford notes pre-scans reveal trouble codes that may not trigger warning lights, and that removing panels, glass or components may introduce new faults. {_a(FORD_PS, "Ford position statement, Oct. 2025")} {_a(ICAR_RTS, "I-CAR")}</li>
<li><strong>General Motors:</strong> all vehicles assessed for collision damage must get a pre-scan during the estimate and a post-scan after repairs. GM adds that even minor body damage or glass replacement may affect safety systems. {_a(GM_PS, "GM position statement, March 2026")}</li>
<li><strong>Honda and Acura:</strong> Honda's statement, updated in March 2024, calls for a preliminary scan during the estimate and a post-repair scan to confirm no trouble codes remain, for vehicles with more than minor cosmetic damage. {_a(HONDA_PS, "summary via Car Buddy Calibration")}</li>
</ul>
<p>Position statements change. Pull the current one for each make from the maker's repair site or I-CAR's Repairability Technical Support portal before you rely on it.</p>

<h2>How scans relate to ADAS calibration</h2>
<p>A scan may show a camera or radar code, but clearing the code doesn't re-aim the sensor. When the procedure calls for calibration, the usual order is pre-scan, repairs, any required alignment, calibration, then post-scan. A clean post-scan after calibration is part of the proof the system works. See <a href="/guides/static-vs-dynamic-calibration/">static vs. dynamic calibration</a> and <a href="/guides/adas-dtc-codes/">ADAS trouble codes</a>.</p>

<h2>How common scans are</h2>
<p>CCC found that in early 2017, fewer than 5% of appraisals had a scan line. By the first quarter of 2021 it was 48.9%, and 70% of appraisals with a scan had two, suggesting both a pre- and post-scan. {_a(CCC_2022, "Claims Journal")}</p>

<h2>Billing and documentation</h2>
<p>Scans go on the estimate as diagnostic operation lines. In CCC, the standard lines come from the MOTOR database, written as labor if your shop scans and as a sublet if a third party does. {_a(CCC_BP, "CCC")} Keep both scan reports in the file, with the VIN and date. More in our <a href="/guides/adas-calibration-billing-insurance-reimbursement/">billing and reimbursement guide</a>.</p>

<h2>Do you need a pre-scan for a small repair?</h2>
<p>Check the maker's statement. Ford's and Honda's are tied to damage beyond minor cosmetic damage, while GM's applies to every vehicle assessed for collision damage. Even where it isn't strictly required, a pre-scan is cheap protection: it records what was wrong before you touched the car.</p>
<p>Need scans and calibration at your shop? See <a href="/services/pre-post-scans/">pre- and post-scan service</a>.</p>
""",
    "faq": [
        ("What is a pre-repair scan?", "A diagnostic scan of the vehicle's computers before collision repairs start, to find trouble codes, including ones with no warning light, so all needed repairs are on the estimate."),
        ("What is a post-repair scan?", "A scan after all repairs are done, to confirm the original faults are fixed and no new ones were introduced before the car goes back to the customer."),
        ("Are pre- and post-repair scans required?", "Several makers require or call for them. Ford requires both for model year 1996 and newer vehicles with damage beyond minor cosmetic damage, and GM requires both for all vehicles assessed for collision damage. Check the current statement for each make."),
        ("Is a scan the same as an ADAS calibration?", "No. A scan reads trouble codes. Calibration re-aims a camera or radar to the vehicle maker's spec. A repair may need both."),
        ("How are pre- and post-scans billed?", "As diagnostic operation lines on the estimate, as labor when your shop does the scan or as a sublet when a third party does it, with the scan reports attached."),
    ],
}

MSO_GUIDE = {
    "slug": "mso-adas-calibration-workflow",
    "kw": "adas calibration workflow",
    "title": "ADAS Calibration Workflow for MSOs and Body Shops: In-House, Sublet or Mobile",
    "desc": "A step-by-step ADAS calibration workflow for collision shops and multi-shop operators, how in-house, sublet, mobile and dealer options compare, and how to keep calibrations from being missed.",
    "body": f"""
<div class="callout"><p><strong>Short answer:</strong> Most collision shops sublet at least some calibrations. Whatever mix you use, the biggest gains come from a standard workflow: identify calibrations at blueprint, write them on the estimate, schedule them around alignment, and attach the report before the car is billed. For a multi-shop operator, the same steps at every location matter more than whether the work is in-house.</p></div>

<h2>How shops handle calibration today</h2>
<p>A 2025 University of North Florida survey of collision shops found 13% did calibrations in-house, 8% split between in-house and sublet, and 8% used a dealer, with the rest using some mix of sublet, in-house, remote and dealer options. Most shops did scans in-house. {_a(RDN_SURVEY, "Repairer Driven News")}</p>

<h2>In-house, sublet, mobile or dealer</h2>
<table><thead><tr><th>Option</th><th>Pros</th><th>Cons</th></tr></thead><tbody>
<tr><td>In-house</td><td>Control over cycle time and scheduling, revenue stays in the shop</td><td>Equipment, space with level floors and lighting, training and staff time</td></tr>
<tr><td>Mobile sublet</td><td>No equipment purchase, the tech comes to you</td><td>Depends on the vendor's schedule, revenue is split</td></tr>
<tr><td>Calibration center</td><td>Controlled environment for static work</td><td>Car has to be moved, adds time out of the shop</td></tr>
<tr><td>Dealer</td><td>Maker-specific tools and software</td><td>Transport, longer waits, often the highest cost</td></tr>
</tbody></table>
<p>Shops that sublet give up some control over cycle time and split revenue, but avoid buying calibration systems, hiring ADAS technicians and training staff. {_a(BSB_SUBLET, "BodyShop Business")} Many MSOs mix them: simple calibrations in-house or mobile, complex or maker-restricted ones at a dealer.</p>

<h2>A standard workflow, step by step</h2>
<ol>
<li><strong>Pre-scan at intake or blueprint.</strong> Record every trouble code before work starts.</li>
<li><strong>Look up the OEM procedure for the VIN.</strong> Note every calibration the repair triggers: windshield, bumper, mirror, alignment, sensor removal.</li>
<li><strong>Write calibrations on the estimate</strong> as their own lines, labor or sublet. Catching them here may avoid a late supplement.</li>
<li><strong>Schedule around the repair.</strong> Many calibrations need the alignment done, tires at spec and the car at normal ride height first. Book the calibration for when the car is ready, not when it's finished.</li>
<li><strong>Calibrate</strong> in-house or through your partner, following the OEM procedure.</li>
<li><strong>Post-scan</strong> after calibration.</li>
<li><strong>Attach the calibration report and post-scan to the repair order</strong> before final billing, with the sublet invoice if used.</li>
<li><strong>Quality check at delivery.</strong> Confirm no warning lights and that the file is complete.</li>
</ol>
<p>Having a standard workflow keeps scans and calibrations from being missed and may cut waiting at the start and end of the repair, whether the tools belong to the shop or a third party. {_a(AUTOSPHERE, "Autosphere")}</p>

<h2>What changes for a multi-shop operator</h2>
<ul>
<li><strong>One process at every location.</strong> The same checklist, the same estimate lines and the same file requirements.</li>
<li><strong>Track two numbers:</strong> how many ADAS-affected jobs you identify and bill a calibration on, and how many of those you keep in-house. The first may matter more.</li>
<li><strong>Central or shared equipment.</strong> Some MSOs keep one calibration bay or mobile van serving several stores.</li>
<li><strong>Vendor standards.</strong> If you sublet, require the same report format, turnaround and insurance certificate from every vendor.</li>
<li><strong>Audit the files.</strong> Spot-check that every calibration line has a report and a post-scan.</li>
</ul>

<h2>Where sublet calibrations go wrong</h2>
<ul>
<li>The vendor's invoice never makes it onto the repair order, so the shop pays for a calibration it doesn't bill.</li>
<li>The car isn't ready (alignment not done, ride height off) when the tech arrives.</li>
<li>No calibration report in the file when the insurer asks.</li>
<li>Nobody owns the step, so it's assumed someone else booked it.</li>
</ul>
<p>Remember that the repairing shop may remain responsible for the calibration even when it's sublet. See <a href="/guides/adas-calibration-liability/">ADAS calibration liability</a>.</p>

<h2>Mobile calibration for your shops</h2>
<p>ADAS Echo connects shops in the Triangle and Western North Carolina with mobile calibration technicians who come to your bays, follow the OEM procedure and leave a report for the file. See <a href="/mobile-adas-calibration/">mobile ADAS calibration</a> or <a href="/body-shops/">set up an account for your shops</a>.</p>
""",
    "faq": [
        ("Should a body shop do ADAS calibration in-house or sublet it?", "It depends on volume, space and staff. In-house gives more control over cycle time but needs equipment, a suitable bay and training. Subletting avoids those costs but splits revenue and depends on the vendor's schedule. Many shops mix the two."),
        ("How many body shops sublet ADAS calibration?", "Most do at least some. A 2025 University of North Florida survey found only 13% of collision shops did calibrations fully in-house."),
        ("What is the right order for scans, alignment and calibration?", "Usually pre-scan, repairs, alignment if needed, calibration, then post-scan. Always follow the vehicle maker's procedure for the specific VIN."),
        ("What is on-site or mobile ADAS calibration?", "A technician brings calibration equipment to your shop and calibrates the car in your bay or lot, following the maker's procedure, instead of you sending the car to a dealer or calibration center."),
        ("How do MSOs keep calibrations from being missed?", "A standard workflow at every location: pre-scan at intake, OEM procedure lookup, calibration lines on the estimate, scheduling around alignment, and no final billing until the calibration report and post-scan are in the file."),
    ],
}

NEW_GUIDES_DEC24 = [BILLING_GUIDE, LIABILITY_GUIDE, SCANS_GUIDE, MSO_GUIDE]

# FMVSS 127 test procedure section (appended to the existing guide)
FMVSS_TEST = f"""
<h2>How FMVSS 127 testing works</h2>
<p>The standard spells out track tests in detail. These figures are from the regulation text (49 CFR 571.127). {_a(FMVSS_CFR, "49 CFR 571.127")}</p>
<table><thead><tr><th>Test</th><th>Conditions</th></tr></thead><tbody>
<tr><td>Stopped lead vehicle</td><td>Test vehicle at 10 to 80 km/h without driver braking, or 70 to 100 km/h with driver braking. It must stop without contact.</td></tr>
<tr><td>Slower-moving lead vehicle</td><td>Lead vehicle at 20 km/h, test vehicle at 40 to 80 km/h without braking or 70 to 100 km/h with braking</td></tr>
<tr><td>Decelerating lead vehicle</td><td>Both at 50 or 80 km/h, 12 to 40 m apart, lead brakes at 0.3 to 0.5 g</td></tr>
<tr><td>Pedestrian crossing</td><td>Adult mannequin from the right at 5 km/h or the left at 8 km/h, test vehicle at 10 to 60 km/h, some tests in darkness</td></tr>
<tr><td>Obstructed child crossing</td><td>Child mannequin stepping out from behind parked vehicles, test vehicle at 10 to 50 km/h</td></tr>
<tr><td>Stationary and walking-along pedestrian</td><td>Test vehicle at 10 to 55 km/h (stationary) or 10 to 65 km/h (walking along the lane)</td></tr>
<tr><td>False activation</td><td>Driving over a steel trench plate and between two parked vehicle targets 4.5 m apart, at 80 km/h. AEB must not add 0.25 g or more of braking.</td></tr>
</tbody></table>
<p>Daylight tests need at least 2,000 lux and darkness tests no more than 0.2 lux, with no rain and temperatures of 0 to 40 °C. The system must also monitor itself and light a malfunction telltale if a sensor is blocked or faulty.</p>

<h3>How vehicle and target positions are controlled and measured</h3>
<p>The rule sets tight tolerances. The test vehicle must stay within 0.3 m of the intended path, hold its yaw rate within ±1.0 degree per second and stay within 1.6 km/h of the test speed. The lead vehicle target must also stay within 0.3 m of the path, and pedestrian mannequins start 4.0 m to the right or 6.0 m to the left, with overlap held within 0.15 m. {_a(FMVSS_CFR, "49 CFR 571.127")}</p>
<p>To measure those positions, test labs typically use GNSS-aided inertial navigation systems in the test vehicle and on the target, with differential corrections from a base station. One maker of these systems says they reach about 1 cm position accuracy at up to 250 measurements a second. {_a(OXTS, "OxTS")}</p>
<p>Why it matters for repairs: a car built to pass these tests depends on its camera and radar being aimed exactly as designed. That's why calibration after a windshield, bumper or alignment job is part of the maker's procedure.</p>
"""
FMVSS_FAQ_ADD = [
    ("What is the FMVSS 127 test procedure?", "Track tests in which the vehicle approaches stopped, slower-moving and braking lead vehicle targets and pedestrian mannequins at set speeds, in daylight and some in darkness, and must avoid contact. It also drives over a steel plate and between parked targets to check that AEB doesn't brake when it shouldn't."),
    ("How are vehicle and target positions measured in AEB tests?", "Test labs typically use GNSS-aided inertial navigation systems on both the test vehicle and the target, with base-station corrections, to track position, speed and heading. FMVSS 127 requires the test vehicle to stay within 0.3 m of the intended path."),
]

# Pre-collision warning page FAQ additions
PCS_FAQ_ADD = [
    ("What is a pre-collision system?", "Toyota and Lexus's name for forward collision warning plus automatic emergency braking. A camera behind the windshield and usually a front radar watch for vehicles and pedestrians ahead, warn you and can brake if a crash looks likely. Other makers use names like collision mitigation braking or forward collision avoidance."),
    ("Why is my pre-collision system unavailable?", "Usually because the camera or radar can't see well enough right now, such as snow, ice, dirt, fog, glare or a blocked windshield, and it often returns once the view clears. If it stays unavailable, or shows after a windshield, bumper or alignment job, the sensor may need inspection or calibration."),
    ("What does 'forward safety system disabled' or 'collision mitigation system problem' mean?", "The car has turned off its forward collision warning and automatic braking because it detected a fault or can't trust its sensors. Messages vary by make. A blocked sensor, a recent repair, a misaimed camera or radar, or a fault code may cause it. Have it scanned if it doesn't clear after the sensors are clean."),
]

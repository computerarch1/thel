"""News posts for adasecho.com/news/. Newest first is handled by the build (sorted by date).
Each post: slug, title (H1), seo_title (<title>), desc (meta + card), date (YYYY-MM-DD), kind, body (HTML), sources [(label, url)].
Write facts in our own words; every fact must trace to a listed source."""

NEWS = [
    {
        "slug": "adas-recalls-week-of-december-21-2026",
        "kind": "Recall roundup",
        "date": "2026-12-21",
        "title": "ADAS Recalls, Week of December 21, 2026: A Bumper Guard That Blocks the Radar",
        "seo_title": "ADAS Recalls: Week of December 21, 2026",
        "desc": "One new ADAS recall since our last roundup: Altec utility trucks with a bumper guard that blocks the Bendix radar. Plus what to know about other new recalls.",
        "body": """
<p>It was a quiet stretch for driver assistance recalls. In the new NHTSA campaigns we checked since our last roundup, one involves a forward radar. It's small, but the cause is one any shop that fits bumpers or guards should know about. Newer filings can take a few days to show up, so check any vehicle by VIN at <a href="https://www.nhtsa.gov/recalls" target="_blank" rel="noopener">nhtsa.gov/recalls</a>.</p>

<h2>Altec utility trucks: bumper guard blocks the Bendix radar</h2>
<p><strong>NHTSA 26V812</strong> covers 38 model year 2026 Altec units: 29 digger derricks and 9 aerial devices, built between January 1 and October 1, 2026. The recall report is dated December 11.</p>
<p>Altec fitted an aftermarket front bumper with a guard to protect the radar. The guard was designed around an earlier Bendix radar. Bendix later gave the radar a wider field of view, and the guard now sits in it. Altec says it didn't know about the change.</p>
<p>With the radar blocked, active braking and active cruise control may not work as designed, and the driver gets no warning. The problem came to light after a fleet customer reported phantom activations and Bendix passed its findings to Altec in September. No crashes or injuries are reported.</p>
<p><strong>The fix:</strong> owners check for a Bendix radar with the guard installed. If both are there, Altec sends a replacement guard kit or does the work at an Altec service center, free of charge. Owner letters are planned for February 5, 2027.</p>
<p>This is Altec's second radar recall in our coverage this year. The first, <strong>NHTSA 26V541</strong>, covered 55 units whose radar was moved during bumper installation and never recalibrated. See our <a href="/news/adas-camera-radar-recalls-december-2026/">earlier December roundup</a>.</p>

<h2>Not ADAS recalls, but worth knowing at check-in</h2>
<ul>
<li><strong>2025 Ram 1500 (NHTSA 26V807):</strong> 24,919 trucks. Part of the electronic brake booster can break, which can disable electronic stability control. The remedy is still being developed.</li>
<li><strong>2025 Ford Super Duty (NHTSA 26V815):</strong> 1,772 trucks. The high-mounted center brake light can fail. The lamp assembly also holds a cargo bed camera, but the camera isn't the defect. Dealers inspect and replace the light for free.</li>
</ul>

<h2>What shops should do</h2>
<ul>
<li>Before fitting a bumper, guard, winch or grille on a vehicle with front radar, confirm the part is approved for that exact radar version. A part that cleared last year's radar may not clear this year's.</li>
<li>Don't wait for a warning light. The Altec report says a blocked radar gives the driver no alert.</li>
<li>If a customer reports phantom braking, look at what's mounted in front of the radar, and at the radar's mounting, before anything else.</li>
<li>If the radar or its mount has been moved, follow the manufacturer's calibration procedure and keep the report with the repair order.</li>
</ul>
<p>Need a radar or camera calibration after a repair? <a href="/book/">Send us the VIN</a>.</p>
""",
        "sources": [
            ("The BRAKE Report: Altec Recalls 38 Utility Trucks as Bumper Guard Blocks Bendix Radar", "https://thebrakereport.com/altec-recall-bumper-guard-blocks-bendix-radar/"),
            ("U.S. DOT open data: NHTSA recalls dataset", "https://data.transportation.gov/api/v3/views/6axg-epim/export.csv?accessType=DOWNLOAD"),
            ("The BRAKE Report: Altec Bendix Braking Recall Covers 55 Units", "https://thebrakereport.com/altec-bendix-braking-recall-26v541/"),
            ("Vehicle Service Pros: NHTSA Recalls Dec. 14-18, 2026", "https://www.vehicleservicepros.com/industry-news/service-repair/article/55426134/national-highway-traffic-safety-administration-nhtsa-nhtsa-recalls-dec-1418-2026-ford-mazda-and-ram"),
        ],
    },
    {
        "slug": "nhtsa-workshop-aftermarket-modifications-adas",
        "kind": "Regulation",
        "date": "2026-12-21",
        "title": "NHTSA Takes a Hard Look at Lift Kits, Bumpers and ADAS",
        "seo_title": "NHTSA Workshop: Lift Kits, Bumpers and ADAS",
        "desc": "NHTSA held a public workshop on how lifts, bumpers, grilles and other modifications affect driver assistance sensors. What it means for shops.",
        "body": """
<p>On December 10, 2026, NHTSA held a public workshop in Washington on what happens to driver assistance systems when a vehicle is modified. No new rule came out of it, but it shows where the agency is looking, and it's a useful reminder for any shop that works on lifted or customized vehicles.</p>

<h2>What NHTSA said</h2>
<p>NHTSA Administrator Jonathan Morrison said these systems are tuned to the vehicle as it leaves the factory. Changes to ride height, suspension, bumper shape or body panels can change where a sensor points or what it sees. He gave two examples:</p>
<ul>
<li>A two-inch lift could shift a radar's vertical view enough that pedestrian automatic emergency braking might miss a small child in front of the vehicle.</li>
<li>A custom grille can get in the way of a sensor's signal.</li>
</ul>
<p>He also said the goal isn't to limit customization.</p>

<h2>What the calibration industry said</h2>
<p>Stew Peregrine, who leads ADAS in North America for equipment maker Autel, told the workshop that lifts, lowering kits and oversized tires change a vehicle's height, pitch and roll, which changes radar and camera angles. Bumpers, winches, wraps and tint can also affect what sensors pick up. He recommended physically measuring sensor angles before almost every calibration, and every time on a modified vehicle. He also said shops carry the liability today.</p>
<p>Peter Brown of the Auto Glass Safety Council told glassBYTEs his main worry is that vehicle technology is moving faster than the workforce trained to service it.</p>

<h2>What it didn't cover</h2>
<p>Calibration after a crash or a routine repair, like a windshield or bumper replacement, was outside the scope. NHTSA plans a separate event on vehicle, maintenance and repair affordability in early 2027.</p>

<h2>How to comment</h2>
<p>The docket is NHTSA-2026-1882 at regulations.gov. The published deadlines don't match: Morrison's remarks say January 27, while the October Federal Register notice says April 19, 2027. If you plan to comment, use the earlier date to be safe.</p>

<h2>What shops should do</h2>
<ul>
<li>Note lifts, lowering kits, tire size changes, aftermarket bumpers, winches and grilles at check-in, with photos.</li>
<li>Ask the customer whether anything was calibrated after the modification.</li>
<li>Check the automaker's procedure for ride height and sensor angle limits. If the vehicle is outside them, tell the customer in writing before any calibration.</li>
<li>Keep the measurements with the calibration report.</li>
</ul>
<p>Related: <a href="/services/radar-calibration/">front radar calibration</a> and this week's <a href="/news/adas-recalls-week-of-december-21-2026/">recall over a bumper guard that blocks the radar</a>. Have a vehicle that needs calibrating? <a href="/book/">Send us the VIN</a>.</p>
""",
        "sources": [
            ("NHTSA: Aftermarket Modifications and ADAS Performance Workshop Brief Opening Remarks", "https://www.nhtsa.gov/speeches-presentations/aftermarket-modifications-and-adas-performance-workshop-brief-opening"),
            ("NHTSA: ADAS Workshop on Aftermarket Modifications and ADAS Performance", "https://www.nhtsa.gov/events/adas-workshop-aftermarket-modifications-and-adas-performance"),
            ("Federal Register, Oct. 29, 2026: NHTSA Workshop on Aftermarket Modifications and ADAS Performance", "https://www.federalregister.gov/documents/2026/10/29/2026-22067/nhtsa-workshop-on-aftermarket-modifications-and-adas-performance"),
            ("Vehicle Service Pros: Autel Senior Director of ADAS addresses calibration challenges at NHTSA ADAS Workshop", "https://www.vehicleservicepros.com/industry-news/news/55425275/autel-autel-senior-director-of-adas-addresses-calibration-challenges-at-nhtsa-adas-workshop"),
            ("glassBYTEs: AGSC Participates in NHTSA ADAS Workshop", "https://glassbytes.com/2026/12/agsc-participates-in-nhtsa-adas-workshop/"),
        ],
    },
    {
        "slug": "adas-camera-radar-recalls-december-2026",
        "kind": "Recall roundup",
        "date": "2026-12-14",
        "title": "ADAS and Camera Recalls to Check This December",
        "seo_title": "ADAS, Camera and Radar Recalls: December 2026 Roundup",
        "desc": "Open recalls involving front cameras, radar, automatic emergency braking and backup cameras, with NHTSA numbers, affected models and the fix for each.",
        "body": """
<p>Most recalls tied to driver assistance systems are fixed with a software update, but they still bring the car into a shop, and some fixes involve replacing or re-aiming a sensor. Here are the open recalls we're tracking this month. Check any vehicle by VIN at <a href="https://www.nhtsa.gov/recalls" target="_blank" rel="noopener">nhtsa.gov/recalls</a>.</p>

<h2>Kenworth and Peterbilt: radar may brake for the wrong lane</h2>
<p><strong>NHTSA 26V744</strong> covers about 6,185 model year 2027 Kenworth T680, T880 and W990 trucks and Peterbilt 567, 579 and 589 trucks. The forward radar can treat stopped or slow vehicles in the lane to the left as if they were ahead of the truck, which can trigger unintended braking. PACCAR traced it to a parameter data set that wasn't written correctly into the radar's memory, so the radar fell back to a default position setting. Dealers will update the radar software at no charge, and owner letters are scheduled for January 10, 2027.</p>

<h2>Hyundai Tucson and Santa Cruz: front camera software can trigger braking early</h2>
<p><strong>NHTSA 26V316</strong> covers about 421,000 2025-2026 Santa Cruz, Tucson, Tucson Hybrid and Tucson Plug-In Hybrid vehicles. Software in the front camera can make the forward collision avoidance system activate too early and apply the brakes unexpectedly. Dealers update the front camera software for free.</p>

<h2>Ram 1500: backup camera may not display</h2>
<p><strong>NHTSA 26V560</strong> covers about 239,131 2025-2026 Ram 1500 pickups built between October 6, 2023 and February 23, 2026. Radio software can keep the rearview image from showing when the truck is shifted into reverse. The fix is a radio software update, by a dealer or over the air. A larger Stellantis campaign, <strong>NHTSA 26V531</strong>, covers roughly 844,000 mostly 2026 Jeep, Ram, Chrysler and Dodge vehicles for a similar blank backup camera problem.</p>

<h2>Mitsubishi Outlander: infotainment software blanks the backup camera</h2>
<p><strong>NHTSA 26V549</strong> covers 67,146 vehicles: 65,940 2025-2026 Outlanders and 1,206 2026 Outlander PHEVs. The infotainment software can keep the backup camera image from appearing in reverse. Mitsubishi says the camera itself isn't defective; dealers update the software.</p>

<h2>Honda Prologue and Acura ZDX: moisture inside the rear camera</h2>
<p><strong>NHTSA 26V306</strong> covers 59,887 vehicles. The rear camera housing may not be bonded properly, letting moisture in and corroding the electronics, so the image can turn blurry, distorted or black. Check with a dealer on the remedy for a specific VIN.</p>

<h2>Why calibration matters: the Altec radar recall</h2>
<p>One recall this year shows exactly what calibration is for. Altec recalled 55 aerial devices and digger derricks (<strong>NHTSA 26V541</strong>) because the front radar box was moved while installing a front bumper and the Bendix automatic braking system was never recalibrated for its new position. An uncalibrated system may not respond as designed and can delay braking. The fix is to recalibrate it. The same thing applies to passenger cars: when a bumper, grille, bracket or windshield moves a sensor, the automaker's procedure usually calls for a calibration.</p>

<h2>Still under investigation: Freightliner phantom braking</h2>
<p>NHTSA upgraded its look at false automatic emergency braking events on 2017-2022 Freightliner Cascadia and Western Star 5700 trucks to an Engineering Analysis (EA25006) in October 2025. It isn't a recall, but it's worth watching for fleets.</p>

<h2>What shops should do</h2>
<ul><li>Run the VIN for open recalls at check-in, especially on cars coming in with a driver assistance warning.</li><li>Recall software updates don't replace a calibration the repair itself requires. If you replaced a windshield or moved a radar, follow the OEM procedure.</li><li>Keep the recall number on the repair order so the insurer and the owner can see what was done.</li></ul>
<p>Need a calibration after a repair? <a href="/book/">Send us the VIN</a>.</p>
""",
        "sources": [
            ("NHTSA Part 573 Safety Recall Report 26V744 (PACCAR)", "https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V744-0157.pdf"),
            ("FreightWaves: PACCAR recalls 6,185 trucks over radar braking fault", "https://www.freightwaves.com/news/paccar-kenworth-peterbilt-radar-braking-recall"),
            ("The Trucker: NHTSA reports recalls for over 8,000 trucks", "https://www.thetrucker.com/?p=836346"),
            ("NHTSA recall acknowledgement 26V316 (Hyundai)", "https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V316-3820.pdf"),
            ("NHTSA recall acknowledgement 26V560 (Ram 1500)", "https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V560-5011.pdf"),
            ("WardsAuto: FCA US recalls 239K Ram 1500 pickups over backup camera failure", "https://www.wardsauto.com/news/fca-us-recalls-239k-ram-1500-pickup-trucks-over-backup-camera-failure/830589/"),
            ("Settlement Insight: Stellantis rearview camera recall 26V531000 and 26V560000", "https://settlementinsight.com/stellantis-rearview-camera-recall"),
            ("NHTSA Part 573 Safety Recall Report 26V549 (Mitsubishi)", "https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V549-3979.pdf"),
            ("autoevolution: 67,146 Mitsubishi Outlander vehicles recalled over software bug", "https://www.autoevolution.com/news/67146-mitsubishi-outlander-vehicles-recalled-over-software-bug-275007.html"),
            ("NHTSA Part 573 Safety Recall Report 26V306 (Honda)", "https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V306-9677.pdf"),
            ("NHTSA Part 573 Safety Recall Report 26V541 (Altec)", "https://static.nhtsa.gov/odi/rcl/2026/RCLRPT-26V541-0509.pdf"),
            ("The Brake Report: Altec Bendix braking recall 26V541", "https://thebrakereport.com/altec-bendix-braking-recall-26v541/"),
            ("The Brake Report: NHTSA expands probe into Daimler Trucks AEB errors", "https://thebrakereport.com/nhtsa-expands-probe-into-daimler-trucks-automatic-emergency-braking-errors/"),
        ],
    },
    {
        "slug": "nhtsa-proposes-aeb-rule-delay-2031",
        "kind": "Regulation",
        "date": "2026-12-14",
        "title": "NHTSA Proposes Pushing the Automatic Emergency Braking Deadline to 2031",
        "seo_title": "NHTSA Proposes AEB Rule Delay to 2031 (FMVSS 127)",
        "desc": "NHTSA proposed moving the FMVSS 127 automatic emergency braking deadline for new cars from September 2029 to September 2031. What changed, what didn't, and what it means for repairs.",
        "body": """
<p>The federal rule that requires automatic emergency braking (AEB) on new cars and light trucks may take effect two years later than planned. NHTSA published a proposal in the Federal Register on November 27, 2026 to move the compliance date for FMVSS No. 127 from September 1, 2029 to September 1, 2031 for major automakers.</p>

<h2>What the rule requires</h2>
<p>NHTSA finalized FMVSS 127 on May 9, 2024. It requires forward collision warning, automatic emergency braking and pedestrian automatic emergency braking on new passenger cars and light trucks. When it finalized the rule, NHTSA estimated it would save at least 360 lives and prevent at least 24,000 injuries a year.</p>

<h2>Why NHTSA wants more time</h2>
<p>The agency says the 2029 date may be impracticable for the industry, pointing to results from high-speed and low-light testing, and it wants to give automakers more time to tune AEB and pedestrian AEB systems to the standard. It's also asking for comments on other possible changes to the rule.</p>

<h2>Nothing has changed yet</h2>
<p>This is a proposal, not a final rule. Until NHTSA reviews comments and publishes a final rule, the September 1, 2029 date stays in place. Public comments are open until January 26.</p>

<h2>What it means for repairs</h2>
<p>A later deadline doesn't change what's already on the road. Many new vehicles already come with automatic emergency braking, and those systems depend on a front camera, a front radar or both being aimed exactly where the automaker designed them. After a windshield replacement, bumper or grille repair, or a radar bracket change, the automaker's procedure usually calls for a calibration, whatever the federal timeline does.</p>
<p>Related: <a href="/services/radar-calibration/">front radar calibration</a> and <a href="/services/windshield-camera-calibration/">windshield camera calibration</a>.</p>
""",
        "sources": [
            ("Federal Register, Nov. 27, 2026: FMVSS No. 127 proposed rule (2026-24140)", "https://www.govinfo.gov/content/pkg/FR-2026-11-27/html/2026-24140.htm"),
            ("The Brake Report: NHTSA proposes two-year delay of automatic emergency braking rule", "https://thebrakereport.com/nhtsa-proposes-aeb-rule-delay-fmvss-127-2031/"),
            ("EVXL: NHTSA proposes delaying automatic braking rule two years, to 2031", "https://evxl.co/2026/11/27/nhtsa-proposes-delaying-automatic-braking-rule-2031/"),
            ("NHTSA press release: final rule on FMVSS No. 127 (2024)", "https://www.nhtsa.gov/press-releases/nhtsa-fmvss-127-automatic-emergency-braking-reduce-crashes"),
            ("Recording Law: NHTSA proposes two-year delay of the FMVSS 127 AEB mandate", "https://www.recordinglaw.com/news/nhtsa-aeb-fmvss-127-compliance-delay-proposed/"),
        ],
    },
    {
        "slug": "insurers-push-back-on-adas-calibration-payments",
        "kind": "Industry",
        "date": "2026-12-14",
        "title": "Shops Report More Insurer Pushback on ADAS Calibration Payments",
        "seo_title": "Insurer Pushback on ADAS Calibration Payments Grows",
        "desc": "Collision shops report insurers limiting what they pay for ADAS calibrations, and surveys show pushback is one of the biggest problems shops face. What's driving it and how to document calibrations so they get paid.",
        "body": """
<p>Getting paid for ADAS calibrations is getting harder for many repair shops. A December 10 report from glassBYTEs says collision shops are seeing Allstate and National General limit calibration payments based on information from Kinetic, an automotive technology company.</p>

<h2>What's being reported</h2>
<ul>
<li>Kinetic's software identifies which calibrations a vehicle needs. Since March 2025 it can also show insurer-specific prices, and 2026 updates added pricing by ZIP code and separate prices for static and dynamic calibrations.</li>
<li>The venture arms of Allstate and Liberty Mutual took part in Kinetic's $21 million funding round in June 2024.</li>
<li>Not every shop sees a problem. The president of a Minnesota glass company told glassBYTEs that Allstate pays on par with most insurers for his calibrations, while National General pays somewhat less.</li>
<li>The report doesn't include a statement from Allstate on how it sets calibration payments.</li>
</ul>

<h2>The surveys say it's widespread</h2>
<p>In ADAS Depot's 2026 benchmark survey, 70% of respondents named insurance pushback as one of their biggest challenges, and nearly half said it's getting worse. Earlier in 2026, a Revv survey of about 300 collision and mechanical shops found 77% reported pushback from insurers on calibration charges, usually over documentation or whether a calibration was required at all. The same survey found 61% of repairs now involve some kind of calibration, but only 44% of shops said they're fully equipped for ADAS work.</p>

<h2>How to keep calibrations from getting cut</h2>
<p>Most pushback comes down to proof. The calibrations that get paid are the ones that show the automaker required them and that they were done:</p>
<ul><li>The OEM procedure or position statement for that VIN</li><li>Pre and post repair scans</li><li>The calibration report from the equipment</li><li>Setup photos showing target placement</li><li>A clear line on the estimate, usually as a sublet</li></ul>
<p>Every ADAS Echo job comes with that documentation. See our <a href="/guides/insurance-documentation-checklist/">insurance documentation checklist</a> or <a href="/body-shops/">how sublet calibration works</a>.</p>
""",
        "sources": [
            ("glassBYTEs: Allstate and the debate over ADAS calibration reimbursement (Dec. 10, 2026)", "https://glassbytes.com/2026/12/allstate-and-the-debate-over-adas-calibration-reimbursement/"),
            ("Collision Repair: ADAS calibrations, businesses falling behind, Revv finds", "https://www.collisionrepairmag.com/technology/article/15818912/revv-adas-calibrations-businesses-falling-behind-revv-finds"),
        ],
    },
    {
        "slug": "winter-windshield-damage-western-nc-camera-calibration",
        "kind": "Local",
        "date": "2026-12-14",
        "title": "Winter Roads in Western NC Mean More Windshield Chips. Here's What That Does to Your Camera",
        "seo_title": "Western NC Winter Windshield Damage and Camera Calibration",
        "desc": "Salt and sand on Western North Carolina roads bring rock chips and cracked windshields. When a windshield is replaced, the camera behind it usually needs calibrating. What Asheville-area drivers and shops should know.",
        "body": """
<p>Winter in the mountains means treated roads. NCDOT crews pre-treat with brine before storms, then spread salt to melt snow and ice and sand to add traction. The department can store up to 180,000 tons of salt and sand and 2.3 million gallons of brine for the season.</p>
<p>That sand and grit gets kicked up by traffic for weeks after a storm, especially on I-26, I-40 and the steep two-lane roads around Asheville. The result for a lot of drivers is a chipped or cracked windshield.</p>

<h2>Why a new windshield matters for driver assistance</h2>
<p>On most newer vehicles, the forward camera for lane keeping, automatic emergency braking and sign reading is mounted to the windshield behind the rearview mirror. When the glass is replaced, the camera comes off and goes back on a new piece of glass, and its aim can shift. Most automakers call for a camera calibration after windshield replacement, and some also need one after related work like an alignment.</p>

<h2>What to do if you've got a chip</h2>
<ul><li>Small chips can often be repaired before they spread, which keeps the original glass and the camera untouched.</li><li>If the windshield needs replacing, ask whether the shop will calibrate the camera afterward and give you the report.</li><li>Watch for warnings after replacement, like lane keep assist unavailable or a camera fault. That's usually a sign the camera needs calibrating.</li></ul>

<h2>For glass and body shops in Western NC</h2>
<p>Winter is the busiest stretch for glass work in the mountains. If you're installing windshields in Asheville, Arden, Hendersonville, Waynesville or nearby, a mobile calibration technician can calibrate at your shop so the car doesn't have to go to a dealer. See <a href="/glass-partners/">glass shop partners</a> or <a href="/western-nc/">our Western NC service area</a>.</p>
""",
        "sources": [
            ("NCDOT: Treating roads (brine, salt and sand)", "https://www.ncdot.gov/travel-maps/traffic-travel/severe-weather/Pages/treating-roads.aspx"),
            ("NCDOT: Winter weather preparation and storage capacity", "https://www.ncdot.gov/travel-maps/traffic-travel/severe-weather/Pages/winter.aspx"),
        ],
    },
]

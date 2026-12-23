"""Dec 17 additions: Toyota page upgrade, new guides, cost guide rewrite."""

TOYOTA_SYSTEM = (
    "Toyota Safety Sense (TSS) is Toyota's package of driver-assist features. Depending on the model year it includes the "
    "Pre-Collision System with Pedestrian Detection (PCS), Lane Departure Alert or Lane Tracing Assist, Automatic High Beams, "
    "Dynamic Radar Cruise Control and Road Sign Assist. Lexus uses the same hardware under the name Lexus Safety System+. "
    "Most versions use two sensors working together: a camera at the top of the windshield and a millimeter-wave radar "
    "behind the front emblem or lower grille."
)

TOYOTA_NOTES = (
    "Toyota's repair information calls for the forward camera to be calibrated after windshield replacement or camera "
    "removal, and for the front radar to be calibrated after the bumper, grille, emblem or radar bracket is removed or "
    "replaced, and after some alignments. Because the camera and radar share data, a fault in one can switch off several "
    "TSS features at once."
)

TOYOTA_EXTRA = """
<h2>TSS versions you will see in the shop</h2>
<ul>
<li><strong>TSS-P and TSS-C (2015 to about 2019):</strong> the first generation. TSS-P pairs a camera with radar; TSS-C on some smaller cars used a camera with a laser sensor.</li>
<li><strong>TSS 2.0 and 2.5 / 2.5+ (about 2019 to 2023):</strong> adds Lane Tracing Assist, low-light pedestrian and cyclist detection, and Road Sign Assist on many models.</li>
<li><strong>TSS 3.0 (2023 and newer models):</strong> wider-view camera and radar, Proactive Driving Assist and more intersection support. Some features receive software updates over time.</li>
</ul>
<p>The version matters because target setups and procedures differ. The technician confirms it by VIN before the job.</p>

<h2>"Pre-Collision System Malfunction" or "PCS Unavailable"</h2>
<p>Toyota shows two different kinds of messages, and they mean different things:</p>
<ul>
<li><strong>"Unavailable" or "Clean sensor":</strong> the system is temporarily off, usually because the radar cover or windshield in front of the camera is blocked by snow, mud, ice or a sticker. Toyota's manuals say to clean the sensor area, and the message clears once conditions return to normal.</li>
<li><strong>"Malfunction" with a flashing PCS light:</strong> the system has found a fault. Toyota's instruction is to have the vehicle inspected. After a collision, a windshield, bumper or grille repair, or an alignment, the most common cause is a sensor that is out of aim and needs calibration.</li>
</ul>
<p>There is no button that "resets" a PCS malfunction caused by misalignment. A scan tool reads the stored codes, and the camera or radar is calibrated to Toyota's procedure. After that, the warning clears.</p>
<p>Also see <a href="/warning-lights/pre-collision-system-malfunction/">pre-collision system malfunction</a> and <a href="/after/windshield-replacement/">calibration after windshield replacement</a>.</p>

<h2>Common Triangle and Western NC jobs</h2>
<ul>
<li>RAV4, Camry, Corolla, Highlander, Tacoma and Sienna after windshield replacement (camera)</li>
<li>Front bumper or grille repairs with the radar behind the Toyota emblem (radar)</li>
<li>Lifted Tacomas and Tundras with larger tires, where the radar's view changes</li>
<li>Lexus RX, NX and ES with Lexus Safety System+</li>
</ul>
"""

GUIDES_NEW = [
    {
        "slug": "tesla-approved-body-shops",
        "title": "Tesla-Approved Body Shops in the Triangle and Asheville",
        "kw": "Tesla approved body shop Raleigh",
        "desc": "Where to get a Tesla repaired after a collision in Raleigh, Durham, Cary, Chapel Hill and Asheville, and what to know about camera calibration afterward.",
        "body": """<p>Tesla keeps its own list of approved body shops, and only shops on it are factory trained and equipped for Tesla structural repairs. Before you choose a shop, confirm its current status in the Tesla app or on Tesla's "Find Us" page, since approvals change.</p>
<h2>Triangle</h2>
<ul>
<li><strong>Tesla Collision Raleigh</strong> (operated by Tesla): 1700 Garner Station Blvd, Raleigh, NC 27603. Listed on Tesla's body shop directory.</li>
<li><strong>Relentless Collision</strong>: Raleigh (2620 Westinghouse Blvd, 919-747-9165), Cary (1640 Piney Plains Rd, 984-465-1026) and Durham (442 Martin Luther King Jr Pkwy, 984-278-6623). The company states on its website that all three locations are Tesla Approved.</li>
</ul>
<h2>Asheville and Western NC</h2>
<ul>
<li><strong>ABRA Auto Body Asheville</strong>: 611 Brevard Rd, Asheville, 828-210-9292. Its location page lists a Tesla Structural certification.</li>
<li>The nearest Tesla-operated collision center to Western NC is Tesla Collision Charlotte, 1845 Sardis Rd N, Charlotte.</li>
</ul>
<p class="note">Listings are based on Tesla's public directory and each shop's own website as of December 2026. ADAS Echo is not affiliated with Tesla or with these shops, and no shop pays to be listed. Shops can email us with corrections.</p>
<h2>Cameras after Tesla repairs</h2>
<p>Tesla's driver-assist features run on cameras (newer models dropped radar and ultrasonic sensors), so windshield, bumper, fender and pillar repairs can affect them. Teslas recalibrate their cameras partly on their own while driving, but after many repairs Tesla's service information calls for a calibration to be started and verified with Tesla's diagnostic software. Approved shops handle this as part of the repair.</p>
<p>See <a href="/makes/tesla/">Tesla camera calibration</a> for more.</p>""",
        "faq": [
            ("Can any body shop repair my Tesla?", "Cosmetic work can be done by many shops, but Tesla recommends its approved body shops, which are trained and equipped to restore structural integrity and finish to Tesla's specifications."),
            ("How do I check if a shop is Tesla approved?", "Use the Tesla app or Tesla's Find Us page and filter for body shops. Approvals change, so check before you book."),
        ],
    },
    {
        "slug": "fmvss-127-explained",
        "title": "FMVSS 127 Explained: The Automatic Emergency Braking Rule",
        "kw": "FMVSS 127",
        "desc": "What the federal automatic emergency braking standard requires, the current compliance dates, and what it means for repairs and calibration.",
        "body": """<p>Federal Motor Vehicle Safety Standard No. 127 is NHTSA's rule requiring automatic emergency braking on new light vehicles. It was adopted in a final rule on May 9, 2024.</p>
<h2>What it requires</h2>
<ul>
<li><strong>Forward collision warning (FCW):</strong> alerts the driver when a crash with a vehicle ahead is imminent.</li>
<li><strong>Automatic emergency braking (AEB):</strong> brakes automatically if the driver doesn't, including at highway speeds.</li>
<li><strong>Pedestrian AEB (PAEB):</strong> detects and brakes for pedestrians, in daylight and darkness.</li>
<li><strong>Malfunction warning:</strong> the driver must be told when the system isn't working.</li>
</ul>
<h2>Compliance dates</h2>
<ul>
<li><strong>Original rule:</strong> all new light vehicles by September 1, 2029, with small-volume and final-stage manufacturers by September 1, 2030.</li>
<li><strong>Proposed delay (November 2026):</strong> NHTSA proposed moving the deadline to September 1, 2031 for major automakers, with small-volume manufacturers in 2032. Public comments are open through late January 2027 under docket NHTSA-2026-2476. The delay isn't final until NHTSA issues a final rule.</li>
</ul>
<p>Read our news post: <a href="/news/nhtsa-proposes-aeb-rule-delay-2031/">NHTSA proposes delaying the AEB rule to 2031</a>.</p>
<h2>What it means for repairs</h2>
<p>Most new vehicles already have AEB, and the rule's tougher performance tests push automakers toward more capable cameras and radar. Those sensors are aimed to fractions of a degree, so calibration after windshield, bumper, grille and alignment work becomes even more important. A malfunction warning that FMVSS 127 requires is also what a driver sees when a sensor is out of calibration after a repair.</p>""",
        "faq": [
            ("Is automatic emergency braking required by law?", "FMVSS 127 requires AEB on new light vehicles from the compliance date. The current rule says September 1, 2029, and NHTSA has proposed moving it to September 1, 2031."),
            ("Does FMVSS 127 apply to cars already on the road?", "No. It applies to new vehicles manufactured after the compliance date."),
        ],
    },
    {
        "slug": "ultrasonic-sensors-adas",
        "title": "Ultrasonic Sensors in ADAS: Parking Sensors Explained",
        "kw": "ultrasonic sensors in ADAS",
        "desc": "How the round parking sensors in your bumper work, what they control, and whether they need calibration after bumper repairs.",
        "body": """<p>Ultrasonic sensors are the small round discs in the front and rear bumper covers. They send out high-frequency sound pulses and time the echo to measure how far away an object is, which makes them good at very short distances.</p>
<h2>What they control</h2>
<ul>
<li>Parking distance warnings (the beeping as you get closer)</li>
<li>Parking Support Brake and other low-speed auto-braking</li>
<li>Active or automated park assist on some models</li>
</ul>
<p>They are not the same as the radar behind the bumper used for blind spot monitoring and adaptive cruise. Those need their own <a href="/services/radar-calibration/">radar calibration</a>.</p>
<h2>Do they need calibration after a bumper repair?</h2>
<p>Usually they need a system check rather than a full calibration. Most automakers don't publish an aiming procedure for park assist sensors, but call for an operation check after the bumper cover is removed, a sensor is replaced or there was an impact near it. Some models do require a calibration or a sensor learn with a scan tool, so the VIN-specific procedure decides.</p>
<h2>Repair details that matter</h2>
<ul>
<li><strong>Sensor brackets and angles:</strong> a bracket glued at the wrong angle can make a sensor see the ground or miss objects.</li>
<li><strong>Paint thickness:</strong> heavy paint or filler over a sensor can mute it. Automakers limit refinish thickness in these areas.</li>
<li><strong>Bumper cover repairs:</strong> some automakers don't allow repairs near sensor mounts.</li>
</ul>
<h2>Teslas without ultrasonic sensors</h2>
<p>Tesla removed ultrasonic sensors from new Model 3 and Model Y vehicles starting in late 2022 and now uses cameras for parking distance. Older Teslas still have them.</p>
<p>See <a href="/services/parking-sensor-calibration/">parking sensor calibration</a>.</p>""",
        "faq": [
            ("Why are my parking sensors beeping constantly after a repair?", "Common causes are a sensor mounted at the wrong angle, a loose connector, or paint or filler over the sensor face. A scan and system check finds which one."),
            ("Do ultrasonic sensors work in rain or snow?", "Heavy snow, ice, mud or water on the sensor face can cause false alerts or switch the system off until it's cleaned."),
        ],
    },
]

COST_BODY = """<p>Calibration prices depend on the vehicle, which systems need calibrating, and whether the job is static, dynamic or both. Here's what national data and repair estimates show.</p>
<h2>Typical ranges</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical cost</th></tr></thead><tbody>
<tr><td>Windshield camera calibration (with glass replacement)</td><td>About $250 to $450 for the calibration. AAA found the ADAS part of a windshield job averaged $360.</td></tr>
<tr><td>Front radar calibration</td><td>About $250 to $500 for calibration alone; $500 to $1,300 if the radar sensor is replaced (AAA)</td></tr>
<tr><td>Blind spot (rear corner radar)</td><td>About $200 to $400 per side</td></tr>
<tr><td>360 / surround camera calibration</td><td>About $300 to $600</td></tr>
<tr><td>Ultrasonic parking sensors</td><td>Usually a system check; $300 to $1,000 if sensors are replaced (AAA)</td></tr>
<tr><td>Pre and post repair scans</td><td>About $100 to $150 combined, often billed separately</td></tr>
</tbody></table>
<p class="note">Ranges are ADAS Echo's estimates, informed by AAA's ADAS repair research and published repair-estimate data. Your price depends on the VIN, the systems involved and what the automaker requires.</p>
<h2>What drives the price</h2>
<ul><li>Number of systems (camera, front radar, blind spot, 360)</li><li>Static, dynamic or both</li><li>Make-specific steps, such as gateway access or special targets</li><li>Whether the car has to be taken to a dealer</li></ul>
<h2>Dealer vs mobile calibration</h2>
<p>Dealers often charge more and the car has to be driven or towed there and back. Mobile calibration is done at the body shop, which usually saves a day or more of cycle time.</p>
<h2>Does insurance pay?</h2>
<p>When the automaker requires the calibration for the repair, it's normally part of the claim. The OEM procedure and the scan and calibration reports are what get it approved. See <a href="/insurance/">insurance and documentation</a>.</p>
<p>For body shops, see <a href="/pricing/">our pricing approach</a>.</p>"""

COST_FAQ = [
    ("How much does ADAS calibration cost?", "Most single calibrations run about $250 to $500. A windshield camera calibration is typically $250 to $450, and jobs with several systems cost more because each calibration is its own line."),
    ("Does insurance cover ADAS calibration?", "Usually, when the automaker's repair procedure requires it. The shop lists it on the estimate with the OEM procedure as support."),
    ("Why does a windshield calibration cost so much?", "It takes specialized targets, a level space, OEM-level software and often a road drive. Done wrong, the safety systems can't be trusted."),
]

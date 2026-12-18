"""Dec 18 additions: windshield and blind spot service expansions, new guides, city ZIPs and prices, mobile lead page."""

PRICE_NOTE = "Prices are ADAS Echo's 2026 to 2027 estimates for North Carolina, informed by AAA's ADAS repair research and published repair-estimate data. Your price depends on the VIN, the systems involved and what the automaker requires."

# ---------------- city ZIP codes and price notes
CITY_ZIPS = {
    "chapel-hill": "27514, 27515, 27516, 27517",
    "durham": "27701, 27703, 27704, 27705, 27707, 27712, 27713",
    "raleigh": "27601, 27603, 27604, 27605, 27606, 27607, 27608, 27609, 27610, 27612, 27613, 27614, 27615, 27616, 27617",
    "cary": "27511, 27513, 27518, 27519",
    "carrboro": "27510",
    "hillsborough": "27278",
    "apex": "27502, 27523, 27539",
    "asheville": "28801, 28803, 28804, 28805, 28806",
    "arden": "28704",
    "fletcher": "28732",
    "weaverville": "28787",
    "black-mountain": "28711",
    "candler": "28715",
    "hendersonville": "28739, 28791, 28792",
    "mills-river": "28759",
    "waynesville": "28785, 28786",
    "brevard": "28712",
    "mars-hill": "28754",
}

CITY_PRICE_ROWS = [
    ("Windshield camera calibration", "$250 to $450"),
    ("Front radar calibration", "$250 to $500"),
    ("Blind spot radar (per side)", "$200 to $400"),
    ("360 / surround cameras", "$300 to $600"),
    ("Pre and post repair scans", "$100 to $150 combined"),
]

# ---------------- windshield service expansion
WINDSHIELD_EXTRA = """
<h2>Why it matters</h2>
<p>The forward camera decides where the lane lines are and how far away the car ahead is. If it's aimed even slightly off after new glass goes in, lane keeping can steer toward the edge of the lane, emergency braking can react late or brake for nothing, and automatic high beams can misbehave. Most automakers make calibration a required step whenever the windshield is replaced, not an optional extra.</p>

<h2>How much windshield calibration costs (2026 to 2027)</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical cost in NC</th></tr></thead><tbody>
<tr><td>Static or dynamic camera calibration</td><td>$250 to $450</td></tr>
<tr><td>Both static and dynamic (some Honda, Nissan, Toyota and GM models)</td><td>$350 to $550</td></tr>
<tr><td>Luxury and European models (special targets, gateway access)</td><td>$400 to $700</td></tr>
<tr><td>Pre and post scans, if billed separately</td><td>$100 to $150</td></tr>
</tbody></table>
<p class="note">Estimates. AAA found the ADAS part of a windshield replacement averaged about $360. See the full <a href="/guides/adas-calibration-cost/">ADAS calibration cost guide</a>.</p>

<h2>How it differs by vehicle</h2>
<ul>
<li><strong>Toyota and Lexus:</strong> most call for a static calibration with a target board, and many newer models also need a short drive. See <a href="/makes/toyota-safety-sense/">Toyota Safety Sense</a>.</li>
<li><strong>Honda and Acura:</strong> many models need an aiming target and a confirmation drive. See <a href="/makes/honda-sensing/">Honda Sensing</a>.</li>
<li><strong>Subaru EyeSight:</strong> stereo cameras that need a precise static setup and, on some years, glass from approved sources. See <a href="/makes/subaru-eyesight/">Subaru EyeSight</a>.</li>
<li><strong>Ford, GM and many Hyundai and Kia models:</strong> often a dynamic calibration on the road with a scan tool connected.</li>
<li><strong>Tesla:</strong> camera calibration is started with Tesla's service software, and the car finishes it while driving. See <a href="/makes/tesla/">Tesla</a>.</li>
<li><strong>Heads-up displays and rain sensors:</strong> some cars also need those reset after new glass.</li>
</ul>

<h2>How long it takes</h2>
<p>Most windshield camera calibrations take 30 to 90 minutes, after the glass adhesive has cured to the glass maker's safe drive-away time. Dynamic drives can take longer in bad weather or where lane markings are faded. See <a href="/guides/how-long-does-calibration-take/">how long calibration takes</a>.</p>

<h2>Things that cause trouble</h2>
<ul>
<li>Aftermarket glass with a different camera bracket or optical quality</li>
<li>A bracket that shifted or wasn't fully seated</li>
<li>Wheel alignment out of spec, since the camera is aimed relative to the car's thrust line</li>
<li>Low tire pressure or extra weight in the car during a static setup</li>
</ul>
<p>Related: <a href="/after/windshield-replacement/">calibration after windshield replacement</a> and <a href="/guides/static-adas-calibration/">static</a> vs <a href="/guides/dynamic-adas-calibration/">dynamic</a> calibration.</p>
"""

WINDSHIELD_FAQ = [
    ("Do I need calibration after windshield replacement?", "On most cars with a forward camera, yes. The automaker's repair procedure calls for calibration whenever the windshield is replaced or the camera is removed."),
    ("How much does windshield calibration cost?", "In North Carolina, most windshield camera calibrations run about $250 to $450. Cars that need both static and dynamic steps, and many luxury models, cost more."),
    ("How long does windshield calibration take?", "Usually 30 to 90 minutes once the glass adhesive has cured. Dynamic drives depend on weather and road markings."),
    ("Can I drive without calibrating after new glass?", "The car will drive, but lane keeping and emergency braking may not work correctly or may switch off. The automaker's procedure calls for calibration before the car is returned to the driver."),
    ("Is windshield calibration covered by insurance?", "Usually, when the automaker's procedure requires it. The calibration and scan reports are what get it approved."),
]

# ---------------- blind spot service expansion
BLIND_EXTRA = """
<h2>How blind spot radar works</h2>
<p>Two radar sensors sit behind the rear bumper cover, one in each corner. They watch the lanes beside and behind the car for blind spot monitoring and, on most cars, rear cross traffic alert. Some cars also use them for lane change assist and rear automatic braking.</p>
<h2>What it costs</h2>
<p>About $200 to $400 per side in North Carolina, depending on the vehicle and whether the automaker requires a static target or a drive. Sensor replacement is extra.</p>
<h2>What to watch for</h2>
<ul>
<li>Bumper cover repairs or refinish over the sensor area, since filler and thick paint can block radar</li>
<li>Brackets bent in a rear-corner hit, even when the cover looks fine</li>
<li>Aftermarket bumper covers with different mounting points</li>
<li>Trailer hitches and bike racks that can block the sensors</li>
</ul>
<p>Also see the <a href="/warning-lights/blind-spot-warning-light/">blind spot warning light</a>.</p>
"""

BLIND_FAQ = [
    ("Does blind spot monitoring need calibration after a bumper repair?", "Often, yes. Most automakers call for calibration or an aiming check after the rear bumper cover is removed, a sensor or bracket is replaced, or there was a hit near the corner."),
    ("How much does blind spot calibration cost?", "About $200 to $400 per side in North Carolina, plus the sensor if it needs replacing."),
    ("Why is my blind spot light on after a repair?", "Common causes are a sensor out of aim, a bracket at the wrong angle, a connector left unplugged, or paint and filler over the sensor."),
]

# ---------------- extra Toyota sections
TOYOTA_MORE = """
<h2>How Toyota differs from other brands</h2>
<ul>
<li><strong>Camera and radar work as a pair.</strong> A misaimed camera can take radar cruise and pre-collision offline too, so one repair often triggers several warnings.</li>
<li><strong>Static targets are common.</strong> Many Toyotas need a measured target setup in a level bay rather than a simple drive.</li>
<li><strong>Radar behind the emblem.</strong> On many models the radar sits behind the Toyota logo, and an aftermarket or repainted emblem can block it.</li>
</ul>
<h2>Things to watch for</h2>
<ul>
<li>"Check PCS System" or "PCS Unavailable" on Lexus and Toyota after glass or bumper work</li>
<li>Non-OEM emblems or grille inserts on the radar path</li>
<li>Lift kits and oversized tires on Tacoma, Tundra and 4Runner changing the sensor angles</li>
<li>Alignment out of spec before calibration, which Toyota's procedure requires fixing first</li>
</ul>
"""

# ---------------- PCS warning addition (Lexus)
PCS_LEXUS = "<h2>Lexus: \"Check PCS System\" and \"Pre-Collision System Unavailable\"</h2><p>Lexus uses the same pre-collision hardware as Toyota under Lexus Safety System+. \"Unavailable\" usually means a blocked or dirty sensor area and clears on its own. \"Check PCS System\" or a malfunction message means the system found a fault, often a camera or radar out of aim after a repair, and needs a scan and calibration.</p>"

# ---------------- how long expansion
HOW_LONG_BODY = """<p>A single calibration usually takes <strong>30 minutes to 2 hours</strong>, including the scans. The bigger question is usually when the car is ready for it.</p>
<h2>Typical times by job</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical time</th></tr></thead><tbody>
<tr><td>Windshield camera (static)</td><td>45 to 90 minutes</td></tr>
<tr><td>Windshield camera (dynamic drive)</td><td>20 to 60 minutes of driving</td></tr>
<tr><td>Front radar</td><td>45 to 90 minutes</td></tr>
<tr><td>Blind spot radar (both sides)</td><td>45 to 90 minutes</td></tr>
<tr><td>360 / surround cameras</td><td>60 to 120 minutes</td></tr>
<tr><td>Several systems after a collision</td><td>2 to 4 hours</td></tr>
</tbody></table>
<h2>How it differs across cars</h2>
<ul>
<li><strong>Toyota, Lexus and Subaru:</strong> static target setups take time to measure, but finish predictably.</li>
<li><strong>Honda and some GM, Nissan and Hyundai models:</strong> may need a static setup plus a confirmation drive.</li>
<li><strong>Dynamic-only cars:</strong> quick in good conditions, slower in rain or on roads with faded lines.</li>
<li><strong>European and luxury models:</strong> extra steps for gateway access, coding and special targets.</li>
</ul>
<h2>Waiting on other repairs</h2>
<p>Calibration is one of the last steps in a repair. It has to wait until:</p>
<ul>
<li>The windshield adhesive reaches its safe drive-away time</li>
<li>Bumpers, brackets and sensors are fully reinstalled</li>
<li>The wheel alignment is done and in spec</li>
<li>Tires are inflated correctly and the fuel tank and cargo match the procedure</li>
<li>Any faults found in the pre-scan are repaired</li>
</ul>
<p>When a shop schedules the calibration for when those are done, most cars are finished the same day.</p>
<h2>Calibration by itself</h2>
<p>If nothing else is being repaired, such as a warning light with no recent work, plan on a scan first. If the fault is only a sensor out of aim, the calibration itself is usually done within an hour or two.</p>
<p>Also see <a href="/guides/static-adas-calibration/">static calibration</a> and <a href="/guides/dynamic-adas-calibration/">dynamic calibration</a>.</p>"""

HOW_LONG_FAQ = [
    ("How long does ADAS calibration take?", "Most single calibrations take 30 minutes to 2 hours. A car that needs several systems calibrated after a collision can take 2 to 4 hours."),
    ("Can I wait while it's done?", "For most single calibrations, yes. Multi-system jobs usually work best scheduled with the shop."),
    ("Why does my shop say calibration has to wait?", "The automaker requires the car to be fully repaired, aligned and set to spec first, and windshield adhesive has to cure before the car can be driven."),
]

# ---------------- new guides
NEW_GUIDES = [
    {
        "slug": "dynamic-adas-calibration",
        "title": "Dynamic ADAS Calibration: How It Works, Cost and Time",
        "kw": "dynamic ADAS calibration",
        "desc": "What dynamic ADAS calibration is, which cars need it, what it costs, how long it takes and what makes it fail.",
        "body": """<p>Dynamic calibration, sometimes called on-road or mobile calibration, aims a camera or radar while the car is driven. A scan tool is connected, the procedure is started, and the sensor learns its position from real lane lines, road edges and traffic.</p>
<h2>How it works</h2>
<ol><li>Pre-scan for faults and confirm the car is ready (alignment, tire pressure, no warning lights)</li>
<li>Start the calibration routine with a scan tool</li>
<li>Drive at the speed and on the road type the automaker specifies, often 20 to 60 mph on straight roads with clear lane markings</li>
<li>The scan tool confirms the calibration completed, then a post-scan checks for faults</li></ol>
<h2>Which cars use it</h2>
<p>Many Ford, GM, Hyundai, Kia, Nissan and Volkswagen models use dynamic calibration for forward cameras, and some use it for radar. Some Honda and Toyota models need a drive after a static setup. Tesla cameras finish calibrating on their own while driving after the routine is started.</p>
<h2>Cost</h2>
<p>Usually $200 to $400 in North Carolina, often a little less than a static calibration because there's no target setup. Cars that need both static and dynamic steps cost more. See the <a href="/guides/adas-calibration-cost/">cost guide</a>.</p>
<h2>How long it takes</h2>
<p>Usually 20 to 60 minutes of driving, plus scans. It can take longer if the roads, weather or traffic don't meet the conditions.</p>
<h2>What makes it fail</h2>
<ul><li>Rain, snow, fog or low sun glare</li><li>Faded or missing lane lines, construction zones and curvy roads</li><li>Heavy traffic that keeps the car below the required speed</li><li>Wheel alignment out of spec or a crooked steering wheel</li><li>Dirty glass or sensor covers</li></ul>
<h2>Dealer vs mobile</h2>
<p>Dealers often run dynamic calibrations too, but the car has to get there and back. A mobile calibrator drives the car from your shop with the same procedure and report.</p>
<p>Compare with <a href="/guides/static-adas-calibration/">static calibration</a>, or see <a href="/guides/static-vs-dynamic-calibration/">static vs dynamic</a> side by side.</p>""",
        "faq": [
            ("What is dynamic ADAS calibration?", "A calibration done by driving the car with a scan tool connected, so the camera or radar learns its aim from real lane lines and traffic."),
            ("How long does a dynamic calibration take?", "Usually 20 to 60 minutes of driving, plus pre and post scans. Bad weather or faded lane lines can make it take longer."),
            ("Is dynamic calibration as accurate as static?", "When the automaker specifies it, yes. The right method is whatever the automaker's procedure calls for that VIN."),
        ],
    },
    {
        "slug": "static-adas-calibration",
        "title": "Static ADAS Calibration: Targets, Setup, Cost and Time",
        "kw": "static ADAS calibration",
        "desc": "What static ADAS calibration is, the space and targets it needs, which cars require it, cost and how long it takes.",
        "body": """<p>Static calibration aims a camera or radar while the car is parked. Targets are placed at exact distances and heights from the car, and a scan tool tells the sensor to find them.</p>
<h2>What the setup needs</h2>
<ul><li>A level floor and enough space in front of (or around) the car, often 20 feet or more</li><li>Make-specific targets, reflectors or patterns</li><li>Measurements from the car's centerline and thrust line</li><li>Even lighting with no reflections or clutter behind the targets</li><li>The car at spec: tire pressure, fuel level, no extra cargo</li></ul>
<h2>Which cars need it</h2>
<p>Most Toyota, Lexus, Subaru and many Honda, Mazda, Mercedes-Benz and BMW systems call for static calibration for forward cameras, and many radars need a static target. 360 camera systems almost always use static mats or boards around the car.</p>
<h2>Cost</h2>
<p>Usually $250 to $500 in North Carolina, depending on the system and the target setup. See the <a href="/guides/adas-calibration-cost/">cost guide</a>.</p>
<h2>How long it takes</h2>
<p>Usually 45 to 90 minutes per system, most of it setup and measurement. Several systems on one car can take a few hours.</p>
<h2>Common problems</h2>
<ul><li>Uneven floors that tilt the car or the target</li><li>Targets measured from the wrong reference point</li><li>Reflective surfaces, windows or moving objects behind the target</li><li>Alignment out of spec before starting</li></ul>
<p>Compare with <a href="/guides/dynamic-adas-calibration/">dynamic calibration</a>, or see <a href="/guides/static-vs-dynamic-calibration/">static vs dynamic</a> side by side.</p>""",
        "faq": [
            ("What is static ADAS calibration?", "A calibration done with the car parked, using targets placed at measured distances so the camera or radar can find its exact aim."),
            ("How much space does static calibration need?", "It depends on the car, but many forward camera setups need a level area of 20 feet or more in front of the vehicle."),
            ("Can static calibration be done at my shop?", "Usually, if there's a level bay with enough room. A mobile calibrator brings the targets and equipment."),
        ],
    },
    {
        "slug": "adas-dtc-codes",
        "title": "ADAS DTCs: Trouble Codes After Collision and Glass Repair",
        "kw": "ADAS DTC",
        "desc": "What ADAS diagnostic trouble codes mean, the common types you'll see after a repair, and how pre and post scans catch them.",
        "body": """<p>A DTC (diagnostic trouble code) is a fault stored by a vehicle module. ADAS modules, like the forward camera, front radar and blind spot radars, store their own codes when something is wrong, and many of them also turn on a warning light.</p>
<h2>Types of ADAS codes</h2>
<ul>
<li><strong>Calibration not complete or not learned:</strong> the sensor was replaced, moved or reset and hasn't been calibrated.</li>
<li><strong>Sensor misalignment or aim out of range:</strong> the camera or radar can see, but it isn't pointing where it should.</li>
<li><strong>Lost communication (U-codes):</strong> a module isn't talking on the network, often an unplugged connector after a repair. For example, U0235 is lost communication with the front distance range (radar) sensor on many vehicles.</li>
<li><strong>Blocked or dirty sensor:</strong> snow, mud, a sticker or paint over the sensor.</li>
<li><strong>Internal sensor faults:</strong> the sensor itself has failed and needs replacing.</li>
<li><strong>Related system codes:</strong> steering angle, yaw rate or wheel speed faults can disable ADAS features even when the cameras and radars are fine.</li>
</ul>
<p>Exact code numbers and meanings vary by automaker, so the scan tool's description and the OEM repair information matter more than the number alone.</p>
<h2>Why pre and post scans matter</h2>
<p>A pre-repair scan records what was already stored before the repair, including faults with no warning light. A post-repair scan confirms nothing was left behind. Many automakers require both, and insurers increasingly expect the reports. See <a href="/services/pre-post-scans/">pre and post repair scans</a>.</p>
<h2>Clearing codes isn't a fix</h2>
<p>Clearing a calibration or misalignment code without calibrating usually brings it back, or leaves the system working poorly without a warning. The fix is the calibration or repair the procedure calls for, followed by a post-scan.</p>
<p>Related: <a href="/warning-lights/">ADAS warning lights</a> and <a href="/guides/insurance-documentation-checklist/">documentation checklist</a>.</p>""",
        "faq": [
            ("What is an ADAS DTC?", "A diagnostic trouble code stored by a driver-assist module, such as the forward camera or radar, when it detects a fault like misalignment, lost communication or an incomplete calibration."),
            ("Will clearing the code fix my ADAS warning?", "Usually not. If the sensor needs calibration or repair, the code and warning come back. The fix is the procedure the automaker calls for."),
            ("Do I need a pre-repair scan?", "Many automakers require pre and post scans on collision repairs, and they're the best way to document ADAS faults before and after the work."),
        ],
    },
]

# ---------------- cost guide 2027 update
COST_2027_BODY = """<p>Updated for 2027. ADAS calibration prices depend on the vehicle, which systems need calibrating, and whether the automaker requires a static setup, a dynamic drive or both.</p>
<h2>North Carolina price ranges (2026 to 2027)</h2>
<table class="shops"><thead><tr><th>Job</th><th>Typical cost in NC</th></tr></thead><tbody>
<tr><td>Windshield camera calibration</td><td>$250 to $450 (AAA found the ADAS part of a windshield job averaged $360)</td></tr>
<tr><td>Front radar calibration</td><td>$250 to $500; $500 to $1,300 if the sensor is replaced (AAA)</td></tr>
<tr><td>Blind spot radar</td><td>$200 to $400 per side</td></tr>
<tr><td>360 / surround cameras</td><td>$300 to $600</td></tr>
<tr><td>Dynamic-only calibration</td><td>$200 to $400</td></tr>
<tr><td>Static and dynamic on the same system</td><td>$350 to $550</td></tr>
<tr><td>Ultrasonic parking sensors</td><td>Usually a system check; $300 to $1,000 if sensors are replaced (AAA)</td></tr>
<tr><td>Pre and post repair scans</td><td>$100 to $150 combined</td></tr>
</tbody></table>
<p class="note">PRICE_NOTE_PLACEHOLDER</p>
<h2>Prices by area</h2>
<ul>
<li><strong>Triangle (Raleigh, Durham, Chapel Hill, Cary, Apex):</strong> the most competition from dealers, glass companies and mobile calibrators, so prices sit in the middle of the ranges above.</li>
<li><strong>Asheville and Western NC:</strong> fewer local calibrators, so dealer sublets and travel can push prices toward the top of the range.</li>
</ul>
<p>See each area: <a href="/locations/">Triangle cities</a> and <a href="/western-nc/">Western NC</a>.</p>
<h2>What drives the price</h2>
<ul><li>Number of systems (camera, front radar, blind spot, 360)</li><li>Static, dynamic or both</li><li>Make-specific steps, such as gateway access or special targets</li><li>Whether the car has to go to a dealer</li></ul>
<h2>Dealer vs mobile calibration</h2>
<p>Dealers often charge more, and the car has to be driven or towed there and back. Mobile calibration is done at the body shop, which usually saves a day or more of cycle time.</p>
<h2>Does insurance pay?</h2>
<p>When the automaker requires the calibration for the repair, it's normally part of the claim. The OEM procedure and the scan and calibration reports are what get it approved. See <a href="/insurance/">insurance and documentation</a>.</p>
<p>For body shops, see <a href="/pricing/">our pricing approach</a>.</p>"""

COST_2027_FAQ = [
    ("How much does ADAS calibration cost in 2027?", "Most single calibrations in North Carolina run about $250 to $500. A windshield camera calibration is typically $250 to $450, and jobs with several systems cost more because each calibration is its own line."),
    ("How much does ADAS calibration cost in North Carolina?", "Expect about $250 to $450 for a windshield camera and $250 to $500 for front radar, with Western NC often toward the top of the range because there are fewer local calibrators."),
    ("Does insurance cover ADAS calibration?", "Usually, when the automaker's repair procedure requires it. The shop lists it on the estimate with the OEM procedure as support."),
    ("Why does calibration cost so much?", "It takes specialized targets, a level space, OEM-level software and often a road drive. Done wrong, the safety systems can't be trusted."),
]
COST_2027_BODY = COST_2027_BODY.replace("PRICE_NOTE_PLACEHOLDER", PRICE_NOTE)

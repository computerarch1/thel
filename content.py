"""Page content for adasecho.com. Body strings are HTML fragments."""

SITE = {
    "name": "ADAS Echo",
    "domain": "adasecho.com",
    "url": "https://adasecho.com",
    "email": "requests@adasecho.com",
    "tagline": "Find ADAS calibration technicians near you",
    "area": ["Chapel Hill", "Carrboro", "Durham", "Raleigh", "Cary", "Apex", "Hillsborough"],
    "area_wnc": ["Asheville", "Arden", "Fletcher", "Weaverville", "Black Mountain", "Candler", "Hendersonville", "Mills River", "Waynesville", "Brevard", "Mars Hill"],
}

# ---------------------------------------------------------------- shared bits
BOOK_CTA = """
<section class="cta">
  <h2>Have a car that needs calibrating?</h2>
  <p>Send the vehicle and what was repaired. We usually connect you with a calibration technician near you within one business day.</p>
  <a class="btn" href="/book/">Request a calibration</a>
</section>"""

DOCS_LIST = """
<ul class="checks">
  <li><strong>OEM procedure</strong> for that exact vehicle, showing why the calibration was required</li>
  <li><strong>Pre-scan and post-scan reports</strong> showing system status before and after</li>
  <li><strong>Calibration report</strong> from the tool, with the result for each system</li>
  <li><strong>Setup photos</strong> of the target placement and the cleared dash</li>
</ul>"""

# ---------------------------------------------------------------- services
SERVICES = [
    {
        "slug": "windshield-camera-calibration",
        "title": "Windshield Camera Calibration",
        "kw": "windshield camera calibration",
        "diagram": "windshield-camera-location.svg",
        "desc": "Forward camera calibration after windshield replacement, camera removal or alignment work, done to the automaker's procedure with a full report.",
        "intro": "The forward camera sits at the top of the windshield behind the rearview mirror. It reads lane lines, signs and the car ahead, and it feeds lane keeping, lane departure warning, automatic high beams and, on many cars, emergency braking.",
        "why": "When the windshield is replaced, the camera comes off its bracket and goes back on new glass. Small differences in glass thickness, bracket position or how the glass sits can change where the camera points. A fraction of a degree is enough to put lane lines in the wrong place.",
        "triggers": ["Windshield replacement", "Camera or bracket removal", "Wheel alignment or steering angle changes", "Suspension or ride height changes", "A lane or camera warning light after any repair"],
        "method": "Depending on the vehicle, the automaker calls for a static calibration (fixed targets placed at measured distances in front of the car), a dynamic calibration (a scan tool connected while the car is driven on clearly marked roads), or both. We follow the procedure for that VIN, not a generic one.",
    },
    {
        "slug": "radar-calibration",
        "title": "Front Radar Calibration",
        "kw": "radar calibration",
        "diagram": "front-radar-location.svg",
        "desc": "Front radar calibration after bumper, grille or front-end repairs in the Triangle. Adaptive cruise and emergency braking restored to factory spec.",
        "intro": "The front radar sits behind the bumper cover or the grille emblem. It sends radio waves ahead of the car and reads the echo to measure distance, speed and direction of the vehicles in front. It drives adaptive cruise control, forward collision warning and automatic emergency braking.",
        "why": "Radar works out where things are relative to the direction it thinks is straight ahead. If a bumper repair, a new bracket or a minor impact tips it even 1 degree, it is about 6 feet off at 100 yards. That is enough to brake for a car in the next lane, or miss the one directly ahead.",
        "triggers": ["Front bumper or grille repair or replacement", "Radar bracket or sensor replacement", "Any front-end collision, even minor", "Wheel alignment on many vehicles", "Radar warning or 'adaptive cruise unavailable' messages"],
        "method": "Radar calibration usually uses a reflector or target placed at a measured distance and height in front of the car, with the vehicle level and centered. Some vehicles also need a dynamic drive. The technician checks the bumper cover, bracket and mounting before calibrating, because calibration can't fix a bent bracket.",
    },
    {
        "slug": "blind-spot-calibration",
        "title": "Blind Spot Monitor Calibration",
        "kw": "blind spot sensor calibration",
        "diagram": "blind-spot-radar-location.svg",
        "desc": "Blind spot and rear cross-traffic radar calibration after rear bumper or quarter panel repairs, documented for the insurer.",
        "intro": "Blind spot monitoring uses two radar sensors behind the corners of the rear bumper. They watch the lanes beside and behind the car for blind spot warning, rear cross-traffic alert and lane change assist.",
        "why": "These sensors are mounted to the bumper cover or brackets that often get removed or replaced in rear-end and side repairs. If one points slightly in or out, the warning can come too late, too early, or for cars two lanes over.",
        "triggers": ["Rear bumper cover removal or replacement", "Quarter panel or rear body repair", "Sensor or bracket replacement", "Blind spot warning light on after a repair"],
        "method": "Most rear radars are calibrated with a target or reflector placed at a set angle and distance from each rear corner, with the scan tool running the automaker's routine. Some self-calibrate on a drive once the routine is started. The technician confirms which applies by VIN.",
    },
    {
        "slug": "360-camera-calibration",
        "title": "360 Surround Camera Calibration",
        "kw": "360 camera calibration",
        "diagram": "360-camera-locations.svg",
        "desc": "Surround view (360) camera calibration after mirror, bumper, grille or tailgate work, using the automaker's mats and targets.",
        "intro": "Surround view systems stitch four cameras together into a bird's-eye view: one in the grille, one on the tailgate or trunk, and one under each side mirror.",
        "why": "When a mirror, bumper, grille or tailgate is replaced or reinstalled, that camera's view shifts. The stitched image shows misaligned seams, curbs in the wrong place, or parking guides that don't match the car.",
        "triggers": ["Side mirror replacement", "Front bumper or grille work", "Tailgate or trunk lid replacement", "Camera replacement", "A warped or misaligned top-down view"],
        "method": "360 calibration uses patterned mats or targets laid out around the car at measured positions, then the scan tool runs the automaker's routine to re-stitch the views.",
    },
    {
        "slug": "parking-sensor-calibration",
        "title": "Parking Sensor Checks and Calibration",
        "kw": "parking sensor calibration",
        "diagram": None,
        "desc": "Parking sensor checks, initialization and calibration after bumper repairs, plus the camera and radar work that often comes with them.",
        "intro": "Parking sensors are the small round sensors in the bumpers. Unlike radar, they use ultrasonic sound pulses and time the echo to measure a few feet of distance.",
        "why": "Most ultrasonic sensors don't need aiming the way radar does, but they do need the right mounting depth and angle in the bumper, and some systems need an initialization or setup routine with a scan tool after replacement.",
        "triggers": ["Bumper cover replacement or refinish", "Sensor or bracket replacement", "Constant beeping or a 'clean sensor' message that won't clear"],
        "method": "The technician scans for faults, checks mounting and runs any initialization the automaker requires. Most bumper jobs with parking sensors also involve radar or cameras, so the whole system gets checked at the same visit.",
    },
    {
        "slug": "pre-post-scans",
        "title": "Pre and Post Repair Scans",
        "kw": "pre and post scan collision",
        "diagram": None,
        "desc": "Pre-repair and post-repair diagnostic scans for collision shops, with reports ready to attach to the estimate and the final invoice.",
        "intro": "A pre-scan reads every module's fault codes before the repair starts. A post-scan confirms the car leaves with no new faults and that every safety system is back online.",
        "why": "Many automakers require pre and post scans after a collision. They catch hidden damage early (so it goes on the first estimate, not a supplement) and prove the car left the shop healthy.",
        "triggers": ["Any collision repair", "Airbag deployment", "Any repair that disconnects modules or sensors"],
        "method": "Technicians scan with OEM-level software and provide both reports as PDFs, ready to attach to the estimate and the final invoice.",
    },
]

# ---------------------------------------------------------------- cities
CITIES = [
    {"slug": "chapel-hill", "name": "Chapel Hill", "county": "Orange County",
     "note": "We match requests from Chapel Hill shops, in town and along 15-501 and NC 54, with a calibration technician nearby.",
     "roads": "15-501, NC 54 and I-40"},
    {"slug": "durham", "name": "Durham", "county": "Durham County",
     "note": "Durham has some of the highest numbers of camera- and radar-heavy vehicles in the Triangle, from Teslas and Rivians to late-model Hondas and Toyotas.",
     "roads": "I-85, the Durham Freeway and I-40"},
    {"slug": "raleigh", "name": "Raleigh", "county": "Wake County",
     "note": "Raleigh has the most body shops in the Triangle, and many independents still sublet calibration to dealers across town.",
     "roads": "I-440, I-40 and US-1"},
    {"slug": "cary", "name": "Cary", "county": "Wake County",
     "note": "Cary and Morrisville shops see a steady flow of late-model SUVs where almost every bumper or windshield job touches a sensor.",
     "roads": "I-40, US-1 and NC 540"},
    {"slug": "carrboro", "name": "Carrboro", "county": "Orange County",
     "note": "Carrboro shops are a few minutes from Chapel Hill, so requests here go to technicians covering both towns.",
     "roads": "NC 54 and Main Street"},
    {"slug": "hillsborough", "name": "Hillsborough", "county": "Orange County",
     "note": "Hillsborough shops can avoid the drive into Durham or Raleigh for dealer calibration.",
     "roads": "I-85, I-40 and US-70"},
    {"slug": "apex", "name": "Apex", "county": "Wake County",
     "note": "Apex and Holly Springs have fast-growing numbers of newer vehicles with full ADAS packages.",
     "roads": "US-1, NC 540 and US-64"},
]

# ---------------------------------------------------------------- Western NC
WNC_CITIES = [
    {"slug": "asheville", "name": "Asheville", "county": "Buncombe County",
     "note": "Asheville is the center of Western North Carolina's repair market, with body shops and glass shops spread from Patton Avenue to Hendersonville Road and Tunnel Road.",
     "roads": "I-26, I-240 and I-40"},
    {"slug": "arden", "name": "Arden", "county": "Buncombe County",
     "note": "Arden sits between Asheville and the airport, with shops along Hendersonville Road and Airport Road that see a lot of late-model commuter cars.",
     "roads": "I-26, US-25 and NC 280"},
    {"slug": "fletcher", "name": "Fletcher", "county": "Henderson County",
     "note": "Fletcher shops along US-25 and I-26 are between Asheville and Hendersonville, so a dealer calibration often means a drive in either direction.",
     "roads": "I-26 and US-25"},
    {"slug": "weaverville", "name": "Weaverville", "county": "Buncombe County",
     "note": "Weaverville shops north of Asheville can skip the drive into town for dealer calibration.",
     "roads": "I-26, US-19/23 and US-25/70"},
    {"slug": "black-mountain", "name": "Black Mountain", "county": "Buncombe County",
     "note": "Black Mountain and Swannanoa shops are east of Asheville along I-40, where highway miles put adaptive cruise and lane keeping to regular use.",
     "roads": "I-40 and US-70"},
    {"slug": "candler", "name": "Candler", "county": "Buncombe County",
     "note": "Candler and Enka shops west of Asheville can keep calibration in their own bay instead of sending cars across the river.",
     "roads": "I-40 and US-19/23"},
    {"slug": "hendersonville", "name": "Hendersonville", "county": "Henderson County",
     "note": "Hendersonville has the most body shops in Henderson County, and many still send calibration out to dealers.",
     "roads": "I-26, US-25 and US-64"},
    {"slug": "mills-river", "name": "Mills River", "county": "Henderson County",
     "note": "Mills River shops sit between Asheville, Hendersonville and Brevard along NC 280.",
     "roads": "NC 280 and NC 191"},
    {"slug": "waynesville", "name": "Waynesville", "county": "Haywood County",
     "note": "Waynesville and Clyde shops in Haywood County are a long drive from the nearest dealer for many makes.",
     "roads": "US-23/74 and I-40"},
    {"slug": "brevard", "name": "Brevard", "county": "Transylvania County",
     "note": "Brevard shops are a long way from most dealers, so on-site calibration saves a round trip over the mountain roads.",
     "roads": "US-64, US-276 and NC 280"},
    {"slug": "mars-hill", "name": "Mars Hill", "county": "Madison County",
     "note": "Mars Hill and Marshall shops in Madison County are north of Asheville off I-26.",
     "roads": "I-26 and US-19"},
]

# ---------------------------------------------------------------- after a repair
AFTER = [
    {"slug": "windshield-replacement", "title": "Calibration After Windshield Replacement",
     "kw": "calibration after windshield replacement",
     "desc": "When a windshield replacement needs ADAS camera calibration, how it's done, and how to make sure it was done right.",
     "body": """<p>If your car has lane keeping, lane departure warning, automatic high beams or a camera-based emergency braking system, there is a camera behind the top of the windshield. Most automakers require that camera to be calibrated whenever the windshield is replaced.</p>
<h2>Why a new windshield affects the camera</h2>
<p>The camera mounts to a bracket bonded to the glass. New glass can sit a hair differently, and aftermarket glass can differ slightly in thickness and optical clarity. The camera then sees the road from a slightly different angle, and lane lines and vehicles show up in the wrong place in its view.</p>
<h2>Static, dynamic or both</h2>
<p>Some vehicles calibrate with fixed targets set at precise distances in front of the car (static). Others need a scan tool connected while driving on well-marked roads (dynamic). Many need both. The automaker's procedure for that VIN decides, not the glass shop's preference.</p>
<h2>How to know it was done</h2>
<p>Ask for the calibration report. A proper calibration ends with a "calibration complete" result from the scan tool and a post-scan showing no stored faults. If you only got a test drive and no report, it's worth checking.</p>
<h2>Glass shops</h2>
<p>If your shop does glass but doesn't calibrate, or only does the camera and not radar, we can handle the calibration after you install. See <a href="/glass-partners/">glass shop partners</a>.</p>"""},
    {"slug": "wheel-alignment", "title": "ADAS Calibration After a Wheel Alignment",
     "kw": "ADAS calibration after alignment",
     "desc": "Why many cars need camera or radar calibration after a wheel alignment, and what tire and alignment shops should check.",
     "body": """<p>Cameras and radar judge "straight ahead" from the car's thrust line, the direction the rear wheels push the car. An alignment that changes the thrust angle or steering angle can leave the sensors pointing slightly off, even though nothing on them was touched.</p>
<h2>Which cars need it</h2>
<p>Many automakers call for a steering angle sensor reset after any alignment, and some call for a forward camera or radar calibration when thrust angle or ride height changes. The requirement varies by make and model, so we check the procedure by VIN.</p>
<h2>Signs it's needed</h2>
<ul><li>Lane keeping that pulls toward one side or disengages often</li><li>A steering wheel that's straight but the car "thinks" it's turning</li><li>Lane, camera or radar warnings after the alignment</li></ul>
<h2>For tire and alignment shops</h2>
<p>We can calibrate at your shop after your alignment, so the car doesn't leave with a warning light or go to the dealer. Send the VIN and we'll tell you what that vehicle needs.</p>"""},
    {"slug": "bumper-repair", "title": "Radar Calibration After Bumper Repair",
     "kw": "radar calibration after bumper repair",
     "desc": "Front and rear bumper repairs often require radar and parking sensor calibration. Here's when and why.",
     "body": """<p>Front radar for adaptive cruise and emergency braking usually sits behind the front bumper cover or grille emblem. Blind spot radars sit behind the rear bumper corners. Removing, refinishing or replacing a bumper cover can disturb all of them.</p>
<h2>What can go wrong</h2>
<ul><li>Bracket bent slightly in the impact, so the sensor is aimed off</li><li>Paint film thickness over the radar area outside the automaker's limit</li><li>Bumper cover sitting a few millimeters differently than before</li></ul>
<p>Calibration can't fix a bent bracket or the wrong paint thickness, so we check mounting first and then calibrate.</p>
<h2>Documentation</h2>
<p>For the insurer, the OEM procedure page that calls for the calibration is the key document. We include it with every report.</p>"""},
    {"slug": "mirror-replacement", "title": "Calibration After Mirror Replacement",
     "kw": "blind spot calibration after mirror replacement",
     "desc": "Side mirror replacement can affect 360 cameras and some blind spot systems. Here's what needs checking.",
     "body": """<p>Many side mirrors now hold a surround view camera underneath, and on some vehicles part of the blind spot system. Replacing or even removing the mirror moves that camera.</p>
<h2>What needs calibrating</h2>
<ul><li><strong>360 / surround cameras</strong>: almost always need a calibration with mats or targets after a mirror camera is disturbed</li><li><strong>Blind spot indicators</strong> in the mirror glass need a function check</li><li><strong>Blind spot radar</strong> is usually in the rear bumper, but check by VIN</li></ul>
<p>Send us the VIN and we'll confirm which apply.</p>"""},
    {"slug": "collision-repair", "title": "ADAS Calibration After an Accident",
     "kw": "ADAS calibration after accident",
     "desc": "After a collision, which ADAS calibrations are usually needed, who pays, and what documentation the insurer expects.",
     "body": """<p>Almost any collision repair on a car built in the last several years touches a sensor: the windshield camera, front or rear radar, surround cameras or parking sensors. Automakers publish which repairs require which calibrations.</p>
<h2>Who pays</h2>
<p>When the calibration is required by the automaker's procedure for the repair, it's normally part of the claim. The body shop lists it on the estimate (often as a sublet line), and the insurer pays the shop. The OEM procedure and the scan reports are what get it approved without a fight.</p>
<h2>What drivers should ask the shop</h2>
<ul><li>Were the pre-scan and post-scan done?</li><li>Which calibrations did the automaker require, and were they completed?</li><li>Can I have a copy of the calibration report?</li></ul>
<h2>What we provide</h2>""" + DOCS_LIST},
]

# ---------------------------------------------------------------- warning lights
WARNINGS = [
    {"slug": "lane-keep-assist-not-working", "title": "Lane Keep Assist Not Working After a Repair",
     "kw": "lane keep assist not working after windshield",
     "desc": "Lane keep assist unavailable or pulling to one side after a windshield or alignment? Common causes and the fix.",
     "body": """<p>Lane keeping depends on the forward camera behind the windshield. If it stopped working, works poorly, or nudges you toward one edge of the lane after recent work, the camera is the first thing to check.</p>
<h2>Common causes</h2>
<ul><li>Windshield replaced without a camera calibration</li><li>Calibration attempted but not completed</li><li>Wheel alignment changed the car's thrust angle</li><li>Dirty, fogged or obstructed glass in front of the camera</li><li>Aftermarket glass with optical differences the camera rejects</li></ul>
<h2>What to do</h2>
<p>Clean the glass in front of the camera first. If the message stays, the camera likely needs a calibration. A scan shows whether a calibration fault is stored.</p>"""},
    {"slug": "adaptive-cruise-unavailable", "title": "Adaptive Cruise Control Unavailable",
     "kw": "adaptive cruise control unavailable",
     "desc": "Why adaptive cruise shows 'unavailable' after a bumper repair or minor hit, and how radar calibration fixes it.",
     "body": """<p>Adaptive cruise uses the front radar and, on many cars, the windshield camera. "Unavailable" usually means the system has decided it can't trust one of them.</p>
<h2>Common causes</h2>
<ul><li>Front radar knocked out of aim by a minor impact or bumper repair</li><li>Radar not calibrated after the bumper cover or bracket was replaced</li><li>Snow, ice, mud or a plate frame blocking the radar</li><li>Camera not calibrated after a windshield replacement</li></ul>
<h2>What to do</h2>
<p>Clear anything in front of the grille emblem or lower bumper area. If it persists, a scan will show radar or camera faults, and most need a calibration to clear.</p>"""},
    {"slug": "pre-collision-system-malfunction", "title": "Pre-Collision System Malfunction Message",
     "kw": "pre collision system malfunction",
     "desc": "What a 'pre-collision system malfunction' or 'PCS unavailable' message means and when calibration is the fix.",
     "body": """<p>"Pre-collision system" or "PCS" is the name Toyota and Lexus use for forward collision warning and automatic emergency braking. Other makes use different names. A malfunction message means the system has switched itself off.</p>
<h2>Common causes</h2>
<ul><li>Front radar or forward camera out of calibration after a repair</li><li>Windshield replaced without calibration</li><li>Radar blocked by dirt, snow or an accessory</li><li>A fault in a related system, such as brakes or steering angle</li></ul>
<h2>What to do</h2>
<p>A scan shows which component set the fault. If it's the radar or camera, calibration to the automaker's procedure usually clears it.</p>"""},
    {"slug": "blind-spot-warning-light", "title": "Blind Spot Warning Light On",
     "kw": "blind spot monitor not working",
     "desc": "Blind spot monitor off or warning light on after rear bumper work? Causes and the calibration fix.",
     "body": """<p>Blind spot monitoring uses radar sensors behind the rear bumper corners. A warning light, a "system unavailable" message, or alerts at the wrong times usually point to one of those sensors.</p>
<h2>Common causes</h2>
<ul><li>Rear bumper cover removed, refinished or replaced without calibration</li><li>Sensor bracket bent in a minor rear impact</li><li>Paint or a body filler layer over the sensor area</li><li>Mud, snow or a trailer hitch accessory interfering</li></ul>
<h2>What to do</h2>
<p>After any rear bumper work, the automaker usually calls for a check or calibration of both sensors. A scan confirms which.</p>"""},
]

# ---------------------------------------------------------------- makes
MAKES = [
    {"slug": "toyota-safety-sense", "title": "Toyota Safety Sense Calibration",
     "kw": "Toyota Safety Sense calibration", "make": "Toyota and Lexus",
     "system": "Toyota Safety Sense (TSS) combines a forward camera and, on most versions, a front radar for pre-collision braking, lane departure alert or lane tracing, automatic high beams and dynamic radar cruise.",
     "notes": "Toyota's procedures call for camera calibration after windshield replacement and radar calibration after work around the front bumper or radar bracket. Many Toyota and Lexus models also need specific target setups, which is where mobile calibration saves shops a trip to the dealer."},
    {"slug": "honda-sensing", "title": "Honda Sensing Calibration",
     "kw": "Honda Sensing calibration", "make": "Honda and Acura",
     "system": "Honda Sensing (and AcuraWatch) uses a forward camera and front radar for collision mitigation braking, road departure mitigation, lane keeping assist and adaptive cruise.",
     "notes": "Honda is strict about glass: the camera is sensitive to windshield optics, so OEM-spec glass matters. Honda procedures call for camera aiming after windshield work and radar aiming after front bumper or grille work."},
    {"slug": "subaru-eyesight", "title": "Subaru EyeSight Calibration",
     "kw": "Subaru EyeSight calibration", "make": "Subaru",
     "system": "EyeSight uses a stereo camera pair at the top of the windshield, two cameras that judge distance the way eyes do, for pre-collision braking, adaptive cruise and lane keeping.",
     "notes": "Because EyeSight relies entirely on the stereo cameras, windshield type and calibration are critical. Subaru calls for calibration after windshield replacement and after camera removal, and EyeSight is known for rejecting glass that isn't up to spec."},
    {"slug": "tesla", "title": "Tesla Camera Calibration",
     "kw": "Tesla camera calibration", "make": "Tesla",
     "system": "Tesla's Autopilot features rely on cameras around the car, including a forward camera cluster at the top of the windshield.",
     "notes": "Tesla cameras typically calibrate dynamically: after work, the car recalibrates as it is driven, and the process can be started from the service menu. Windshield replacement, camera bracket work and some body repairs still require checking that calibration completes and that no camera faults remain."},
    {"slug": "ford", "title": "Ford Co-Pilot360 Calibration",
     "kw": "Ford F-150 ADAS calibration", "make": "Ford and Lincoln",
     "system": "Ford Co-Pilot360 uses a windshield camera, front radar and, on many trucks and SUVs, blind spot radars and 360 cameras.",
     "notes": "F-150s and Explorers are some of the most common ADAS jobs in North Carolina. Trucks add their own steps, such as ride height checks, and mirrors with cameras or blind spot components on many trims."},
    {"slug": "hyundai-kia", "title": "Hyundai and Kia ADAS Calibration",
     "kw": "Hyundai Kia ADAS calibration", "make": "Hyundai, Kia and Genesis",
     "system": "Hyundai SmartSense and Kia Drive Wise use a forward camera, front radar, blind spot radars and, on many models, surround view cameras.",
     "notes": "Many Hyundai, Kia and Genesis models need a security gateway login before calibration can run, and feature sets vary a lot by trim, so the exact procedure depends on the VIN."},
]

# ---------------------------------------------------------------- guides
GUIDES = [
    {"slug": "static-vs-dynamic-calibration", "title": "Static vs Dynamic ADAS Calibration",
     "kw": "static vs dynamic ADAS calibration",
     "desc": "The difference between static and dynamic ADAS calibration, which vehicles need which, and why some need both.",
     "body": """<p>There are two main ways to calibrate a camera or radar, and the automaker decides which one a vehicle needs.</p>
<h2>Static calibration</h2>
<p>The car sits still on a level floor. Targets or reflectors are placed at exact distances, heights and angles from the car's centerline and thrust line, and a scan tool tells the sensor to find them. It needs space, a level surface, controlled lighting and careful measurement.</p>
<h2>Dynamic calibration</h2>
<p>A scan tool starts the calibration, then the car is driven at set speeds on roads with clear lane markings until the sensor reports it's done. It depends on weather, traffic and road markings, and can take anywhere from a few minutes to much longer.</p>
<h2>Both</h2>
<p>Many vehicles need a static calibration followed by a dynamic one, or a dynamic drive to confirm a static result.</p>
<h2>What decides it</h2>
<p>Only the automaker's procedure for that VIN. A calibration done the "wrong" way may appear to work and still leave the sensor off.</p>""",
     "faq": [("Can I choose static or dynamic?", "No. The automaker's procedure for that VIN decides. Some vehicles allow either; many allow only one."),
             ("How long does each take?", "A static calibration often takes 30 to 90 minutes including setup. Dynamic calibrations depend on roads and weather and can take from a few minutes to over an hour."),
             ("Can mobile calibration do static calibrations?", "Yes, when the shop has a level area with enough room and controlled lighting. The technician checks the space before starting.")]},
    {"slug": "adas-calibration-cost", "title": "What ADAS Calibration Costs in North Carolina",
     "kw": "ADAS calibration cost NC",
     "desc": "Typical ADAS calibration costs in North Carolina, what drives the price, and when insurance covers it.",
     "body": """<p>Calibration prices depend on the vehicle, which systems need calibrating, and whether the job is static, dynamic or both.</p>
<h2>Typical ranges</h2>
<ul><li><strong>Single camera or radar calibration:</strong> insurers commonly pay in the low hundreds of dollars per calibration</li><li><strong>Pre and post scans:</strong> often billed separately, roughly $100 to $150 combined</li><li><strong>Multiple systems on one car:</strong> each calibration is usually its own line</li><li><strong>Dealers:</strong> often charge more and take longer, partly because the car has to be taken there</li></ul>
<h2>What drives the price</h2>
<ul><li>Number of systems (camera, front radar, blind spot, 360)</li><li>Static, dynamic or both</li><li>Make-specific steps, such as gateway access or special targets</li></ul>
<h2>Does insurance pay?</h2>
<p>When the automaker requires the calibration for the repair, it's normally part of the claim. The OEM procedure and scan reports are what get it approved.</p>
<p>For body shops, see <a href="/pricing/">our pricing approach</a>.</p>""",
     "faq": [("Does insurance cover ADAS calibration?", "Usually, when the automaker's repair procedure requires it. The shop lists it on the estimate with the OEM procedure as support."),
             ("Why does a windshield calibration cost so much?", "It takes specialized targets, a level space, OEM-level software and often a road drive. Done wrong, the safety systems can't be trusted.")]},
    {"slug": "sublet-calibration-guide", "title": "Subletting ADAS Calibration: A Guide for Body Shops",
     "kw": "sublet ADAS calibration",
     "desc": "How body shops sublet ADAS calibration, what to put on the estimate, what documents insurers expect, and how to protect your shop.",
     "body": """<p>Most independent body shops don't do enough calibrations to justify the equipment, space and training. Subletting to a mobile calibrator lets you keep the car in your bay and the work on your invoice.</p>
<h2>How the sublet works</h2>
<ol><li>Identify required calibrations from the OEM procedures for the repair (the technician can check by VIN)</li><li>Add the calibration as a sublet line on the estimate, with the OEM procedure attached</li><li>The technician calibrates at your shop when the repair is ready</li><li>You get the reports to attach to the final invoice; the insurer pays you; you pay the technician</li></ol>
<h2>What insurers want to see</h2>""" + DOCS_LIST + """
<h2>Protecting your shop</h2>
<p>Your shop stays responsible for the complete repair even when the calibration is sublet. Ask any calibration vendor for a certificate of insurance and a copy of every report, and keep them with the RO.</p>""",
     "faq": [("Who is liable for a sublet calibration?", "The repairing shop generally remains responsible for the complete repair. That's why documentation and a vendor's insurance certificate matter."),
             ("Can I mark up a sublet calibration?", "Many shops do. Some insurers push back on sublet markup, so it's worth knowing each carrier's position.")]},
    {"slug": "insurance-documentation-checklist", "title": "ADAS Calibration Documentation Checklist for Insurers",
     "kw": "ADAS calibration documentation insurance",
     "desc": "The documents that get ADAS calibrations approved and paid: OEM procedures, scan reports and calibration results.",
     "body": """<p>Most calibration payment disputes come down to documentation. Here's what to attach for each calibration line.</p>""" + DOCS_LIST + """
<h2>Tips</h2>
<ul><li>Attach the OEM procedure on the first estimate, not at the end</li><li>Make sure the VIN on every report matches the car</li><li>Keep copies with the repair order</li></ul>""",
     "faq": [("What's the most important document?", "The automaker's repair or calibration procedure that shows the calibration is required for the repair performed.")]},
    {"slug": "mobile-vs-shop-calibration", "title": "Mobile vs In-Shop ADAS Calibration",
     "kw": "mobile ADAS calibration vs shop",
     "desc": "When mobile ADAS calibration works, when a fixed calibration center is better, and what conditions a shop needs.",
     "body": """<p>Mobile calibration brings the equipment to your shop. A fixed calibration center has a dedicated, controlled bay. Both can meet the automaker's standards when done properly.</p>
<h2>What mobile calibration needs</h2>
<ul><li>A level floor area with enough room in front of (and sometimes around) the car</li><li>Even lighting without reflections or bright sunlight on the targets</li><li>Correct tire pressures, fuel level and an empty car, per the procedure</li></ul>
<h2>When a fixed center is better</h2>
<p>When the shop has no suitable space, or the procedure needs a very large or strictly controlled area. The technician will tell you before coming out if your space won't work.</p>""",
     "faq": [("Is mobile calibration as accurate?", "It can be, when the floor, space and lighting meet the procedure. The setup is what matters, not whether the equipment arrived in a van.")]},
    {"slug": "how-long-does-calibration-take", "title": "How Long Does ADAS Calibration Take?",
     "kw": "how long does ADAS calibration take",
     "desc": "How long camera, radar and multi-system ADAS calibrations usually take, and what slows them down.",
     "body": """<p>Most single calibrations take between 30 minutes and 2 hours, including setup and scans.</p>
<h2>What affects the time</h2>
<ul><li>Static setups take longer to measure and place</li><li>Dynamic drives depend on weather, traffic and lane markings</li><li>Multiple systems on one car add up</li><li>Faults found during the pre-scan have to be fixed first</li></ul>""",
     "faq": [("Can I wait while it's done?", "For most single calibrations, yes. Multi-system jobs usually work best scheduled with the shop.")]},
]

FAQ_HOME = [
    ("What is ADAS calibration?", "Re-aiming the cameras and radar that run lane keeping, adaptive cruise, emergency braking and blind spot monitoring, so they see the road where the automaker designed them to."),
    ("Does the technician come to our shop?", "Yes. Technicians in our network are mobile and work at body shops, glass shops and tire and alignment shops."),
    ("What do we get after each job?", "The OEM procedure, pre and post scan reports, the calibration report and setup photos, ready to attach to the invoice."),
    ("Which areas do you serve?", "Anywhere in the U.S. Send the request with your city and we'll connect you with a calibration technician nearby, either a network partner or a highly rated local provider we contact on your behalf. See the city pages for local technicians, shops and prices."),
    ("Does ADAS Echo do the calibration?", "No. Calibrations are done by independent technicians who bill you directly. ADAS Echo connects you with them and may receive a referral fee. It doesn't change what you pay."),
]


# ---- Dec 17 updates
from content_dec17 import TOYOTA_SYSTEM, TOYOTA_NOTES, TOYOTA_EXTRA, GUIDES_NEW, COST_BODY, COST_FAQ
for _m in MAKES:
    if _m["slug"] == "toyota-safety-sense":
        _m["system"], _m["notes"], _m["extra"] = TOYOTA_SYSTEM, TOYOTA_NOTES, TOYOTA_EXTRA
        _m["title"] = "Toyota Safety Sense Calibration"
for _g in GUIDES:
    if _g["slug"] == "adas-calibration-cost":
        _g["body"], _g["faq"] = COST_BODY, COST_FAQ
        _g["title"] = "ADAS Calibration Cost in North Carolina (2026 Price Ranges)"
        _g["desc"] = "What ADAS calibration costs in North Carolina: typical prices for windshield camera, radar, blind spot and 360 camera calibration, and when insurance pays."
GUIDES.extend(GUIDES_NEW)

# ---- Dec 18 updates
from content_dec18 import (CITY_ZIPS, CITY_PRICE_ROWS, PRICE_NOTE, WINDSHIELD_EXTRA, WINDSHIELD_FAQ, BLIND_EXTRA, BLIND_FAQ,
    TOYOTA_MORE, PCS_LEXUS, HOW_LONG_BODY, HOW_LONG_FAQ, NEW_GUIDES, COST_2027_BODY, COST_2027_FAQ)
for _s in SERVICES:
    if _s["slug"] == "windshield-camera-calibration":
        _s["extra"], _s["faq"] = WINDSHIELD_EXTRA, WINDSHIELD_FAQ
        _s["desc"] = "Windshield camera calibration explained: what it is, why it matters, 2026 to 2027 costs in NC, how it differs by car, how long it takes, and mobile service at your shop."
    if _s["slug"] == "blind-spot-calibration":
        _s["extra"], _s["faq"] = BLIND_EXTRA, BLIND_FAQ
for _m in MAKES:
    if _m["slug"] == "toyota-safety-sense":
        _m["extra"] = _m.get("extra", "") + TOYOTA_MORE
for _w in WARNINGS:
    if _w["slug"] == "pre-collision-system-malfunction":
        _w["body"] = _w["body"] + PCS_LEXUS
for _g in GUIDES:
    if _g["slug"] == "how-long-does-calibration-take":
        _g["body"], _g["faq"] = HOW_LONG_BODY, HOW_LONG_FAQ
        _g["desc"] = "How long ADAS calibration takes by system and by car, what it waits on during a repair, and how long it takes on its own."
    if _g["slug"] == "adas-calibration-cost":
        _g["body"], _g["faq"] = COST_2027_BODY, COST_2027_FAQ
        _g["title"] = "ADAS Calibration Cost in North Carolina (2027 Price Guide)"
        _g["desc"] = "What ADAS calibration costs in North Carolina in 2027: windshield camera, radar, blind spot and 360 camera prices, Triangle vs Western NC, and when insurance pays."
GUIDES.extend(NEW_GUIDES)

# ---- Dec 20: PCS page rewrite (location-free, cross-make)
from content_dec20 import PCS_TITLE, PCS_DESC, PCS_BODY, PCS_FAQ, WARNING_DISCLAIMER
for _w in WARNINGS:
    if _w["slug"] == "pre-collision-system-malfunction":
        _w["title"], _w["desc"], _w["body"], _w["faq"] = PCS_TITLE, PCS_DESC, PCS_BODY, PCS_FAQ
        _w["h1"] = "Pre-Collision System Malfunction: What It Means and How to Fix It"

# ---- Dec 20b: other warning pages, stats, recalls
from content_dec20b import LKA, ACC, BSM, STATS_TITLE, STATS_DESC, STATS_BODY, STATS_FAQ, RECALLS_TITLE, RECALLS_DESC, RECALLS_BODY, RECALLS_FAQ
_WMAP = {"lane-keep-assist-not-working": LKA, "adaptive-cruise-unavailable": ACC, "blind-spot-warning-light": BSM}
for _w in WARNINGS:
    if _w["slug"] in _WMAP:
        _w.update(_WMAP[_w["slug"]])
GUIDES.append({"slug": "adas-statistics", "title": STATS_TITLE, "kw": "adas statistics", "desc": STATS_DESC, "body": STATS_BODY, "faq": STATS_FAQ})
GUIDES.append({"slug": "adas-recalls-2026", "title": RECALLS_TITLE, "kw": "adas recalls 2026", "desc": RECALLS_DESC, "body": RECALLS_BODY, "faq": RECALLS_FAQ})
GUIDE_UPDATED = {"tesla-approved-body-shops": "2026-12-17", "fmvss-127-explained": "2026-12-17", "ultrasonic-sensors-adas": "2026-12-17",
    "adas-calibration-cost": "2026-12-18", "how-long-does-calibration-take": "2026-12-18", "dynamic-adas-calibration": "2026-12-18",
    "static-adas-calibration": "2026-12-18", "adas-dtc-codes": "2026-12-18", "adas-statistics": "2026-12-20", "adas-recalls-2026": "2026-12-20"}
WARNING_UPDATED = "2026-12-20"

# ---- Dec 21: internal links to static/dynamic guides
for _g in GUIDES:
    if _g["slug"] == "static-vs-dynamic-calibration":
        _g["body"] = _g["body"].replace("<h2>Dynamic calibration</h2>", '<p>More detail: <a href="/guides/static-adas-calibration/">static ADAS calibration: targets, setup, cost and time</a>.</p>\n<h2>Dynamic calibration</h2>', 1)
        _g["body"] = _g["body"].replace("<h2>Both</h2>", '<p>More detail: <a href="/guides/dynamic-adas-calibration/">dynamic ADAS calibration: how it works, cost and time</a>.</p>\n<h2>Both</h2>', 1)

from content_dec22 import START_GUIDE
GUIDES.append(START_GUIDE)

from content_dec23 import TRAINING_GUIDE
GUIDES.append(TRAINING_GUIDE)
GUIDE_UPDATED["adas-calibration-training-certification"] = "2026-12-23"
for _g in GUIDES:
    if _g["slug"] == "start-adas-calibration-business":
        _g["body"] = _g["body"].replace("<p>Shops and insurers increasingly ask who trained your techs, so keep the certificates.</p>", '<p>Shops and insurers increasingly ask who trained your techs, so keep the certificates. Compare the options in our <a href="/guides/adas-calibration-training-certification/">ADAS calibration training and certification guide</a>.</p>', 1)

from content_national import NATIONAL_CITIES, NATIONAL_PRICE_NOTE, LISTINGS_AS_OF

# ---- Dec 24: billing, liability, scans, MSO guides; FMVSS test section; PCS FAQs; disclaimer
from content_dec24 import NEW_GUIDES_DEC24, FMVSS_TEST, FMVSS_FAQ_ADD, PCS_FAQ_ADD, GUIDE_DISCLAIMER
GUIDES.extend(NEW_GUIDES_DEC24)
for _g in GUIDES:
    if _g["slug"] == "fmvss-127-explained":
        _g["body"] = _g["body"].replace("<h2>What it means for repairs</h2>", FMVSS_TEST + "<h2>What it means for repairs</h2>") if "<h2>What it means for repairs</h2>" in _g["body"] else _g["body"] + FMVSS_TEST
        _g["faq"] = list(_g["faq"]) + FMVSS_FAQ_ADD
for _w in WARNINGS:
    if _w["slug"] == "pre-collision-system-malfunction":
        _w["faq"] = list(_w["faq"]) + PCS_FAQ_ADD
for _s in ["adas-calibration-billing-insurance-reimbursement", "adas-calibration-liability", "pre-post-repair-scans", "mso-adas-calibration-workflow", "fmvss-127-explained"]:
    GUIDE_UPDATED[_s] = "2026-12-24"
_LINKS = {
    "sublet-calibration-guide": '<p>More for shops: <a href="/guides/adas-calibration-billing-insurance-reimbursement/">billing and insurance reimbursement</a>, <a href="/guides/mso-adas-calibration-workflow/">a standard calibration workflow for MSOs</a> and <a href="/guides/adas-calibration-liability/">who is liable when a calibration is skipped</a>.</p>',
    "insurance-documentation-checklist": '<p>See also <a href="/guides/adas-calibration-billing-insurance-reimbursement/">how to bill calibration and handle short pays</a> and <a href="/guides/pre-post-repair-scans/">what OEMs require for pre- and post-repair scans</a>.</p>',
    "start-adas-calibration-business": '<p>Selling to body shops? Learn how they think about <a href="/guides/mso-adas-calibration-workflow/">calibration workflow</a>, <a href="/guides/adas-calibration-billing-insurance-reimbursement/">billing</a> and <a href="/guides/adas-calibration-liability/">liability</a>.</p>',
}
for _g in GUIDES:
    if _g["slug"] in _LINKS:
        _g["body"] = _g["body"] + _LINKS[_g["slug"]]
for _s in SERVICES if "SERVICES" in globals() else []:
    if _s.get("slug") == "pre-post-scans":
        _s["extra"] = _s.get("extra", "") + '<p>For what Ford, GM and Honda require, see our <a href="/guides/pre-post-repair-scans/">pre- and post-repair scans guide</a>.</p>'

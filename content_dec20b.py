"""Dec 20: warning page rewrites (lane keep, adaptive cruise, blind spot), stats page, recalls page."""

def _table(rows):
    return ('<table class="shops"><thead><tr><th>Make</th><th>System name</th><th>Messages you may see</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows) + "</tbody></table>")

MAKES_NOTE = "<p>Every automaker names the system differently, and message wording changes by model and year. These are common examples, not a complete list.</p>"

LKA = dict(
    title="Lane Keep Assist Not Working: Causes and Messages by Make",
    h1="Lane Keep Assist Not Working: What It Means and How to Fix It",
    desc="Why lane keep assist or lane departure warning stops working, the most common causes, how the warning looks on Toyota, Honda, Subaru, Ford, GM, Hyundai, Kia and other makes, and what fixes it.",
    body=f"""
<p>Lane keep assist and lane departure warning use the forward camera behind the windshield to read lane lines. When the camera can't see the lines, or when it's out of aim, the system turns off and shows a warning. The car still steers normally, but it won't warn you or steer you back if you drift.</p>
<h2>"Unavailable" vs "malfunction"</h2>
<ul>
<li><strong>Unavailable or temporarily off:</strong> the camera can't see the lane lines right now. Faded or missing lines, rain, snow, glare, a dirty windshield, driving below the system's minimum speed or using a turn signal can all do this. It usually comes back on its own.</li>
<li><strong>Malfunction or service required:</strong> the system found a fault and stays off. This usually needs a scan, and often a camera calibration.</li>
</ul>
<h2>Common causes</h2>
<ul>
<li>Windshield replaced without calibrating the forward camera</li>
<li>Wheel alignment done, which can change the direction the car tracks compared with where the camera points</li>
<li>Suspension work, a lift or level kit, or different tire sizes that change ride height</li>
<li>Steering angle sensor not reset after alignment or steering work</li>
<li>Dirt, fog, ice, a sticker, dash cam or tint strip in front of the camera</li>
<li>A hot camera on a sunny day, which some cars shut off until it cools</li>
<li>Low battery voltage or a recent battery replacement</li>
</ul>
<h2>How the warning looks on different makes</h2>
{MAKES_NOTE}
{_table([
("Toyota and Lexus", "Lane Tracing Assist (LTA), Lane Departure Alert (LDA)", '"LTA Unavailable", "Lane Departure Alert Malfunction", "LDA Unavailable"'),
("Honda and Acura", "Lane Keeping Assist System (LKAS), Road Departure Mitigation (RDM)", '"LKAS Problem", "Road Departure Mitigation System Problem", "Some Driver Assist Systems Cannot Operate"'),
("Subaru", "EyeSight Lane Keep Assist, Lane Departure Warning", '"EyeSight Disabled", "EyeSight Temporarily Stopped", "Lane Keep Assist Off"'),
("Ford and Lincoln", "Lane-Keeping System, Lane Centering", '"Lane Keeping Sys. Malfunction Service Required", "Front Camera Low Visibility Clean Screen"'),
("Chevrolet, GMC, Buick and Cadillac", "Lane Keep Assist, Lane Departure Warning", '"Service Lane Keep Assist", "Front Camera Blocked, Clean Windshield", "Service Driver Assist"'),
("Hyundai, Kia and Genesis", "Lane Keeping Assist (LKA), Lane Following Assist (LFA)", '"Check Lane Keeping Assist System", "Check Driver Assistance System"'),
("Nissan and Infiniti", "Lane Departure Warning, Intelligent Lane Intervention", '"Lane Departure Warning System Fault", "Unavailable: Front Camera"'),
("Mazda", "Lane-keep Assist System (LAS), Lane Departure Warning (LDWS)", "An amber LDWS or LAS light, \"Lane-keep Assist Malfunction\""),
("Volkswagen and Audi", "Lane Assist (VW), active lane assist (Audi)", '"Lane Assist: Error", "Lane Assist: Camera\'s View Restricted", "Lane Assist Currently Unavailable"'),
("Jeep, Ram, Chrysler and Dodge", "LaneSense", '"LaneSense Unavailable", "Service LaneSense System"'),
("Tesla", "Lane Departure Avoidance", '"Lane Departure Avoidance Unavailable", "Autopilot Features Temporarily Unavailable"'),
])}
<h2>What to do</h2>
<ol>
<li><strong>Rule out the simple things.</strong> Clean the windshield in front of the camera, clear anything mounted near it and try a road with clear lane lines at highway speed.</li>
<li><strong>Note what changed.</strong> A windshield replacement, alignment, suspension work or new tires right before the warning points to calibration.</li>
<li><strong>Get a scan</strong> to see whether the camera or a related system, like the steering angle sensor, set the fault.</li>
<li><strong>Calibrate the camera</strong> to the automaker's procedure if it's out of aim. Some cars use targets in a shop, and some calibrate on a road drive.</li>
</ol>
<p>Related: <a href="/services/windshield-camera-calibration/">windshield camera calibration</a>, <a href="/guides/static-vs-dynamic-calibration/">static vs dynamic calibration</a> and <a href="/after/windshield-replacement/">calibration after windshield replacement</a>.</p>
""",
    faq=[
        ("Why does lane keep assist stop working after a windshield replacement?", "The camera that reads lane lines mounts to the windshield. A new windshield can shift its aim slightly, so most automakers require a camera calibration after replacement. Without it, the system may turn off or steer late."),
        ("Can an alignment cause a lane keep assist warning?", "Yes. The camera assumes the car tracks straight ahead. An alignment can change that, so some automakers call for a camera calibration or a steering angle reset after an alignment."),
        ("Why does lane keep assist turn off on some roads?", "It needs clear lane lines and usually a minimum speed. Faded paint, construction zones, rain, snow and glare can make it go unavailable for a while. That's normal and not a fault."),
        ("Is it safe to drive without lane keep assist?", "The car steers normally without it, but you lose the warning and steering help if you drift. Drive with that in mind and check your owner's manual."),
    ],
)

ACC = dict(
    title="Adaptive Cruise Control Unavailable: Causes and Messages by Make",
    h1="Adaptive Cruise Control Unavailable: What It Means and How to Fix It",
    desc="Why adaptive cruise control says unavailable or not available, the most common causes, how the warning looks on Toyota, Honda, Subaru, Ford, GM, Hyundai, Kia and other makes, and what fixes it.",
    body=f"""
<p>Adaptive cruise control keeps a set distance from the car ahead using a front radar, the windshield camera or both. Most cars share these sensors with automatic emergency braking, so a cruise warning often comes with a collision warning too. When it says unavailable, you can still drive normally, but cruise control won't hold speed or distance.</p>
<h2>"Unavailable" vs "malfunction"</h2>
<ul>
<li><strong>Unavailable, temporarily stopped or sensor blocked:</strong> usually dirt, snow, ice, heavy rain or road spray on the radar or camera. It often clears once the sensor is clean.</li>
<li><strong>Malfunction or service required:</strong> a fault in the radar, camera or a related system. This usually needs a scan and often a calibration.</li>
</ul>
<h2>Common causes</h2>
<ul>
<li>Front bumper, grille or emblem removed, replaced or painted over the radar area</li>
<li>Radar bracket bent or the radar knocked out of aim by a minor hit, even without visible damage</li>
<li>Windshield replaced without a camera calibration, on cars that use the camera for cruise</li>
<li>Snow, ice, mud or bugs covering the radar, or an aftermarket plate frame, bull bar or light bar in front of it</li>
<li>A fault in brakes, ABS or stability control, which cruise control depends on</li>
<li>Stability control switched off, the parking brake on, or a speed outside the system's range</li>
</ul>
<h2>How the warning looks on different makes</h2>
{MAKES_NOTE}
{_table([
("Toyota and Lexus", "Dynamic Radar Cruise Control", '"Cruise Control Unavailable", "Radar Cruise Control Unavailable", "Clean Radar Sensor"'),
("Honda and Acura", "Adaptive Cruise Control (ACC)", '"ACC Problem", "Adaptive Cruise Control Cannot Operate: Front Sensor Blocked", "Some Driver Assist Systems Cannot Operate"'),
("Subaru", "EyeSight Adaptive Cruise Control", '"EyeSight Disabled", "EyeSight Temporarily Stopped"'),
("Ford and Lincoln", "Adaptive Cruise Control", '"Adaptive Cruise Not Available", "Adaptive Cruise Not Available Sensor Blocked", "Adaptive Cruise Malfunction"'),
("Chevrolet, GMC, Buick and Cadillac", "Adaptive Cruise Control", '"Adaptive Cruise Temporarily Unavailable", "Service Adaptive Cruise Control", "Front Radar Blocked"'),
("Hyundai, Kia and Genesis", "Smart Cruise Control (SCC)", '"Check Smart Cruise Control System", "Smart Cruise Control Disabled. Radar Blocked"'),
("Nissan and Infiniti", "Intelligent Cruise Control", '"Intelligent Cruise Control System Fault", "Unavailable: Front Radar Obstruction"'),
("Mazda", "Mazda Radar Cruise Control (MRCC)", '"Mazda Radar Cruise Control Malfunction", an amber MRCC light'),
("Volkswagen and Audi", "Adaptive Cruise Control (ACC)", '"ACC: Sensor View Restricted", "ACC Currently Not Available", "ACC: Error"'),
("Jeep, Ram, Chrysler and Dodge", "Adaptive Cruise Control (ACC)", '"ACC/FCW Unavailable, Wipe Front Radar Sensor", "Service ACC/FCW"'),
("Tesla", "Traffic-Aware Cruise Control", '"Traffic-Aware Cruise Control Unavailable", "Autopilot Features Temporarily Unavailable"'),
])}
<h2>What to do</h2>
<ol>
<li><strong>Clean the sensors.</strong> Clear the radar area in the bumper or grille and the windshield in front of the camera. Remove anything mounted in front of them.</li>
<li><strong>Check the basics.</strong> Make sure stability control is on, the parking brake is off and no brake or ABS lights are showing.</li>
<li><strong>Note what changed.</strong> Bumper, grille or windshield work, or a minor front-end hit, points to calibration.</li>
<li><strong>Get a scan, then calibrate</strong> the radar or camera to the automaker's procedure if it's out of aim.</li>
</ol>
<p>Related: <a href="/services/radar-calibration/">front radar calibration</a>, <a href="/warning-lights/pre-collision-system-malfunction/">pre-collision system malfunction</a> and <a href="/guides/adas-dtc-codes/">ADAS trouble codes</a>.</p>
""",
    faq=[
        ("Why does adaptive cruise say unavailable in rain or snow?", "Heavy rain, snow, slush and road spray can block the radar or camera. Most cars turn adaptive cruise off until the sensor can see again. Cleaning the sensor area usually brings it back."),
        ("Why did adaptive cruise stop working after bumper repair?", "The front radar sits behind the bumper or grille. Removing the bumper, replacing it or painting over the radar area can change its aim or block its signal, so most automakers require a radar calibration afterward."),
        ("Is adaptive cruise connected to automatic emergency braking?", "On most cars, yes. Both use the same front radar or camera, so a problem that turns off adaptive cruise often turns off collision warning and emergency braking too."),
        ("Can I still use regular cruise control?", "Some cars let you switch to conventional cruise control without distance control. Check your owner's manual for your model."),
    ],
)

BSM = dict(
    title="Blind Spot Warning Light On: Causes and Messages by Make",
    h1="Blind Spot Warning Light On or Not Working: What It Means and How to Fix It",
    desc="Why the blind spot monitor warning light comes on or the system stops working, the most common causes, how the warning looks on Toyota, Honda, Subaru, Ford, GM, Hyundai, Kia and other makes, and what fixes it.",
    body=f"""
<p>Blind spot monitoring uses radar sensors hidden behind the rear bumper corners to watch the lanes beside and behind you. It lights an indicator in the mirror when a car is in your blind spot, and many systems also handle rear cross-traffic alert. When it shows a warning, the system is off, so the mirror lights won't warn you.</p>
<h2>"Unavailable" vs "malfunction"</h2>
<ul>
<li><strong>Unavailable or sensor blocked:</strong> mud, snow, ice or a trailer, bike rack or cargo carrier in front of the sensors. Some cars also turn it off when towing.</li>
<li><strong>Malfunction or service required:</strong> a sensor fault or a sensor out of aim. This usually needs a scan and often a calibration.</li>
</ul>
<h2>Common causes</h2>
<ul>
<li>Rear bumper removed, replaced or repaired, including bracket or sensor replacement</li>
<li>Thick paint or body filler over the sensor area after a repair, which can block the radar signal</li>
<li>A minor rear hit that bent a bracket or knocked a sensor out of aim</li>
<li>A hitch, bike rack, cargo carrier or trailer close to the bumper corners</li>
<li>Mud, snow, ice or road salt on the rear bumper</li>
<li>Damage to a side mirror, on cars where the indicator or a related part is in the mirror</li>
</ul>
<h2>How the warning looks on different makes</h2>
{MAKES_NOTE}
{_table([
("Toyota and Lexus", "Blind Spot Monitor (BSM)", '"BSM Malfunction", "Blind Spot Monitor Unavailable", "Check BSM"'),
("Honda and Acura", "Blind Spot Information (BSI)", '"Blind Spot Information System Problem", "Blind Spot Information Cannot Operate"'),
("Subaru", "Subaru Rear Vehicle Detection (SRVD), Blind Spot Detection", 'An amber SRVD warning light, "Blind Spot Detection System Malfunction"'),
("Ford and Lincoln", "Blind Spot Information System (BLIS)", '"Blind Spot System Fault", "Blind Spot Not Available Sensor Blocked", "Cross Traffic Alert Fault"'),
("Chevrolet, GMC, Buick and Cadillac", "Side Blind Zone Alert, Lane Change Alert", '"Side Blind Zone Alert System Unavailable", "Service Side Detection System"'),
("Hyundai, Kia and Genesis", "Blind-Spot Collision Warning (BCW)", '"Check Blind-Spot Collision Warning System", "Blind-Spot Collision Warning Disabled. Radar Blocked"'),
("Nissan and Infiniti", "Blind Spot Warning (BSW)", '"Blind Spot Warning System Fault", "Unavailable: Side Radar Obstruction"'),
("Mazda", "Blind Spot Monitoring (BSM)", 'An amber BSM light, "BSM Malfunction"'),
("Volkswagen and Audi", "Side Assist (VW), Audi side assist", '"Side Assist: Sensor View Restricted", "Side Assist: Error", "Side Assist Currently Unavailable"'),
("Jeep, Ram, Chrysler and Dodge", "Blind Spot Monitoring", '"Blind Spot Monitoring Unavailable", "Service Blind Spot System"'),
])}
<h2>What to do</h2>
<ol>
<li><strong>Clean the rear bumper corners</strong> and remove anything mounted near them, like a bike rack or cargo carrier.</li>
<li><strong>Note what changed.</strong> Rear bumper repair, paint work or a minor rear hit points to calibration or a sensor problem.</li>
<li><strong>Get a scan</strong> to see which sensor set the fault.</li>
<li><strong>Calibrate the sensors</strong> to the automaker's procedure, and check that no filler or extra paint covers the sensor area.</li>
</ol>
<p>Related: <a href="/services/blind-spot-calibration/">blind spot monitor calibration</a> and <a href="/services/pre-post-scans/">pre and post repair scans</a>.</p>
""",
    faq=[
        ("Why did my blind spot warning come on after rear bumper repair?", "The sensors sit behind the rear bumper corners. Removing the bumper, replacing brackets or adding filler and paint over the sensor area can change their aim or weaken the radar signal. Most automakers require a calibration after this work."),
        ("Can a bike rack or hitch set off the blind spot warning?", "Yes. Anything close to the bumper corners can block the sensors, and many cars turn blind spot monitoring off while towing a trailer."),
        ("Does blind spot monitoring affect rear cross-traffic alert?", "On most cars the same rear sensors do both, so when blind spot monitoring is off, rear cross-traffic alert usually is too."),
        ("Is it safe to drive with the blind spot warning on?", "The car drives normally, but you lose the mirror warnings. Check your mirrors and shoulder before changing lanes until it's fixed."),
    ],
)

STATS_TITLE = "ADAS Statistics: Crash Reduction, Repair Costs and Calibration Data"
STATS_DESC = "Key ADAS statistics from IIHS, NHTSA, AAA and repair industry data: how much automatic emergency braking and blind spot monitoring cut crashes, what ADAS adds to repair bills, and how often repairs need calibration."
STATS_BODY = """
<p>These figures come from published research by safety groups, government agencies and repair industry data firms. Each one links to its source, so you can check the details and the year it covers. You're welcome to cite this page.</p>

<h2>Crash reduction</h2>
<ul>
<li>Automatic emergency braking cut rear-end crashes by <strong>50%</strong> and rear-end injury crashes by <strong>56%</strong> in IIHS research. Forward collision warning alone cut them by 27% and 20%. <a href="https://www.iihs.org/news/detail/front-crash-prevention-slashes-police-reported-rear-end-crashes" target="_blank" rel="noopener">IIHS</a></li>
<li>A government and automaker study of 12 million police-reported crashes found front-to-rear crashes were <strong>49%</strong> lower with forward collision warning plus automatic braking, and injury rear-end crashes 53% lower. <a href="https://www.cbsnews.com/detroit/news/studies-find-automatic-braking-can-cut-crashes-over-40" target="_blank" rel="noopener">PARTS, via AP</a></li>
<li>Newer AEB systems cut front-to-rear crashes by up to <strong>52%</strong>, and pedestrian AEB cut single-vehicle frontal crashes with pedestrians and cyclists by 9%. <a href="https://www.mitre.org/news-insights/news-release/parts-announces-new-data" target="_blank" rel="noopener">PARTS, January 2025</a></li>
<li>Pickups with AEB rear-ended other vehicles at a <strong>43%</strong> lower rate. <a href="https://www.iihs.org/news/detail/autobrake-slashes-rear-end-crash-rates-for-pickups-but-few-are-equipped" target="_blank" rel="noopener">IIHS, 2022</a></li>
<li>Automatic braking that recognizes pedestrians cut pedestrian crashes by <strong>27%</strong>. <a href="https://www.iihs.org/research-areas/advanced-driver-assistance" target="_blank" rel="noopener">IIHS</a></li>
<li>Blind spot monitoring lowered lane-change crash rates by <strong>14%</strong>. <a href="https://pubmed.ncbi.nlm.nih.gov/29927678/" target="_blank" rel="noopener">IIHS study, Traffic Injury Prevention, 2018</a></li>
<li>Lane departure warning lowered single-vehicle, sideswipe and head-on crashes by <strong>11%</strong>, and injury crashes of those types by 21%. <a href="https://www.iihs.org/news/detail/lane-departure-warning-blind-spot-detection-help-drivers-avoid-trouble" target="_blank" rel="noopener">IIHS, 2017</a></li>
<li>Cars with AEB had a <strong>13%</strong> lower rate of property damage liability claims. <a href="https://www.iihs.org/news/detail/autobrake-is-good-but-it-could-be-better" target="_blank" rel="noopener">IIHS and HLDI</a></li>
</ul>

<h2>How common ADAS is</h2>
<ul>
<li>In 2025, front AEB was standard on <strong>30.6%</strong> of registered vehicles and optional on another 14.8%, so it was available on 45.4% of vehicles on the road. <a href="https://www.iihs.org/media/a14defa9-8140-4fd9-b76d-9929ff272919/2U4dfw/HLDI%20Research/Bulletins/hldi_bulletin_43-03.pdf" target="_blank" rel="noopener">HLDI</a></li>
<li>In December 2026, IIHS reported that automakers had met the final goal of their voluntary pledge to put AEB on nearly all vehicles up to 10,000 pounds. <a href="https://www.iihs.org/news/detail/automakers-meet-final-goal-of-automatic-braking-commitment" target="_blank" rel="noopener">IIHS</a></li>
<li>Federal standard FMVSS No. 127 requires AEB, pedestrian AEB and forward collision warning on new light vehicles made on or after <strong>September 1, 2029</strong>. NHTSA projected it will save at least 360 lives and prevent at least 24,000 injuries a year. <a href="https://www.nhtsa.gov/press-releases/nhtsa-fmvss-127-automatic-emergency-braking-reduce-crashes" target="_blank" rel="noopener">NHTSA</a> See our <a href="/guides/fmvss-127-explained/">FMVSS 127 guide</a>.</li>
</ul>

<h2>Repair costs</h2>
<ul>
<li>ADAS can add up to <strong>37.6%</strong> to the total repair cost after a crash. <a href="https://newsroom.aaa.com/2023/12/fixing-advanced-vehicle-systems-makes-up-over-one-third-of-repair-costs-following-a-crash/" target="_blank" rel="noopener">AAA, December 2023</a></li>
<li>In the same study, ADAS parts and calibration averaged <strong>$1,540</strong> in a minor front collision repair, <strong>$684</strong> in a minor rear collision repair, and <strong>$360</strong> (25.4% of the bill) in a windshield replacement. <a href="https://newsroom.aaa.com/wp-content/uploads/2023/11/Report_Cost-of-ADAS-Repairs-FINAL-23.pdf" target="_blank" rel="noopener">AAA report</a></li>
<li>About <strong>71%</strong> of the cost of a side mirror replacement ($1,067) came from the ADAS camera in the mirror. <a href="https://newsroom.aaa.com/2023/12/fixing-advanced-vehicle-systems-makes-up-over-one-third-of-repair-costs-following-a-crash/" target="_blank" rel="noopener">AAA</a></li>
<li>An earlier AAA study found a minor front or rear collision on an ADAS car could cost up to <strong>$5,300</strong> to repair, about two and a half times the cost on a car without these systems. <a href="https://newsroom.aaa.com/2018/10/new-vehicle-technologies-double-repair-bills-minor-collisions/" target="_blank" rel="noopener">AAA, 2018</a></li>
<li>AAA estimated about <strong>14.5 million</strong> windshield replacements a year in the U.S. <a href="https://www.wfmj.com/story/39355561/study-vehicle-safety-systems-can-add-3000-to-repair-costs" target="_blank" rel="noopener">AAA, via WFMJ</a></li>
</ul>

<h2>How often repairs need calibration</h2>
<ul>
<li>Only <strong>0.9%</strong> of repairable collision appraisals included a calibration in 2017. By 2025 it was more than <strong>23%</strong>, and almost 70% included a scan. <a href="https://www.cccis.com/news-and-insights/posts/the-current-state-of-calibrations-a-turning-point-for-collision-repair" target="_blank" rel="noopener">CCC Intelligent Solutions</a></li>
<li>Caliber Collision reported <strong>53%</strong> of its collision repairs needed ADAS calibration in late 2024 and <strong>65%</strong> by mid-2025, ahead of its earlier projection of about 75% by 2027. <a href="https://www.caliber.com/insights/calibration-update" target="_blank" rel="noopener">Caliber</a></li>
<li>Enlyte found calibrations on <strong>34.7%</strong> of repair estimates in 2025, up from 12.1% in 2022. <a href="https://www.autobodynews.com/regional/midwest-regional-news/iihs-hldi-sensor-equipped-vehicles-show-higher-claim-severity-but-lower-overall-insurance-losses" target="_blank" rel="noopener">Enlyte, via Autobody News</a></li>
<li>A 2020 review of 100 Canadian collision estimates found <strong>88%</strong> of needed calibrations were missed: 15 of 122 required calibrations were on the estimates. <a href="https://www.repairerdrivennews.com/wp-content/uploads/2020/10/20201026-adasThink-Report-Final.pdf" target="_blank" rel="noopener">adasThink</a></li>
<li><strong>86%</strong> of collision repair shops do at least some calibration in-house. <a href="https://fenderbender.com/news/latest-news/news/55339419/revv-revv-report-finds-only-21-of-shops-have-optimized-calibration-processes" target="_blank" rel="noopener">Revv, December 2025</a></li>
</ul>

<h2>Recalls</h2>
<ul>
<li>In May 2026, CARFAX reported nearly <strong>7 million</strong> vehicles on U.S. roads with an unfixed backup camera recall. <a href="https://amp.insurancejournal.com/news/national/2026/05/12/869506.htm" target="_blank" rel="noopener">CARFAX, via Insurance Journal</a></li>
<li>See our <a href="/guides/adas-recalls-2026/">2026 ADAS recall summary</a> for the biggest camera and braking recalls this year.</li>
</ul>
<p class="note">Figures are as published by each source for the years and vehicles they studied. Studies differ in method, so numbers aren't always directly comparable. Check the source before citing a figure.</p>
"""
STATS_FAQ = [
    ("How much does automatic emergency braking reduce crashes?", "IIHS research found automatic emergency braking cut rear-end crashes by about 50% and rear-end injury crashes by 56%. A large government and automaker study found similar results, about 49%."),
    ("How much does ADAS add to repair costs?", "AAA found ADAS can add up to 37.6% to a repair bill after a crash. ADAS parts and calibration averaged $1,540 in a minor front collision and $360 in a windshield replacement in its 2023 study."),
    ("How many collision repairs need ADAS calibration?", "It depends on the data set. CCC found calibrations on more than 23% of repairable appraisals in 2025, Enlyte found 34.7% of estimates, and Caliber Collision reported 65% of its repairs needed calibration by mid-2025."),
]

RECALLS_TITLE = "ADAS Recalls in 2026: Cameras, Radar and Automatic Braking"
RECALLS_DESC = "A summary of the biggest 2026 recalls involving front cameras, radar, automatic emergency braking and backup cameras, with NHTSA campaign numbers, affected models and fixes."
RECALLS_BODY = """
<p>2026 brought several large recalls tied to driver assistance systems, from automatic emergency braking that brakes too early to backup cameras that go blank. Most are fixed with a software update at the dealer, free of charge. Check any vehicle by VIN at <a href="https://www.nhtsa.gov/recalls" target="_blank" rel="noopener">nhtsa.gov/recalls</a>.</p>

<h2>Automatic emergency braking and forward cameras</h2>
<h3>Hyundai Tucson and Santa Cruz: early or unexpected braking (NHTSA 26V316)</h3>
<p>Hyundai recalled 421,078 model year 2025 and 2026 Santa Cruz, Tucson, Tucson Hybrid and Tucson Plug-In Hybrid vehicles in May 2026. Front camera software can make Forward Collision-Avoidance Assist brake earlier than expected. Dealers update the front camera software for free. <a href="https://static.nhtsa.gov/odi/rcl/2026/RCAK-26V316-3820.pdf" target="_blank" rel="noopener">NHTSA recall acknowledgment</a></p>
<h3>Kenworth and Peterbilt trucks: radar braking for the wrong lane (NHTSA 26V744)</h3>
<p>About 6,185 model year 2027 Kenworth and Peterbilt trucks can treat slow or stopped vehicles in the next lane as if they were ahead, which can cause unexpected braking. Dealers update the radar software. Details in our <a href="/news/adas-camera-radar-recalls-december-2026/">December recall roundup</a>.</p>

<h2>Backup cameras</h2>
<p>Backup camera recalls were the biggest ADAS-related recall category in 2026. In May, CARFAX reported nearly 7 million vehicles on U.S. roads with an unfixed backup camera recall. <a href="https://amp.insurancejournal.com/news/national/2026/05/12/869506.htm" target="_blank" rel="noopener">Insurance Journal</a></p>
<ul>
<li><strong>General Motors (NHTSA 26V212):</strong> 276,879 vehicles whose rearview camera may show a distorted or blank image. Owner letters started May 20, 2026. <a href="https://static.nhtsa.gov/odi/rcl/2026/RCLQRT-26V212-0687.pdf" target="_blank" rel="noopener">NHTSA</a></li>
<li><strong>Lexus (NHTSA 26V162):</strong> about 144,200 non-hybrid 2022 to 2025 NX250 and NX350, 2023 to 2026 RX350 and 2024 to 2026 TX350 vehicles whose rearview camera image may not display. <a href="https://www.foxbusiness.com/lifestyle/toyota-recalls-more-than-144000-lexus-vehicles-over-rearview-camera-failure-risk" target="_blank" rel="noopener">Fox Business</a>, <a href="https://static.nhtsa.gov/odi/rcl/2026/RCLQRT-26V162-0353.pdf" target="_blank" rel="noopener">NHTSA</a></li>
<li><strong>Tesla:</strong> more than 210,000 vehicles recalled in May 2026 for lagging rearview camera images. <a href="https://amp.insurancejournal.com/news/national/2026/05/12/869506.htm" target="_blank" rel="noopener">Insurance Journal</a></li>
<li><strong>Volkswagen Atlas and Atlas Cross Sport:</strong> 79,579 model year 2024 to 2026 SUVs where a voltage dip can stop the backup camera image from showing. VINs became searchable July 28, 2026. <a href="https://www.autoguide.com/auto/manufacturers/volkswagen/volkswagen-recalls-79-579-suvs-for-rearview-camera-failures-44635927" target="_blank" rel="noopener">AutoGuide</a></li>
</ul>

<h2>What this means for repairs</h2>
<ul>
<li>A recall software update can change how a camera or radar behaves. If a car comes in for collision or glass work with an open ADAS recall, it's worth having the recall done too.</li>
<li>Run a pre-repair scan so recall-related faults aren't mistaken for collision damage, and a post-repair scan to confirm the system is clear.</li>
<li>Recall software updates don't replace a calibration after a repair, and a calibration doesn't apply a recall update.</li>
</ul>
<p>We post new ADAS recalls as they're announced on our <a href="/news/">news and recalls</a> page. For more data, see <a href="/guides/adas-statistics/">ADAS statistics</a>.</p>
<p class="note">Recall counts and details are as reported in NHTSA filings and news coverage at the time and can change as recalls are amended. This is not a complete list of 2026 recalls. Always check a specific vehicle by VIN.</p>
"""
RECALLS_FAQ = [
    ("How do I check if my car has an ADAS recall?", "Enter the 17-character VIN at nhtsa.gov/recalls or on the automaker's website. The VIN is on the driver's side dashboard, the door jamb sticker and your registration."),
    ("Do ADAS recalls cost anything to fix?", "No. Safety recall repairs are done by the automaker's dealers free of charge."),
    ("Does a recall update replace an ADAS calibration?", "No. A recall update changes the software. A calibration aims the camera or radar after a repair. A car may need both."),
]

"""National city pages (Dec 23, 2026). Listings come from Google Maps searches run Dec 23, 2026; see research/*.txt."""
import os

LISTINGS_AS_OF = "December 2026"

NATIONAL_PRICE_NOTE = ("Prices are ADAS Echo's 2026 to 2027 national estimates, informed by AAA's ADAS repair research and published "
                       "repair-estimate data. Big-metro dealer rates often run higher. Your price depends on the VIN, the systems involved and what the automaker requires.")

# Calibration providers kept by hand from research/*.txt: only listings whose name or category says calibration/ADAS,
# rated 4.5 or higher, not marked closed. Glass and body lists are the highest-reviewed 4.5+ shops.
CAL_KEEP = {
    "charlotte-nc": ["Adas Calibration Expert"],
    "atlanta-ga": ["Atlanta ADAS Calibration and Diagnostics", "Glover's Auto Services"],
    "nashville-tn": ["PACE - Precision Automotive Calibration Experts (multiple Middle Tennessee locations)"],
    "dallas-tx": ["ADAS Automotive Calibration / Mektek Electromotive", "ADAS Calibration Pro", "Metroplex Programming", "AK Calibration & Auto Glass",
                  "Dallas Calibration Services", "Smart Vehicle Solutions", "DFW Auto Calibrations", "MR ADAS Programming"],
    "houston-tx": ["Budget Auto Glass & ADAS Calibration Center", "DNA Safety Repair", "ADAS Specialists of Texas, LLC", "Texas Automotive Calibrations",
                   "Tony's Auto Repair & ADAS Calibration"],
    "austin-tx": ["Rayo's Airbags, ADAS Calibration & Alignment Services", "ADAS Now", "ADAS Calibration Solutions, LLC"],
    "phoenix-az": ["Phx ADAS Calibration Center", "PRO-CAL ADAS Calibration & Glass", "Ace Calibration", "The Windshield Calibration Center",
                   "Certified ADAS", "Mobile ADAS Calibration", "Dynamic Calibration Systems"],
    "denver-co": ["ADAS Solutions USA - Aurora", "ADAS Service Centers", "ADAS Solutions USA - Littleton"],
    "tampa-fl": ["Required Recalibration Services", "High Quality Auto Glass & ADAS Calibration", "U.S. Mobile Calibrations", "ADAS & GO Tampa", "ADAS & GO Brandon"],
    "orlando-fl": ["ADAS PLUS", "ADAS Mobile Calibrations", "U.S. Mobile Calibrations"],
}

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load(slug):
    fn = os.path.join(_HERE, "research", slug.split("-")[0] + ".txt")
    sec, out = None, {"adas": [], "glass": [], "body": []}
    for line in open(fn, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("["):
            sec = line.strip("[]")
            continue
        p = line.split("|")
        if len(p) < 5 or "CLOSED" in p:
            continue
        name, rating, count, cat, addr = p[:5]
        if not rating:
            continue
        out[sec].append({"name": name, "rating": rating, "count": int(count or 0), "cat": cat, "addr": addr})
    keep = CAL_KEEP.get(slug, [])
    out["adas"] = [x for x in out["adas"] if x["name"] in keep and float(x["rating"]) >= 4.5]
    out["glass"] = sorted(out["glass"], key=lambda x: -x["count"])[:5]
    out["body"] = sorted(out["body"], key=lambda x: -x["count"])[:6]
    return out


NATIONAL_CITIES = [
    {
        "slug": "charlotte-nc", "name": "Charlotte", "state": "NC", "state_name": "North Carolina", "metro": "the Charlotte area",
        "note": "Uptown to Ballantyne, plus Matthews, Concord, Huntersville and Gastonia.",
        "areas": ["Uptown", "South End", "SouthPark", "Ballantyne", "University City", "Matthews", "Mint Hill", "Pineville", "Huntersville", "Cornelius",
                  "Concord", "Mooresville", "Gastonia", "Indian Trail", "Fort Mill and Rock Hill, SC"],
        "intro": ("Charlotte drivers put a lot of miles on I-77, I-85 and the I-485 loop, and that's where most windshield chips and fender benders start. "
                  "Newer cars from the dealers along Independence Boulevard and South Boulevard almost all have a camera behind the windshield and radar in the grille, "
                  "so a lot of routine repairs here now end with a calibration."),
        "local": [("Gravel trucks and construction on I-77 and I-485",
                   "Years of widening work around the I-77 express lanes and the outer loop mean gravel and debris, and that means cracked windshields. "
                   "If your car has a camera at the top of the windshield, the new glass needs a calibration before lane keeping and emergency braking can be trusted."),
                  ("Shops send calibration out more than you'd think",
                   "Plenty of Charlotte body shops and glass shops don't own calibration targets, so they sublet the work to a mobile technician or send the car to the dealer. "
                   "Ask your shop who's doing it and ask for the before-and-after scan reports.")],
        "state_note": "North Carolina doesn't require insurers to waive the deductible on windshields, so check your comprehensive coverage before you file.",
        "faqs": [("Do I have to go to the dealer for calibration in Charlotte?",
                  "No. Mobile technicians can do most camera and radar calibrations at a body shop, glass shop or your home if there's enough level space. Some jobs still need a dealer scan tool, and the technician will tell you up front."),
                 ("Does it work for Fort Mill and Rock Hill?", "Yes. Requests from York County, SC are matched the same way as Charlotte requests.")],
    },
    {
        "slug": "atlanta-ga", "name": "Atlanta", "state": "GA", "state_name": "Georgia", "metro": "metro Atlanta",
        "note": "Inside the Perimeter plus Marietta, Sandy Springs, Alpharetta, Decatur and Gwinnett.",
        "areas": ["Midtown", "Buckhead", "Downtown", "Decatur", "Sandy Springs", "Dunwoody", "Marietta", "Smyrna", "Alpharetta", "Roswell", "Johns Creek",
                  "Duluth", "Lawrenceville", "Norcross", "Kennesaw", "Stone Mountain", "College Park"],
        "intro": ("Between I-285, the Downtown Connector and GA-400, metro Atlanta has some of the most stop-and-go traffic in the country, and rear-end crashes and bumper repairs come with it. "
                  "On a newer car, a bumper or grille repair often means the front radar has to be re-aimed, and a new windshield means the camera does too."),
        "local": [("Bumper repairs mean radar calibration",
                   "Most Atlanta collision repairs are low-speed front and rear hits in traffic. Adaptive cruise and emergency braking use the radar behind the bumper or emblem, "
                   "and the automaker usually requires a calibration whenever that area is removed or repaired."),
                  ("Pollen season and the windshield camera",
                   "Spring pollen coats everything in yellow. A dirty windshield in front of the camera can trigger lane-keep warnings that look like a calibration problem. "
                   "Clean the glass first, and if the warning stays on, then it's worth a scan.")],
        "state_note": "Georgia doesn't have a zero-deductible windshield law, so the glass and calibration usually go under your comprehensive deductible.",
        "faqs": [("Can calibration be done OTP and in Gwinnett and Cobb?",
                  "Yes. Requests from anywhere in metro Atlanta are matched with a technician who covers that side of town."),
                 ("How long does it take?", "Most single calibrations take 30 to 90 minutes once the car is repaired. Dynamic calibrations need a test drive on well-marked roads.")],
    },
    {
        "slug": "nashville-tn", "name": "Nashville", "state": "TN", "state_name": "Tennessee", "metro": "Middle Tennessee",
        "note": "Davidson County plus Franklin, Brentwood, Murfreesboro, Hendersonville and Mt. Juliet.",
        "areas": ["Downtown", "The Gulch", "East Nashville", "Germantown", "Green Hills", "Antioch", "Bellevue", "Donelson", "Brentwood", "Franklin",
                  "Murfreesboro", "Smyrna", "La Vergne", "Hendersonville", "Gallatin", "Mt. Juliet", "Lebanon"],
        "intro": ("Nashville has grown fast, and so has traffic on I-24, I-40, I-65 and Briley Parkway. More newer cars and more congestion mean more windshield and bumper jobs that need calibration afterward. "
                  "The good news is Middle Tennessee has calibration specialists with locations around the region."),
        "local": [("I-24 between Murfreesboro and downtown",
                   "The I-24 commute is one of the busiest in the state. Rock chips and rear-end crashes are common, and both can lead to a calibration on a newer car."),
                  ("Storm season",
                   "Spring storms and hail in Middle Tennessee can mean a run on windshields. If your car has a forward camera, make sure the glass shop calibrates it or arranges it before you drive off.")],
        "state_note": "Tennessee doesn't require insurers to waive the windshield deductible, so check your comprehensive coverage.",
        "faqs": [("Is calibration available in Franklin and Murfreesboro?",
                  "Yes. Calibration specialists in Middle Tennessee cover Williamson and Rutherford counties as well as Davidson."),
                 ("Do I need a calibration after an alignment?", "Often, yes. Many automakers call for a steering angle sensor reset or camera calibration after an alignment. The technician checks by VIN.")],
    },
    {
        "slug": "dallas-tx", "name": "Dallas", "state": "TX", "state_name": "Texas", "metro": "Dallas-Fort Worth",
        "note": "Dallas plus Plano, Frisco, Irving, Garland, Arlington and the rest of DFW.",
        "areas": ["Uptown", "Oak Lawn", "Deep Ellum", "Lake Highlands", "Oak Cliff", "Plano", "Frisco", "McKinney", "Richardson", "Garland", "Mesquite",
                  "Irving", "Carrollton", "Addison", "Grand Prairie", "Arlington", "Fort Worth"],
        "intro": ("Dallas-Fort Worth is hail country. A single spring storm can send thousands of cars to body shops and glass shops at once, "
                  "and on most cars built in the last several years, new glass or a repaired front end means the cameras and radar have to be calibrated."),
        "local": [("Hail season and windshield replacements",
                   "After a big DFW hail storm, glass shops get backed up. Ask whether the shop calibrates in-house or sends it out, and get the calibration report with your invoice."),
                  ("Long highway commutes",
                   "Drivers on I-35E, I-635, the Dallas North Tollway and US-75 rely on adaptive cruise and lane keeping more than most. Those are the features that drift when a camera or radar is off.")],
        "state_note": "Texas doesn't have a zero-deductible windshield law, so most drivers pay their comprehensive deductible for a replacement.",
        "faqs": [("Can I get calibration in Plano, Frisco or Fort Worth?",
                  "Yes. Requests from anywhere in DFW are matched with a technician who covers that part of the Metroplex."),
                 ("Does hail damage affect ADAS?", "It can. Hail that breaks the windshield or damages the grille, emblem or mirrors can affect the camera, front radar or surround cameras.")],
    },
    {
        "slug": "houston-tx", "name": "Houston", "state": "TX", "state_name": "Texas", "metro": "greater Houston",
        "note": "Inside the Loop plus Katy, Cypress, The Woodlands, Sugar Land, Pearland and Pasadena.",
        "areas": ["Downtown", "Midtown", "The Heights", "Montrose", "Galleria", "Westchase", "Energy Corridor", "Katy", "Cypress", "Spring", "The Woodlands",
                  "Humble", "Kingwood", "Pasadena", "Pearland", "Sugar Land", "Missouri City", "League City"],
        "intro": ("Houston is huge and almost everyone drives, so the beltways and freeways see more than their share of crashes and windshield damage. "
                  "Calibration is now part of many routine repairs here, and there are a good number of specialists spread across the metro."),
        "local": [("Flooding and electrical problems",
                   "Flood-damaged cars can have sensor and wiring faults that look like calibration problems. A pre-scan shows whether it's a calibration issue or something electrical."),
                  ("Big distances",
                   "From Katy to Baytown is a long drive, so it's worth matching with a technician on your side of town. That's what we do when you send a request.")],
        "state_note": "Texas doesn't have a zero-deductible windshield law, so most drivers pay their comprehensive deductible for a replacement.",
        "faqs": [("Do you match requests in Katy, Cypress and The Woodlands?", "Yes. Requests from anywhere in greater Houston are matched with a technician who covers that area."),
                 ("Can a mobile tech calibrate in the summer heat?", "Usually, yes. Static calibration needs a level, well-lit space, so many technicians work inside a shop bay. They'll tell you what they need.")],
    },
    {
        "slug": "austin-tx", "name": "Austin", "state": "TX", "state_name": "Texas", "metro": "the Austin area",
        "note": "Austin plus Round Rock, Cedar Park, Pflugerville, Georgetown, Kyle and Buda.",
        "areas": ["Downtown", "East Austin", "South Congress", "Mueller", "North Austin", "The Domain", "Westlake", "Round Rock", "Cedar Park", "Leander",
                  "Pflugerville", "Georgetown", "Manor", "Kyle", "Buda", "Bee Cave", "Lakeway"],
        "intro": ("Austin's growth has put a lot of newer cars on I-35, MoPac and SH 130, and a lot of construction on top of that. Gravel, chips and fender benders are part of the commute, "
                  "and on most newer cars the repair isn't finished until the camera or radar is calibrated."),
        "local": [("I-35 construction",
                   "The I-35 rebuild through central Austin means lane shifts, debris and stop-and-go traffic. That's a recipe for windshield chips and rear-end crashes."),
                  ("Newer cars, more sensors",
                   "Austin has a lot of late-model cars and EVs with cameras all around. Mirror replacements and bumper repairs on these cars often need surround camera or blind spot radar calibration.")],
        "state_note": "Texas doesn't have a zero-deductible windshield law, so most drivers pay their comprehensive deductible for a replacement.",
        "faqs": [("Do you cover Round Rock, Cedar Park and Georgetown?", "Yes. Requests from across the Austin area, including Williamson and Hays counties, are matched the same way."),
                 ("Do EVs need calibration too?", "Yes. Most EVs use the same windshield camera and radar setup, and some have more cameras than gas cars.")],
    },
    {
        "slug": "phoenix-az", "name": "Phoenix", "state": "AZ", "state_name": "Arizona", "metro": "the Valley",
        "note": "Phoenix plus Scottsdale, Tempe, Mesa, Chandler, Gilbert, Glendale and Peoria.",
        "areas": ["Downtown", "Arcadia", "Ahwatukee", "North Phoenix", "Scottsdale", "Tempe", "Mesa", "Chandler", "Gilbert", "Queen Creek", "Glendale",
                  "Peoria", "Surprise", "Goodyear", "Avondale", "Cave Creek"],
        "intro": ("Valley drivers replace a lot of windshields. Heat, gravel on the freeways and a zero-deductible glass option that many drivers carry all add up, "
                  "and nearly every newer car needs its windshield camera calibrated after the glass goes in. Phoenix also has more calibration specialists than most cities."),
        "local": [("Gravel, heat and cracked glass",
                   "Rock chips on the Loop 101, Loop 202 and I-10 spread fast in summer heat. If your car has a forward camera, the new windshield needs a calibration."),
                  ("Monsoon dust",
                   "Monsoon storms and dust can cover cameras and sensors. Clean them first if you see a camera or radar warning. If it stays on, get a scan.")],
        "state_note": ("Arizona law requires insurers that sell comprehensive coverage to offer a zero-deductible glass option. If you have it, ask your insurer "
                       "whether calibration is covered along with the glass."),
        "faqs": [("Is calibration covered by Arizona full glass coverage?", "It often is when the calibration is needed because of the glass replacement, but policies vary. Ask your insurer before the job."),
                 ("Do you cover the East and West Valley?", "Yes. Requests from Mesa and Gilbert to Glendale and Surprise are matched with a technician on that side of the Valley.")],
    },
    {
        "slug": "denver-co", "name": "Denver", "state": "CO", "state_name": "Colorado", "metro": "the Denver metro",
        "note": "Denver plus Aurora, Lakewood, Littleton, Englewood, Arvada and Westminster.",
        "areas": ["Downtown", "LoDo", "Capitol Hill", "Highlands", "Cherry Creek", "Central Park", "Aurora", "Lakewood", "Littleton", "Englewood", "Centennial",
                  "Highlands Ranch", "Parker", "Arvada", "Westminster", "Thornton", "Broomfield"],
        "intro": ("Denver drivers deal with hail in summer and sand, gravel and road treatment in winter. Both are hard on windshields, grilles and sensors, "
                  "and on newer cars the repair usually ends with a calibration."),
        "local": [("Hail and windshields",
                   "The Front Range gets more hail than most of the country. After a storm, make sure the glass shop calibrates the camera or arranges it, and keep the report."),
                  ("Winter road grime",
                   "Winter road treatment and slush can coat the front radar and cameras. A dirty sensor can throw a warning that clears once it's clean. If it doesn't, it's time for a scan.")],
        "state_note": "Colorado doesn't have a zero-deductible windshield law, so check your comprehensive coverage and deductible.",
        "faqs": [("Do you cover Aurora, Lakewood and Littleton?", "Yes. Requests from across the Denver metro are matched with a technician who covers that area."),
                 ("Can calibration be done in winter?", "Yes. Static calibration is done indoors. Dynamic calibration needs clear lane lines, so a technician may wait for dry roads.")],
    },
    {
        "slug": "tampa-fl", "name": "Tampa", "state": "FL", "state_name": "Florida", "metro": "Tampa Bay",
        "note": "Tampa plus Brandon, Riverview, Wesley Chapel, Clearwater and St. Petersburg.",
        "areas": ["Downtown", "South Tampa", "Westshore", "Ybor City", "Seminole Heights", "Carrollwood", "Town 'n' Country", "Brandon", "Riverview",
                  "Wesley Chapel", "Lutz", "Land O' Lakes", "Plant City", "Clearwater", "St. Petersburg", "Largo"],
        "intro": ("Tampa Bay drivers see a lot of windshield work, from rock chips on I-4 and I-275 to storm damage. On most newer cars, a new windshield means the forward camera has to be calibrated, "
                  "and Florida law has specific rules about how glass and calibration claims work."),
        "local": [("Storm season",
                   "After a hurricane or tropical storm, glass and body shops get busy fast. Flood-damaged cars can also have sensor and wiring faults, so a pre-scan matters."),
                  ("I-275 and I-4 traffic",
                   "Rear-end crashes in Howard Frankland and I-4 traffic often damage the front bumper or grille, where the radar sits. That usually means a radar calibration after the repair.")],
        "state_note": ("Florida law waives the comprehensive deductible for windshield replacement on many policies, though since 2023 insurers can offer an optional windshield deductible. "
                       "The same 2023 law banned assignment of benefits for glass claims and requires repair shops to tell you whether ADAS calibration is needed."),
        "faqs": [("Is windshield calibration free in Florida?", "Often there's no deductible for the windshield, and calibration done with the replacement is usually part of the claim. Check your policy, since some now carry a windshield deductible."),
                 ("Do you cover Pinellas and Pasco?", "Yes. Requests from Clearwater, St. Pete, Wesley Chapel and the rest of Tampa Bay are matched the same way.")],
    },
    {
        "slug": "orlando-fl", "name": "Orlando", "state": "FL", "state_name": "Florida", "metro": "Central Florida",
        "note": "Orlando plus Kissimmee, Winter Park, Sanford, Clermont and Lake Nona.",
        "areas": ["Downtown", "College Park", "Thornton Park", "Lake Nona", "Dr. Phillips", "Winter Park", "Maitland", "Altamonte Springs", "Oviedo", "Sanford",
                  "Kissimmee", "St. Cloud", "Winter Garden", "Ocoee", "Clermont", "Apopka"],
        "intro": ("Central Florida has heavy tourist traffic on I-4 and the toll roads, plenty of rental and rideshare cars, and summer storms almost every afternoon. "
                  "That adds up to a lot of windshield and bumper repairs, and most of them now need a calibration afterward."),
        "local": [("I-4 and tourist traffic",
                   "Stop-and-go on I-4 near the parks and downtown means rear-end crashes. Front bumper and grille repairs often need a radar calibration."),
                  ("Love bugs and summer storms",
                   "Love bug season and afternoon storms can coat the camera area and front sensors. Clean them first if you see a warning, and get a scan if it doesn't clear.")],
        "state_note": ("Florida law waives the comprehensive deductible for windshield replacement on many policies, though since 2023 insurers can offer an optional windshield deductible. "
                       "The same 2023 law banned assignment of benefits for glass claims and requires repair shops to tell you whether ADAS calibration is needed."),
        "faqs": [("Do you cover Kissimmee and Clermont?", "Yes. Requests from across Central Florida, including Osceola, Seminole and Lake counties, are matched the same way."),
                 ("Is windshield calibration free in Florida?", "Often there's no deductible for the windshield, and calibration done with the replacement is usually part of the claim. Check your policy, since some now carry a windshield deductible.")],
    },
]

for _c in NATIONAL_CITIES:
    _c["listings"] = _load(_c["slug"])

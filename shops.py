"""Factual shop data for the directory. Google ratings pulled Dec 14, 2026 from Google Maps;
BBB from bbb.org category pages. Shown as plain text with links - never marked up as AggregateRating."""

AS_OF = "December 2026"

# group -> list of shops
SHOPS = {
    "chapel-hill": {
        "title": "Body Shops in Chapel Hill, Carrboro and Hillsborough",
        "kw": "body shops Chapel Hill NC",
        "intro": "Independent and regional collision repair shops in southern Orange County.",
        "shops": [
            ("Elite Auto Body", "Chapel Hill", "4117 Old Greensboro Rd, Chapel Hill", "Independent", 4.9, 157, "A+ (BBB Accredited)", "ChIJY7kTY5nFrIkRLBQ_AerENXI"),
            ("Classic Collision", "Chapel Hill", "11744 US Hwy 15 501 N Ste A, Chapel Hill", "Multi-location group", 4.8, 936, None, "ChIJIQX_11_BrIkROXU0B_Aa9AQ"),
            ("Carolinas Collision Center", "Chapel Hill", "1705 Legion Rd, Chapel Hill", "Independent", 4.2, 126, None, "ChIJKXQbv1XdrIkRtTBgchwJ39M"),
            ("Hatley's Body Shop", "Carrboro", "100 Lloyd St, Carrboro", "Independent", 4.8, 85, None, "ChIJ_8VjwR7DrIkRMZsCnRGVv48"),
            ("KNS Automotive", "Carrboro", "102 Cobb St, Carrboro", "Independent (body and mechanical)", 4.5, 132, "A+ (BBB Accredited)", "ChIJp6ywwh7DrIkRK20HKbcW4cc"),
            ("Cunningham Collision Center", "Hillsborough", "500 Cornerstone Ct, Hillsborough", "Independent", 4.8, 51, None, "ChIJIwh53ODerIkRPnh7eQUrquY"),
        ],
    },
    "durham": {
        "title": "Body Shops in Durham",
        "kw": "body shops Durham NC",
        "intro": "Collision repair shops across Durham, from long-running family shops to newer independents.",
        "shops": [
            ("Brown Brothers Body Works", "Durham", "411 Erwin Rd, Durham", "Independent", 4.8, 196, "A+ (BBB Accredited)", "ChIJgSfPLY_nrIkRhi3KQ1-DZ-4"),
            ("Sport Durst Collision and Cosmetic Center", "Durham", "3621 Durham-Chapel Hill Blvd, Durham", "Independent", 4.5, 316, None, "ChIJl9yC5ormrIkR2rsCC7DNn-U"),
            ("Impact Auto Works / Roland's Auto Center", "Durham", "1214 Avondale Dr, Durham", "Independent", 4.5, 143, "A+ (BBB Accredited, as Roland's Auto Center)", "ChIJ4whudYDkrIkRKs-21aqqm48"),
            ("Collision Specialists, Inc.", "Durham", "4714 S Alston Ave, Durham", "Independent", 4.6, 133, None, "ChIJvZ8cpAzvrIkRuDniMOJsC4w"),
            ("United Paint & Body Shop", "Durham", "815 E Trinity Ave, Durham", "Independent", 4.5, 47, None, "ChIJ6Z37NoDjrIkRAUkF0f1uRIg"),
            ("Friends AutoBody Shop", "Durham", "1901 E Peabody St, Durham", "Independent", 4.4, 36, None, "ChIJp1mOQ_LkrIkR4Y3Xt5xJMmQ"),
            ("Auto Art Collision", "Durham", "1015 Ellis Rd, Durham", "Independent", 4.8, 30, None, "ChIJ6aMrLm_lrIkRL_b_n7EXopM"),
        ],
    },
    "raleigh": {
        "title": "Body Shops in Raleigh, Cary and Apex",
        "kw": "body shops Raleigh NC",
        "intro": "Independent collision repair shops in Wake County.",
        "shops": [
            ("Affordable Auto Works", "Raleigh", "1621 Capital Blvd, Raleigh", "Independent", 4.8, 436, None, "ChIJf7KjIC5frIkR-CCF8Kpu-nQ"),
            ("Price's Paint & Body Shop", "Raleigh", "221 Russ St, Raleigh", "Independent", 4.7, 265, None, "ChIJ5xOskuJerIkRxDGf3cNM5IY"),
            ("Classic Collision", "Raleigh", "301 S Rogers Ln, Raleigh", "Multi-location group", 4.9, 252, None, "ChIJw2tM6qpdrIkRcZ29-UIhQrc"),
            ("Xtreme Auto Collision", "Raleigh", "4805 Hargrove Rd #102, Raleigh", "Independent", 4.8, 242, None, "ChIJ-xt8hTlZrIkRqQ4Ut_YkcKw"),
            ("Lanier Auto Body & Paint", "Raleigh", "1007 Trinity Rd, Raleigh", "Independent, family owned", 4.9, 143, None, "ChIJnR-KR4nzrIkRSj9Ej9o8vtc"),
            ("Slick Ricks Auto Works", "Raleigh", "1211 Corporation Pkwy, Raleigh", "Independent", 5.0, 105, None, "ChIJQ_sNxfjyrIkRV-8K4n-GAgo"),
            ("Cary Collision Center", "Apex", "809 Center St, Apex", "Independent", 4.8, 141, None, "ChIJMeSVeViNrIkRjLTIfiN_wOc"),
        ],
    },
    "asheville": {
        "title": "Body Shops in Asheville, Arden, Fletcher and Weaverville",
        "kw": "body shops Asheville NC",
        "region": "wnc", "bbb_checked": False,
        "intro": "Collision repair shops in Buncombe County and northern Henderson County, from national chains to local shops.",
        "shops": [
            ("Collision Veterans Accident Repair", "Asheville", "791 Dogwood Rd, Asheville", "Multi-location group (NC and SC)", 4.7, 263, None, "ChIJpVqPNX2NWYgREu5ycopf4eg"),
            ("Caliber Collision (Piney Park Rd)", "Asheville", "15 Piney Park Rd, Asheville", "National chain", 4.8, 301, None, "ChIJe7dJYvCNWYgR3sEl8yLFF48"),
            ("Caliber Collision (Truckers Pl)", "Asheville", "17 Truckers Pl, Asheville", "National chain", 4.8, 190, None, "ChIJtTrxv-rzWYgRlT8lYWX1VN8"),
            ("ABRA Auto Body Asheville", "Asheville", "611 Brevard Rd, Asheville", "National chain", 4.5, 418, None, "ChIJMwBL5waNWYgRMWILRLz-YtU"),
            ("Crash Champions Collision Repair Asheville", "Asheville", "100 Highland Center Blvd, Asheville", "National chain", 4.3, 330, None, "ChIJpcKeBf-NWYgR4YVNzNG8Svs"),
            ("First Aid Collision Arden", "Arden", "369 Rockwood Rd, Arden", "Regional group", 4.8, 506, None, "ChIJQ2zo_sHsWYgRs6iVuvh3THk"),
            ("Gerber Collision & Glass", "Arden", "38 Old Shoals Rd, Arden", "National chain", 4.7, 535, None, "ChIJk7ldB_7sWYgRCL_8Keq-eYE"),
            ("Maaco Auto Body Shop & Painting", "Arden", "100B Airport Rd, Arden", "National franchise", 4.8, 88, None, "ChIJeb8MW5HtWYgRmhVaR4VnpCo"),
            ("Fletcher Collision", "Fletcher", "3599 Hendersonville Rd, Fletcher", "Local shop", 4.2, 66, None, "ChIJLTjD6W3sWYgRnSKnLAPjOMw"),
            ("Four Seasons Paint & Body", "Fletcher", "99 Old Brickyard Rd, Fletcher", "Local shop", 4.5, 28, None, "ChIJ1SXuSujCWYgRz9Q9WNJtl1w"),
            ("Parks Auto Sales and Collision Repair", "Weaverville", "80 Stoney Knob Rd, Weaverville", "Local shop (sales and collision)", 4.8, 317, None, "ChIJ-94T-q6KWYgRPZdXAW_S-QA"),
            ("Tom's Auto Body", "Weaverville", "77 S Main St, Weaverville", "Local shop", 4.8, 50, None, "ChIJ3w4MIcCKWYgRED2QqDY-i8Y"),
        ],
    },
    "hendersonville": {
        "title": "Body Shops in Hendersonville and Flat Rock",
        "kw": "body shops Hendersonville NC",
        "region": "wnc", "bbb_checked": False,
        "intro": "Collision repair shops in Henderson County.",
        "shops": [
            ("Caliber Collision", "Hendersonville", "1380 Spartanburg Hwy, Hendersonville", "National chain", 4.8, 336, None, "ChIJbflHnTXDWYgRMgqkUPrM3gs"),
            ("First Aid Collision Hendersonville", "Hendersonville", "627 Signal Hill Rd, Hendersonville", "Regional group", 4.8, 238, None, "ChIJOSSUZLfpWYgRgkFo_4-Nx9I"),
            ("Hendersonville Body Shop LLC", "Hendersonville", "110 Tracy Grove Rd, Hendersonville", "Local shop", 4.5, 47, None, "ChIJfdWiC3bCWYgRFXi15HKEYmk"),
            ("Collins Auto Body & Collision LLC", "Hendersonville", "544 S Grove St, Hendersonville", "Local shop", 4.7, 41, None, "ChIJOz6YrODpWYgR87x5-NwB9fw"),
            ("Collision Automotive Refinishing Service", "East Flat Rock", "100 Upward Rd, East Flat Rock", "Local shop", 4.9, 38, None, "ChIJp-iENfrCWYgRk288ZGpHu1Y"),
        ],
    },
    "waynesville": {
        "title": "Body Shops in Waynesville and Haywood County",
        "kw": "body shops Waynesville NC",
        "region": "wnc", "bbb_checked": False,
        "intro": "Collision repair shops in Waynesville and the rest of Haywood County.",
        "shops": [
            ("Waynesville Body Shop", "Waynesville", "48 Water St, Waynesville", "Local shop", 4.9, 75, None, "ChIJaw3zXSp3WYgRR7hfoKqt5SA"),
            ("Precision Body Works", "Waynesville", "182 Richland St, Waynesville", "Local shop", 4.8, 78, None, "ChIJZ1uvIStxWYgRw-vAlCkNHUA"),
            ("Accelerated Collision Repair", "Waynesville", "3216 Asheville Rd, Waynesville", "Local shop", 4.7, 175, None, "ChIJmwPNwzJ3WYgRqgsUumZVgH8"),
        ],
    },
}

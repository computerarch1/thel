# Snapshot from CDC NWSS (data.cdc.gov atcp-73re), levels 0-4 for flu A, SARS-CoV-2, RSV. x = no data.
# Selected: metros with the highest Google search interest for "virus going around" (past 12 months),
# plus the largest US metros. Week = latest sample week for that county.
STATE_NOTES = {
    "North Carolina": {"text": "North Carolina's state wastewater lab is paused for the holidays. The newest NC samples are from the week ending Dec. 12, and the state expects to post new data after Jan. 13, 2027.", "until": "2027-01-20"},
}
SNAP_WEEK = "2026-12-12"
RAW = """
West Virginia|Ohio|12-12|141|Wheeling
Tennessee|Sullivan|12-12|323|Kingsport, Bristol
Tennessee|Washington|12-12|x4x|Johnson City
Ohio|Hamilton|12-12|030|Cincinnati
Ohio|Lucas|12-12|030|Toledo
Tennessee|Hamilton|12-12|240|Chattanooga
Michigan|Ingham|12-12|430|Lansing
Indiana|Allen|12-12|040|Fort Wayne
Pennsylvania|Allegheny|12-12|241|Pittsburgh
Ohio|Cuyahoga|12-12|000|Cleveland
Ohio|Summit|12-12|231|Akron
California|Humboldt|12-12|230|Eureka
North Carolina|New Hanover|12-12|140|Wilmington
Ohio|Montgomery|12-12|010|Dayton
Tennessee|Knox|12-12|321|Knoxville
Missouri|Greene|12-12|140|Springfield
Ohio|Mahoning|12-12|221|Youngstown
Michigan|Marquette|12-12|200|Marquette
Alabama|Madison|12-12|140|Huntsville
North Carolina|Guilford|12-12|340|Greensboro, High Point
North Carolina|Forsyth|12-12|140|Winston-Salem
Rhode Island|Providence|12-12|020|Providence
Mississippi|Harrison|12-12|030|Gulfport, Biloxi
Kentucky|Jefferson|12-12|222|Louisville
Texas|Wichita|12-12|232|Wichita Falls
Iowa|Scott|12-12|030|Davenport
New York|New York|12-05|120|Manhattan
New York|Kings|12-05|230|Brooklyn
New York|Queens|12-05|221|Queens
California|Los Angeles|12-12|232|Los Angeles
Illinois|Cook|12-12|231|Chicago
Texas|Dallas|12-12|322|Dallas
Texas|Harris|12-12|234|Houston
Georgia|Fulton|12-12|223|Atlanta
Pennsylvania|Philadelphia|12-12|340|Philadelphia
District of Columbia|District of Columbia|12-12|341|Washington, DC
Arizona|Maricopa|12-12|04x|Phoenix
Massachusetts|Suffolk|12-12|332|Boston
Washington|King|12-12|141|Seattle
Colorado|Denver|12-12|230|Denver
Florida|Miami-Dade|12-12|234|Miami
Minnesota|Hennepin|12-12|040|Minneapolis
California|San Francisco|12-12|424|San Francisco
North Carolina|Mecklenburg|12-12|243|Charlotte
North Carolina|Wake|12-12|230|Raleigh
North Carolina|Durham|12-12|231|Durham
North Carolina|Orange|12-12|231|Chapel Hill
Virginia|Fairfax|12-12|224|Fairfax
Texas|Travis|12-12|234|Austin
California|San Diego|12-12|242|San Diego
Florida|Orange|12-12|233|Orlando
Michigan|Wayne|12-05|411|Detroit
Utah|Salt Lake|12-12|441|Salt Lake City
Nevada|Clark|12-12|221|Las Vegas
Ohio|Franklin|12-12|020|Columbus
Indiana|Marion|12-12|010|Indianapolis
Wisconsin|Milwaukee|12-12|340|Milwaukee
Missouri|Jackson|12-12|230|Kansas City
Louisiana|Orleans|12-12|242|New Orleans
Idaho|Ada|12-12|221|Boise
Nebraska|Douglas|12-12|230|Omaha
South Dakota|Minnehaha|12-12|340|Sioux Falls
Oregon|Lane|12-12|130|Eugene
Tennessee|Shelby|12-12|240|Memphis
Texas|Tarrant|12-12|242|Fort Worth
Florida|Palm Beach|12-12|234|West Palm Beach
South Carolina|Charleston|12-12|144|Charleston
North Carolina|Buncombe|12-05|140|Asheville
Colorado|El Paso|12-12|020|Colorado Springs
California|Sacramento|12-12|333|Sacramento
California|Alameda|12-12|333|Oakland
California|Orange|12-12|323|Anaheim, Irvine
California|Riverside|12-12|241|Riverside
New Jersey|Essex|12-12|222|Newark
New Jersey|Bergen|12-12|232|Hackensack
Connecticut|Hartford|12-05|440|Hartford
Massachusetts|Middlesex|12-12|332|Cambridge, Lowell
Iowa|Polk|12-12|140|Des Moines
Utah|Utah|12-12|341|Provo
Arkansas|Pulaski|12-12|341|Little Rock
Alabama|Jefferson|12-12|223|Birmingham
"""
ABBR = {"Alabama":"AL","Arizona":"AZ","Arkansas":"AR","California":"CA","Colorado":"CO","Connecticut":"CT","District of Columbia":"DC","Florida":"FL","Georgia":"GA","Idaho":"ID","Illinois":"IL","Indiana":"IN","Iowa":"IA","Kentucky":"KY","Louisiana":"LA","Massachusetts":"MA","Michigan":"MI","Minnesota":"MN","Mississippi":"MS","Missouri":"MO","Nebraska":"NE","Nevada":"NV","New Jersey":"NJ","New York":"NY","North Carolina":"NC","Ohio":"OH","Oregon":"OR","Pennsylvania":"PA","Rhode Island":"RI","South Carolina":"SC","South Dakota":"SD","Tennessee":"TN","Texas":"TX","Utah":"UT","Virginia":"VA","Washington":"WA","West Virginia":"WV","Wisconsin":"WI"}
def rows():
    out=[]
    for line in RAW.strip().splitlines():
        st,co,wk,lv,cities=line.split("|")
        sy,sm=int(SNAP_WEEK[:4]),SNAP_WEEK[5:7]
        y=sy-1 if (wk[:2]=="12" and sm=="01") else sy
        out.append(dict(state=st,county=co,week=f"{y}-"+wk,L=[None if c=="x" else int(c) for c in lv],cities=cities))
    return out

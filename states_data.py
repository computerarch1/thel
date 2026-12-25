# 2023 case counts from CDC NNDSS finalized annual tables (Tables 2k, 2f/2g ehrlichiosis-anaplasmosis, 2q SFR).
# None = not reportable (N). 0 = no reported cases (dash).
# ehr = E. chaffeensis + E. ewingii. New York = NY excl. NYC + NYC.
# ticks: keys into TICKS. region: north / south / west / mountain.
STATES = {
 "AZ": dict(name="Arizona", lyme=16, ana=8, ehr=0, sfr=48, ticks=["browndog","rmwood"], region="mountain"),
 "CA": dict(name="California", lyme=109, ana=22, ehr=0, sfr=12, ticks=["westernbl","dog","pacific","browndog"], region="west"),
 "CO": dict(name="Colorado", lyme=32, ana=None, ehr=None, sfr=2, ticks=["rmwood","browndog"], region="mountain"),
 "CT": dict(name="Connecticut", lyme=3239, ana=65, ehr=6, sfr=9, ticks=["bl","dog","lonestar"], region="north"),
 "FL": dict(name="Florida", lyme=271, ana=43, ehr=41, sfr=28, ticks=["lonestar","bl","dog","gulf","browndog"], region="south"),
 "GA": dict(name="Georgia", lyme=18, ana=2, ehr=13, sfr=33, ticks=["lonestar","bl","dog","gulf"], region="south"),
 "IL": dict(name="Illinois", lyme=372, ana=34, ehr=55, sfr=20, ticks=["bl","dog","lonestar"], region="north"),
 "IN": dict(name="Indiana", lyme=257, ana=2, ehr=62, sfr=15, ticks=["bl","dog","lonestar"], region="north"),
 "ME": dict(name="Maine", lyme=2942, ana=777, ehr=3, sfr=0, ticks=["bl","dog"], region="north"),
 "MD": dict(name="Maryland", lyme=2470, ana=29, ehr=55, sfr=25, ticks=["bl","lonestar","dog","gulf"], region="north"),
 "MA": dict(name="Massachusetts", lyme=9715, ana=741, ehr=12, sfr=6, ticks=["bl","dog"], region="north"),
 "MI": dict(name="Michigan", lyme=1152, ana=64, ehr=6, sfr=3, ticks=["bl","dog"], region="north"),
 "MN": dict(name="Minnesota", lyme=2938, ana=508, ehr=8, sfr=3, ticks=["bl","dog"], region="north"),
 "MO": dict(name="Missouri", lyme=16, ana=11, ehr=481, sfr=112, ticks=["lonestar","dog","bl"], region="south"),
 "NJ": dict(name="New Jersey", lyme=7224, ana=195, ehr=109, sfr=24, ticks=["bl","lonestar","dog"], region="north"),
 "NY": dict(name="New York", lyme=22173, ana=2017, ehr=191, sfr=17, ticks=["bl","lonestar","dog"], region="north"),
 "OH": dict(name="Ohio", lyme=1307, ana=12, ehr=13, sfr=27, ticks=["dog","bl","lonestar"], region="north"),
 "OK": dict(name="Oklahoma", lyme=3, ana=3, ehr=22, sfr=29, ticks=["lonestar","dog","gulf","bl"], region="south"),
 "OR": dict(name="Oregon", lyme=61, ana=5, ehr=0, sfr=3, ticks=["westernbl","rmwood","dog"], region="west"),
 "PA": dict(name="Pennsylvania", lyme=16671, ana=1292, ehr=63, sfr=12, ticks=["bl","dog","lonestar"], region="north"),
 "SC": dict(name="South Carolina", lyme=55, ana=0, ehr=0, sfr=12, ticks=["lonestar","dog","bl","gulf"], region="south"),
 "TN": dict(name="Tennessee", lyme=50, ana=2, ehr=107, sfr=86, ticks=["lonestar","dog","bl","gulf"], region="south"),
 "TX": dict(name="Texas", lyme=27, ana=2, ehr=14, sfr=15, ticks=["lonestar","dog","gulf","bl","browndog"], region="south"),
 "UT": dict(name="Utah", lyme=16, ana=2, ehr=0, sfr=0, ticks=["rmwood"], region="mountain"),
 "VA": dict(name="Virginia", lyme=1747, ana=31, ehr=98, sfr=92, ticks=["lonestar","bl","dog","gulf"], region="south"),
 "WA": dict(name="Washington", lyme=25, ana=3, ehr=0, sfr=2, ticks=["westernbl","rmwood","dog"], region="west"),
 "WI": dict(name="Wisconsin", lyme=6283, ana=670, ehr=49, sfr=13, ticks=["bl","dog"], region="north"),
}
# NC kept on its own richer page; its 2023 CDC numbers for cross-check: lyme 228, ana 8, ehr 112, sfr 229.

TICKS = {
 "bl": ("Blacklegged (deer) tick", "Widely found across the eastern U.S. Spreads Lyme disease, anaplasmosis, babesiosis and Powassan virus."),
 "westernbl": ("Western blacklegged tick", "Found mainly along the Pacific Coast. Spreads Lyme disease and anaplasmosis."),
 "lonestar": ("Lone star tick", "Widely found in the southeastern and eastern U.S. Spreads ehrlichiosis and is linked to alpha-gal syndrome, a red meat allergy."),
 "dog": ("American dog tick", "Widely found east of the Rocky Mountains and in limited areas on the Pacific Coast. Can spread Rocky Mountain spotted fever and tularemia."),
 "rmwood": ("Rocky Mountain wood tick", "Found in the Rocky Mountain states, mostly at higher elevations. Can spread Rocky Mountain spotted fever, Colorado tick fever and tularemia."),
 "gulf": ("Gulf Coast tick", "Found in coastal areas along the Atlantic coast and the Gulf of Mexico. Can spread a form of spotted fever rickettsiosis."),
 "browndog": ("Brown dog tick", "Found throughout the U.S., often around dogs and homes. Spreads Rocky Mountain spotted fever in the Southwest and along the U.S.-Mexico border."),
 "pacific": ("Pacific Coast tick", "Found in California and along the Pacific Coast. Can spread a form of spotted fever rickettsiosis and tularemia."),
}

SEASON = {
 "north": ("Tick season usually runs from spring through fall. Young blacklegged ticks (nymphs), which cause most Lyme disease cases, are most active from late spring into summer. Adult blacklegged ticks are active in fall and can bite on mild winter days.", "lllmhhhhmmll"),
 "south": ("Ticks can be active for much of the year in warmer areas. Bites are most common from spring through summer, when lone star and dog ticks are most active.", "llmmhhhhmmll"),
 "west": ("Western blacklegged ticks are active in the cooler, wetter months. Adults are most active from fall through spring, and nymphs in spring and early summer.", "mmmhhmllmmmm"),
 "mountain": ("Rocky Mountain wood ticks are most active from early spring to early summer, especially at higher elevations. Brown dog ticks can be active year-round around homes and dogs.", "llmhhhmlllll"),
}

REGIONS_ORDER = [
 ("Northeast", ["CT","ME","MA","NJ","NY","PA"]),
 ("Mid-Atlantic and Southeast", ["MD","VA","NC","SC","GA","FL","TN"]),
 ("Midwest", ["IL","IN","MI","MN","MO","OH","WI"]),
 ("South Central", ["OK","TX"]),
 ("West", ["AZ","CA","CO","OR","UT","WA"]),
]

POWASSAN_STATES = {"CT","ME","MA","MI","MN","NJ","NY","PA","WI"}
HIGH_LYME = {"CT","ME","MD","MA","MN","NJ","NY","PA","VA","WI"}

#!/usr/bin/env python3
"""Usage: python3 apply_refresh.py '0|12-19|141;1|12-19|323;...'  (output of refresh.js)
Updates levels/weeks in data.py RAW (keeps old values for counties with no data) and sets SNAP_WEEK and build UPDATED."""
import sys, re, os, datetime
here = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(here, "data.py"); s = open(p).read()
m = re.search(r'RAW = """\n(.*?)"""', s, re.S); lines = m.group(1).strip().splitlines()
year = datetime.date.today().year; changed = 0; weeks = []
for part in sys.argv[1].strip().strip(";").split(";"):
    f = part.split("|")
    if len(f) < 3: continue
    i, wk, lv = int(f[0]), f[1], f[2]
    st, co, owk, olv, cities = lines[i].split("|")
    y = year - 1 if wk.startswith("12") and datetime.date.today().month == 1 else year
    weeks.append(f"{y}-{wk}")
    if (owk, olv) != (wk, lv): changed += 1
    lines[i] = "|".join([st, co, wk, lv, cities])
s = s[:m.start(1)] + "\n".join(lines) + "\n" + s[m.end(1):]
if weeks: s = re.sub(r'SNAP_WEEK = "[^"]+"', f'SNAP_WEEK = "{max(weeks)}"', s)
# rows() builds week as "2026-"+MM-DD; make it use the year of SNAP_WEEK, rolling back for Dec weeks in Jan
open(p, "w").write(s)
b = os.path.join(here, "build.py"); bs = open(b).read()
bs = re.sub(r'UPDATED = "[^"]+"', f'UPDATED = "{datetime.date.today().isoformat()}"', bs)
open(b, "w").write(bs)
print(f"{changed} counties changed; latest week {max(weeks) if weeks else '?'}")

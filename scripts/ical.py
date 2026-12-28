import os,re,json,urllib.request
# ICAL_URL = Booking, GOOGLE_ICAL_URL = vlastní Google kalendář (nepovinné, celodenní události)
f=lambda s:f"{s[:4]}-{s[4:6]}-{s[6:]}"
out=[]
for k in ("ICAL_URL","GOOGLE_ICAL_URL"):
    u=os.environ.get(k)
    if not u: continue
    t=urllib.request.urlopen(u,timeout=30).read().decode()
    assert "BEGIN:VCALENDAR" in t
    for e in t.split("BEGIN:VEVENT")[1:]:
        a=re.search(r"DTSTART[^:\n]*:(\d{8})",e);b=re.search(r"DTEND[^:\n]*:(\d{8})",e)
        if not(a and b): continue
        r=k=="GOOGLE_ICAL_URL" and re.search(r"SUMMARY:.*(zamluv|rezerv)",e,re.I)
        out.append([f(a[1]),f(b[1])]+(["r"] if r else []))
if os.environ.get("ICAL_URL"): json.dump(sorted(out),open("data/obsazenost.json","w"))

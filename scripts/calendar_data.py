"""Read only contributions visible in the public GitHub calendar. Fail closed on incomplete data."""
from datetime import date,timedelta
from html.parser import HTMLParser
from urllib.request import Request,urlopen
from urllib.parse import urlencode
import json,re
from pathlib import Path

class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.cells={};self.tips={};self.tip=None;self.buf=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("data-date") and a.get("id") and a.get("data-level") is not None:
            self.cells[a["data-date"]]=(a["id"],a["data-level"])
        if tag=="tool-tip" and "for" in a:
            self.tip=a["for"];self.buf=[]
    def handle_data(self,data):
        if self.tip is not None:self.buf.append(data)
    def handle_endtag(self,tag):
        if tag=="tool-tip" and self.tip is not None:
            self.tips[self.tip]=" ".join("".join(self.buf).split());self.tip=None
def parse_calendar(html,start,end):
    p=CalendarParser();p.feed(html)
    expected=[start+timedelta(days=n) for n in range((end-start).days+1)]
    days=[]
    for d in expected:
        key=d.isoformat()
        if key not in p.cells:raise ValueError("Public contribution calendar is incomplete")
        cell,level=p.cells[key]
        tip=p.tips.get(cell,"")
        m=re.match(r"^(No|[0-9][0-9,]*) contribution(?:s)? on ",tip,re.I)
        if not m or level not in {"0","1","2","3","4"}:raise ValueError("Unrecognized public contribution markup")
        count=0 if m.group(1).lower()=="no" else int(m.group(1).replace(",",""))
        if (count==0)!=(level=="0"):raise ValueError("Mismatched contribution level")
        days.append({"date":key,"count":count,"level":int(level)})
    return days
def fetch_calendar(username,today):
    start=today-timedelta(days=364)
    url=f"https://github.com/users/{username}/contributions?"+urlencode({"from":start.isoformat(),"to":today.isoformat()})
    req=Request(url,headers={"User-Agent":"Profile-Public-Calendar","Accept":"text/html","Accept-Language":"en-US,en;q=0.9"})
    with urlopen(req,timeout=30) as r:
        html=r.read().decode("utf-8")
    return parse_calendar(html,start,today)
def summarize(days):
    total=sum(d["count"] for d in days);active=sum(d["count"]>0 for d in days)
    best=run=0
    for d in days:
        run=run+1 if d["count"]>0 else 0;best=max(best,run)
    return total,active,best

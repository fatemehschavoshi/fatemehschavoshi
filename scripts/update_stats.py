"""Refresh public profile metrics using GitHub's official REST API."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from navy_design import *

USERNAME = "fatemehschavoshi"
BASE = "https://api.github.com"
COLORS=[TEAL,BLUE,MINT,AMBER,"#c6d5e4"]

def api(path, token=""):
    headers={"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28","User-Agent":"fatemeh-profile-stats"}
    if token: headers["Authorization"]="Bearer "+token
    try:
        with urlopen(Request(BASE+path,headers=headers),timeout=25) as response:
            return json.load(response)
    except HTTPError as e:
        if token and e.code in (401,403,404):
            return api(path)
        raise

def pages(path,token="",max_pages=100):
    result=[]
    for page in range(1,max_pages+1):
        items=api(path+("&" if "?" in path else "?")+f"per_page=100&page={page}",token)
        if not isinstance(items,list): raise ValueError("Expected a list from GitHub")
        result.extend(items)
        if len(items)<100: return result
    return result

def week_counts(events,today):
    # Calendar weeks, Monday to Sunday; last week is current partial week.
    monday=today-timedelta(days=today.weekday())
    start=monday-timedelta(weeks=11)
    counts=[0]*12
    for event in events:
        try: day=datetime.fromisoformat(event["created_at"].replace("Z","+00:00")).date()
        except (KeyError,ValueError,TypeError): continue
        if start<=day<=today:
            counts[(day-start).days//7]+=1
    return counts

def collect(token=""):
    now=datetime.now(timezone.utc)
    user=api(f"/users/{USERNAME}",token)
    repos=pages(f"/users/{USERNAME}/repos?type=owner",token)
    owned=[r for r in repos if not r.get("private") and r.get("owner",{}).get("login","").lower()==USERNAME.lower()]
    original=[r for r in owned if not r.get("fork") and r.get("name","").lower()!=USERNAME.lower()]
    languages=Counter(r["language"] for r in original if r.get("language"))
    return dict(repos=int(user["public_repos"]),followers=int(user["followers"]),
                stars=sum(int(r.get("stargazers_count",0)) for r in original),
                languages=dict(languages),lang_note="Primary language · own non-fork projects",
                recent=[{"name":r["name"],"date":(r.get("updated_at") or "")[:10],"language":r.get("language") or "Mixed"} for r in sorted(original,key=lambda r:r.get("updated_at") or "",reverse=True) if r.get("updated_at")][:3],
                stamp=now.strftime("%Y-%m-%d %H:%M UTC"),initial=False)

def render(data):
    w,h=960,293
    b=shell(w,h)
    for i,(key,name,kind,c) in enumerate([("repos","Public repositories","folder",TEAL),("followers","Followers","users",BLUE),("stars","Stars on own projects","star",AMBER)]):
        x=18+310*i
        b+=rect(x,16,300,77,"#14263c","#2e4964",11)
        b+=icon(kind,x+16,34,c,1.05)
        val=data.get(key)
        b+=text(x+62,51,"—" if val is None else f"{val:,}",28,INK,700)
        b+=text(x+62,74,name,14,MUTED)
    b+=rect(18,106,450,150,"#102136","#2e4964",11)
    b+=rect(480,106,462,150,"#102136","#2e4964",11)
    b+=text(34,131,"Language mix",17,INK,700)
    b+=text(34,150,"Primary language of owned non-fork projects",11.5,MUTED)
    languages=Counter(data.get("languages") or {})
    total=sum(languages.values())
    top=languages.most_common(4);rest=total-sum(n for _,n in top)
    if rest:top.append(("Other",rest))
    if total:
        x=34
        for i,(name,n) in enumerate(top):
            width=n/total*417
            b+=f'<rect x="{x}" y="163" width="{width}" height="11" rx="3" fill="{COLORS[i]}"><animate attributeName="opacity" values=".75;1;.75" dur="4s" begin="{i*.2}s" repeatCount="indefinite"/></rect>'
            x+=width
        for i,(name,n) in enumerate(top):
            col=i%2;row=i//2;x=34+col*211;y=196+row*20
            b+=dot(x+4,y-4,4,COLORS[i])+text(x+14,y,name[:18],12,MUTED)+text(x+195,y,f"{100*n/total:.0f}%",12,INK,600,"end")
    else:
        b+=text(243,211,"No language data available",13,MUTED,400,"middle")
    b+=text(496,131,"Latest public project updates",17,INK,700)
    b+=text(925,149,"UTC DATE",11,MUTED,600,"end",True)
    recent=data.get("recent") or []
    if recent:
        for i,r in enumerate(recent):
            y=173+i*26
            c=[TEAL,BLUE,MINT][i]
            if i<len(recent)-1:b+=line(502,y,502,y+20,"#385b72",1.6)
            b+=dot(502,y-4,4,c)
            n=r["name"];n=n if len(n)<=34 else n[:31]+"…"
            b+=text(516,y,n,12.5,INK,600,mono=True)
            b+=text(926,y,r["date"],12,MUTED,400,"end",True)
    else:b+=text(711,209,"No recent public repo dates available",13,MUTED,400,"middle")
    b+=dot(27,274,3.5,TEAL)
    stamp=data.get("stamp","")
    b+=text(38,278,("Verified snapshot · " if data.get("initial") else "Updated · ")+stamp,12,MUTED,400,mono=True)
    b+=text(933,278,"Daily refresh via GitHub Actions",12,MUTED,400,"end")
    return svg(w,h,"GitHub statistics, language mix, and recent public repository updates",b)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--initial",action="store_true",help="Use only facts confirmed on public profile on 2026-12-31")
    args=parser.parse_args()
    if args.initial:
        data=dict(repos=11,followers=8,stars=15,languages={"Python":6,"C#":2,"JavaScript":1,"C":1},recent=[{"name":"reqlang","date":"2026-12-23"},{"name":"matra","date":"2026-12-12"},{"name":"roll-a-ball-obstacle-challenge","date":"2026-10-17"}],stamp="2026-12-31",initial=True)
    else:
        data=collect(os.environ.get("GITHUB_TOKEN",""))
    svg_text=render(data)
    # Never overwrite an existing dashboard on a failed required request.
    tmp=ASSETS/"stats.svg.tmp"
    tmp.write_text(svg_text,encoding="utf-8")
    tmp.replace(ASSETS/"stats.svg")

if __name__=="__main__": main()

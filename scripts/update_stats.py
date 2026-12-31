"""Refresh public profile metrics using GitHub's official REST API."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from dashboard_design import *
from calendar_data import fetch_calendar,summarize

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
                calendar=fetch_calendar(USERNAME,now.date()),stamp=now.strftime("%Y-%m-%d %H:%M UTC"),initial=False)

def render(data):
    w,h=960,525
    b=shell(w,h)+title_line(24,32,"GitHub activity","Public repository statistics & visible contributions")
    # Summary metrics share the same MATRA-inspired card treatment.
    for i,(key,name,kind,c) in enumerate([("repos","Public repositories","folder",TEAL),("followers","Followers","users",BLUE),("stars","Stars on own projects","star",AMBER)]):
        x=22+307*i
        b+=card(x,65,302,65,"url(#tile)",10)
        b+=rect(x+12,76,40,40,"#234052","none",8)+icon(kind,x+17,81,c,.93)
        val=data.get(key)
        b+=text(x+63,96,"—" if val is None else f"{val:,}",25,INK,700)+text(x+63,116,name,12.5,MUTED)
    b+=card(22,142,916,213,"#16283a",12)
    days=data.get("calendar") or []
    total,active,best=summarize(days)
    if days:
        start=date.fromisoformat(days[0]["date"]);end=date.fromisoformat(days[-1]["date"])
        b+=text(40,170,f"{total:,} contributions",20,INK,700)
        b+=text(40,190,f"{start.strftime('%d %b %Y')} – {end.strftime('%d %b %Y')}  ·  last {len(days)} days",12,MUTED)
        b+=text(915,169,f"{active} active days",14,TEAL,700,"end")
        b+=text(915,190,f"{best}-day longest streak",12,MUTED,500,"end")
        week0=start-timedelta(days=(start.weekday()+1)%7)
        palette=["#2b3e50","#235c65","#2b9187","#54bfad","#9ee6cf"]
        sx=73;sy=212;step_x=15.9;step_y=15.8;size=12.7
        used_months=set()
        for d in days:
            day=date.fromisoformat(d["date"]);diff=(day-week0).days;col=diff//7;row=diff%7
            xx=sx+col*step_x;yy=sy+row*step_y
            b+=f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{size}" height="{size}" rx="3" fill="{palette[d["level"]]}"><title>{d["date"]}: {d["count"]} contributions</title></rect>'
            key=(day.year,day.month)
            if key not in used_months:
                used_months.add(key)
                b+=text(xx,207,day.strftime("%b"),10.5,MUTED)
        for row,name in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:b+=text(40,sy+row*step_y+10,name,10.5,MUTED)
        last=(end-week0).days;xx=sx+(last//7)*step_x;yy=sy+(last%7)*step_y
        b+=f'<rect x="{xx-1:.1f}" y="{yy-1:.1f}" width="{size+2}" height="{size+2}" rx="3" stroke="{TEAL}" stroke-width="1.4" fill="none"><animate attributeName="opacity" values=".5;1;.5" dur="3s" repeatCount="indefinite"/></rect>'
        b+=text(40,338,"Click to open GitHub’s interactive activity view",11.5,MUTED)
        b+=text(756,338,"Less",11,MUTED)
        for i,c in enumerate(palette):b+=rect(790+i*17,327,12,12,c,"none",3)
        b+=text(883,338,"More",11,MUTED)
    else:
        b+=text(480,235,"Annual contribution calendar not available yet",17,MUTED,600,"middle")
    b+=card(22,369,450,125,"url(#tile)",11)+card(484,369,454,125,"url(#tile)",11)
    b+=text(38,394,"Language mix",16,INK,700)+text(38,411,"Primary language · owned non-fork projects",11,MUTED)
    languages=Counter(data.get("languages") or {});total_lang=sum(languages.values())
    top=languages.most_common(4);rest=total_lang-sum(n for _,n in top)
    if rest:top.append(("Other",rest))
    if total_lang:
        x=38
        for i,(name,n) in enumerate(top):
            width=n/total_lang*417
            b+=rect(x,421,width,10,COLORS[i],"none",3);x+=width
        for i,(name,n) in enumerate(top):
            col=i%2;row=i//2;x=38+col*211;y=449+row*15
            b+=dot(x+4,y-4,3.5,COLORS[i])+text(x+13,y,name[:18],11.3,MUTED)+text(x+195,y,f"{100*n/total_lang:.0f}%",11.3,INK,600,"end")
    else:b+=text(247,457,"No language data",12,MUTED,400,"middle")
    b+=text(500,394,"Latest public project updates",16,INK,700)+text(922,413,"UTC DATE",10.5,MUTED,600,"end",True)
    recent=data.get("recent") or []
    for i,r in enumerate(recent[:3]):
        y=435+i*20;c=[TEAL,BLUE,MINT][i]
        b+=dot(505,y-4,3.3,c)+text(517,y,r["name"][:34],11.7,INK,600,mono=True)+text(922,y,r["date"],11.3,MUTED,400,"end",True)
    if not recent:b+=text(710,454,"No recent public project dates",12,MUTED,400,"middle")
    b+=dot(27,510,3.2,TEAL)+text(38,514,("Verified snapshot · " if data.get("initial") else "Updated · ")+data.get("stamp",""),11.5,MUTED,400,mono=True)
    b+=text(933,514,"Daily refresh via GitHub Actions",11.5,MUTED,400,"end")
    return svg(w,h,"Public GitHub overview and rolling annual contribution heatmap",b)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--initial",action="store_true",help="Use only facts confirmed on public profile on 2026-12-31")
    args=parser.parse_args()
    if args.initial:
        data=dict(repos=11,followers=8,stars=15,languages={"Python":6,"C#":2,"JavaScript":1,"C":1},recent=[{"name":"reqlang","date":"2026-12-23"},{"name":"matra","date":"2026-12-12"},{"name":"roll-a-ball-obstacle-challenge","date":"2026-10-17"}],calendar=json.loads((ASSETS/"dashboard"/"calendar-snapshot.json").read_text()),stamp="2026-12-31",initial=True)
    else:
        data=collect(os.environ.get("GITHUB_TOKEN",""))
    svg_text=render(data)
    # Never overwrite an existing dashboard on a failed required request.
    tmp=ASSETS/"stats.svg.tmp"
    tmp.write_text(svg_text,encoding="utf-8")
    tmp.replace(ASSETS/"stats.svg")

if __name__=="__main__": main()

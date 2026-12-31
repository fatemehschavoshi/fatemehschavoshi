"""Refresh public profile metrics using GitHub's official REST API."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from design import *

USERNAME = "fatemehschavoshi"
BASE = "https://api.github.com"
COLORS=[TEAL,LILAC,"#88c4ff",CORAL,"#e6c58b"]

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
    # Event API is deliberately distinct from the contribution calendar.
    try:
        raw=pages(f"/users/{USERNAME}/events/public",token,max_pages=3)
        events=[e for e in raw if e.get("public") is True]
        activity=week_counts(events,now.date())
    except (HTTPError,URLError,TimeoutError,ValueError):
        activity=None
    return dict(repos=int(user["public_repos"]),followers=int(user["followers"]),
                stars=sum(int(r.get("stargazers_count",0)) for r in original),
                languages=dict(languages),lang_note="Own non-fork repos · primary language",
                recent=[{"name":r["name"],"date":(r.get("pushed_at") or "")[:10],"language":r.get("language") or "Mixed"} for r in sorted(original,key=lambda r:r.get("pushed_at") or "",reverse=True) if r.get("pushed_at")][:3],
                activity=activity,stamp=now.strftime("%Y-%m-%d %H:%M UTC"),initial=False)

def render(data):
    w,h=960,469
    b=shell(w,h)+label(26,34,"gh profile --stats")
    b+=txt(934,34,"SNAPSHOT" if data.get("initial") else "DAILY SYNC",12,MUTED,600,"end",True)
    for i,(key,name,c) in enumerate([("repos","Public repositories",TEAL),("followers","Followers",LILAC),("stars","Stars on own repos",CORAL)]):
        x=22+310*i
        b+=rect(x,49,296,77,"#1a1531",LINE,13)
        val=data.get(key)
        b+=txt(x+15,84,"—" if val is None else f"{val:,}",29,c,700)+txt(x+15,109,name,14,MUTED)
        b+=sprite(["terminal","heart","star"][i],x+247,68,c,3)
    b+=rect(22,140,452,150,"#1a1531",LINE,13)
    b+=rect(486,140,452,150,"#1a1531",LINE,13)
    b+=txt(37,163,"Language mix",17,INK,700)+txt(37,182,data["lang_note"],11,MUTED)
    languages=Counter(data.get("languages") or {})
    total=sum(languages.values())
    top=languages.most_common(4)
    rest=total-sum(k for _,k in top)
    if rest: top.append(("Other",rest))
    if total:
        x=38
        for i,(name,n) in enumerate(top):
            width=n/total*420
            b+=rect(x,194,width,11,COLORS[i],"none",3)
            x+=width
        for i,(name,n) in enumerate(top):
            col=i%2; row=i//2
            x=38+col*210;y=228+row*19
            safe=name if len(name)<=18 else name[:17]+"…"
            b+=circle(x+4,y-4,4,COLORS[i])+txt(x+15,y,safe,12,MUTED)+txt(x+200,y,f"{100*n/total:.0f}%",12,INK,600,"end")
    else:
        b+=txt(248,235,"No language data available",14,MUTED,400,"middle")
    b+=txt(503,163,"Recent public activity",17,INK,700)
    activity=data.get("activity")
    activity_note="12 weeks · public events (up to 300)" if activity is None else f"12 weeks · {sum(activity)} returned public events (up to 300)"
    b+=txt(503,182,activity_note,11,MUTED)
    counts=data.get("activity")
    if counts is None:
        b+=txt(712,229,"Activity not yet synced",15,LILAC,600,"middle")
        b+=txt(712,249,"Run the refresh workflow after setup.",12,MUTED,400,"middle")
    else:
        maxn=max(max(counts),1)
        for i,n in enumerate(counts):
            x=506+34*i
            bar=52*n/maxn
            b+=rect(x,197,22,64,"#33244d","none",5)
            if n:
                b+=rect(x,261-bar,22,bar,LILAC if i%2==0 else CORAL,"none",0)
                b+=txt(x+11,257-bar,str(n),10,INK,600,"middle",True)
        b+=txt(506,278,"11 weeks ago",11,MUTED)+txt(914,278,"This week",11,MUTED,400,"end")
    b+=step(22,302,916,129,"#1a1531",LINE,7)
    b+=txt(37,326,"Latest public repository pushes",17,INK,700)
    b+=txt(918,326,"DATE (UTC)",11,MUTED,600,"end",True)
    recent=data.get("recent") or []
    if recent:
        for i,r in enumerate(recent):
            y=350+i*28
            c=[TEAL,LILAC,CORAL][i]
            if i<2: b+=line(48,y+2,48,y+20,"#5a477b",1.5)
            b+=rect(44,y-10,8,8,c,"none",0)
            n=r["name"];n=n if len(n)<52 else n[:49]+"…"
            b+=txt(65,y,n,14,INK,600,mono=True)
            lang=r.get("language","")
            b+=txt(727,y,lang[:22],12,c,600,"end")
            b+=txt(919,y,r["date"],12,MUTED,400,"end",True)
    else:
        b+=txt(480,382,"No recent public repository push dates available",14,MUTED,400,"middle")
    stamp=data.get("stamp","")
    b+=circle(29,451,3,TEAL if not data.get("initial") else CORAL)
    b+=txt(39,455,"Initial snapshot · "+stamp if data.get("initial") else "Updated · "+stamp,12,MUTED,400,mono=True)
    return svg(w,h,"GitHub metrics and public activity",b)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--initial",action="store_true",help="Use only facts confirmed on public profile on 2026-12-31")
    args=parser.parse_args()
    if args.initial:
        data=dict(repos=10,followers=8,stars=None,languages={"Python":5,"C":1},lang_note="6 pinned projects only · initial snapshot",activity=None,stamp="2026-12-31",initial=True)
    else:
        data=collect(os.environ.get("GITHUB_TOKEN",""))
    svg_text=render(data)
    # Never overwrite an existing dashboard on a failed required request.
    tmp=ASSETS/"stats.svg.tmp"
    tmp.write_text(svg_text,encoding="utf-8")
    tmp.replace(ASSETS/"stats.svg")

if __name__=="__main__": main()

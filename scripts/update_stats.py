"""Refresh public profile metrics using GitHub's official REST API."""
import argparse
from collections import Counter
from datetime import date, datetime, timedelta, timezone
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from signature_design import *
from calendar_data import fetch_calendar,summarize

USERNAME = "fatemehschavoshi"
BASE = "https://api.github.com"
COLORS=[CYAN,BLUE,MINT,LAV,"#cad6e5"]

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
    w,h=960,484
    b=shell(w,h)+label(22,27,"activity / github overview")
    for i,(key,name,kind,c) in enumerate([("repos","Public repositories","folder",CYAN),("followers","Followers","users",BLUE),("stars","Stars on own projects","star",LAV)]):
        x=18+309*i
        b+=card(x,42,304,65,"url(#card)",9)
        b+=f'<g class="stat-icon" style="animation-delay:{i*.65}s">'+icon(kind,x+17,57,c,1.0)+'</g>'
        val=data.get(key)
        b+=text(x+62,72,"—" if val is None else f"{val:,}",26,INK,700)+text(x+62,93,name,12.3,MUTED)
    b+=card(18,119,924,207,"#111b28",10)
    days=data.get("calendar") or [];total,active,best=summarize(days)
    if days:
        start=date.fromisoformat(days[0]["date"]);end=date.fromisoformat(days[-1]["date"])
        b+=text(34,145,f"{total:,} contributions",19,INK,700)
        b+=text(34,165,f"{start.strftime('%d %b %Y')} – {end.strftime('%d %b %Y')}  ·  {len(days)} days",11.7,MUTED)
        b+=text(926,145,f"{active} active days",14,CYAN,700,"end")
        b+=text(926,165,f"{best}-day longest streak",12,LAV,500,"end")
        week0=start-timedelta(days=(start.weekday()+1)%7)
        palette=["#233142","#284d68","#397d9b","#6eb7c9","#acdadb"]
        sx,sy,dx,dy,size=69,187,16.0,15.8,12.6
        months=set()
        for d in days:
            day=date.fromisoformat(d["date"]);diff=(day-week0).days;col=diff//7;row=diff%7
            xx=sx+col*dx; yy=sy+row*dy
            b+=f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{size}" height="{size}" rx="2.5" fill="{palette[d["level"]]}"><title>{d["date"]}: {d["count"]} contributions</title></rect>'
            if d["level"]>=3:
                b+=f'<rect class="heat-twinkle" style="animation-delay:{(col+row)*.13:.2f}s" x="{xx-.5:.1f}" y="{yy-.5:.1f}" width="{size+1}" height="{size+1}" rx="2.5" fill="none" stroke="{LAV}" stroke-width=".8"/>'
            key=(day.year,day.month)
            if key not in months:months.add(key);b+=text(xx,182,day.strftime("%b"),10.5,MUTED)
        for row,n in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:b+=text(33,sy+row*dy+10,n,10.5,MUTED)
        b+=text(34,311,"Click to explore the interactive contribution calendar",11.5,MUTED)
        b+=text(761,311,"Less",11,MUTED)
        for i,c in enumerate(palette):b+=rect(796+i*17,300,12,12,c,"none",2)
        b+=text(891,311,"More",11,MUTED)
    else:b+=text(480,222,"Annual contribution calendar is unavailable",15,MUTED,500,"middle")
    b+=card(18,338,450,116,"url(#card)",10)+card(480,338,462,116,"url(#card)",10)
    b+=text(34,360,"Language mix",15.5,INK,700)+text(34,377,"Primary language · public, non-fork projects",11,MUTED)
    languages=Counter(data.get("languages") or {});total_lang=sum(languages.values())
    top=languages.most_common(4);rest=total_lang-sum(n for _,n in top)
    if rest:top.append(("Other",rest))
    if total_lang:
        x=34
        for i,(name,n) in enumerate(top):
            width=n/total_lang*417
            b+=rect(x,387,width,10,COLORS[i],"none",3)
            b+=f'<rect class="lang-pulse" style="animation-delay:{i*.5}s" x="{x:.1f}" y="387" width="{width:.1f}" height="10" rx="3" fill="white" opacity="0"/>'
            x+=width
        for i,(name,n) in enumerate(top):
            col=i%2;row=i//2;x=34+col*211;y=415+row*15
            b+=dot(x+4,y-4,3.4,COLORS[i])+text(x+13,y,name[:18],11.3,MUTED)+text(x+195,y,f"{100*n/total_lang:.0f}%",11.3,INK,600,"end")
    else:b+=text(243,419,"No language data",12,MUTED,400,"middle")
    b+=text(496,360,"Latest public project updates",15.5,INK,700)
    b+=text(926,378,"UTC DATE",10.4,MUTED,600,"end",True)
    recent=data.get("recent") or []
    for i,r in enumerate(recent[:3]):
        y=398+i*20;c=[CYAN,BLUE,LAV][i]
        b+=f'<g class="stat-icon" style="animation-delay:{i*.5}s">'+dot(501,y-4,3.4,c)+'</g>'
        b+=text(513,y,r["name"][:34],11.8,INK,600,mono=True)+text(926,y,r["date"],11.3,MUTED,400,"end",True)
    if not recent:b+=text(711,413,"No recent public project dates",12,MUTED,400,"middle")
    b+=dot(25,469,3.2,CYAN)+text(35,473,("Verified snapshot · " if data.get("initial") else "Updated · ")+data.get("stamp",""),11.4,MUTED,400,mono=True)
    b+=text(934,473,"Daily refresh via GitHub Actions",11.4,MUTED,400,"end")
    # SVG animations use stable values; only accents gently pulse. No disappearing text.
    css="""<style>
    .stat-icon { animation: accentBreath 3.2s ease-in-out infinite; }
    .heat-twinkle { opacity:.12; animation: dayShine 5.5s ease-in-out infinite; }
    .lang-pulse { animation: languageGlow 6s ease-in-out infinite; }
    @keyframes accentBreath { 0%,100%{opacity:.64} 50%{opacity:1} }
    @keyframes dayShine { 0%,65%,100%{opacity:.12} 82%{opacity:.9} }
    @keyframes languageGlow { 0%,70%,100%{opacity:0} 82%{opacity:.18} }
    @media (prefers-reduced-motion: reduce){ .stat-icon,.heat-twinkle,.lang-pulse{animation:none;} }
    </style>"""
    return svg(w,h,"GitHub statistics and annual contribution heatmap",b).replace("</defs>","</defs>"+css,1)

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

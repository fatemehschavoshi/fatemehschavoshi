"""Daily refresh of the new profile's isolated SVGs. Never touch earlier profile assets."""
from collections import Counter
from datetime import datetime,timezone,date,timedelta
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import json,os,argparse
from atelier_design import *
from calendar_data import fetch_calendar,summarize

USER="fatemehschavoshi"
def api(path,token=""):
    headers={"Accept":"application/vnd.github+json","User-Agent":"fatemeh-public-profile","X-GitHub-Api-Version":"2022-11-28"}
    if token:headers["Authorization"]="Bearer "+token
    try:
        with urlopen(Request("https://api.github.com"+path,headers=headers),timeout=30) as r:return json.load(r)
    except HTTPError as exc:
        if token and exc.code in (401,403,404):return api(path)
        raise

def collect():
    token=os.environ.get("GITHUB_TOKEN","");now=datetime.now(timezone.utc)
    user=api("/users/"+USER,token); repos=[]
    for page in range(1,101):
        batch=api(f"/users/{USER}/repos?type=owner&per_page=100&page={page}",token)
        if not isinstance(batch,list):raise ValueError("Repository API did not return a list")
        repos.extend(batch)
        if len(batch)<100:break
    actual=[r for r in repos if not r["private"] and not r["fork"] and r["name"].lower()!=USER and r["owner"]["login"].lower()==USER]
    calendar=fetch_calendar(USER,now.date())
    return {"repos":user["public_repos"],"followers":user["followers"],"stars":sum(r["stargazers_count"] for r in actual),
            "languages":dict(Counter(r["language"] for r in actual if r.get("language"))),
            "calendar":calendar,"stamp":now.strftime("%Y-%m-%d %H:%M UTC")}

def overview(data):
    w,h=760,220
    b=shell(w,h)+heading(20,31,"GitHub overview")+tx(740,29,"Public activity",14,MUTED,500,"end")
    cols=[("Public repositories","repos","terminal"),("Followers","followers","heart"),("Project stars","stars","star")]
    for i,(label,key,ico) in enumerate(cols):
        x=16+i*246;b+=box(x,44,236,67,"#182438",EDGE,7)
        b+=sprite(ico,x+14,61,BLUE if i!=2 else VIOLET,3)
        b+=tx(x+57,77,data[key],29,INK,700)+tx(x+57,97,label,13.2,MUTED,500)
    b+=tx(20,140,"Languages",17,INK,700)+tx(740,140,"Primary language · own public projects",12.5,MUTED,400,"end")
    counts=Counter(data["languages"]);total=sum(counts.values())
    if total:
        items=counts.most_common(4)
        other=total-sum(n for _,n in items)
        if other:items.append(("Other",other))
        x=20
        for i,(name,n) in enumerate(items):
            wid=720*n/total;b+=box(x,151,wid,12,PALETTE[i],"none",2)
            b+=f'<rect x="{x:.2f}" y="151" width="{wid:.2f}" height="12" rx="2" fill="#ffffff" opacity="0" class="glow" style="animation-delay:{i*.65}s"/>'
            x+=wid
        for i,(name,n) in enumerate(items):
            x=20+(i%4)*181;y=183+i//4*17
            b+=box(x,y-10,8,8,PALETTE[i],"none",1)+tx(x+14,y,name,14,MUTED)+tx(x+165,y,f"{n/total:.0%}",14,INK,600,"end")
    else:b+=tx(20,181,"No language data",14,MUTED)
    b+=tx(20,211,"Daily sync · "+data["stamp"],11.5,MUTED,400,mono=True)
    return svg(w,h,"GitHub overview and repository language distribution",b,'''<style>.glow{animation:shine 5s ease-in-out infinite}@keyframes shine{0%,65%,100%{opacity:0}82%{opacity:.16}}@media(prefers-reduced-motion:reduce){.glow{animation:none}}</style>''')

def calendar(data):
    w,h=760,218;days=data["calendar"];total,active,best=summarize(days)
    b=shell(w,h)+heading(20,31,"Contribution calendar")
    b+=tx(741,29,"Last 365 days",14,MUTED,500,"end")
    b+=tx(20,63,f"{total:,} contributions",23,INK,700)
    b+=tx(740,57,f"{active} active days  ·  {best}-day longest streak",14,BLUE,600,"end")
    if not days:
        b+=tx(380,128,"Calendar unavailable",17,MUTED,500,"middle");return svg(w,h,"Contribution calendar",b)
    start=date.fromisoformat(days[0]["date"]);end=date.fromisoformat(days[-1]["date"])
    b+=tx(20,81,f"{start:%d %b %Y} – {end:%d %b %Y}",12.3,MUTED,500)
    # All dates visible and verified; each square represents precisely one day.
    week0=start-timedelta(days=(start.weekday()+1)%7)
    cols=(end-week0).days//7+1;dx=682/cols;sz=dx-2.2;sx,sy,dy=52,104,12.4
    colors=["#2c3a50","#42678a","#6095c0","#8bbce1","#c0b5ed"]
    months=set()
    for d in days:
        day=date.fromisoformat(d["date"]);index=(day-week0).days;col,row=index//7,index%7
        x=sx+col*dx;y=sy+row*dy
        b+=f'<rect x="{x:.2f}" y="{y:.2f}" width="{sz:.2f}" height="{sz:.2f}" rx="2" fill="{colors[d["level"]]}"><title>{d["date"]}: {d["count"]} contributions</title></rect>'
        if d["level"]>=3:b+=f'<rect x="{x:.2f}" y="{y:.2f}" width="{sz:.2f}" height="{sz:.2f}" rx="2" fill="none" stroke="#ffffff" stroke-width=".7" opacity=".1" class="cell" style="animation-delay:{(col*.17+row*.29):.2f}s"/>'
        key=(day.year,day.month)
        if key not in months:
            months.add(key);b+=tx(x,99,day.strftime("%b"),10.7,MUTED,500)
    for row,n in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:b+=tx(19,sy+row*dy+8,n,11,MUTED)
    b+=tx(20,203,"Open GitHub activity ↗",13,BLUE,600)
    b+=tx(600,203,"Less",11.5,MUTED)
    for i,c in enumerate(colors):b+=box(631+i*15,192,11,11,c,"none",2)
    b+=tx(710,203,"More",11.5,MUTED)
    return svg(w,h,"Public GitHub contribution calendar, last 365 days",b,'''<style>.cell{animation:sparkle 5s ease-in-out infinite}@keyframes sparkle{0%,65%,100%{opacity:.1}80%{opacity:.8}}@media(prefers-reduced-motion:reduce){.cell{animation:none}}</style>''')

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--snapshot",action="store_true")
    args=parser.parse_args()
    data=json.loads((A/"public-snapshot.json").read_text()) if args.snapshot else collect()
    # Generate both successfully before replacing either; preserve prior data on a fetch error.
    outputs={"overview.svg":overview(data),"calendar.svg":calendar(data)}
    for name,s in outputs.items():
        p=A/(name+".tmp");p.write_text(s,encoding="utf-8");p.replace(A/name)
    (A/"public-snapshot.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
if __name__=="__main__":main()

"""Daily refresh of the new profile's isolated SVGs. Never touch earlier profile assets."""
from collections import Counter
from datetime import datetime,timezone,date,timedelta
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import json,os,argparse
from velvet_design import *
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

def activity(data,t=None):
    w,h=760,342
    b=shell(w,h)+heading(17,25,"GitHub activity")
    b+=dot(650,20,2.8,TEAL,anim_attr(t,.2))+tx(742,24,"Daily update",12.5,MUTED,500,"end")
    for i,(label,key,kind) in enumerate([("Public repositories","repos","folder"),("Followers","followers","heart"),("Project stars","stars","star")]):
        x=15+i*246;c=ROSE if i==2 else BLUE
        b+=box(x,37,238,56,PANEL,EDGE,6)
        b+=icon(kind,x+13,52,23,c,anim_attr(t,i*.2))
        b+=tx(x+48,62,data[key],24,INK,700)+tx(x+48,81,label,12.7,MUTED)
    b+=tx(18,114,"Repository languages",15,INK,600)+tx(742,114,"Primary language · public projects",12,MUTED,500,"end")
    counts=Counter(data["languages"]);total=sum(counts.values())
    if total:
        items=counts.most_common(4);other=total-sum(n for _,n in items)
        if other:items.append(("Other",other))
        colors=[LANG_PALETTE.get(name,EXTRA_COLORS[i%len(EXTRA_COLORS)]) for i,(name,_) in enumerate(items)]
        x=19
        for i,(name,n) in enumerate(items):
            wid=722*n/total;b+=box(round(x,2),124,round(wid,2),12,colors[i],"none",1)
            x+=wid
        # Language bar and labels are stable: no moving sheen or ambiguous live colors.
        spacing=722/len(items)
        for i,(name,n) in enumerate(items):
            x=19+i*spacing
            b+=box(x,146,8,8,colors[i],"none",1)+tx(x+13,155,name,12.5,MUTED)
            b+=tx(x+spacing-8,155,f"{n/total:.0%}",12.5,INK,600,"end")
    else:b+=tx(19,155,"No language data",13,MUTED)
    b+=line(16,170,744,170)
    days=data["calendar"];contributions,active,streak=summarize(days)
    b+=tx(18,193,f"{contributions:,} contributions",19,INK,700)
    b+=tx(742,193,f"{active} active days · {streak}-day longest streak",13.2,ROSE,600,"end")
    if days:
        start=date.fromisoformat(days[0]["date"]);end=date.fromisoformat(days[-1]["date"])
        b+=tx(18,211,f"{start:%d %b %Y} – {end:%d %b %Y}",11.8,MUTED)
        week0=start-timedelta(days=(start.weekday()+1)%7);cols=(end-week0).days//7+1
        dx=687/cols;sz=dx-2.3;sx,sy,dy=52,230,11.6;months=set()
        for d in days:
            day=date.fromisoformat(d["date"]);index=(day-week0).days;col,row=index//7,index%7
            xx=sx+col*dx;yy=sy+row*dy
            b+=f'<rect x="{xx:.2f}" y="{yy:.2f}" width="{sz:.2f}" height="{sz:.2f}" fill="{HEAT[d["level"]]}" rx="2"><title>{d["date"]}: {d["count"]} contributions</title></rect>'
            key=(day.year,day.month)
            if key not in months:
                months.add(key);b+=tx(xx,225,day.strftime("%b"),10.4,MUTED,500)
        for row,n in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:b+=tx(18,sy+row*dy+8,n,10.8,MUTED)
    else:b+=tx(380,272,"Calendar unavailable",16,MUTED,500,"middle")
    b+=tx(18,325,"Open native activity ↗",12.1,BLUE,600)
    b+=tx(567,324,"Less",11.5,MUTED,500,"end")
    for i,c in enumerate(HEAT):b+=box(577+i*21,315,13,13,c,"none",2)
    b+=tx(715,324,"More",11.5,MUTED,500)
    b+=tx(742,338,data["stamp"],10.5,MUTED,400,"end",True)
    return svg(w,h,"Public GitHub metrics, languages and annual contribution calendar",b,t is None)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--snapshot",action="store_true")
    args=parser.parse_args()
    data=json.loads((A/"public-snapshot.json").read_text()) if args.snapshot else collect()
    save("activity.svg",activity(data))
    p=A/"public-snapshot.json";tmp=p.with_suffix(".tmp");tmp.write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8");tmp.replace(p)
if __name__=="__main__":main()

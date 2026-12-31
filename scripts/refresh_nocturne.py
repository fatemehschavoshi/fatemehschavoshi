"""Daily refresh of the new profile's isolated SVGs. Never touch earlier profile assets."""
from collections import Counter
from datetime import datetime,timezone,date,timedelta
from urllib.request import Request,urlopen
from urllib.error import HTTPError
import json,os,argparse
from nocturne_design import *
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

def activity(data,t=0):
    w,h=760,322
    b=shell(w,h)+heading(17,25,"GitHub activity")+tx(742,24,"Daily update",12.5,MUTED,500,"end")
    for i,(label,key,ico) in enumerate([("Public repositories","repos","terminal"),("Followers","followers","heart"),("Project stars","stars","star")]):
        x=15+i*246;c=VIOLET if i==2 else BLUE
        b+=box(x,37,238,52,"#111923",EDGE,5)
        b+=sprite(ico,x+13,48,c,2.5+0.25*(1+sin(2*pi*t+i*2)))
        b+=tx(x+48,62,data[key],24,INK,700)+tx(x+48,80,label,12.5,MUTED)
    b+=tx(18,112,"Languages",15,INK,600)+tx(742,112,"Primary language of own public projects",12,MUTED,500,"end")
    counts=Counter(data["languages"]);total=sum(counts.values())
    if total:
        items=counts.most_common(4);other=total-sum(n for _,n in items)
        if other:items.append(("Other",other))
        x=19
        for i,(name,n) in enumerate(items):
            wid=722*n/total;b+=box(x,121,wid,10,PALETTE[i],"none",2)
            x+=wid
        sheen=19+680*t
        b+=box(sheen,121,42,10,"#ffffff","none",2,extra='opacity=".23"')
        for i,(name,n) in enumerate(items):
            x=19+(i%4)*181;y=148+(i//4)*15
            b+=box(x,y-9,7,7,PALETTE[i],"none",1)+tx(x+11,y,name,12.7,MUTED)+tx(x+165,y,f"{n/total:.0%}",12.7,INK,600,"end")
    else:b+=tx(19,148,"No language data",13,MUTED)
    b+=line(16,169,744,169)
    days=data["calendar"];contributions,active,streak=summarize(days)
    b+=tx(18,191,f"{contributions:,} contributions",18.8,INK,700)
    b+=tx(742,190,f"{active} active days · {streak}-day longest streak",13.2,BLUE,600,"end")
    if days:
        start=date.fromisoformat(days[0]["date"]);end=date.fromisoformat(days[-1]["date"])
        b+=tx(18,208,f"{start:%d %b %Y} – {end:%d %b %Y}",11.6,MUTED)
        week0=start-timedelta(days=(start.weekday()+1)%7);cols=(end-week0).days//7+1
        dx=687/cols;sz=dx-2.4;sx,sy,dy=52,226,11.3
        colors=["#2b3443","#3f5f7e","#5e91bb","#91b8df","#c0b1e6"]
        months=set()
        sweep=t*(cols+8)-4
        for d in days:
            day=date.fromisoformat(d["date"]);index=(day-week0).days;col,row=index//7,index%7
            x=sx+col*dx;y=sy+row*dy
            b+=box(round(x,2),round(y,2),round(sz,2),round(sz,2),colors[d["level"]],"none",1.7)
            # Animate the outline of actual nonzero cells, never fake additional activity.
            power=max(0,1-abs(col-sweep)/3)
            if d["level"] and power>0:
                b+=box(round(x,2),round(y,2),round(sz,2),round(sz,2),"none","#e4eafa",1.7,extra=f'stroke-width="1.6" opacity="{.2+.8*power:.3f}"')
            key=(day.year,day.month)
            if key not in months:
                months.add(key);b+=tx(x,222,day.strftime("%b"),10.2,MUTED,500)
        for row,n in [(1,"Mon"),(3,"Wed"),(5,"Fri")]:b+=tx(18,sy+row*dy+8,n,10.6,MUTED)
    else:b+=tx(380,254,"Calendar unavailable",16,MUTED,500,"middle")
    b+=tx(18,314,"Open native activity ↗",12,BLUE,600)+tx(742,314,data["stamp"],11,MUTED,400,"end",True)
    return svg(w,h,"Public GitHub metrics, languages and annual contribution calendar",b)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--snapshot",action="store_true")
    args=parser.parse_args()
    data=json.loads((A/"public-snapshot.json").read_text()) if args.snapshot else collect()
    # Render before replacing the public snapshot. No fabricated or partial update on error.
    from render_nocturne import render
    render("activity",lambda t:activity(data,t),24,8)
    save("activity.svg",activity(data,.5))
    p=A/"public-snapshot.json";tmp=p.with_suffix(".tmp")
    tmp.write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8");tmp.replace(p)
if __name__=="__main__":main()

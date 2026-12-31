"""Original pixel developer portfolio. Every visible module uses a single accessible palette."""
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import sin,cos,pi
GLYPHS={'A': ['01110', '11011', '11011', '11111', '11011', '11011', '11011'], 'C': ['01111', '11000', '11000', '11000', '11000', '11000', '01111'], 'D': ['11110', '11011', '11011', '11011', '11011', '11011', '11110'], 'E': ['11111', '11000', '11000', '11110', '11000', '11000', '11111'], 'F': ['11111', '11000', '11000', '11110', '11000', '11000', '11000'], 'H': ['11011', '11011', '11011', '11111', '11011', '11011', '11011'], 'I': ['11111', '01110', '01110', '01110', '01110', '01110', '11111'], 'M': ['11011', '11111', '11111', '11011', '11011', '11011', '11011'], 'O': ['01110', '11011', '11011', '11011', '11011', '11011', '01110'], 'S': ['01111', '11000', '11000', '01110', '00011', '00011', '11110'], 'T': ['11111', '01110', '01110', '01110', '01110', '01110', '01110'], 'V': ['11011', '11011', '11011', '11011', '11011', '01010', '00100'], ' ': ['00000', '00000', '00000', '00000', '00000', '00000', '00000']}
SPRITES={'code': ['00100100', '01000100', '10001001', '10001001', '01010010', '00110010', '00000100', '00000000'], 'brain': ['00111100', '01111110', '11011011', '11011011', '11111111', '01111110', '01011010', '00100100'], 'net': ['00011000', '00011000', '00111100', '00100100', '11000011', '11011011', '00011000', '00011000'], 'chip': ['00100100', '01111110', '11111111', '01100110', '01100110', '11111111', '01111110', '00100100'], 'terminal': ['11111111', '10000001', '10100001', '10010101', '10100001', '10001101', '10000001', '11111111'], 'graph': ['10000001', '10000011', '10000110', '10001100', '10111000', '11000000', '10000000', '11111111'], 'star': ['00011000', '00011000', '00111100', '11111111', '00111100', '00011000', '00011000', '00000000'], 'heart': ['01100110', '11111111', '11111111', '11111111', '01111110', '00111100', '00011000', '00000000']}

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"assets"/"nocturne"
W=760
BG="#0d1117"
NAVY="#10151d"; SURFACE="#101720"; INNER="#141c27"; EDGE="#303b4a"
INK="#e8edf6"; MUTED="#aab5c8"; BLUE="#a3c5e8"; VIOLET="#c0b1e6"; AQUA="#98d5ce"
PALETTE=[BLUE,VIOLET,AQUA,"#92a7db","#7c92b5"]
def tx(x,y,s,z=16,c=INK,weight=400,anchor="start",mono=False):
    f="DejaVu Sans Mono,Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" fill="{c}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(s))}</text>'
def box(x,y,w,h,f=INNER,s=EDGE,r=7,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" {extra}/>'
def line(x1,y1,x2,y2,c=EDGE,sw=1,extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def dot(x,y,r,c,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def step(x,y,w,h,f,s=EDGE,d=6):
    return f'<path d="M{x+d} {y}H{x+w-d}V{y+d}H{x+w}V{y+h-d}H{x+w-d}V{y+h}H{x+d}V{y+h-d}H{x}V{y+d}H{x+d}Z" fill="{f}" stroke="{s}" stroke-width="1.1"/>'
def shell(w,h):
    return box(.8,.8,w-1.6,h-1.6,"url(#paper)",EDGE,11)
def svg(w,h,title,b,css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><defs>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0d1117"/><stop offset="1" stop-color="#111722"/></linearGradient>
<linearGradient id="accent"><stop stop-color="#a0c7ed"/><stop offset="1" stop-color="#c6b5f0"/></linearGradient>
<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#1a2637"/><stop offset="1" stop-color="#121a26"/></linearGradient>
<pattern id="grid" width="19" height="19" patternUnits="userSpaceOnUse"><path d="M19 0H0V19" stroke="#819ebf" stroke-opacity=".035" fill="none"/></pattern>
<clipPath id="portrait-clip"><rect x="22" y="39" width="130" height="137" rx="5"/></clipPath>
</defs>{css}{b}</svg>'''
def bitmap(s,x,y,p,c):
    out=[]
    for i,ch in enumerate(s):
        for r,row in enumerate(GLYPHS[ch]):
            for j,v in enumerate(row):
                if v=="1":out.append(f"M{x+(i*6+j)*p} {y+r*p}h{p}v{p}h-{p}z")
    return f'<path d="{"".join(out)}" fill="{c}" shape-rendering="crispEdges"/>'
def sprite(kind,x,y,c,p=3):
    rows=SPRITES.get(kind,SPRITES["code"])
    return "".join(box(x+j*p,y+i*p,p,p,c,"none",0) for i,row in enumerate(rows) for j,v in enumerate(row) if v=="1")
def star(x,y,p,c,op=1):
    return f'<g opacity="{op:.3f}">'+box(x-p,y-2*p,2*p,4*p,c,"none",0)+box(x-2*p,y-p,4*p,2*p,c,"none",0)+'</g>'
def heading(x,y,s):
    return sprite("code",x,y-17,BLUE,2.1)+tx(x+26,y,s,19,INK,700)
def save(name,s):
    A.mkdir(parents=True,exist_ok=True);(A/name).write_text(s,encoding="utf-8")
@lru_cache(maxsize=1)
def portrait():
    return b64encode((A/"portrait.png").read_bytes()).decode()
def hero(t=0):
    w,h=760,219
    b=shell(w,h)+box(2,2,w-4,h-4,"url(#grid)","none",10)
    b+=box(12,10,736,23,"#131b25",EDGE,5)
    for i,c in enumerate([VIOLET,BLUE,AQUA]):b+=box(23+i*12,18,7,7,c,"none",1)
    b+=tx(65,26,"fatemehschavoshi / profile",13,MUTED,600,mono=True)+tx(737,26,"~/workspace",12.5,BLUE,500,"end",True)
    b+=step(16,39,143,137,"#0d1220","#465973",6)
    # Float the entire original portrait, leaving clear margins. No cropping or opacity fade.
    bob=4*sin(2*pi*t*2)
    b+=f'<g clip-path="url(#portrait-clip)"><rect x="22" y="39" width="130" height="137" fill="#0c1020"/><image x="23" y="{43+bob:.2f}" width="126" height="126" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{portrait()}"/></g>'
    # A visible but gentle scan stripe travels across the portrait and a bright four-corner pixel frame.
    scan=48+114*((t*2)%1)
    b+=f'<rect x="23" y="{scan:.2f}" width="126" height="3" fill="{BLUE}" opacity=".18" clip-path="url(#portrait-clip)"/>'
    for i,(x,y,c) in enumerate([(22,45,BLUE),(153,45,VIOLET),(22,170,VIOLET),(153,170,AQUA)]):
        power=(1+sin(2*pi*t*3+i*1.6))/2
        b+=star(x,y,2.0+power*1.4,c,.46+.54*power)
    b+=tx(179,58,"Hi, I'm",15,BLUE,600)
    b+=bitmap("FATEMEH SADAT",179,68,3.55,INK)
    # Animated gradient: text remains readable at every frame.
    q=(1+sin(2*pi*t))/2
    b+=bitmap("CHAVOSHI",179,100,4.15,BLUE)
    b+=f'<g opacity="{.15+.7*q:.3f}">'+bitmap("CHAVOSHI",179,100,4.15,VIOLET)+'</g>'
    b+=tx(180,147,"Computer Science Student",20,INK,600)
    b+=tx(180,169,"Software · AI · Networking · Embedded · Games",14.5,MUTED)
    # Original pixel-star constellation -- pulse, drift and orbit across clear space.
    for i,(x,y,p,c) in enumerate([(645,60,3,BLUE),(708,81,4,VIOLET),(603,111,2.3,AQUA),(724,143,2,BLUE),(661,143,3,VIOLET)]):
        phase=2*pi*t*(1 if i%2==0 else 2)+i*1.2
        f=(1+sin(phase))/2
        b+=star(x+5*cos(phase),y+7*sin(phase),p*(.75+.5*f),c,.28+.72*f)
    b+=sprite("code",660,92+4*sin(2*pi*t),BLUE,3.5)
    b+=box(16,186,728,23,"#0b1018",EDGE,5)
    # Terminal actually types complete real commands, then holds before a repeat.
    cmds=["git status","python -m reqlang --help","dotnet --version"]
    ix=min(2,int(t*3));phase=(t*3)%1;cmd=cmds[ix]
    n=min(len(cmd),int(len(cmd)*min(1,phase/.52)))
    b+=tx(27,202,"$ "+cmd[:n],13.5,AQUA,600,mono=True)
    if int(t*24)%2==0:b+=box(28+(2+n)*8.14,190,7,14,BLUE,"none",1)
    b+=tx(734,202,"build · learn · explore",12,MUTED,400,"end",True)
    return svg(w,h,"Fatemeh Sadat Chavoshi — animated pixel portrait and developer introduction",b)

def social(title,kind,w,t=0):
    b=box(.8,.8,w-1.6,29.4,NAVY,EDGE,5)+sprite(kind,10,7,BLUE,2)
    b+=tx(34,20,title,14,INK,600)+tx(w-13,20-2*sin(t*2*pi),"↗",13,BLUE,700,"end")
    return svg(w,31,title,b)

STACK=[
 ("code","Software","Python · C# · JS · ASP.NET Core · Razor Pages · Flask · Git"),
 ("brain","AI / ML","scikit-learn · SVM · HOG · Logistic regression · Evaluation"),
 ("net","Networks","Mininet · Ryu · OpenFlow · OVS · TCP · BGP · OSPF · SDN"),
 ("chip","Embedded","STM32 · C · ARM Cortex-M · Fault detection"),
 ("terminal","Games","Unity 6 · C# · 3D gameplay · Physics · UI"),
]
def skills(t=0):
    w,h=760,185
    b=shell(w,h)+heading(17,25,"Skills & toolkit")+line(16,34,744,34)
    for i,(kind,title,tech) in enumerate(STACK):
        y=40+i*28
        c=BLUE if i!=1 else VIOLET
        active=max(0,1-abs((t*5+.5)%5-i))
        b+=box(15,y,730,24,"#111923",EDGE,4)
        b+=box(16,y+1,728,22,c,"none",4,extra=f'opacity="{.015+active*.11:.3f}"')
        b+=sprite(kind,24,y+4,c,2.05)+tx(52,y+17,title,15,INK,600)
        b+=line(153,y+3,153,y+21,EDGE)+tx(165,y+17,tech,13.4,MUTED,500)
        b+=box(15,y+3,3,18,c,"none",1,extra=f'opacity="{.16+.84*active:.3f}"')
        b+=dot(732,y+12,2.6+1.5*active,c,f'opacity="{.3+.7*active:.3f}"')
    return svg(w,h,"Skills: software, AI, networking, embedded, games",b)

PROJECTS=[
 ("matra","MATRA","Scientific article study & PDF review","ASP.NET Core · Razor Pages","book"),
 ("reqlang","ReqLang","Requirements DSL & interpreter","Python · Language design","terminal"),
 ("ThesisHub_CLI_API_Final","ThesisHub","Thesis management web app & CLI","Python · Flask","book"),
 ("cat-dog-svm-classifier","Cat vs Dog Classifier","SVM image classifier with HOG","Python · scikit-learn","brain"),
 ("tcp-fairness-rtt-analysis","TCP Fairness & RTT","Network fairness over shared links","Mininet · Ryu","graph"),
 ("sdn-link-aggregation","SDN Link Aggregation","OpenFlow SELECT groups & throughput","OpenFlow · OVS","net"),
 ("bgp-path-vector-routing-sdn","BGP Path Vector over SDN","AS path selection & rerouting","Python · Ryu","net"),
 ("stm32-thermal-protection-system","STM32 Thermal Protection","Thermal protection & fault detection","C · STM32 · ARM","chip"),
 ("roll-a-ball-obstacle-challenge","Roll-a-Ball","3D obstacle-course game prototype","Unity 6 · C#","ball"),
 ("the-lightkeepers","The Lightkeepers","Adventure-platformer prototype","Unity 6 · C#","light"),
]
def project_icon(kind,x,y,t,c):
    phase=2*pi*t
    pulse=(1+sin(phase))/2
    b=step(x,y,42,42,"url(#tile)",EDGE,4)
    if kind=="book":
        b+=box(x+7,y+7,28,26,"none",c,2)+line(x+21,y+8,x+21,y+32,c,1.3)
        for j in range(3):b+=line(x+10,y+12+j*7,x+18,y+12+j*7,c,1.5)+line(x+24,y+12+j*7,x+32,y+12+j*7,c,1.5)
        b+=line(x+8,y+8+24*t,x+34,y+8+24*t,AQUA,2.5)
    elif kind=="ball":
        b+=line(x+6,y+35,x+36,y+35,c,1.5)
        xx=x+8+26*pulse;yy=y+29-17*abs(cos(phase))
        b+=dot(xx,yy,5.8,c)+dot(xx-1.8,yy-1.8,1.3,INK)
    elif kind=="light":
        b+=star(x+21,y+21,4+2*pulse,c,.5+.5*pulse)+star(x+8,y+9,1.6,BLUE)+star(x+34,y+31,1.5,AQUA)
    else:
        b+=sprite(kind,x+9,y+8,c,3)
        if kind=="net":b+=dot(x+6+30*t,y+34,3.3,AQUA)
        elif kind=="brain":b+=line(x+7,y+7+26*t,x+35,y+7+26*t,AQUA,2.3)
        elif kind=="terminal":b+=box(x+28,y+28,6,6,AQUA,"none",0,extra=f'opacity="{.3+.7*pulse:.3f}"')
        elif kind=="chip":b+=box(x+15,y+14,12,12,AQUA,"none",2,extra=f'opacity="{.12+.5*pulse:.3f}"')
        elif kind=="graph":b+=dot(x+10+24*t,y+31-22*t,3.5,AQUA)
    return b
def project(p,t=0):
    slug,name,desc,tech,kind=p
    w,h=372,94;c=VIOLET if slug=="reqlang" else BLUE
    b=shell(w,h)+project_icon(kind,11,10,t,c)
    # All titles fit in the card, including the two longest.
    name_size=18 if len(name)>24 else 19.5
    b+=tx(64,28,name,name_size,INK,700)+tx(64,45,tech,12.7,c,600)
    b+=tx(13,69,desc,14.4,MUTED)+tx(355,86,"↗",14,c,700,"end")
    b+=line(13,80,340,80,EDGE,1)
    # A noticeable moving 74px highlight on an otherwise stable line.
    x=13+250*(1+sin(2*pi*t))/2
    b+=line(x,80,x+73,80,c,2.4,extra='opacity=".86"')
    return svg(w,h,name,b)
def project_heading():
    return svg(W,35,"Projects",shell(W,35)+heading(16,24,"Projects")+tx(741,24,"10 public repositories",13,MUTED,400,"end"))
def save_static():
    save("hero.svg",hero(.56));save("skills.svg",skills(.25));save("projects.svg",project_heading())
    for p in PROJECTS:save(p[0]+".svg",project(p,.22))
    for title,kind,w in [("LinkedIn","net",135),("Telegram","terminal",135),("GitHub","code",123)]:
        save(title.lower()+".svg",social(title,kind,w,.25))
if __name__=="__main__":save_static()

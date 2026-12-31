"""Original pixel developer portfolio. Every visible module uses a single accessible palette."""
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import sin,cos,pi
GLYPHS={'A': ['01110', '11011', '11011', '11111', '11011', '11011', '11011'], 'C': ['01111', '11000', '11000', '11000', '11000', '11000', '01111'], 'D': ['11110', '11011', '11011', '11011', '11011', '11011', '11110'], 'E': ['11111', '11000', '11000', '11110', '11000', '11000', '11111'], 'F': ['11111', '11000', '11000', '11110', '11000', '11000', '11000'], 'H': ['11011', '11011', '11011', '11111', '11011', '11011', '11011'], 'I': ['11111', '01110', '01110', '01110', '01110', '01110', '11111'], 'M': ['11011', '11111', '11111', '11011', '11011', '11011', '11011'], 'O': ['01110', '11011', '11011', '11011', '11011', '11011', '01110'], 'S': ['01111', '11000', '11000', '01110', '00011', '00011', '11110'], 'T': ['11111', '01110', '01110', '01110', '01110', '01110', '01110'], 'V': ['11011', '11011', '11011', '11011', '11011', '01010', '00100'], ' ': ['00000', '00000', '00000', '00000', '00000', '00000', '00000']}
SPRITES={'code': ['00100100', '01000100', '10001001', '10001001', '01010010', '00110010', '00000100', '00000000'], 'brain': ['00111100', '01111110', '11011011', '11011011', '11111111', '01111110', '01011010', '00100100'], 'net': ['00011000', '00011000', '00111100', '00100100', '11000011', '11011011', '00011000', '00011000'], 'chip': ['00100100', '01111110', '11111111', '01100110', '01100110', '11111111', '01111110', '00100100'], 'terminal': ['11111111', '10000001', '10100001', '10010101', '10100001', '10001101', '10000001', '11111111'], 'graph': ['10000001', '10000011', '10000110', '10001100', '10111000', '11000000', '10000000', '11111111'], 'star': ['00011000', '00011000', '00111100', '11111111', '00111100', '00011000', '00011000', '00000000'], 'heart': ['01100110', '11111111', '11111111', '11111111', '01111110', '00111100', '00011000', '00000000']}

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"assets"/"atelier"
W=760
BG="#0d1117"
NAVY="#131d2d"; SURFACE="#141e30"; INNER="#19263a"; EDGE="#35445e"
INK="#edf1fa"; MUTED="#b3c0d5"; BLUE="#a0c7ed"; VIOLET="#c6b5f0"; AQUA="#a4ded6"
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
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#131d2e"/><stop offset="1" stop-color="#171e31"/></linearGradient>
<linearGradient id="accent"><stop stop-color="#a0c7ed"/><stop offset="1" stop-color="#c6b5f0"/></linearGradient>
<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#1e2e47"/><stop offset="1" stop-color="#182337"/></linearGradient>
<pattern id="grid" width="19" height="19" patternUnits="userSpaceOnUse"><path d="M19 0H0V19" stroke="#91aeed" stroke-opacity=".035" fill="none"/></pattern>
<clipPath id="portrait-clip"><rect x="22" y="56" width="156" height="162" rx="6"/></clipPath>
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
    w,h=760,268
    b=step(1,1,w-2,h-2,"url(#paper)",EDGE,8)+box(3,3,w-6,h-6,"url(#grid)","none",7)
    b+=box(12,12,736,30,"#1c2a40",EDGE,6)
    for i,c in enumerate([VIOLET,BLUE,AQUA]):b+=box(23+i*13,23,7,7,c,"none",1)
    b+=tx(68,32,"fatemehschavoshi",14,MUTED,600,mono=True)+tx(736,32,"~/profile",14,BLUE,500,"end",True)
    b+=step(16,50,168,174,"#0f1829","#657ba0",7)
    b+=f'<g clip-path="url(#portrait-clip)"><image x="22" y="56" width="156" height="162" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{portrait()}"/></g>'
    # Stable full portrait; a soft frame sparkle moves, never clips the identity.
    for i,(x,y,c) in enumerate([(25,59,BLUE),(175,59,VIOLET),(25,215,VIOLET),(175,215,AQUA)]):
        b+=star(x,y,2.2,c,.52+.48*(1+sin(2*pi*t+i*1.1))/2)
    b+=tx(205,70,"Hello, I'm",17,BLUE,600)
    b+=bitmap("FATEMEH SADAT",205,82,4,INK)
    b+=bitmap("CHAVOSHI",205,118,5,"url(#accent)")
    b+=tx(205,181,"Computer Science Student",23,INK,600)
    b+=tx(205,207,"Software · AI · Networks · Embedded · Games",15.2,MUTED,500)
    # Original pixel constellation to accent the existing artwork.
    for i,(x,y,p,c) in enumerate([(652,70,3,BLUE),(704,94,4,VIOLET),(638,132,2,AQUA),(721,153,2,BLUE),(676,155,2.5,BLUE),(607,92,1.4,VIOLET)]):
        b+=star(x,y,p,c,.35+.65*(1+sin(2*pi*t+i*.9))/2)
    b+=sprite("code",666,102,BLUE,2.7)
    # Four valid, complete lines: no clipped marquee or partial project card.
    b+=box(16,232,728,25,"#0e1725",EDGE,5)
    cmds=["$ python -m reqlang --help","$ dotnet --version","$ git log --oneline","$ ls ~/projects"]
    cmd=cmds[min(3,int(t*4))];b+=tx(28,250,cmd,14.1,AQUA,600,mono=True)
    if int(t*16)%2==0:b+=box(29+len(cmd)*8.5,238,7,14,BLUE,"none",1)
    b+=tx(733,250,"▸ build · learn · explore",12.5,MUTED,500,"end",True)
    return svg(w,h,"Fatemeh Sadat Chavoshi · CS student · original animated pixel portrait",b)

def button(title,kind,w):
    b=box(.8,.8,w-1.6,34.4,NAVY,EDGE,6)
    b+=sprite(kind,12,9,BLUE,2.2)+tx(38,23,title,16,INK,600)+tx(w-12,23,"↗",14,BLUE,700,"end")
    return svg(w,36,title,b)

STACK=[
 ("code","Software","Python · C# · JavaScript","ASP.NET Core · Razor Pages · Flask · Git"),
 ("brain","AI / ML","scikit-learn · SVM · HOG","Logistic regression · Model evaluation"),
 ("net","Networking","Mininet · Ryu · OpenFlow · OVS","TCP · BGP · OSPF · SDN"),
 ("chip","Embedded","STM32 · C · ARM Cortex-M","Fault detection · Embedded systems"),
 ("terminal","Games","Unity 6 · C#","3D gameplay · Physics · UI"),
]
def skills(t=0):
    w,h=760,287
    b=shell(w,h)+heading(20,31,"Skills & toolkit")
    b+=line(20,44,740,44)
    for i,(kind,title,d1,d2) in enumerate(STACK):
        y=54+i*45
        col=BLUE if i!=1 else VIOLET
        b+=box(16,y,728,40,"#182438","#31405a",5)
        b+=box(23,y+6,28,28,"#24344e","none",4)
        b+=sprite(kind,27,y+10,col,2.5)
        b+=tx(62,y+25,title,17,INK,700)
        b+=line(185,y+7,185,y+33,EDGE)
        b+=tx(198,y+17,d1,15.6,INK,600)+tx(198,y+32,d2,13.4,MUTED)
        op=.34+.66*(1+cos(2*pi*t-i*1.21))/2
        b+=dot(728,y+20,3,col,f'opacity="{op:.3f}"')
    return svg(w,h,"Skills: software; artificial intelligence; networking; embedded systems; game development",b)

# slug, name, actual concise description, stack, original visual identifier.
PROJECTS=[
 ("matra","MATRA","Scientific article study, PDF annotation & review","ASP.NET Core · Razor Pages","book"),
 ("reqlang","ReqLang","Requirements DSL, interpreter & validation","Python · Language design","terminal"),
 ("ThesisHub_CLI_API_Final","ThesisHub","Thesis management web app and CLI","Python · Flask","book"),
 ("cat-dog-svm-classifier","Cat vs Dog Classifier","SVM image classification with HOG features","Python · scikit-learn","brain"),
 ("tcp-fairness-rtt-analysis","TCP Fairness & RTT","Shared bottleneck and unequal RTT flows","Mininet · Ryu","graph"),
 ("sdn-link-aggregation","SDN Link Aggregation","OpenFlow SELECT groups and throughput","OpenFlow · OVS","net"),
 ("bgp-path-vector-routing-sdn","BGP Path Vector over SDN","Path selection, loop prevention & rerouting","Python · Ryu","net"),
 ("stm32-thermal-protection-system","STM32 Thermal Protection","Thermal protection and fault detection","C · STM32 · ARM","chip"),
 ("roll-a-ball-obstacle-challenge","Roll-a-Ball","3D obstacle-course game prototype","Unity 6 · C#","ball"),
 ("the-lightkeepers","The Lightkeepers","Adventure-platformer game prototype","Unity 6 · C#","light"),
]
def project_icon(name,kind,x,y,t,c):
    b=step(x,y,58,58,"url(#tile)",EDGE,5)
    p=2*pi*t
    b+=box(x+3,y+3,5,5,c,"none",0,extra=f'opacity="{.4+.6*(1+sin(p))/2:.3f}"')
    if kind=="book":
        b+=box(x+12,y+12,34,31,"none",c,3)
        b+=line(x+29,y+14,x+29,y+42,c,1.6)
        for k in range(3):b+=line(x+16,y+19+k*7,x+25,y+19+k*7,c,1.5)+line(x+33,y+19+k*7,x+42,y+19+k*7,c,1.5)
        b+=line(x+15,y+16+24*t,x+43,y+16+24*t,AQUA,1.5)
    elif kind=="ball":
        b+=line(x+9,y+44,x+49,y+44,c,1.7)
        xx=x+15+28*(1+sin(p))/2; yy=y+36-14*abs(cos(p))
        b+=dot(xx,yy,7,c)+dot(xx-2,yy-2,1.5,INK)
    elif kind=="light":
        b+=star(x+29,y+27,5,c,.67+.33*(1+sin(p))/2)
        b+=star(x+13,y+16,2,BLUE,.4+.6*(1+cos(p))/2)+star(x+44,y+42,2,AQUA)
    else:
        b+=sprite(kind,x+13,y+13,c,4)
        if kind=="net":b+=dot(x+11+36*t,y+47,3,AQUA)
        elif kind=="brain":b+=line(x+10,y+12+31*t,x+47,y+12+31*t,AQUA,1.8)
        elif kind=="terminal":b+=box(x+37,y+39,6,6,c,"none",0,extra=f'opacity="{1 if int(t*4)%2==0 else .2}"')
        elif kind=="chip":b+=box(x+20,y+20,18,18,"none",AQUA,2,extra=f'opacity="{.2+.8*(1+sin(p))/2:.3f}"')
        elif kind=="graph":b+=dot(x+13+30*t,y+40-24*t,3,AQUA)
    return b
def project(p,t=0):
    slug,name,desc,tech,kind=p
    w,h=760,91
    c=VIOLET if slug=="reqlang" else BLUE
    b=shell(w,h)+project_icon(slug,kind,15,16,t,c)
    if slug in ("matra","reqlang"):
        b+=line(9,15,9,76,c,2.6,extra='opacity=".86"')
    b+=tx(87,27,name,22,INK,700)
    b+=tx(87,49,desc,16.0,MUTED)
    b+=tx(87,72,tech,14.5,c,600)
    # The whole tile is clickable; one small link affordance.
    b+=box(701,29,35,35,"#1e2d42",EDGE,6)
    b+=tx(718.5,52,"↗",21,BLUE,600,"middle")
    b+=line(86,82,142,82,c,1.7,extra=f'opacity="{.25+.6*(1+sin(2*pi*t))/2:.3f}"')
    return svg(w,h,name,b)

def project_heading():
    return svg(W,43,"Projects",shell(W,43)+heading(20,29,"Projects")+tx(739,28,"10 public repositories",14,MUTED,400,"end"))
def save_static():
    save("hero.svg",hero(.11));save("skills.svg",skills(.14));save("projects.svg",project_heading())
    for p in PROJECTS:save(p[0]+".svg",project(p,.17))
    for title,kind,w in [("LinkedIn","net",150),("Telegram","terminal",150),("GitHub","code",138)]:
        save(title.lower()+".svg",button(title,kind,w))
if __name__=="__main__":save_static()

"""Original midnight-blue developer portfolio. Readable layout, restrained pixel accents."""
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import sin, pi, cos
import random

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/"assets"
NAVY=ASSETS/"navy"
BG="#0b1628"; PANEL="#101f34"; CARD="#13243b"; STROKE="#29425b"
INK="#edf5ff"; MUTED="#a9bfd4"; TEAL="#62e4da"; BLUE="#8fbaff"; MINT="#9ee3c0"; AMBER="#ffca91"
ACCENTS=[TEAL,BLUE,MINT,AMBER]

def text(x,y,s,size=16,color=INK,weight=400,anchor="start",mono=False):
    family="ui-monospace,Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=PANEL,stroke="none",r=0,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
def line(x1,y1,x2,y2,c=STROKE,sw=1,extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def dot(x,y,r,c,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def shell(w,h):
    return rect(.6,.6,w-1.2,h-1.2,"url(#bg)",STROKE,18)
def svg(w,h,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title>
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#081323"/><stop offset="1" stop-color="#13253d"/></linearGradient>
<linearGradient id="main-accent"><stop stop-color="#62e4da"/><stop offset="1" stop-color="#8fbaff"/></linearGradient>
<linearGradient id="code-bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#11243a"/><stop offset="1" stop-color="#0b1728"/></linearGradient>
<radialGradient id="aura"><stop stop-color="#206595" stop-opacity=".4"/><stop offset="1" stop-color="#206595" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="#92bfff" stroke-opacity=".05"/></pattern></defs>{body}</svg>'''
def store(name,content):
    p=NAVY/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content,encoding="utf-8")
def icon(name,x,y,c=TEAL,s=1):
    paths={
      "code":'<path d="m11 10-6 6 6 6m10-12 6 6-6 6m-3-15-4 18"/>',
      "brain":'<path d="M15 7a6 6 0 0 0-9 5 5 5 0 0 0 0 8 6 6 0 0 0 9 4V7m2 0a6 6 0 0 1 9 5 5 5 0 0 1 0 8 6 6 0 0 1-9 4V7M7 14l8 2m10-2-8 2M8 23l7-4m9 4-7-4"/>',
      "network":'<path d="M16 8 6 24h20L16 8M16 8v16"/><circle cx="16" cy="7" r="3" fill="#14253b"/><circle cx="6" cy="24" r="3" fill="#14253b"/><circle cx="26" cy="24" r="3" fill="#14253b"/>',
      "chip":'<rect x="7" y="7" width="18" height="18" rx="3"/><rect x="12" y="12" width="8" height="8" rx="1"/><path d="M12 3v4m8-4v4M12 25v4m8-4v4M3 12h4m-4 8h4m18-8h4m-4 8h4"/>',
      "game":'<path d="M10 9h12a5 5 0 0 1 5 4l3 9c1 4-3 5-6 2l-4-4h-8l-4 4c-3 3-7 2-6-2l3-9a5 5 0 0 1 5-4zm0 3v8m-4-4h8"/><circle cx="23" cy="14" r="1"/><circle cx="26" cy="17" r="1"/>',
      "book":'<path d="M5 6h9l2 2 2-2h9v20h-9l-2 2-2-2H5zM16 8v20M9 11h4m-4 5h4m6-5h4m-4 5h4"/>',
      "terminal":'<rect x="3" y="6" width="26" height="21" rx="3"/><path d="m8 12 5 5-5 5m9 0h7"/>',
      "graph":'<path d="M5 5v22h23M9 22l6-9 5 5 7-10"/>',
      "star":'<path d="m16 4 3.8 8 8.7 1.2-6.2 6.2 1.4 8.6L16 24l-7.7 4 1.4-8.6-6.2-6.2 8.7-1.2Z"/>',
      "users":'<circle cx="12" cy="11" r="4"/><path d="M4 26v-3a8 8 0 0 1 16 0v3M22 8a4 4 0 0 1 0 8m2 4a6 6 0 0 1 4 6"/>',
      "folder":'<path d="M4 8h10l3 4h11v14H4z"/>',
      "link":'<path d="M14 7h11v11M25 7 11 21M21 20v5H7V11h5"/>',
    }
    return f'<g transform="translate({x} {y}) scale({s})" stroke="{c}" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{paths[name]}</g>'

def chip(x,y,label,c=TEAL,size=12):
    w=len(label)*size*.57+20
    return rect(x,y,w,23,"#152a40","#33506c",6)+text(x+w/2,y+15.5,label,size,c,600,"middle"),w

def spark(x,y,p,c,alpha=1):
    return f'<g opacity="{alpha:.3f}">'+rect(x+2*p,y, p,p*5,c)+rect(x,y+2*p,5*p,p,c)+'</g>'

@lru_cache(maxsize=1)
def avatar():
    p=NAVY/"portrait.png"
    return b64encode(p.read_bytes()).decode()

def hero(t=0):
    w,h=960,275
    b=shell(w,h)
    b+=rect(1,1,w-2,h-2,"url(#grid)","none",18)
    b+=f'<ellipse cx="150" cy="140" rx="170" ry="145" fill="url(#aura)"/>'
    # Profile window header
    b+=rect(17,15,926,35,"#14253b","#29425b",9)
    for i,c in enumerate(["#ee8792",AMBER,TEAL]): b+=dot(31+i*14,32,3.6,c)
    b+=text(82,36,"fatemehschavoshi / profile",13,MUTED,600,mono=True)
    b+=text(927,36,"CS STUDENT",12,TEAL,700,"end",True)
    # Portrait with gently floating pixel avatar, rim shimmer, and 3 subtle pixel glints
    b+=rect(24,65,182,185,"#0a1629","#3d6685",12)
    b+=f'<clipPath id="portrait"><rect x="29" y="70" width="172" height="175" rx="8"/></clipPath>'
    drift=3.8*sin(2*pi*t)
    b+=f'<g clip-path="url(#portrait)"><rect x="29" y="70" width="172" height="175" fill="#081323"/><image x="29" y="{70+drift:.2f}" width="172" height="175" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{avatar()}"/></g>'
    for i,(x,y) in enumerate([(38,83),(178,82),(175,224)]):
        a=.30+.70*(1+sin(2*pi*(2*t+i*.21)))/2
        b+=spark(x,y,2.4,TEAL if i!=1 else BLUE,a)
    # Name and role - stable, generously spaced, no typewriter on main identity
    b+=text(231,88,"Hello, I’m",17,TEAL,600)
    b+=text(228,135,"Fatemeh Sadat",40,INK,700)
    b+=text(228,183,"Chavoshi",49,"url(#main-accent)",700)
    b+=text(232,212,"Computer Science Student",20,INK,500)
    b+=text(233,238,"Software  ·  AI  ·  Networks  ·  Games  ·  Embedded",12.6,MUTED,500)
    # Coding area: animated typing, prompt, bracket, and cyan cursor.
    x,y=694,65
    b+=rect(x,y,242,185,"url(#code-bg)","#2e4964",12)
    b+=text(x+16,y+23,"profile.ts",12,BLUE,600,mono=True)
    b+=line(x+14,y+35,x+228,y+35,"#2e4964")
    commands=[("const",TEAL),(" profile = {",INK)]
    b+=text(x+15,y+56,commands[0][0],12,commands[0][1],600,mono=True)+text(x+59,y+56,commands[1][0],12,INK,400,mono=True)
    b+=text(x+27,y+76,'field: "CS",',12,BLUE,500,mono=True)
    b+=text(x+27,y+96,'mode: "learning",',12,BLUE,500,mono=True)
    b+=text(x+27,y+116,'build: true',12,BLUE,500,mono=True)
    b+=text(x+15,y+136,"};",12,TEAL,600,mono=True)
    cmd=["$ git status","$ python run.py","$ build --learn"][min(2,int(t*3))]
    pct=(t*3)%1
    n=min(len(cmd),int(3+pct*len(cmd)*1.9))
    b+=text(x+15,y+162,cmd[:n],12,TEAL,600,mono=True)
    if int(t*15)%2==0 or n<len(cmd):b+=rect(x+17+n*7.22,y+150,7.5,13,TEAL)
    # Moving signal dots along the bottom border (faint and away from text).
    pos=26+(914*((t*.98)%1))
    b+=line(26,260,934,260,"#29425b",1)
    b+=line(max(26,pos-34),260,pos,260,TEAL,2)
    b+=rect(pos,258,4,4,TEAL)
    return svg(w,h,"Animated profile header — Fatemeh Sadat Chavoshi",b)

STACK=[
 ("code","Software",["Python","C#","JavaScript","ASP.NET Core","Razor Pages","Flask","Git"],TEAL),
 ("brain","AI / ML",["Scikit-learn","SVM","HOG","Logistic Regression","Model evaluation"],BLUE),
 ("network","Networks",["Mininet","Ryu","OpenFlow","OVS","TCP","BGP","OSPF"],MINT),
 ("chip","Embedded",["STM32","C","ARM Cortex-M","Fault detection"],AMBER),
 ("game","Game development",["Unity 6","C#","3D gameplay","Physics","UI"],TEAL),
]
def skills(t=0):
    w,h=960,276
    b=shell(w,h)
    for i,(sp,title,tags,c) in enumerate(STACK):
        y=13+i*52
        active=(1+sin(2*pi*(t-i/5)))/2
        b+=rect(20,y,38,38,"#17314a","#31546b",8)
        b+=rect(20,y,38,38,"none",c,8,extra=f'opacity="{.2+.8*active:.3f}"')
        b+=line(20,y+41,20+70*active,y+41,c,1.4,extra=f'opacity="{active:.3f}"')
        b+=icon(sp,25,y+5,c,.87)
        b+=text(70,y+24,title,17,INK,700)
        pos=270
        for tag in tags:
            piece,tw=chip(pos,y+8,tag,c,12.5);b+=piece;pos+=tw+7
        b+=dot(928,y+19,3.2,c,f'opacity="{.25+.75*active:.3f}"')
        if i<4:b+=line(20,y+45,940,y+45,"#263b50")
    return svg(w,h,"Technology stack: software, AI, networks, embedded and game development",b)

# Complete inventory from the public repository listing.
PROJECTS=[
 ("matra","MATRA","Scientific article study & review","ASP.NET Core · Razor Pages","book",TEAL,"Scientific articles, PDF annotation, study tracking and supervisor review."),
 ("reqlang","ReqLang","Requirements DSL and interpreter","Python · Language design","terminal",BLUE,"Dependency analysis, acceptance criteria, implementation ordering and reports."),
 ("ThesisHub_CLI_API_Final","ThesisHub","Thesis management web app & CLI","Python · Flask","folder",TEAL,"Student–professor workflows and defense scheduling."),
 ("cat-dog-svm-classifier","Cat vs Dog Classifier","Image classification with SVM + HOG","Python · scikit-learn","brain",BLUE,"Image classification with grid search and logistic regression baseline."),
 ("tcp-fairness-rtt-analysis","TCP Fairness & RTT","Shared-bottleneck fairness experiment","Mininet · Ryu","graph",MINT,"Equal and unequal RTT flow comparison."),
 ("sdn-link-aggregation","SDN Link Aggregation","Multi-link SDN throughput experiment","OpenFlow · OVS","network",MINT,"OpenFlow SELECT groups, Open vSwitch and iperf3."),
 ("bgp-path-vector-routing-sdn","BGP Path Vector over SDN","BGP-like routing and failover simulation","Python · Ryu","network",MINT,"AS_PATH selection, LOCAL_PREF, loop prevention and rerouting."),
 ("stm32-thermal-protection-system","STM32 Thermal Protection","Thermal protection and fault detection","C · STM32 · ARM","chip",AMBER,"Embedded C and ARM Cortex-M assembly for STM32."),
 ("roll-a-ball-obstacle-challenge","Roll-a-Ball","3D obstacle-course game","Unity 6 · C#","game",TEAL,"Physics-based movement, collectibles, unlockable gates and maze."),
 ("the-lightkeepers","The Lightkeepers","Adventure-platformer prototype","Unity 6 · C#","game",BLUE,"Adventure-platformer prototype about restoring light across islands."),
]
def featured(p,t=0):
    name,title,desc,stack,ic,c,detail=p
    w,h=465,191
    b=shell(w,h)
    b+=rect(15,15,435,4,c,"none",2,extra=f'opacity="{.4+.6*(1+sin(2*pi*t))/2:.3f}"')
    b+=text(20,50,title,28,INK,700)
    b+=text(20,76,desc,15,MUTED,600)
    # Animated project-specific mini illustration sits in the corner.
    b+=rect(360,34,79,72,"#142b43","#365878",11)
    if ic=="book":
       b+=icon("book",375,44,c,1.5)
       scan=53+32*((t*.999)%1)
       b+=line(376,scan,422,scan,c,2,extra='opacity=".65"')
    else:
       b+=icon("terminal",375,44,c,1.5)
       if int(t*6)%2==0:b+=rect(407,77,6,7,c)
    # Clear hierarchy, minimal copy and spacious bottom line.
    if name=="matra":
       b+=text(20,108,"PDF annotation · Study tracking",13,MUTED)
       b+=text(20,128,"Supervisor review · Article management",13,MUTED)
    else:
       b+=text(20,108,"Dependencies · Acceptance criteria",13,MUTED)
       b+=text(20,128,"Implementation ordering · Reporting",13,MUTED)
    b+=line(20,144,445,144,"#31475e")
    b+=text(20,168,stack,14,c,600)
    b+=icon("link",411,151,c,.8)
    return svg(w,h,title,b)
def project(p,t=None):
    name,title,desc,stack,ic,c,detail=p
    w,h=465,113
    b=shell(w,h)
    b+=rect(15,15,43,43,"#17314a","#31546b",10)
    if t is not None and name=="roll-a-ball-obstacle-challenge":
        # An original tiny rolling ball animation, not a game screenshot.
        bx=25+23*((1+sin(2*pi*t))/2); by=36-7*abs(cos(2*pi*t))
        b+=line(22,46,51,46,c,1.4)
        b+=dot(bx,by,6,c)
        b+=dot(bx-2,by-2,1.5,INK)
    elif t is not None and name=="the-lightkeepers":
        a=.35+.65*(1+sin(2*pi*t))/2
        b+=rect(28,29,15,16,c,"none",3,extra=f'opacity="{a:.3f}"')
        b+=rect(31,25,9,4,c,"none",1)
        b+=line(26,49,45,49,c,1.3)
        b+=spark(20,20,1.5,TEAL,a)+spark(44,37,1.3,BLUE,1-a/2)
    else:b+=icon(ic,21,21,c,.97)
    b+=text(71,31,title,18.5,INK,700)
    b+=text(71,53,desc,13.5,MUTED)
    b+=line(17,70,447,70,"#2b4359")
    b+=text(18,94,stack,13.5,c,600)
    b+=icon("link",415,79,c,.77)
    return svg(w,h,title,b)
def contact(name,handle,c,w):
    return svg(w,35,name,rect(.6,.6,w-1.2,33.8,"#14263c","#3b5774",8)+text(w/2,22,name+"  /  "+handle,12,c,600,"middle"))
def save_static():
    store("hero.svg",hero(.23))
    store("skills.svg",skills(.1))
    for p in PROJECTS:
        store(p[0]+".svg",featured(p,.1) if p[0] in ("matra","reqlang") else project(p,.15) if p[0] in ("roll-a-ball-obstacle-challenge","the-lightkeepers") else project(p))
    store("linkedin.svg",contact("LinkedIn","fatemehschavoshi",BLUE,213))
    store("telegram.svg",contact("Telegram","@fatemehschavoshi",TEAL,225))
    store("github.svg",contact("GitHub","Profile source",MUTED,170))
if __name__=="__main__":save_static()

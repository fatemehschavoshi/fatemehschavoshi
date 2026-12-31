"""Original dark navy / burgundy profile. SVG motion is intentional, slow and independent of text/data."""
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import cos,pi

ROOT=Path(__file__).resolve().parents[1]
A=ROOT/"assets"/"velvet"
W=760
BG="#0d1117"; PANEL="#111822"; INNER="#151e2b"; EDGE="#303b4a"
INK="#edf0f5"; MUTED="#aeb9ca"; BLUE="#a0c2e6"; ROSE="#d2a0b1"; WINE="#773449"; TEAL="#92c4b8"
LANG_PALETTE={"Python":"#76a6d4","C#":"#b95f83","JavaScript":"#d5b375","C":"#77b7a7","Other":"#8492aa"}
EXTRA_COLORS=["#a49ade","#89b8d8","#d29e86","#8492aa"]
HEAT=["#252e3b","#592b40","#8f4761","#c07591","#e9b8c9"]

def tx(x,y,s,z=16,c=INK,weight=400,anchor="start",mono=False,extra=""):
    f="DejaVu Sans Mono,Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{z}" font-weight="{weight}" fill="{c}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'
def box(x,y,w,h,f=INNER,s=EDGE,r=7,extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" {extra}/>'
def line(x1,y1,x2,y2,c=EDGE,sw=1,extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'
def dot(x,y,r,c,extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {extra}/>'
def shell(w,h):
    return box(.8,.8,w-1.6,h-1.6,"url(#paper)",EDGE,10)
def wave(t,phase=0):
    return .5-.5*cos(2*pi*(t+phase))
def tint(a,b,p):
    return "#"+"".join(f"{round(int(a[i:i+2],16)*(1-p)+int(b[i:i+2],16)*p):02x}" for i in (1,3,5))
STYLE="""<style>
@keyframes accentBreath {0%,100%{opacity:.68} 46%,72%{opacity:1}}
@keyframes nameTint {0%,100%{fill:#a0c2e6} 45%,72%{fill:#d2a0b1}}
@keyframes portraitHue {0%,100%{filter:hue-rotate(0deg) saturate(.86)} 45%,70%{filter:hue-rotate(54deg) saturate(.90)}}
@keyframes outlineBreath {0%,100%{stroke:#35465c} 45%,72%{stroke:#87516a}}
.soft {animation:accentBreath 12s ease-in-out infinite;}
.name-tint {animation:nameTint 12s ease-in-out infinite;}
.avatar {animation:portraitHue 14s ease-in-out infinite;}
.outline-pulse {animation:outlineBreath 12s ease-in-out infinite;}
@media (prefers-reduced-motion:reduce) {.soft,.name-tint,.avatar,.outline-pulse{animation:none !important;}}
</style>"""
def svg(w,h,title,b,animated=True,defs=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><defs>
<linearGradient id="paper" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0d1117"/><stop offset="1" stop-color="#121924"/></linearGradient>
<linearGradient id="warm" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#202b3b"/><stop offset="1" stop-color="#372230"/></linearGradient>
<clipPath id="portrait-clip"><rect x="25" y="48" width="148" height="148" rx="11"/></clipPath>
{defs}</defs>{STYLE if animated else ""}{b}</svg>'''
# Original small line icons, not pixel sprites or imported profile artwork.
PATHS={
 "code":"M8 5L3 12l5 7M16 5l5 7-5 7M14 3l-4 18",
 "brain":"M9 4a4 4 0 0 0-4 4 4 4 0 0 0-1 7 4 4 0 0 0 5 5h1V4zm6 0a4 4 0 0 1 4 4 4 4 0 0 1 1 7 4 4 0 0 1-5 5h-1V4M6 11h4M14 11h4",
 "net":"M12 6v5M5 18l7-7 7 7M12 2a2 2 0 1 0 0 4 2 2 0 0 0 0-4ZM3 18a2 2 0 1 0 2-2 2 2 0 0 0-2 2ZM17 18a2 2 0 1 0 2-2 2 2 0 0 0-2 2Z",
 "chip":"M7 7h10v10H7zM9 2v5m6-5v5M9 17v5m6-5v5M2 9h5m-5 6h5m10-6h5m-5 6h5M10 10h4v4h-4z",
 "terminal":"M3 5h18v14H3zM6 9l4 3-4 3m6 0h5",
 "book":"M3 5c4-1 7 0 9 2v13c-2-2-5-3-9-2zm18 0c-4-1-7 0-9 2v13c2-2 5-3 9-2z",
 "graph":"M4 4v16h16M6 16l5-5 4 2 5-7",
 "heart":"M20 9c0 4-8 9-8 9S4 13 4 9c0-5 6-6 8-2 2-4 8-3 8 2z",
 "star":"M12 3l2.8 5.8 6.4.9-4.6 4.5 1.1 6.4-5.7-3-5.7 3 1.1-6.4-4.6-4.5 6.4-.9z",
 "ball":"M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16M8 8l3 3",
 "light":"M12 2v4m0 12v4M2 12h4m12 0h4M5 5l3 3m8 8 3 3m0-14-3 3M8 16l-3 3M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8",
 "folder":"M3 7V5h7l2 3h9v12H3z",
}
def icon(kind,x,y,size,c=BLUE,extra=""):
    return f'<g transform="translate({x} {y}) scale({size/24:.4f})" {extra}><path d="{PATHS.get(kind,PATHS["code"])}" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
def heading(x,y,s):
    return icon("code",x,y-16,19,ROSE)+tx(x+28,y,s,18.5,INK,700)
def anim_attr(t,phase=0):
    return 'class="soft" style="animation-delay:-'+str(round(phase*12,2))+'s"' if t is None else f'opacity="{.68+.32*wave(t,phase):.3f}"'
def save(name,content):
    A.mkdir(parents=True,exist_ok=True);(A/name).write_text(content,encoding="utf-8")
@lru_cache(maxsize=1)
def portrait():
    return b64encode((A/"portrait.png").read_bytes()).decode()
def hero(t=None):
    w,h=760,218
    anim=t is None;phase=.27 if anim else t
    b=shell(w,h)
    b+=box(13,11,734,25,"#141d29",EDGE,5)
    for i,c in enumerate([WINE,BLUE,TEAL]):b+=dot(25+i*13,23.5,3.7,c)
    b+=tx(67,28,"fatemehschavoshi",13,MUTED,600,mono=True)+tx(735,28,"~/profile",13,BLUE,500,"end",True)
    b+=box(20,43,158,158,"#0c101a","#485971",12,extra='class="outline-pulse"' if anim else "")
    # The actual portrait is stationary. Its original pixel hues gradually rotate;
    # no moving overlay, no scanner, and no geometry distortion.
    hue=0 if anim else 54*wave(phase)
    defs=f'<filter id="portrait-tint" color-interpolation-filters="sRGB"><feColorMatrix type="hueRotate" values="{hue:.3f}"/><feColorMatrix type="saturate" values=".90"/></filter>'
    attr='class="avatar"' if anim else 'filter="url(#portrait-tint)"'
    b+=f'<g clip-path="url(#portrait-clip)"><image x="25" y="48" width="148" height="148" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{portrait()}" {attr}/></g>'
    b+=tx(200,62,"Hi, I'm",15.5,MUTED,600)
    b+=tx(200,97,"Fatemeh Sadat",30,INK,700)
    # Two balanced name spans with a measured gap; no pixel lettering or overlapping layers.
    b+=tx(430,97,"Chavoshi",30,BLUE if anim else tint(BLUE,ROSE,wave(phase)),700,extra='class="name-tint"' if anim else "")
    b+=tx(200,130,"Computer Science Student",21,INK,500)
    b+=tx(200,155,"Software · AI · Networks · Embedded systems · Games",14.5,MUTED)
    # Sparse, softly pulsing accent dots; no sliding code, star or motion stripe.
    for i,(x,y,r,c) in enumerate([(705,58,3,WINE),(726,73,2,BLUE),(681,126,3,ROSE)]):
        b+=dot(x,y,r,c,anim_attr(t,i*.21))
    b+=box(200,175,543,28,"#0c121a",EDGE,5)
    b+=tx(211,194,"$ python -m reqlang --help",13.2,TEAL,600,mono=True)
    b+=box(427,181,6,15,ROSE,"none",1,extra=anim_attr(t,.2))
    b+=tx(732,194,"build · learn · explore",12,MUTED,400,"end",True)
    return svg(w,h,"Fatemeh Sadat Chavoshi — computer science student",b,anim,defs)

def social(title,kind,w,t=None):
    b=box(.8,.8,w-1.6,31.4,PANEL,EDGE,6)+icon(kind,10,8,17,BLUE)
    b+=tx(36,22,title,14,INK,600)+tx(w-13,22,"↗",13,ROSE,700,"end",extra=anim_attr(t,.15))
    return svg(w,33,title,b,t is None)

STACK=[
 ("code","Software","Python · C# · JavaScript · ASP.NET Core · Razor Pages · Flask · Git"),
 ("brain","AI / ML","scikit-learn · SVM · HOG · Logistic regression · Evaluation"),
 ("net","Networking","Mininet · Ryu · OpenFlow · OVS · TCP · BGP · OSPF · SDN"),
 ("chip","Embedded","STM32 · C · ARM Cortex-M · Fault detection"),
 ("terminal","Games","Unity 6 · C# · 3D gameplay · Physics · UI"),
]
def skills(t=None):
    w,h=760,188
    b=shell(w,h)+heading(17,26,"Skills & toolkit")+line(16,36,744,36)
    for i,(kind,title,tech) in enumerate(STACK):
        y=43+i*28;c=ROSE if i in (1,3) else BLUE
        b+=box(15,y,730,24,PANEL,"#273342",5)
        b+=icon(kind,23,y+4,17,c)+tx(51,y+17,title,14.8,INK,600)
        b+=line(153,y+4,153,y+20,EDGE)+tx(165,y+17,tech,13.5,MUTED)
        b+=dot(731,y+12,2.8,c,anim_attr(t,i*.16))
    return svg(w,h,"Skills and toolkit",b,t is None)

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
def project(p,t=None):
    slug,name,desc,tech,kind=p;w,h=372,86
    c=ROSE if slug in ("matra","cat-dog-svm-classifier","stm32-thermal-protection-system","the-lightkeepers") else BLUE
    b=shell(w,h)+box(11,10,40,40,"url(#warm)",EDGE if t is None else tint("#35465c","#87516a",wave(t)),7,extra='class="outline-pulse"' if t is None else "")
    b+=icon(kind,21,20,20,c)
    sz=17.5 if len(name)>24 else 19
    b+=tx(62,27,name,sz,INK,700)+tx(62,45,tech,12.8,c,600)
    b+=tx(13,70,desc,14.1,MUTED)+tx(355,70,"↗",14,c,700,"end",extra=anim_attr(t,.25))
    return svg(w,h,name,b,t is None)
def project_heading():
    return svg(W,36,"Projects",shell(W,36)+heading(16,24,"Projects")+tx(742,24,"10 public repositories",13,MUTED,400,"end"),False)
def save_static():
    save("hero.svg",hero());save("skills.svg",skills());save("projects.svg",project_heading())
    for p in PROJECTS:save(p[0]+".svg",project(p))
    for title,kind,w in [("LinkedIn","net",135),("Telegram","terminal",135),("GitHub","code",123)]:
        save(title.lower()+".svg",social(title,kind,w))
if __name__=="__main__":save_static()

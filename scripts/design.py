"""Original retro-pixel terminal graphics for Fatemeh's GitHub profile."""
from pathlib import Path
from html import escape
from base64 import b64encode
import random

ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/"assets"
INK="#f4edff"; MUTED="#b8b0d7"; TEAL="#88f6e9"; LILAC="#bba7ff"; CORAL="#ff9ccf"; BG="#110d21"; PANEL="#1a1531"; LINE="#554477"
PINK="#ff82c4"
def txt(x,y,s,size=18,color=INK,weight=400,anchor="start",mono=False):
    family="ui-monospace,Consolas,monospace" if mono else "Arial,Helvetica,sans-serif"
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(str(s))}</text>'
def rect(x,y,w,h,fill=PANEL,stroke=LINE,r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(r,3)}" fill="{fill}" stroke="{stroke}"/>'
def line(x1,y1,x2,y2,c=LINE,width=1,extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{width}" {extra}/>'
def circle(x,y,r,c,extra=""):
    return f'<rect x="{x-r}" y="{y-r}" width="{r*2}" height="{r*2}" fill="{c}" {extra}/>'
def step(x,y,w,h,f,s=LINE,d=8,sw=1):
    return f'<path d="M{x+d} {y}H{x+w-d}V{y+d}H{x+w}V{y+h-d}H{x+w-d}V{y+h}H{x+d}V{y+h-d}H{x}V{y+d}H{x+d}Z" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
def svg(w,h,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><defs>
<linearGradient id="paper" x2="1" y2="1"><stop stop-color="#130e25"/><stop offset="1" stop-color="#231736"/></linearGradient>
<linearGradient id="accent"><stop stop-color="#ff94d0"/><stop offset="1" stop-color="#b5a1ff"/></linearGradient>
<pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse"><path d="M16 0H0V16" stroke="#bba7ff" stroke-opacity=".05" fill="none"/></pattern>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#0e0b1a" opacity=".11"/></pattern>
</defs>{body}</svg>'''
def shell(w,h):
    return step(1,1,w-2,h-2,"url(#paper)",LINE,8,1.5)
def label(x,y,name,c=TEAL):
    return txt(x,y,">_",16,c,700,mono=True)+txt(x+28,y,name,13,c,700,mono=True)
def save(name,s):
    ASSETS.mkdir(parents=True,exist_ok=True)
    (ASSETS/name).write_text(s,encoding="utf-8")

GLYPHS={
"A":["01110","11011","11011","11111","11011","11011","11011"],
"C":["01111","11000","11000","11000","11000","11000","01111"],
"D":["11110","11011","11011","11011","11011","11011","11110"],
"E":["11111","11000","11000","11110","11000","11000","11111"],
"F":["11111","11000","11000","11110","11000","11000","11000"],
"H":["11011","11011","11011","11111","11011","11011","11011"],
"I":["11111","01110","01110","01110","01110","01110","11111"],
"M":["11011","11111","11111","11011","11011","11011","11011"],
"O":["01110","11011","11011","11011","11011","11011","01110"],
"S":["01111","11000","11000","01110","00011","00011","11110"],
"T":["11111","01110","01110","01110","01110","01110","01110"],
"V":["11011","11011","11011","11011","11011","01010","00100"],
" ":["00000"]*7}
def bitmap(text,x,y,p,c):
    out=""
    for i,ch in enumerate(text):
        for r,row in enumerate(GLYPHS[ch]):
            for j,cell in enumerate(row):
                if cell=="1": out+=rect(x+(i*6+j)*p,y+r*p,p,p,c,"none",0)
    return out

SPRITES={
"code":["00100100","01000100","10001001","10001001","01010010","00110010","00000100","00000000"],
"brain":["00111100","01111110","11011011","11011011","11111111","01111110","01011010","00100100"],
"net":["00011000","00011000","00111100","00100100","11000011","11011011","00011000","00011000"],
"chip":["00100100","01111110","11111111","01100110","01100110","11111111","01111110","00100100"],
"terminal":["11111111","10000001","10100001","10010101","10100001","10001101","10000001","11111111"],
"graph":["10000001","10000011","10000110","10001100","10111000","11000000","10000000","11111111"],
"star":["00011000","00011000","00111100","11111111","00111100","00011000","00011000","00000000"],
"heart":["01100110","11111111","11111111","11111111","01111110","00111100","00011000","00000000"]}
def sprite(name,x,y,c=TEAL,p=3):
    out=""
    for r,row in enumerate(SPRITES[name]):
        for j,k in enumerate(row):
            if k=="1":out+=rect(x+j*p,y+r*p,p,p,c,"none",0)
    return out

def hero():
    w,h=960,250
    b=shell(w,h)+step(2,2,w-4,h-4,"url(#grid)","none",8)
    b+=rect(10,10,940,31,"#2b2146","none",0)
    for i,c in enumerate([CORAL,LILAC,TEAL]):b+=rect(22+i*14,20,8,8,c,"none")
    b+=txt(80,30,"fatemehschavoshi@github:~",13,LILAC,700,mono=True)
    b+=txt(931,30,"PROFILE TERMINAL",12,MUTED,500,"end",True)
    # The portrait is embedded so SVG renderers do not need external image fetches.
    b+=step(21,52,194,176,"#271944","#7553b7",7,2)
    portrait=ASSETS/"pixel-avatar.png"
    if portrait.exists():
        encoded=b64encode(portrait.read_bytes()).decode()
        b+=f'<image x="32" y="60" width="172" height="160" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{encoded}"/>'
    else:
        b+=sprite("heart",87,100,LILAC,8)
    b+=rect(32,60,172,160,"url(#scan)","none")
    for x,y in [(30,60),(198,60),(30,214),(198,214)]:b+=rect(x,y,6,6,TEAL,"none")
    # Tactile pixel lettering; vector squares instead of a third-party font.
    b+=bitmap("FATEMEH SADAT",244,60,4,INK)
    b+=bitmap("CHAVOSHI",244,101,5,CORAL)
    b+=txt(245,164,"Computer Science Student",22,MUTED,600)
    b+=txt(245,192,"software  /  ai  /  networks  /  embedded",14,TEAL,500,mono=True)
    b+=txt(245,222,">_ building, learning & experimenting",13,LILAC,400,mono=True)
    b+=f'<rect x="581" y="209" width="8" height="14" fill="{TEAL}"><animate attributeName="opacity" values="1;1;0;0;1" dur="1.5s" repeatCount="indefinite"/></rect>'
    # Decorative bits with deliberate pixel geometry, not a replica of another profile.
    rng=random.Random(27)
    for i in range(20):
        x=rng.randrange(762,925,4); y=rng.randrange(49,229,4);p=rng.choice([2,3,4])
        b+=rect(x,y,p,p,rng.choice(["#765aa6","#bba7ff","#88f6e9"]), "none")
    b+=sprite("star",834,66,CORAL,4)+sprite("star",899,135,LILAC,2)+sprite("heart",806,164,TEAL,3)
    b+=sprite("code",862,105,"#71639b",3)
    return svg(w,h,"Fatemeh Sadat Chavoshi — pixel terminal developer profile",b)

def tech():
    w,h=960,209
    b=shell(w,h)+label(25,32,"cat ./learning-path")
    specs=[
      ("code","SOFTWARE","Python · C# · JavaScript","ASP.NET Core · Flask · Git",TEAL),
      ("brain","AI / ML","SVM · HOG · scikit-learn","Classification · Evaluation",CORAL),
      ("net","NETWORKS","Mininet · Ryu · OpenFlow","OVS · TCP · BGP · OSPF",LILAC),
      ("chip","EMBEDDED","STM32 · C · ARM","Cortex-M · Fault detection","#83bcff"),
    ]
    for i,(sp,title,d1,d2,c) in enumerate(specs):
        x=23+(i%2)*464;y=49+(i//2)*73
        b+=step(x,y,449,64,"#1a1531","#463560",5)
        b+=step(x+8,y+10,43,43,"#2c2045","#635085",4)
        b+=sprite(sp,x+17,y+19,c,3)
        b+=txt(x+63,y+22,title,12,c,700,mono=True)+txt(x+63,y+41,d1,14,INK,600)+txt(x+63,y+56,d2,12,MUTED)
    return svg(w,h,"Software development, machine learning, computer networks and embedded systems",b)

PROJECTS=[
 ("cat-dog-svm-classifier","Cat vs Dog Classifier","ML","SVM + HOG image classification","Grid search and baseline comparison",["Python","scikit-learn"],"brain",CORAL),
 ("stm32-thermal-protection-system","STM32 Thermal Protection","EMBEDDED","Thermal protection and fault detection","STM32 + Cortex-M assembly",["C","STM32"],"chip","#83bcff"),
 ("tcp-fairness-rtt-analysis","TCP Fairness & RTT","NETWORKS","Equal vs unequal RTT flows","Shared bottleneck analysis",["Mininet","Ryu"],"graph",TEAL),
 ("sdn-link-aggregation","SDN Link Aggregation","NETWORKS","OpenFlow SELECT groups and OVS","Multi-link throughput experiments",["OpenFlow","iperf3"],"net",LILAC),
 ("bgp-path-vector-routing-sdn","BGP Path Vector over SDN","ROUTING","AS_PATH and LOCAL_PREF policies","Loop prevention and rerouting",["Python","Ryu"],"net",TEAL),
 ("ThesisHub_CLI_API_Final","ThesisHub","SOFTWARE","Modular thesis management workflows","Flask web app + CLI",["Python","Flask"],"terminal",CORAL),
]
def project_card(p):
    slug,title,domain,d1,d2,tags,kind,c=p
    w,h=470,130
    b=shell(w,h)+rect(1,12,4,h-24,c,"none",0)
    b+=step(16,15,39,39,"#2c2045","#635085",4)+sprite(kind,24,23,c,3)
    b+=txt(68,28,domain,11,c,700,mono=True)+txt(68,50,title,18,INK,700)
    b+=txt(18,75,d1,14,MUTED)+txt(18,94,d2,13,MUTED)
    x=18
    for tag in tags:
        tw=len(tag)*7+18
        b+=rect(x,104,tw,18,"#33244d","none",0)+txt(x+9,117,tag,11,c,600)
        x+=tw+6
    b+=txt(448,116,"OPEN >",11,c,700,"end",True)
    return svg(w,h,title,b)
def contact(name,detail,color,width):
    h=30
    b=step(1,1,width-2,h-2,"#221833",LINE,4)
    b+=txt(width/2,20,f"{name} / {detail}",11,color,600,"middle",True)
    return svg(width,h,name,b)
def section():
    return svg(960,43,"Selected public projects",shell(960,43)+label(24,27,"ls ./featured-projects")+txt(929,27,"PUBLIC REPOS",11,LILAC,600,"end",True))

if __name__=="__main__":
    save("hero.svg",hero())
    save("tech.svg",tech())
    save("projects-heading.svg",section())
    save("linkedin.svg",contact("LINKEDIN","fatemehschavoshi",TEAL,215))
    save("telegram.svg",contact("TELEGRAM","fatemehschavoshi",CORAL,215))
    save("github.svg",contact("GITHUB","profile",LILAC,156))
    for p in PROJECTS:save(p[0]+".svg",project_card(p))

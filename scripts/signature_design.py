"""Original seamless midnight profile with restrained violet accents and animated vector details."""
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import sin,cos,pi
from navy_design import ROOT,ASSETS,PROJECTS,STACK,icon,text,rect,line,dot,spark

SIG=ASSETS/"signature"
BG="#0d1117"; SURFACE="#101925"; PANEL="#131e2c"; BORDER="#26364b"
INK="#e9edf5"; MUTED="#a2afc2"; CYAN="#83d1e5"; BLUE="#9ab8e8"; MINT="#9bd6cf"; LAV="#b9aedc"; AMBER="#e6bfa1"
ACCENTS=[CYAN,BLUE,MINT,LAV]

def svg(w,h,title,body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><defs>
<linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0e151f"/><stop offset=".70" stop-color="#111b2b"/><stop offset="1" stop-color="#151b2c"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#142030"/><stop offset="1" stop-color="#111925"/></linearGradient>
<linearGradient id="accent"><stop stop-color="#86c8e9"/><stop offset=".77" stop-color="#a9c8ef"/><stop offset="1" stop-color="#b9aedc"/></linearGradient>
<radialGradient id="halo"><stop stop-color="#42658d" stop-opacity=".31"/><stop offset="1" stop-color="#42658d" stop-opacity="0"/></radialGradient>
<radialGradient id="halo2"><stop stop-color="#65558d" stop-opacity=".13"/><stop offset="1" stop-color="#65558d" stop-opacity="0"/></radialGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#111925" stop-opacity=".88"/><stop offset=".18" stop-color="#111925" stop-opacity="0"/><stop offset=".82" stop-color="#111925" stop-opacity="0"/><stop offset="1" stop-color="#111925" stop-opacity=".88"/></linearGradient>
<pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" stroke="#8fbaf3" stroke-opacity=".038" fill="none"/></pattern>
</defs>{body}</svg>'''
def shell(w,h):
    return rect(.5,.5,w-1,h-1,"url(#surface)",BORDER,13)
def card(x,y,w,h,fill="url(#card)",r=9,stroke=BORDER):
    return rect(x,y,w,h,fill,stroke,r)
def store(name,body):
    p=SIG/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body,encoding="utf-8")
def label(x,y,title,subtitle=None,c=CYAN):
    q=text(x,y,"›",19,c,700)+text(x+18,y,title,15,c,700,mono=True)
    if subtitle:q+=text(x+18,y+18,subtitle,11.5,MUTED)
    return q

@lru_cache(maxsize=1)
def portrait():
    return b64encode((ASSETS/"navy"/"portrait.png").read_bytes()).decode()

def hero(t=0):
    w,h=960,247
    b=shell(w,h)+rect(1,1,w-2,h-2,"url(#grid)","none",13)
    b+='<ellipse cx="112" cy="133" rx="175" ry="138" fill="url(#halo)"/><ellipse cx="806" cy="145" rx="190" ry="145" fill="url(#halo2)"/>'
    b+=rect(15,12,930,27,"#121c2a",BORDER,7)
    for i,c in enumerate([LAV,BLUE,CYAN]):b+=dot(28+i*12,25,3,c)
    b+=text(73,30,"fatemehschavoshi / dev workspace",12,MUTED,600,mono=True)
    b+=text(932,29,"COMPUTER SCIENCE",11,CYAN,600,"end",True)
    # Portrait and tiny moving corner particles: no alteration of the person.
    b+=card(19,50,156,174,"#0b1320",10)
    b+=f'<clipPath id="ava"><rect x="24" y="55" width="146" height="164" rx="7"/></clipPath><g clip-path="url(#ava)"><rect x="24" y="55" width="146" height="164" fill="#081323"/><image x="24" y="{55+3.2*sin(2*pi*t):.2f}" width="146" height="164" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{portrait()}"/></g>'
    for i,(x,y) in enumerate([(28,59),(149,60),(148,199)]):
        b+=spark(x,y,2.0,CYAN if i!=1 else LAV,.2+.8*(1+sin(2*pi*(t*2+i*.19)))/2)
    b+=text(197,69,"Hi, I’m",14,CYAN,600)
    b+=text(194,106,"Fatemeh Sadat",34,INK,700)
    b+=text(194,148,"Chavoshi",43,"url(#accent)",700)
    b+=text(197,176,"Computer Science Student",17.5,INK,500)
    b+=text(198,197,"Software  ·  AI  ·  Networks  ·  Embedded  ·  Games",12,MUTED)
    # Actual valid shell commands type; keep identity stable.
    b+=card(195,207,443,26,"#101827",6)
    cmds=["$ python -m reqlang --help","$ dotnet --version","$ git log --oneline","$ ls ~/projects"]
    i=min(3,int(t*4));f=(t*4)%1;cmd=cmds[i];n=min(len(cmd),int(3+f*len(cmd)*1.8))
    b+=text(205,224,cmd[:n],12.2,CYAN,600,mono=True)
    if n<len(cmd) or int(t*16)%2==0:b+=rect(207+n*7.3,212,7,13,CYAN)
    # A small scrolling, real project workbench instead of a huge colored code box.
    b+=text(665,65,"WORKBENCH",11.6,BLUE,700,mono=True)
    b+=card(656,75,288,158,"#111925",10)
    b+='<clipPath id="work"><rect x="664" y="80" width="271" height="146" rx="7"/></clipPath><g clip-path="url(#work)">'
    tiles=[("book","MATRA","Scientific article study",CYAN),("terminal","ReqLang","Requirements language",LAV),("network","Network labs","SDN · BGP · TCP",MINT),("game","Unity projects","Game development",BLUE),("chip","STM32","Embedded systems",CYAN)]
    offset=t*len(tiles)*52
    for j in range(len(tiles)*2+2):
        ic,title,detail,c=tiles[j%len(tiles)];y=83+j*52-offset
        if y>232 or y+49<80:continue
        b+=card(667,y,264,46,"url(#card)",7)
        b+=icon(ic,676,y+7,c,.95)+text(717,y+19,title,14.4,INK,700)+text(717,y+35,detail,11.5,MUTED)
    b+='</g>'+rect(664,80,271,146,"url(#fade)","none",7)
    return svg(w,h,"Fatemeh Sadat Chavoshi — animated developer workspace",b)

def nav_button(textlabel,c,w,kind):
    return svg(w,32,textlabel,card(.6,.6,w-1.2,30.8,"#121c29",7)+icon(kind,9,5,c,.66)+text(34,20.5,textlabel,12.4,c,600))

def skill_chip(x,y,label,c,active):
    w=len(label)*7.0+17
    return card(x,y,w,21,"#121f2d",5,stroke=("#46617d" if active else BORDER))+text(x+w/2,y+14,label,12,c,600,"middle"),w

def skills(t=0):
    w,h=960,230
    b=shell(w,h)+label(22,25,"skills / toolkit")
    for i,((ic,name,tags,_),c) in enumerate(zip(STACK,[CYAN,LAV,MINT,BLUE,CYAN])):
        y=40+i*36
        pulse=(1+sin(2*pi*(t-i*.2)))/2
        b+=card(18,y,924,32,"#141f2c",7)
        b+=rect(22,y+4,26,24,"#1b2d41","none",5)+icon(ic,25,y+6,c,.65)
        b+=text(59,y+21,name,14.5,INK,600)
        pos=259
        for j,tag in enumerate(tags):
            active=(int(t*17)+i)%len(tags)==j
            piece,tw=skill_chip(pos,y+5,tag,c,active);b+=piece;pos+=tw+6
        b+=f'<rect x="18" y="{y+7}" width="2.5" height="18" rx="1" fill="{c}" opacity="{.25+.75*pulse:.3f}"/>'
        b+=dot(930,y+16,3,c,f'opacity="{.2+.8*pulse:.3f}"')
    return svg(w,h,"Skills and toolkit — animated highlights",b)

def project_heading():
    return svg(960,40,"Public project portfolio",shell(960,40)+label(22,26,"projects / portfolio")+text(936,25,"10 PUBLIC PROJECTS",11.5,MUTED,600,"end",True))

def anim_icon(p,x,y,t,c,featured=False):
    name,title,desc,stack,ic,_,detail=p
    a=(1+sin(2*pi*t))/2
    out=rect(x,y,43,43,"#1b2b3d",BORDER,8)
    out+=rect(x,y,43,43,"none",c,8,extra=f'opacity="{.2+.7*a:.3f}"')
    if name=="roll-a-ball-obstacle-challenge":
        bx=x+9+25*(1+sin(2*pi*t))/2;by=y+25-8*abs(cos(2*pi*t))
        out+=line(x+7,y+34,x+36,y+34,c,1.3)+dot(bx,by,5.6,c)+dot(bx-1.6,by-1.7,1.2,INK)
    elif name=="the-lightkeepers":
        out+=rect(x+17,y+15,11,15,c,"none",2,extra=f'opacity="{.35+.65*a:.3f}"')+spark(x+6,y+7,1.6,LAV,.25+.75*a)+spark(x+31,y+25,1.2,CYAN,1-.6*a)
    elif name in ("tcp-fairness-rtt-analysis","sdn-link-aggregation","bgp-path-vector-routing-sdn"):
        out+=icon(ic,x+7,y+7,c,.9)
        px=x+8+26*(t%1);out+=dot(px,y+33,2.7,c)
    elif name=="stm32-thermal-protection-system":
        out+=icon(ic,x+7,y+7,c,.9)+rect(x+18,y+20,7,9,"none",c,1)+rect(x+20,y+25-4*a,3,3+4*a,c,"none",1)
    elif name=="cat-dog-svm-classifier":
        out+=icon(ic,x+7,y+7,c,.9)+line(x+7,y+8+26*(t%1),x+35,y+8+26*(t%1),c,1.2,extra='opacity=".75"')
    elif name=="ThesisHub_CLI_API_Final":
        out+=icon(ic,x+7,y+7,c,.9)
        if int(t*4)%2==0:out+=f'<path d="M{x+20} {y+22}l4 4 8-9" stroke="{c}" stroke-width="1.5" fill="none" stroke-linecap="round"/>'
    elif name=="matra":
        out+=icon("book",x+7,y+7,c,.9)+line(x+8,y+8+24*t,x+35,y+8+24*t,c,1.25,extra='opacity=".75"')
    elif name=="reqlang":
        out+=icon("terminal",x+7,y+7,c,.9)
        if int(t*4)%2==0:out+=rect(x+27,y+26,5,5,c)
    else:out+=icon(ic,x+7,y+7,c,.9)
    return out

def project(p,t=0,featured=False):
    name,title,desc,stack,ic,_,detail=p
    index=PROJECTS.index(p)
    c=[CYAN,LAV,MINT,BLUE][index%4]
    w,h=(465,145) if featured else (465,94)
    b=shell(w,h)
    if featured:
        b+=rect(1,1,w-2,h-2,"url(#grid)","none",13)
        b+=anim_icon(p,16,16,t,c,True)
        b+=text(73,35,title,24,INK,700)
        b+=text(73,55,desc,13.4,MUTED,500)
        if name=="matra":b+=text(18,83,"PDF annotation  ·  Study tracking  ·  Supervisor review",12.4,MUTED)
        else:b+=text(18,83,"Interpreter  ·  Dependencies  ·  Acceptance criteria",12.4,MUTED)
        b+=line(18,98,447,98,BORDER)
        b+=text(18,123,stack,13,c,600)+icon("link",416,107,c,.8)
        length=35+34*(1+sin(2*pi*t))/2
        b+=line(15,4,15+length,4,c,2)
    else:
        b+=anim_icon(p,12,12,t,c)
        b+=text(67,29,title,17.5,INK,700)+text(67,48,desc,12.8,MUTED)
        b+=line(15,61,450,61,BORDER)
        b+=text(15,80,stack,12.5,c,600)+icon("link",421,65,c,.73)
    return svg(w,h,title,b)

def save_static():
    store("hero.svg",hero(.15));store("skills.svg",skills(.2));store("projects-heading.svg",project_heading())
    for p in PROJECTS:store(p[0]+".svg",project(p,.18,p[0] in ("matra","reqlang")))
    for n,lab,c,w,ic in [("nav-skills","Skills",CYAN,110,"code"),("nav-projects","Projects",BLUE,126,"folder"),("nav-activity","Activity",LAV,124,"graph"),("linkedin","LinkedIn",BLUE,126,"link"),("telegram","Telegram",CYAN,126,"link")]:
        store(n+".svg",nav_button(lab,c,w,ic))
if __name__=="__main__":save_static()

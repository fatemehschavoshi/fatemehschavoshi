"""MATRA-inspired personal developer dashboard: cohesive navy surfaces and floating project tiles."""
import sys
from pathlib import Path
from html import escape
from base64 import b64encode
from functools import lru_cache
from math import sin,cos,pi
from navy_design import ROOT, ASSETS, PROJECTS, STACK, icon, text, rect, line, dot, chip, spark
DASH=ASSETS/"dashboard"
BG="#101d30"; SURFACE="#142538"; PANEL="#1a2b3d"; BORDER="#344a60"
INK="#f0f5fb"; MUTED="#aebfd1"; TEAL="#72e0cf"; BLUE="#91baff"; MINT="#9ae2bc"; AMBER="#efc17f"; ROSE="#ebaabb"

def svg(w,h,title,b):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title,quote=True)}"><title>{escape(title)}</title><defs>
<linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#142333"/><stop offset=".62" stop-color="#15263b"/><stop offset="1" stop-color="#142e39"/></linearGradient>
<linearGradient id="tile" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#22354a"/><stop offset="1" stop-color="#192b3d"/></linearGradient>
<linearGradient id="accent"><stop stop-color="#92c9f9"/><stop offset="1" stop-color="#72e0cf"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#172a3b" stop-opacity=".95"/><stop offset=".21" stop-color="#172a3b" stop-opacity="0"/><stop offset=".79" stop-color="#172a3b" stop-opacity="0"/><stop offset="1" stop-color="#172a3b" stop-opacity=".95"/></linearGradient>
<radialGradient id="aura"><stop stop-color="#366e9b" stop-opacity=".36"/><stop offset="1" stop-color="#366e9b" stop-opacity="0"/></radialGradient>
<radialGradient id="aura2"><stop stop-color="#1c918f" stop-opacity=".23"/><stop offset="1" stop-color="#1c918f" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" stroke="#aacfff" stroke-opacity=".04" fill="none"/></pattern>
</defs>{b}</svg>'''
def shell(w,h):
    return rect(.5,.5,w-1,h-1,"url(#surface)",BORDER,17)
def card(x,y,w,h,fill="url(#tile)",r=12):
    return rect(x,y,w,h,fill,BORDER,r)
def title_line(x,y,title,desc=None):
    out=text(x,y,title,22,INK,700)
    if desc: out+=text(x,y+21,desc,13,MUTED)
    return out
def store(name,s):
    p=DASH/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding="utf-8")
@lru_cache(maxsize=1)
def portrait():
    return b64encode((ASSETS/"navy"/"portrait.png").read_bytes()).decode()

def hero(t=0):
    w,h=960,295
    b=shell(w,h)+rect(1,1,w-2,h-2,"url(#grid)","none",17)
    b+='<ellipse cx="134" cy="156" rx="200" ry="156" fill="url(#aura)"/><ellipse cx="828" cy="182" rx="214" ry="168" fill="url(#aura2)"/>'
    # Full dashboard surface, with small window controls and a stable role label.
    b+=card(20,15,920,33,"#1b2a3c",8)
    for i,c in enumerate([ROSE,AMBER,TEAL]):b+=dot(34+i*13,31,3.4,c)
    b+=text(79,36,"fatemehschavoshi / workspace",12.5,MUTED,600,mono=True)
    b+=text(924,36,"COMPUTER SCIENCE",11.5,TEAL,600,"end",True)
    # GIF portrait: gentle hover motion and independently twinkling corner stars.
    b+=card(23,69,177,190,"#0d1a2d",13)
    b+=f'<clipPath id="portrait2"><rect x="29" y="75" width="165" height="178" rx="9"/></clipPath><g clip-path="url(#portrait2)"><rect x="29" y="75" width="165" height="178" fill="#081323"/><image x="29" y="{75+3.5*sin(2*pi*t):.2f}" width="165" height="178" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{portrait()}"/></g>'
    for i,(x,y) in enumerate([(36,81),(172,82),(176,232)]):
        b+=spark(x,y,2.3,TEAL if i%2==0 else BLUE,.2+.8*(1+sin(2*pi*(t*2+i*.23)))/2)
    # Prominent identity zone - stable, generous space and two color accents.
    b+=text(224,89,"Hi, I’m",16.5,TEAL,600)
    b+=text(220,134,"Fatemeh Sadat",39,INK,700)
    b+=text(219,181,"Chavoshi",49,"url(#accent)",700)
    b+=text(224,210,"Computer Science Student",19.5,INK,500)
    b+=text(224,235,"Software · AI · Networks · Embedded · Games",13,MUTED)
    # Compact terminal command: genuinely animated typing, no fabricated commit data.
    b+=card(220,249,430,28,"#102237",6)
    commands=["$ ls ~/projects","$ python reqlang --help","$ dotnet --version","$ git log --oneline"]
    j=min(3,int(4*t));local=(t*4)%1
    command=commands[j];n=min(len(command),int(3+local*len(command)*1.9))
    b+=text(231,267,command[:n],12.5,TEAL,600,mono=True)
    if n<len(command) or int(t*16)%2==0:b+=rect(233+n*7.5,255,7,13,TEAL)
    # MATRA-inspired scrolling cards show actual projects in a clipped window.
    b+=text(680,69,"PROJECT WORKSPACE",12,BLUE,700,mono=True)
    b+=card(669,80,268,197,"#142635",12)
    b+='<clipPath id="tileviewport"><rect x="678" y="88" width="250" height="180" rx="8"/></clipPath><g clip-path="url(#tileviewport)">'
    tiles=[("book","MATRA","Web app · Razor Pages",TEAL),("terminal","ReqLang","DSL · Python",BLUE),("network","SDN & BGP","Network simulation",MINT),("game","Unity projects","Game development",AMBER),("chip","STM32","Embedded systems",ROSE)]
    period=62*len(tiles);offset=period*t
    for ii in range(len(tiles)*2+2):
        ic,name,detail,c=tiles[ii%len(tiles)]
        y=89+ii*62-offset
        if y>272 or y+57<88:continue
        b+=card(680,y,245,54,"url(#tile)",9)
        b+=rect(689,y+9,36,36,"#223d50","none",8)+icon(ic,693,y+13,c,.87)
        b+=text(735,y+23,name,15,INK,700)+text(735,y+41,detail,11.2,MUTED)
    b+='</g>'+rect(678,88,250,180,"url(#fade)","none",8)
    return svg(w,h,"Interactive-style animated personal dashboard header",b)
def nav_button(label,c,w,kind):
    b=card(.5,.5,w-1,36,"#203348",9)+icon(kind,10,7,c,.7)+text(39,23,label,12.8,c,600)
    return svg(w,37,label,b)
def skills(t=0):
    w,h=960,319
    b=shell(w,h)+title_line(24,34,"Skills & toolkit","Languages, tools and areas of exploration")
    titles=["Software","AI / ML","Networking","Embedded","Game development"]
    for i,((ic,_,tags,c),name) in enumerate(zip(STACK,titles)):
        y=65+i*48
        # Same blue-gray raised cards throughout the dashboard.
        active=(1+sin(2*pi*(t-i/5)))/2
        color=[TEAL,BLUE,MINT,AMBER,TEAL][i]
        b+=card(22,y,916,42,"#1b2e41",9)
        b+=rect(29,y+5,32,32,"#244052","none",7)+icon(ic,32,y+8,color,.8)
        b+=text(70,y+26,name,15.8,INK,600)
        pos=258
        for tag in tags:
            piece,tw=chip(pos,y+9,tag,color,12.4);b+=piece;pos+=tw+6
        b+=dot(919,y+21,3.3,color,f'opacity="{.25+.75*active:.3f}"')
    return svg(w,h,"Skills and toolkit",b)
def main_project(p,t=0):
    name,title,desc,stack,ic,_,detail=p
    c=TEAL if name=="matra" else BLUE
    w,h=465,196
    b=shell(w,h)
    b+=rect(1,1,w-2,h-2,"url(#grid)","none",17)
    b+=card(16,16,433,160,"url(#tile)",13)
    b+=rect(28,29,61,61,"#234357","none",11)+icon(ic,35,36,c,1.45)
    glow=.35+.65*(1+sin(2*pi*t))/2
    b+=rect(28,29,61,61,"none",c,11,extra=f'opacity="{glow:.3f}"')
    if name=="matra":
        sy=36+34*t;b+=line(35,sy,79,sy,c,1.5,extra='opacity=".6"')
    elif int(t*8)%2==0:b+=rect(63,68,6,7,c)
    b+=text(105,57,title,26,INK,700)+text(105,82,desc,14,MUTED,500)
    if name=="matra":
        b+=text(30,114,"PDF annotation · Study tracking · Supervisor review",13.2,MUTED)
    else:b+=text(30,114,"Requirements · Dependencies · Acceptance criteria",13.2,MUTED)
    b+=line(30,128,434,128,BORDER)
    b+=text(30,151,stack,13,c,600)+icon("link",408,133,c,.85)
    return svg(w,h,title,b)
def project(p,t=None):
    name,title,desc,stack,ic,c,detail=p
    w,h=465,115
    b=shell(w,h)+card(9,9,447,97,"url(#tile)",11)
    b+=rect(22,21,37,37,"#234052","none",9)
    if t is not None and name=="roll-a-ball-obstacle-challenge":
        x=29+22*(1+sin(2*pi*t))/2;y=41-6*abs(cos(2*pi*t))
        b+=line(27,49,55,49,c,1.2)+dot(x,y,5.4,c)+dot(x-1.6,y-1.8,1.4,INK)
    elif t is not None and name=="the-lightkeepers":
        glow=.4+.6*(1+sin(2*pi*t))/2;b+=rect(35,31,12,15,c,"none",3,extra=f'opacity="{glow:.3f}"')+spark(24,22,1.3,TEAL,glow)+spark(49,40,1.3,BLUE,glow)
    else:b+=icon(ic,25,24,c,.96)
    b+=text(73,37,title,18,INK,700)+text(73,58,desc,13.1,MUTED)
    b+=line(22,70,444,70,BORDER)
    b+=text(24,91,stack,13,c,600)+icon("link",414,75,c,.8)
    return svg(w,h,title,b)
def save_static():
    store("hero.svg",hero(.16));store("skills.svg",skills(.15))
    for p in PROJECTS:
        store(p[0]+".svg",main_project(p,.2) if p[0] in ("matra","reqlang") else project(p,.23) if p[0] in ("roll-a-ball-obstacle-challenge","the-lightkeepers") else project(p))
    for name,label,c,w,ic in [("nav-skills","Skills",TEAL,114,"code"),("nav-projects","Projects",BLUE,130,"folder"),("nav-activity","Activity",MINT,130,"graph"),("linkedin","LinkedIn",BLUE,132,"link"),("telegram","Telegram",TEAL,132,"link")]:
        store(name+".svg",nav_button(label,c,w,ic))
if __name__=="__main__":save_static()

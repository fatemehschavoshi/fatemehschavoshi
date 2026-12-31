"""Animated, original pixel-cosmos graphics. SVG frames with embedded avatar."""
from design import *
from math import sin, cos, pi
from functools import lru_cache

@lru_cache(maxsize=1)
def portrait_data():
    return b64encode((ASSETS/"pixel-avatar.png").read_bytes()).decode()

def luminous_star(x,y,t,c=CORAL,p=3,phase=0):
    pulse=(sin(2*pi*(t*2+phase))+1)/2
    opacity=.22+.78*pulse
    center=sprite("star",x,y,c,p)
    # Pixel steps and halo fade on independent phases.
    return f'<g opacity="{opacity:.3f}">{center}</g>'

def frame_svg(t=0):
    w,h=960,263
    b=shell(w,h)+step(2,2,w-4,h-4,"url(#grid)","none",8)
    # A warm, bright perimeter in the same palette as the portrait.
    b+=line(20,2,390,2,CORAL,2)+line(580,2,940,2,TEAL,2)
    b+=rect(10,11,940,31,"#312247","none")
    for i,c in enumerate([CORAL,LILAC,TEAL]):b+=rect(22+i*14,21,8,8,c,"none")
    b+=txt(76,31,"fatemehschavoshi · ~/profile",13,LILAC,600,mono=True)
    b+=txt(932,31,"CS STUDENT",12,TEAL,700,"end",True)
    # Portrait is a real raster from the generated pixel avatar, with floating motion.
    ax,ay=23,53
    b+=step(ax,ay,198,192,"#2d1b43","#7955a3",7,2)
    move=3*sin(2*pi*t)
    b+=f'<clipPath id="portrait-window"><rect x="30" y="60" width="184" height="178"/></clipPath>'
    b+=f'<g clip-path="url(#portrait-window)"><rect x="30" y="60" width="184" height="178" fill="#130d22"/><image x="30" y="{60+move:.2f}" width="184" height="178" preserveAspectRatio="xMidYMid slice" xlink:href="data:image/png;base64,{portrait_data()}"/><rect x="30" y="60" width="184" height="178" fill="url(#scan)"/></g>'
    glow=.38+.62*(1+sin(2*pi*t))/2
    for x,y in [(30,60),(208,60),(30,232),(208,232)]:b+=f'<rect x="{x}" y="{y}" width="6" height="6" fill="{TEAL}" opacity="{glow:.3f}"/>'
    # Sparkles frame the avatar, never cover the silhouette or readable content.
    for j,(x,y,p,c) in enumerate([(33,64,2,LILAC),(188,70,2,TEAL),(34,208,2,CORAL),(189,216,2,LILAC)]):
        b+=luminous_star(x,y,t,c,p,j*.18)
    b+=txt(246,79,"Hello, I'm",15,TEAL,600,mono=True)
    b+=txt(242,122,"Fatemeh Sadat",44,INK,700)
    b+=txt(242,166,"Chavoshi",48,CORAL,700)
    b+=txt(246,195,"Computer Science Student",20,"#dfd6fa",500)
    b+=line(247,208,701,208,"#554477")
    # A changing shell command paired with a gentle blinking cursor.
    lines=["$ exploring software engineering","$ learning AI & machine learning","$ experimenting with computer networks","$ building embedded systems"]
    idx=min(3,int(t*4))
    local=(t*4)%1
    phrase=lines[idx]
    n=min(len(phrase),int(4+local*len(phrase)*1.75))
    typed=phrase[:n]
    b+=txt(246,233,typed,14,TEAL,500,mono=True)
    if int(t*16)%2==0 or n<len(phrase):
        b+=rect(246+8.45*len(typed)+3,221,8,14,TEAL,"none")
    # Right-side pixel constellation and softly moving comet, away from the name.
    b+=f'<g opacity=".32"><path d="M787 82 847 111 900 81M847 111 876 170 919 199M847 111 771 166 806 215" stroke="{LILAC}" stroke-width="1.2" stroke-dasharray="3 5" fill="none"/></g>'
    stars=[(769,73,2,TEAL),(828,95,4,CORAL),(886,70,2,LILAC),(866,157,3,TEAL),(902,189,3,CORAL),(759,154,3,LILAC),(793,204,2,TEAL),(912,124,2,LILAC)]
    for i,(x,y,p,c) in enumerate(stars):b+=luminous_star(x,y,t,c,p,i*.123)
    rng=random.Random(11)
    for i in range(15):
        x=rng.randrange(735,930,4);y=rng.randrange(54,247,4)
        a=.12+.65*((sin(2*pi*(t*2+i*.23))+1)/2)
        b+=f'<rect x="{x}" y="{y}" width="3" height="3" fill="{rng.choice([TEAL,LILAC,CORAL])}" opacity="{a:.3f}"/>'
    # Trail repeats at both ends of the loop outside the visible central arc.
    comet=t*2%1
    if .06<comet<.94:
        cx=926-172*comet;cy=57+153*comet
        for i in range(6):
            a=(1-i/6)*min(1,(comet-.06)*9,(.94-comet)*9)
            b+=f'<rect x="{cx+i*7:.1f}" y="{cy-i*6:.1f}" width="{5 if i==0 else 3}" height="{5 if i==0 else 3}" fill="{TEAL}" opacity="{a:.3f}"/>'
    return svg(w,h,"Fatemeh Sadat Chavoshi – animated pixel portrait",b)

def toolkit_frame(t=0):
    w,h=960,242
    b=shell(w,h)+step(2,2,w-4,h-4,"url(#grid)","none",8)
    b+=label(25,33,"~/toolkit")
    b+=txt(932,33,"LANGUAGES & TOOLS",11,MUTED,600,"end",True)
    specs=[
      ("terminal","Software development",["Python","C#","JavaScript","ASP.NET Core","Flask","Git"],TEAL),
      ("brain","AI & machine learning",["Scikit-learn","SVM","HOG","Model evaluation"],CORAL),
      ("net","Computer networks",["Mininet","Ryu","OpenFlow","OVS","TCP / BGP","OSPF"],LILAC),
      ("chip","Embedded systems",["STM32","C","ARM Cortex-M","Fault detection"],"#83bcff"),
    ]
    for i,(sp,title,tags,c) in enumerate(specs):
        x=23+(i%2)*464;y=47+(i//2)*92
        pulse=.27+.73*((sin(2*pi*(t-i*.25))+1)/2)
        b+=step(x,y,449,82,"#1a1531","#554477",5)
        b+=f'<rect x="{x+2}" y="{y+9}" width="3" height="64" fill="{c}" opacity="{pulse:.3f}"/>'
        b+=step(x+12,y+14,51,51,"#2c2045","#735a98",6)
        b+=sprite(sp,x+21,y+23,c,4)
        b+=txt(x+76,y+27,title,18,INK,700)
        px=x+76;py=y+40
        for tag in tags:
            tw=len(tag)*6.5+16
            if px+tw>x+436:px=x+76;py+=21
            b+=rect(px,py,tw,18,"#2c2342","#594773",2)
            b+=txt(px+8,py+12.5,tag,11,c,600)
            px+=tw+5
    return svg(w,h,"Animated toolkit with software, AI, network and embedded skills",b)

def featured_header():
    return svg(960,46,"Featured public work",shell(960,46)+label(25,29,"~/selected-work")+txt(934,29,"EXPLORE THE REPOSITORIES",11,MUTED,600,"end",True))

def project_v3(p):
    slug,title,domain,d1,d2,tags,kind,c=p
    w,h=470,148
    b=shell(w,h)+rect(3,9,4,h-18,c,"none")
    # A stronger icon and varied accent; use the full available card width for reading.
    b+=step(17,15,48,48,"#2c2045","#6d508d",5)+sprite(kind,25,23,c,4)
    b+=txt(78,28,domain,12,c,700,mono=True)+txt(77,51,title,18,INK,700)
    b+=line(18,68,450,68,"#47365e")
    b+=txt(18,88,d1,14,"#d0c6e9")+txt(18,107,d2,13,MUTED)
    x=18
    for tag in tags:
        tw=len(tag)*7+18
        b+=rect(x,119,tw,20,"#2e2343","#624e83",2)+txt(x+9,133,tag,11,c,600)
        x+=tw+6
    b+=txt(449,133,"OPEN >",12,c,700,"end",True)
    return svg(w,h,title,b)

V3_PROJECTS=[
 ("matra","MATRA","FULL-STACK","Scientific article study & review","PDF annotation, tracking and supervision",["ASP.NET Core","Razor Pages"],"code",TEAL),
 ("reqlang","ReqLang","LANGUAGE DESIGN","Requirements analysis and DSL interpreter","Dependencies, criteria and reporting",["Python","DSL"],"terminal",CORAL),
]+PROJECTS

def save_static():
    save("hero.svg",frame_svg(.095))
    save("tech.svg",toolkit_frame(.1))
    save("projects-heading.svg",featured_header())
    for p in V3_PROJECTS:save(p[0]+".svg",project_v3(p))

if __name__=="__main__":save_static()

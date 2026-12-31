"""Builds every SVG in assets/ and README.md. Standard library only.
   python scripts/build.py           # rebuild from scripts/data.json
   python scripts/build.py --fetch   # refresh public GitHub numbers first
All text is drawn as paths, so it looks identical on every device."""
import json, sys, os, math, random
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "scripts"
A = ROOT / "assets"
USER = "fatemehschavoshi"
G = json.loads((S / "glyphs.json").read_text(encoding="utf-8"))
AV = json.loads((S / "avatar.json").read_text(encoding="utf-8"))

BG, PANEL, EDGE = "#0c1324", "#111b31", "#233253"
INK, MUTED = "#e9eefb", "#93a5c9"
AQUA, BLUE, WINE, RED, VIOLET = "#52d6cc", "#7fa8ee", "#d4637f", "#8f2740", "#a48cec"
LANG = {"Python": BLUE, "C#": VIOLET, "JavaScript": AQUA, "C": WINE}


class Canvas:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.body, self.glyphs, self.css = [], {}, []

    def add(self, s):
        self.body.append(s)

    def width(self, s, size, f="r"):
        g = G[f]
        return sum(g["g"].get(c, g["g"]["?"])[0] for c in s) * size / g["upm"]

    def run(self, x, y, s, size=15, color=INK, f="r", anchor="start", limit=None):
        if limit and self.width(s, size, f) > limit:
            raise ValueError(f"Text too wide: {s}")
        g = G[f]
        x -= {"start": 0, "middle": .5, "end": 1}[anchor] * self.width(s, size, f)
        k, pos, uses = size / g["upm"], 0, []
        for c in s:
            c = c if c in g["g"] else "?"
            adv, d = g["g"][c]
            if d:
                key = f"{f}{ord(c)}"
                self.glyphs[key] = d
                uses.append(f'<use href="#{key}" x="{pos}"/>')
            pos += adv
        return f'<g fill="{color}" transform="translate({x:.2f} {y}) scale({k:.5f} {-k:.5f})">{"".join(uses)}</g>'

    def text(self, *a, **kw):
        self.add(self.run(*a, **kw))

    def rect(self, x, y, w, h, fill, r=0, stroke="none", extra=""):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>')

    def frame(self):
        self.rect(1, 1, self.w - 2, self.h - 2, BG, 14, EDGE)

    def save(self, name):
        defs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in self.glyphs.items())
        css = "".join(self.css)
        (A / name).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img">'
            f'<title>{self.title.replace("&", "&amp;")}</title><defs>{defs}</defs>'
            f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'{"".join(self.body)}</svg>', encoding="utf-8")


TWINKLE = ".tw{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.2}}"


def sparkle(c, x, y, r, color, delay):
    q = r * .22
    c.add(f'<path class="tw" style="animation-delay:-{delay}s" fill="{color}" d="M{x} {y-r}L{x+q} {y-q}L{x+r} {y}L{x+q} {y+q}L{x} {y+r}L{x-q} {y+q}L{x-r} {y}L{x-q} {y-q}Z"/>')


def title_bar(c, label):
    c.rect(2, 2, c.w - 4, 38, PANEL, 13)
    for i, col in enumerate([WINE, VIOLET, AQUA]):
        c.add(f'<circle cx="{24+i*18}" cy="21" r="5" fill="{col}"/>')
    c.text(c.w / 2, 26, label, 13, MUTED, "m", "middle")


def header():
    c = Canvas(850, 340, "Fatemeh Sadat Chavoshi, computer science student")
    c.frame()
    random.seed(7)
    for i in range(46):
        c.add(f'<circle class="tw" style="animation-delay:-{random.random()*3:.1f}s" cx="{random.randint(262,830)}" cy="{random.randint(18,252)}" r="{random.choice([.8,1,1.4])}" fill="{random.choice([INK,BLUE,AQUA,VIOLET])}" opacity=".7"/>')
    for x, y, r, col, d in [(794, 48, 9, AQUA, 0), (732, 92, 6, VIOLET, 1), (806, 176, 7, WINE, 2), (268, 38, 5, BLUE, .5)]:
        sparkle(c, x, y, r, col, d)
    # comets
    c.add(f'<linearGradient id="tail"><stop stop-color="{AQUA}" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>')
    for x, y, d in [(430, 14, 0), (640, 30, 3.5)]:
        c.add(f'<g transform="translate({x} {y}) rotate(24)"><g class="comet" style="animation-delay:{d}s"><rect width="70" height="1.8" rx="1" fill="url(#tail)"/><circle cx="70" cy=".9" r="2.2" fill="#fff"/></g></g>')
    # floating code symbols
    for x, y, s, col, d in [(696, 52, "</>", VIOLET, 0), (752, 140, "{ }", AQUA, 1.5), (708, 204, "=>", WINE, 3)]:
        c.add(f'<g class="float" style="animation-delay:-{d}s">' + c.run(x, y, s, 20, col, "m") + '</g>')
    # pixel portrait
    c.rect(28, 30, 212, 212, "#07101f", 14, VIOLET)
    c.add('<clipPath id="pc"><rect x="30" y="32" width="208" height="208" rx="12"/></clipPath><g clip-path="url(#pc)">')
    c.add('<g class="bob"><g transform="translate(30 36) scale(2.167)" shape-rendering="crispEdges">' + "".join(f'<path fill="{k}" d="{v}"/>' for k, v in AV.items()) + '</g></g>')
    c.add(f'<rect class="scan" x="30" y="32" width="208" height="3" fill="{AQUA}" opacity=".3"/></g>')
    c.text(270, 68, "Hi there, I’m", 17, AQUA, "s")
    c.text(268, 112, "Fatemeh Sadat", 40, INK, "h")
    c.add(f'<linearGradient id="nm" gradientUnits="userSpaceOnUse" x1="0" x2="420" spreadMethod="reflect"><stop stop-color="#e0718d"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{AQUA}"/></linearGradient>')
    c.text(268, 158, "Chavoshi", 40, "url(#nm)", "h")
    c.text(270, 190, "Computer Science Student", 17, INK, "s")
    # typing line
    lines = ["building software with Python and C#", "exploring AI, networks and embedded systems", "making games with Unity 6"]
    total = 12
    c.text(270, 224, ">", 15, WINE, "m")
    for i, s in enumerate(lines):
        w = c.width(s, 14, "m")
        a, b, e, f = i / 3, i / 3 + .14, i / 3 + .30, (i + 1) / 3
        pts = [(0, 0), (a, 0), (b, w), (e, w), (f - .001, 0), (1, 0)] if i else [(0, 0), (b, w), (e, w), (f - .001, 0), (1, 0)]
        kt = ";".join(f"{p[0]:.3f}" for p in pts)
        xs = ";".join(f"{p[1]:.1f}" for p in pts)
        op = "1;0" if i == 0 else ("0;1;0" if i == 1 else "0;1")
        opt = "0;0.333" if i == 0 else ("0;0.333;0.666" if i == 1 else "0;0.666")
        c.add(f'<clipPath id="t{i}"><rect x="288" y="208" width="{w if i==0 else 0:.1f}" height="24"><animate attributeName="width" dur="{total}s" repeatCount="indefinite" keyTimes="{kt}" values="{xs}"/></rect></clipPath>')
        c.add(f'<g clip-path="url(#t{i})" opacity="{1 if i==0 else 0}"><animate attributeName="opacity" calcMode="discrete" dur="{total}s" repeatCount="indefinite" keyTimes="{opt}" values="{op}"/>' + c.run(288, 224, s, 14, MUTED, "m") + '</g>')
    # scrolling project ribbon
    c.rect(2, 266, 846, 1, EDGE)
    c.add('<clipPath id="rb"><rect x="14" y="276" width="822" height="50"/></clipPath><g clip-path="url(#rb)"><g class="roll">')
    names = [("MATRA", AQUA), ("ReqLang", VIOLET), ("ThesisHub", BLUE), ("Cat vs Dog SVM", WINE), ("TCP Fairness", AQUA), ("SDN Aggregation", BLUE), ("BGP over SDN", VIOLET), ("STM32 Thermal", WINE), ("Roll-a-Ball", AQUA), ("The Lightkeepers", VIOLET)]
    widths = [c.width(n, 14, "s") + 48 for n, _ in names]
    loop = sum(w + 12 for w in widths)
    x = 16
    for n, col, w in [(n, col, w) for _ in range(2) for (n, col), w in zip(names, widths)]:
        c.rect(x, 284, w, 34, PANEL, 17, EDGE)
        c.add(f'<circle cx="{x+19:.1f}" cy="301" r="4" fill="{col}"/>')
        c.text(x + 31, 306, n, 14, INK, "s")
        x += w + 12
    c.add('</g></g>')
    c.css += [TWINKLE,
              ".float{animation:fl 5s ease-in-out infinite}@keyframes fl{50%{transform:translateY(-9px)}}",
              ".bob{animation:fl 6s ease-in-out infinite}",
              ".scan{animation:sc 5s linear infinite}@keyframes sc{to{transform:translateY(208px)}}",
              ".comet{opacity:0;animation:cm 7s linear infinite}@keyframes cm{0%{opacity:0;transform:translateX(0)}4%{opacity:1}18%{opacity:0;transform:translateX(230px)}100%{opacity:0;transform:translateX(230px)}}",
              f".roll{{animation:rl 40s linear infinite}}@keyframes rl{{to{{transform:translateX(-{loop:.1f}px)}}}}"]
    c.save("header.svg")


def about():
    c = Canvas(850, 232, "About Fatemeh: software, AI, networking, embedded systems and games")
    c.frame()
    title_bar(c, "about-me.py")
    rows = [("class", " Fatemeh:", ""), ("    studies ", "= ", '"Computer Science"'), ("    builds  ", "= ", '["web apps", "a requirements DSL", "games"]'),
            ("    explores", " = ", '["machine learning", "SDN", "embedded systems"]'), ("    status  ", "= ", '"always learning"')]
    for i, (a, b, s) in enumerate(rows):
        y = 74 + i * 33
        c.text(26, y, str(i + 1), 14, "#4b5d85", "m")
        x = 58
        parts = [(a, VIOLET if i == 0 else AQUA), (b, INK), (s, "#e58aa1")]
        c.add(f'<g class="ln" style="animation-delay:{i*.35}s">')
        for t, col in parts:
            if t:
                c.text(x, y, t, 15, col, "m")
                x += c.width(t, 15, "m")
        c.add('</g>')
    c.rect(x + 4, y - 14, 9, 18, AQUA, 1, extra='class="cur"')
    c.css += [".ln{animation:in .7s ease both}@keyframes in{from{opacity:0;transform:translateX(-10px)}}",
              ".cur{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}"]
    c.save("about.svg")


def stack():
    groups = [("Software", AQUA, ["Python", "C#", "JavaScript", "ASP.NET Core", "Razor Pages", "Flask", "Git"]),
              ("AI / ML", VIOLET, ["scikit-learn", "SVM", "HOG", "Logistic Regression", "Model evaluation"]),
              ("Networking", BLUE, ["Mininet", "Ryu", "OpenFlow", "Open vSwitch", "TCP", "BGP", "OSPF"]),
              ("Embedded", WINE, ["STM32", "C", "ARM Cortex-M", "Fault detection"]),
              ("Games", AQUA, ["Unity 6", "C#", "3D gameplay", "Physics", "UI"])]
    c = Canvas(850, 300, "Skills: software, AI and ML, networking, embedded systems and games")
    c.frame()
    title_bar(c, "toolkit")
    n = 0
    for i, (name, col, items) in enumerate(groups):
        y = 56 + i * 47
        c.rect(24, y + 6, 4, 22, col, 2)
        c.text(40, y + 22, name, 15, INK, "s")
        x = 160
        for t in items:
            w = c.width(t, 13, "s") + 26
            c.rect(x, y, w, 34, PANEL, 9, EDGE)
            c.rect(x, y, w, 34, "none", 9, col, f'class="gl" style="animation-delay:{n*.18:.2f}s"')
            c.text(x + w / 2, y + 22, t, 13, INK, "s", "middle")
            x += w + 10
            n += 1
        assert x <= 836, name
    c.css.append(".gl{opacity:0;animation:gl 6s ease-in-out infinite}@keyframes gl{8%{opacity:1}20%,100%{opacity:0}}")
    c.save("stack.svg")


def activity(data):
    days = data["calendar"]
    total = sum(d["count"] for d in days)
    active = sum(d["count"] > 0 for d in days)
    best = run = 0
    for d in days:
        run = run + 1 if d["count"] else 0
        best = max(best, run)
    c = Canvas(850, 404, "GitHub activity and language mix")
    c.frame()
    title_bar(c, "github activity")
    stats = [(total, "contributions", AQUA), (active, "active days", BLUE), (best, "day best streak", WINE), (data["repos"], "public repos", VIOLET), (data["stars"], "stars", AQUA)]
    for i, (v, label, col) in enumerate(stats):
        x = 20 + i * 163
        c.rect(x, 54, 155, 78, PANEL, 10, EDGE)
        c.text(x + 77.5, 92, f"{v:,}", 28, col, "h", "middle")
        c.text(x + 77.5, 117, label, 13, MUTED, "r", "middle")
    first = date.fromisoformat(days[0]["date"])
    origin = first - timedelta(days=(first.weekday() + 1) % 7)
    pal = ["#18233c", "#1f4560", "#27737f", "#3aa9a5", "#7ae7db"]
    seen, last = set(), -99
    for d in days:
        day = date.fromisoformat(d["date"])
        col, row = divmod((day - origin).days, 7)
        x, y = 56 + col * 14.4, 166 + row * 14.4
        c.rect(x, y, 11.4, 11.4, pal[d["level"]], 2.5, extra=f'class="w" style="animation-delay:{col*.07:.2f}s"')
        if (day.year, day.month) not in seen and col - last > 2 and col < 51:
            c.text(x, 156, day.strftime("%b"), 12, MUTED)
            seen.add((day.year, day.month))
            last = col
    for row, name in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        c.text(22, 176 + row * 14.4, name, 12, MUTED)
    langs = Counter(data["languages"])
    n = sum(langs.values()) or 1
    c.text(24, 300, "Language mix", 16, INK, "s")
    c.text(826, 300, "primary language of own public repos", 12, MUTED, "r", "end")
    c.add('<clipPath id="lg"><rect x="24" y="312" width="802" height="12" rx="6"/></clipPath><g clip-path="url(#lg)">')
    x = 24
    for name, k in langs.most_common():
        w = 802 * k / n
        c.rect(x, 312, w, 12, LANG.get(name, MUTED))
        x += w
    c.add('<rect class="shine" x="-60" y="312" width="60" height="12" fill="#fff" opacity=".35"/></g>')
    x = 24
    for name, k in langs.most_common(5):
        s = f"{name}  {100*k/n:.0f}%"
        c.add(f'<circle cx="{x+5}" cy="346" r="5" fill="{LANG.get(name, MUTED)}"/>')
        c.text(x + 17, 351, s, 13, INK)
        x += c.width(s, 13) + 48
    c.text(826, 385, "Updated " + data["stamp"], 12, MUTED, "r", "end")
    c.css += [".w{animation:wv 6s ease-in-out infinite}@keyframes wv{6%{opacity:.45}12%{opacity:1}}",
              ".shine{animation:sh 4s ease-in-out infinite}@keyframes sh{to{transform:translateX(920px)}}"]
    c.save("activity.svg")


PROJECTS = [
    ("matra", "MATRA", ["Scientific article study and review,", "with PDF annotation and tracking."], "ASP.NET Core · Razor Pages", AQUA, "book"),
    ("reqlang", "ReqLang", ["A DSL and interpreter for", "software requirements."], "Python · Language design", VIOLET, "code"),
    ("ThesisHub_CLI_API_Final", "ThesisHub", ["Thesis management web app and CLI,", "including defense scheduling."], "Python · Flask", BLUE, "book"),
    ("cat-dog-svm-classifier", "Cat vs Dog Classifier", ["Image classification with SVM and", "HOG features, tuned by grid search."], "Python · scikit-learn", WINE, "net"),
    ("tcp-fairness-rtt-analysis", "TCP Fairness & RTT", ["How flows share a bottleneck with", "equal and unequal RTT."], "Mininet · Ryu", AQUA, "bars"),
    ("sdn-link-aggregation", "SDN Link Aggregation", ["Multi-link throughput with OpenFlow", "SELECT groups and iperf3."], "OpenFlow · OVS", BLUE, "net"),
    ("bgp-path-vector-routing-sdn", "BGP over SDN", ["Path-vector routing with loop", "prevention and failover."], "Python · Ryu", VIOLET, "net"),
    ("stm32-thermal-protection-system", "STM32 Thermal Guard", ["Thermal protection and fault", "detection on a microcontroller."], "C · STM32 · ARM", WINE, "bars"),
    ("roll-a-ball-obstacle-challenge", "Roll-a-Ball", ["A 3D obstacle course with gates,", "collectibles and a maze."], "Unity 6 · C#", AQUA, "ball"),
    ("the-lightkeepers", "The Lightkeepers", ["An adventure-platformer about", "restoring light to islands."], "Unity 6 · C#", VIOLET, "star"),
]


def icon(c, kind, col):
    line = f'fill="none" stroke="{col}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "code":
        c.add(f'<g class="pl"><path {line} d="M355 33l-10 10 10 10M379 33l10 10-10 10M371 30l-8 26"/></g>')
    elif kind == "book":
        c.add(f'<g class="pl"><path {line} d="M367 34q-10-7-22-2v22q12-5 22 2q10-7 22-2V32q-12-5-22 2v22"/></g>')
    elif kind == "net":
        c.add(f'<path {line} class="dash" stroke-dasharray="5 6" d="M348 53L367 31L387 53Z"/>')
        for x, y in [(348, 53), (367, 31), (387, 53)]:
            c.add(f'<circle cx="{x}" cy="{y}" r="5" fill="{col}"/>')
    elif kind == "bars":
        for i, h in enumerate([16, 26, 20, 30]):
            c.rect(345 + i * 12, 56 - h, 7, h, col, 2, extra=f'class="bar" style="animation-delay:-{i*.4}s"')
    elif kind == "ball":
        c.add(f'<path {line} d="M340 56h52"/><g class="run"><circle cx="350" cy="45" r="9" {line}/><circle cx="350" cy="40" r="2" fill="{col}"/></g>')
    else:
        sparkle(c, 367, 43, 16, col, 0)
        sparkle(c, 388, 30, 6, col, 1.5)


def projects():
    for i, (slug, name, desc, tech, col, kind) in enumerate(PROJECTS):
        c = Canvas(416, 160, f"{name}: {' '.join(desc)}")
        c.frame()
        c.rect(20, 1, 70, 3, col, 1.5)
        icon(c, kind, col)
        c.text(20, 46, name, 20, INK, "h", limit=305)
        for j, s in enumerate(desc):
            c.text(20, 78 + j * 22, s, 14, MUTED, limit=378)
        c.add(f'<circle cx="25" cy="135" r="5" fill="{col}"/>')
        c.text(37, 140, tech, 13, INK, "s")
        c.rect(1, 1, 414, 158, "none", 14, col, f'class="trace" pathLength="100" stroke-dasharray="12 88" style="animation-delay:-{i*.7}s"')
        c.css += [TWINKLE, ".trace{animation:tr 8s linear infinite}@keyframes tr{to{stroke-dashoffset:-100}}",
                  ".pl{animation:pu 3s ease-in-out infinite}@keyframes pu{50%{opacity:.45}}",
                  ".dash{animation:ds 1.2s linear infinite}@keyframes ds{to{stroke-dashoffset:-22}}",
                  ".bar{transform-box:fill-box;transform-origin:bottom;animation:br 2s ease-in-out infinite}@keyframes br{50%{transform:scaleY(.45)}}",
                  ".run{animation:rn 3s ease-in-out infinite alternate}@keyframes rn{to{transform:translateX(32px)}}"]
        c.save(f"p-{slug}.svg")


def extras():
    c = Canvas(850, 96, "Featured projects")
    c.text(425, 58, "Featured projects", 24, INK, "h", "middle")
    for x, col, d in [(290, AQUA, 0), (560, VIOLET, 1.5)]:
        sparkle(c, x, 49, 9, col, d)
    c.css.append(TWINKLE)
    # heading sits in its own navy pill so it reads on light theme too
    c.body.insert(0, f'<rect x="255" y="24" width="340" height="50" rx="25" fill="{BG}" stroke="{EDGE}"/>')
    c.save("projects.svg")
    for slug, label, col in [("linkedin", "LinkedIn", BLUE), ("telegram", "Telegram", AQUA), ("repos", "All repositories", VIOLET)]:
        c = Canvas(200, 76, label)
        c.add('<g transform="translate(0 16)">')
        c.rect(1, 1, 198, 42, PANEL, 21, col)
        w = c.width(label, 15, "s")
        c.add(f'<circle class="tw" cx="{100-w/2-9:.1f}" cy="22" r="4" fill="{col}"/>')
        c.text(108, 27, label, 15, INK, "s", "middle")
        c.css.append(TWINKLE)
        c.add("</g>")
        c.save(f"l-{slug}.svg")
    c = Canvas(850, 120, "Thanks for visiting")
    c.frame()
    for i, (col, op) in enumerate([(RED, .55), (VIOLET, .35), (AQUA, .25)]):
        y = 80 + i * 9
        d = f"M-425 {y}" + "q106 -26 212 0t213 0" * 4 + "V118H-425Z"
        c.add(f'<clipPath id="f{i}"><rect x="2" y="2" width="846" height="116" rx="13"/></clipPath><g clip-path="url(#f{i})"><path class="wv" style="animation-duration:{9+i*3}s" fill="{col}" opacity="{op}" d="{d}"/></g>')
    c.text(425, 50, "Thanks for stopping by. Keep building.", 17, INK, "s", "middle")
    c.css.append(".wv{animation:mv 10s linear infinite}@keyframes mv{to{transform:translateX(425px)}}")
    c.save("footer.svg")


def readme():
    gh = f"https://github.com/{USER}"
    img = lambda n, alt, w="100%": f'<img src="./assets/{n}.svg" width="{w}" alt="{alt}">'
    p = lambda x: f"<p>{x}</p>"
    link = lambda url, n, alt: f'<a href="{url}">{img(n, alt, "150")}</a>'
    out = ['<div align="center">', "", p(img("header", "Fatemeh Sadat Chavoshi, computer science student")),
           p(" ".join([link("https://www.linkedin.com/in/fatemehschavoshi/", "l-linkedin", "LinkedIn"),
                       link("https://t.me/fatemehschavoshi", "l-telegram", "Telegram"),
                       link(f"{gh}?tab=repositories", "l-repos", "All repositories")])),
           p(img("about", "About me")), p(img("stack", "Toolkit")),
           p(f'<a href="{gh}">{img("activity", "GitHub activity")}</a>'), p(img("projects", "Featured projects"))]
    for i in range(0, len(PROJECTS), 2):
        out.append(p(" ".join(f'<a href="{gh}/{q[0]}">{img("p-"+q[0], q[1], "49%")}</a>' for q in PROJECTS[i:i+2])))
    out += [p(img("footer", "Thanks for visiting")), "", "</div>", ""]
    (ROOT / "README.md").write_text("\n".join(out), encoding="utf-8")


def fetch(data):
    from calendar_data import fetch_calendar
    def api(path):
        h = {"User-Agent": "profile-build", "Accept": "application/vnd.github+json"}
        if os.environ.get("GITHUB_TOKEN"):
            h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
        with urlopen(Request("https://api.github.com" + path, headers=h), timeout=30) as r:
            return json.load(r)
    user = api(f"/users/{USER}")
    own = [r for r in api(f"/users/{USER}/repos?type=owner&per_page=100") if not r["fork"] and r["name"].lower() != USER]
    now = datetime.now(timezone.utc)
    data.update(repos=user["public_repos"], stars=sum(r["stargazers_count"] for r in own),
                languages=dict(Counter(r["language"] for r in own if r["language"])),
                calendar=fetch_calendar(USER, now.date()), stamp=now.strftime("%Y-%m-%d"))
    (S / "data.json").write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    A.mkdir(exist_ok=True)
    data = json.loads((S / "data.json").read_text(encoding="utf-8"))
    if "--fetch" in sys.argv:
        fetch(data)
        activity(data)
    else:
        header(); about(); stack(); activity(data); projects(); extras(); readme()

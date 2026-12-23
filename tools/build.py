#!/usr/bin/env python3
"""Builds the Cao Far Can You Go? page: scene SVG is generated here so it can be previewed as a PNG."""
import math, random, re, sys
random.seed(7)
HERE = sys.argv[1] if len(sys.argv) > 1 else "."

ROAD = ("M340 236 L185 258 Q158 265 185 274 L315 296 Q342 303 315 312 L185 334 Q158 341 185 350 "
        "L315 372 Q342 379 315 388 L185 410 Q158 417 185 426 L250 440 Q268 445 268 452")
EXIT = ROAD + " L268 462 Q270 484 292 484 L620 484"

# light / dark pairs for the scene
C = {
 "sky1": ("#f9dfcf", "#1d2c45"), "sky2": ("#9ec6e3", "#070f1d"), "sky3": ("#d9e8f3", "#112038"),
 "sun": ("#fff6e8", "#eef3fa"),
 "far1": ("#bccfd6", "#223650"), "far2": ("#9db8bf", "#26404c"),
 "water1": ("#8fb8d3", "#16304d"), "water2": ("#5f8fb0", "#0c2139"),
 "fog": ("#ffffff", "#a9bfd3"),
 "hill1": ("#e6dccd", "#36394a"), "hill2": ("#cbbfae", "#23242f"),
 "hedge": ("#6f9c74", "#2e4a3d"), "hedge2": ("#93bb93", "#3f6150"), "hedge3": ("#b8d6b1", "#557a63"),
 "curb": ("#f1ece6", "#5b5a66"), "brick": ("#c46a5c", "#7a3f3a"), "brick2": ("#a9564a", "#5e302d"),
 "asphalt": ("#5c6573", "#262b36"), "walk": ("#e4ddd4", "#454856"),
 "cloud": ("#ffffff", "#2a3d5c"),
}
def var(k): return f"var(--s-{k})"

def css_vars():
    return ";".join(f"--s-{k}:light-dark({a},{b})" for k, (a, b) in C.items())

def subst(svg, dark=False):
    svg = re.sub(r'style="fill:light-dark\((#[0-9a-f]+),(#[0-9a-f]+)\)"', lambda m: f'fill="{m.group(2 if dark else 1)}"', svg)
    return re.sub(r"var\(--s-([a-z0-9]+)\)", lambda m: C[m.group(1)][1 if dark else 0], svg).replace("var(--acc)", "#c0362c")

ACC, ACC_D, ACC_L = "var(--acc)", "#8e2a22", "#e2654f"

def bridge():
    o = []
    # side spans and main cable
    hang = []
    for x in range(139, 362, 9):
        s = (x - 127) / 240
        y = 62 + 344 * s * (1 - s)
        if y < 155: hang.append(f'<path d="M{x} 156 V{y:.1f}"/>')
    for x in range(10, 120, 10):
        s = (x + 10) / 137; y = 150 - (150 - 62) * s**1.6
        hang.append(f'<path d="M{x} 156 V{y:.1f}"/>')
    for x in range(380, 500, 10):
        s = (510 - x) / 143; y = 150 - (150 - 62) * s**1.6
        hang.append(f'<path d="M{x} 156 V{y:.1f}"/>')
    o.append(f'<g stroke="{ACC}" stroke-width=".8" opacity=".75">{"".join(hang)}</g>')
    o.append(f'<path d="M-10 150 Q70 120 127 62 Q247 234 367 62 Q430 120 510 150" fill="none" stroke="{ACC}" stroke-width="2.6"/>')
    # towers: two legs each, light on left face, shadow on right
    for tx in (113, 353):
        for lx in (tx, tx + 18):
            o.append(f'<path d="M{lx} 174 L{lx+1.2} 58 H{lx+7.8} L{lx+9} 174Z" fill="{ACC}"/>')
            o.append(f'<path d="M{lx+5.5} 174 L{lx+5.5} 58 H{lx+7.8} L{lx+9} 174Z" fill="{ACC_D}"/>')
            o.append(f'<path d="M{lx+.4} 170 L{lx+1.4} 60" stroke="{ACC_L}" stroke-width="1"/>')
        for y in (66, 92, 120):
            o.append(f'<rect x="{tx}" y="{y}" width="27" height="4.5" fill="{ACC}"/><rect x="{tx}" y="{y+3}" width="27" height="1.5" fill="{ACC_D}"/>')
        o.append(f'<rect x="{tx-1}" y="55" width="11" height="4" fill="{ACC}"/><rect x="{tx+17}" y="55" width="11" height="4" fill="{ACC}"/>')
    # deck with truss
    o.append(f'<rect x="-10" y="153" width="520" height="6" fill="{ACC}"/><rect x="-10" y="159" width="520" height="4" fill="{ACC_D}"/>')
    o.append('<path d="M-10 159 ' + " ".join(f"L{x} 163 L{x+5} 159" for x in range(-10, 510, 10)) + f'" fill="none" stroke="{ACC}" stroke-width=".7"/>')
    return "".join(o)

def mix(a, b, k):
    pa = [int(a[i:i+2], 16) for i in (1, 3, 5)]; pb = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x*(1-k)+y*k):02x}" for x, y in zip(pa, pb))
def ld(a, b): return f'style="fill:light-dark({a},{b})"'

def house(x, base, w, h, col, roof):
    colst = ld(col, mix(col, "#141c2e", .6))
    trim = ld("#ffffff", "#9aa6bb")
    t = base - h
    o = ['<g>']
    o.append(f'<ellipse cx="{x+w/2+4}" cy="{base+2}" rx="{w*.55}" ry="5" fill="#1b2433" opacity=".12" filter="url(#blur3)"/>')
    o.append(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" rx="3" {colst}/>')
    o.append(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" rx="3" fill="url(#facade)"/>')
    if roof == "gable":
        o.append(f'<path d="M{x-3} {t+1} Q{x+w/2} {t-19} {x+w+3} {t+1}Z" {colst}/><path d="M{x+w/2} {t-9} Q{x+w*.78} {t-6} {x+w+3} {t+1}H{x+w/2}Z" fill="#1b2433" opacity=".08"/>')
        o.append(f'<circle cx="{x+w/2}" cy="{t-5}" r="3.2" {trim}/>')
    o.append(f'<rect x="{x-3}" y="{t-1}" width="{w+6}" height="5" rx="2.5" {trim}/>')
    for bx in range(int(x)+2, int(x + w)-1, 6):
        o.append(f'<circle cx="{bx+1}" cy="{t+6}" r="1" {trim} opacity=".8"/>')
    bw = w * .46; bx = x + (w - bw) / 2
    o.append(f'<rect x="{bx}" y="{t+10}" width="{bw}" height="{h-28}" rx="2" fill="#ffffff" opacity=".22"/>')
    for row in (t + 14, t + 14 + (h - 33) / 2):
        rh = (h - 39) / 2
        for wx in (bx + 2, bx + bw / 2 - 3, bx + bw - 8):
            o.append(f'<rect x="{wx:.1f}" y="{row:.1f}" width="6" height="{rh:.1f}" rx="1.5" {ld("#56758e","#ffd27a")}/>'
                     f'<rect x="{wx+.6:.1f}" y="{row+.6:.1f}" width="2" height="{rh*.6:.1f}" rx="1" fill="#ffffff" opacity=".45"/>')
    o.append(f'<rect x="{x+3}" y="{base-14}" width="8" height="14" rx="3" {ld("#7f8fa8","#3b4458")}/><rect x="{x+1}" y="{base-2}" width="12" height="2" rx="1" {trim}/>')
    o.append(f'<rect x="{bx+2}" y="{base-12}" width="{bw-4}" height="12" rx="2" {trim} opacity=".8"/>')
    o.append(f'<rect x="{x+w*.74}" y="{t}" width="{w*.26}" height="{h}" rx="3" fill="#1b2433" opacity=".07"/>')
    o.append('</g>')
    return "".join(o)

def houses():
    cols = ["#d6e8ef", "#e7dcf0", "#f4dcdc", "#d8eadc", "#dde5f5", "#f3e6d3", "#cde0ec", "#e8efdc"]
    o = []; i = 0
    for base in (300, 378, 452):
        for x, w in ((2, 54), (60, 56), (378, 56), (438, 60)):
            h = 60 if base < 452 else 54
            if base == 452 and x == 60: x, w = 62, 50
            o.append(house(x, base, w, h, cols[i % len(cols)], "gable" if i % 3 == 0 else "flat")); i += 1
    for (tx, ty) in ((128, 318), (124, 396), (366, 322), (370, 398), (30, 236), (470, 238)):
        o.append(tree(tx, ty))
    return "".join(o)

def tree(tx, ty):
    return (f'<ellipse cx="{tx+5}" cy="{ty+1}" rx="11" ry="3" fill="#1b2433" opacity=".12" filter="url(#blur3)"/>'
            f'<path d="M{tx} {ty} V{ty-10}" stroke="#7a6556" stroke-width="2.5" stroke-linecap="round"/>'
            f'<circle cx="{tx}" cy="{ty-17}" r="11" fill="{var("hedge")}"/><circle cx="{tx-3}" cy="{ty-20}" r="7.5" fill="{var("hedge2")}"/><circle cx="{tx-5}" cy="{ty-23}" r="3.5" fill="{var("hedge3")}"/>')

def path_points(d, n):
    toks = re.findall(r"[MLQ]|-?\d+\.?\d*", d)
    pts = []; i = 0; cur = None; segs = []
    while i < len(toks):
        c = toks[i]; i += 1
        if c == "M": cur = (float(toks[i]), float(toks[i+1])); i += 2
        elif c == "L":
            p = (float(toks[i]), float(toks[i+1])); i += 2; segs.append(("L", cur, p)); cur = p
        elif c == "Q":
            q = (float(toks[i]), float(toks[i+1])); p = (float(toks[i+2]), float(toks[i+3])); i += 4
            segs.append(("Q", cur, q, p)); cur = p
    for s in segs:
        for k in range(n):
            t = k / n
            if s[0] == "L": a, b = s[1], s[2]; pts.append((a[0] + (b[0]-a[0])*t, a[1] + (b[1]-a[1])*t))
            else:
                a, q, b = s[1], s[2], s[3]
                pts.append(((1-t)**2*a[0] + 2*t*(1-t)*q[0] + t*t*b[0], (1-t)**2*a[1] + 2*t*(1-t)*q[1] + t*t*b[1]))
    return pts

def garden():
    pts = path_points(ROAD, 10)
    o = []
    for (x, y) in pts[::2]:
        for side in (-1, 1):
            ox = x + random.uniform(-6, 6); oy = y + side * random.uniform(15, 19); r = random.uniform(5, 7.5)
            o.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{r:.1f}" fill="{var("hedge2")}"/>'
                     f'<circle cx="{ox-1.5:.1f}" cy="{oy-2:.1f}" r="{r*.45:.1f}" fill="{var("hedge3")}" opacity=".8"/>')
    flowers = ["#f4a7bb", "#f9d4de", "#ffffff", "#f6c1a6", "#c9b8f0", "#fbe3a0"]
    for (x, y) in pts:
        for side in (-1, 1):
            if random.random() < .5:
                o.append(f'<circle cx="{x+random.uniform(-5,5):.1f}" cy="{y+side*random.uniform(13,20):.1f}" r="{random.uniform(1.5,2.4):.1f}" fill="{random.choice(flowers)}" opacity=".95"/>')
    return "".join(o)

def lamps():
    o = []
    for x in (36, 136, 368, 470):
        o.append(f'<circle cx="{x}" cy="426" r="9" fill="#ffe9b0" opacity=".35" filter="url(#blur3)"/>'
                 f'<path d="M{x} 456 V428" stroke="#5b6476" stroke-width="2" stroke-linecap="round"/><path d="M{x-4} 428 H{x+4} L{x+2} 421 H{x-2}Z" fill="#5b6476"/><circle cx="{x}" cy="426" r="2.2" fill="#fff1c4"/>')
    return "".join(o)

def clouds():
    o = []
    for cx, cy, s in ((150, 44, 1), (330, 30, .8), (450, 70, .7), (40, 30, .6)):
        o.append(f'<g opacity=".8" filter="url(#blur2)"><ellipse cx="{cx}" cy="{cy}" rx="{34*s}" ry="{9*s}" fill="{var("cloud")}"/><ellipse cx="{cx-12*s}" cy="{cy-6*s}" rx="{16*s}" ry="{9*s}" fill="{var("cloud")}"/><ellipse cx="{cx+10*s}" cy="{cy-8*s}" rx="{14*s}" ry="{10*s}" fill="{var("cloud")}"/></g>')
    return "".join(o)

def scene():
    return f'''
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("sky2")}"/><stop offset=".55" stop-color="{var("sky3")}"/><stop offset="1" stop-color="{var("sky1")}"/></linearGradient>
 <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("water1")}"/><stop offset="1" stop-color="{var("water2")}"/></linearGradient>
 <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("hill1")}"/><stop offset="1" stop-color="{var("hill2")}"/></linearGradient>
 <linearGradient id="facade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity=".35"/><stop offset=".6" stop-color="#ffffff" stop-opacity="0"/></linearGradient>
 <linearGradient id="brickg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("brick")}"/><stop offset="1" stop-color="{var("brick2")}"/></linearGradient>
 <radialGradient id="glow"><stop offset="0" stop-color="{var("sun")}" stop-opacity=".9"/><stop offset=".35" stop-color="{var("sun")}" stop-opacity=".45"/><stop offset="1" stop-color="{var("sun")}" stop-opacity="0"/></radialGradient>
 <linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("fog")}" stop-opacity="0"/><stop offset="1" stop-color="{var("fog")}" stop-opacity=".45"/></linearGradient>
 <filter id="blur2" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="2.5"/></filter>
 <filter id="blur3" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="3"/></filter>
 <filter id="blur6" x="-30%" y="-200%" width="160%" height="500%"><feGaussianBlur stdDeviation="6"/></filter>
 <clipPath id="frame"><rect width="500" height="520" rx="26"/></clipPath>
</defs>
<g clip-path="url(#frame)">
 <rect width="500" height="520" fill="url(#sky)"/>
 <circle cx="70" cy="104" r="90" fill="url(#glow)"/>
 <circle cx="70" cy="104" r="24" fill="{var("sun")}"/>
 {clouds()}
 <path d="M0 134 C50 108 110 104 170 124 C230 98 300 92 360 112 C[REDACTED-PAN] V180 H0Z" fill="{var("far1")}"/>
 <path d="M250 150 C310 126 380 122 430 136 C460 128 485 130 500 134 V180 H250Z" fill="{var("far2")}"/>
 <path d="M0 160 C60 146 120 144 190 156 V180 H0Z" fill="{var("far2")}" opacity=".8"/>
 <rect y="120" width="500" height="60" fill="url(#haze)"/>
 <rect y="166" width="500" height="80" fill="url(#water)"/>
 <g opacity=".22" filter="url(#blur2)"><rect x="113" y="172" width="27" height="40" fill="#c0362c"/><rect x="353" y="172" width="27" height="40" fill="#c0362c"/></g>
 <g stroke="#fff" stroke-opacity=".4" stroke-width="1.2" stroke-linecap="round"><path d="M30 186 H70"/><path d="M200 196 H250"/><path d="M400 184 H430"/><path d="M300 206 H340"/><path d="M90 212 H120"/><path d="M440 214 H470"/></g>
 {bridge()}
 <g fill="{var("fog")}" opacity=".7" filter="url(#blur6)"><ellipse cx="60" cy="176" rx="110" ry="10"/><ellipse cx="260" cy="182" rx="140" ry="9"/><ellipse cx="460" cy="176" rx="100" ry="11"/><ellipse cx="170" cy="194" rx="90" ry="7"/></g>
 <path d="M0 236 C110 212 390 210 500 230 V520 H0Z" fill="url(#hill)"/>
 <path d="M0 236 C110 212 390 210 500 230" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
 {houses()}
 <path d="{ROAD}" fill="none" stroke="#1b2433" stroke-opacity=".12" stroke-width="54" stroke-linecap="round" stroke-linejoin="round" transform="translate(3 4)" filter="url(#blur3)"/>
 <path d="{ROAD}" fill="none" stroke="{var("hedge")}" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
 {garden()}
 <path d="{ROAD}" fill="none" stroke="{var("curb")}" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"/>
 <path id="road" d="{ROAD}" fill="none" stroke="url(#brickg)" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="{ROAD}" fill="none" stroke="{var("brick2")}" stroke-width="22" stroke-dasharray="1 5" opacity=".45"/>
 <path d="{ROAD}" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" transform="translate(-3 -4)"/>
 <rect y="452" width="500" height="7" fill="{var("walk")}"/>
 <rect y="459" width="500" height="44" fill="{var("asphalt")}"/>
 <rect y="459" width="500" height="4" fill="#000" opacity=".08"/>
 <rect y="503" width="500" height="17" fill="{var("walk")}"/>
 <path d="M0 481 H500" stroke="#f4d27a" stroke-width="2" stroke-dasharray="14 10" stroke-linecap="round"/>
 <g fill="#fff" opacity=".75">{"".join(f'<rect x="{x}" y="462" width="5" height="16" rx="1"/>' for x in range(236, 300, 10))}</g>
 {lamps()}
 <path id="exit" d="{EXIT}" fill="none"/>
'''

CAR = f'''<g id="car">
 <ellipse cx="0" cy="1" rx="40" ry="6" fill="#1b2433" opacity=".3" filter="url(#blur2)"/>
 <g id="rock" transform-origin="0 0">
 <g transform="translate(0 -27)">
  <!-- tin cans on strings behind the car -->
  <g stroke="#8b93a3" stroke-width=".8" fill="none"><path d="M-37 18 Q-46 24 -52 24"/><path d="M-37 16 Q-48 19 -58 20"/></g>
  <rect x="-55" y="21" width="5" height="5" rx="1" fill="#d5dae2" stroke="#8b93a3" stroke-width=".5"/>
  <rect x="-61" y="17" width="5" height="5" rx="1" fill="#d5dae2" stroke="#8b93a3" stroke-width=".5"/>
  <!-- wheels -->
  <circle cx="-22" cy="24" r="4.2" fill="#2e2622"/><circle cx="22" cy="24" r="4.2" fill="#2e2622"/>
  <circle cx="-22" cy="24" r="1.5" fill="#8b93a3"/><circle cx="22" cy="24" r="1.5" fill="#8b93a3"/>
  <!-- Esther, long wavy hair and a cream cardigan -->
  <g transform="translate(-11 0)">
   <path d="M-8.5 -6 C-10 -1 -11 3 -9 7 C-10.5 10 -8 13 -6 12 L6 12 C8 13 10.5 10 9 7 C11 3 10 -1 8.5 -6 Z" fill="#3b2a24"/>
   <ellipse cx="0" cy="10" rx="7" ry="6" fill="#f3e6cc"/><path d="M-1.6 5 L0 12 L1.6 5" fill="#fff"/>
   <circle cx="0" cy="-3" r="7.6" fill="#f2cba9"/>
   <path d="M-7.8 -3.5 C-7 -11 7 -11 7.8 -3.5 C5 -7 1 -8 -1 -6.5 C-3 -8 -6 -7 -7.8 -3.5 Z" fill="#3b2a24"/>
   <circle cx="-2.6" cy="-2.4" r=".9" fill="#2e2622"/><circle cx="2.6" cy="-2.4" r=".9" fill="#2e2622"/>
   <path d="M-1.6 .6 Q0 1.8 1.6 .6" fill="none" stroke="#9c4b4b" stroke-width=".8" stroke-linecap="round"/>
   <circle cx="-4.6" cy=".2" r="1.3" fill="#f0a3a3" opacity=".6"/><circle cx="4.6" cy=".2" r="1.3" fill="#f0a3a3" opacity=".6"/>
  </g>
  <!-- Victor, glasses and a white shirt, waving -->
  <g transform="translate(11 0)">
   <path d="M5 8 L10 -2" stroke="#f2cba9" stroke-width="2" stroke-linecap="round"/><circle cx="10.4" cy="-2.8" r="1.6" fill="#f2cba9"/>
   <ellipse cx="0" cy="10" rx="7" ry="6" fill="#ffffff" stroke="#d7dbe2" stroke-width=".5"/><path d="M-1.5 5 L0 7.5 L1.5 5" fill="none" stroke="#c4cad4" stroke-width=".6"/>
   <circle cx="0" cy="-3" r="7.6" fill="#ecc19c"/>
   <path d="M-7.6 -4 C-7.4 -11.5 7.4 -11.5 7.6 -4 C6 -6.4 3 -7.2 0 -6.6 C-3 -7.4 -6 -6.6 -7.6 -4 Z" fill="#231c1a"/>
   <g fill="none" stroke="#2a2a2e" stroke-width=".8"><circle cx="-2.8" cy="-2.4" r="2.2"/><circle cx="2.8" cy="-2.4" r="2.2"/><path d="M-.6 -2.6 H.6"/></g>
   <circle cx="-2.8" cy="-2.4" r=".7" fill="#2e2622"/><circle cx="2.8" cy="-2.4" r=".7" fill="#2e2622"/>
   <path d="M-1.8 1 Q0 2.4 1.8 1" fill="none" stroke="#7a3d3d" stroke-width=".8" stroke-linecap="round"/>
  </g>
  <!-- car body: open sides with posts, red lower panel, cream roof -->
  <g fill="#7a4b2f">{"".join(f'<rect x="{x}" y="-13" width="2.4" height="20" rx=".8"/>' for x in (-36.5, -24, 22, 34.1))}</g>
  <rect x="-38" y="6" width="76" height="16" rx="3" fill="#b8372f" stroke="#5e1d19" stroke-width=".7"/>
  <path d="M-37 9 H37" stroke="#d9a441" stroke-width="1.1"/>
  <rect x="-34" y="11.5" width="68" height="7.5" rx="1.6" fill="#a33029"/>
  <path d="M0 13 c-1.6 -1.8 -4.2 -.4 -2.6 1.8 L0 17.2 L2.6 14.8 c1.6 -2.2 -1 -3.6 -2.6 -1.8z" fill="#fff4f0"/>
  <rect x="-42" y="-20" width="84" height="7.5" rx="3.5" fill="#f4e7cd" stroke="#c9b48c" stroke-width=".6"/>
  <rect x="-27" y="-25" width="54" height="5.5" rx="2" fill="#e3cfa6" stroke="#c9b48c" stroke-width=".5"/>
  <g fill="#a9d2e6">{"".join(f'<rect x="{x}" y="-24" width="3.4" height="3.2" rx=".6"/>' for x in range(-24, 25, 6))}</g>
  <circle cx="0" cy="-27" r="2.2" fill="#e2b84a" stroke="#8c6a1c" stroke-width=".5"/>
  <rect x="36" y="-2" width="3" height="4" rx="1" fill="#fff4c2" stroke="#c9a640" stroke-width=".4"/>
  <rect x="-39" y="0" width="2" height="3.4" rx=".8" fill="#e8636a"/>
  <path d="M-45 22 H45" stroke="#2e2622" stroke-width="1.6" stroke-linecap="round"/>
 </g>
 </g>
</g>'''

sc = scene()
open(f"{HERE}/preview.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc)}<g transform="translate(250 446) scale(1.35)">{CAR}</g></g></svg>')
open(f"{HERE}/preview-dark.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc, True)}</g></svg>')
tpl = open(f"{HERE}/template.html").read()
import time
open(f"{HERE}/index.html", "w").write(tpl.replace("questions.js?v=BUILD", "questions.js?v=" + str(int(time.time()))).replace("/*SCENEVARS*/", css_vars()).replace("<!--SCENE-->", sc).replace("<!--CAR-->", CAR))
print("built")

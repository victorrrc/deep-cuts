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
 "sky1": ("#fff3d9", "#1d2c45"), "sky2": ("#5aa9e6", "#070f1d"), "sky3": ("#b9def6", "#112038"),
 "sun": ("#fff8d6", "#eef3fa"),
 "far1": ("#b5d0c4", "#223650"), "far2": ("#8fb8a4", "#26404c"),
 "water1": ("#7cc3e6", "#16304d"), "water2": ("#3f8fbf", "#0c2139"),
 "fog": ("#ffffff", "#a9bfd3"),
 "hill1": ("#efe4cf", "#36394a"), "hill2": ("#d8c8ad", "#23242f"),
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
    deep = ld(mix(col, "#1b2433", .12), mix(col, "#141c2e", .7))
    trim = ld("#ffffff", "#9aa6bb")
    glass = ld("#5f7f98", "#ffd27a")
    t = base - h
    o = ['<g>']
    o.append(f'<ellipse cx="{x+w/2+4}" cy="{base+2}" rx="{w*.55}" ry="5" fill="#1b2433" opacity=".12" filter="url(#blur3)"/>')
    o.append(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" rx="2.5" {colst}/>')
    o.append(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" rx="2.5" fill="url(#facade)"/>')
    # thin siding lines
    o.append('<g stroke="#1b2433" stroke-opacity=".05" stroke-width=".6">' + "".join(f'<path d="M{x+1} {yy:.1f} H{x+w-1}"/>' for yy in [t+8+k*3.2 for k in range(int((h-10)/3.2))]) + '</g>')
    if roof == "gable":
        o.append(f'<path d="M{x-3} {t+1} L{x+w/2} {t-16} L{x+w+3} {t+1}Z" {colst}/><path d="M{x-3} {t+1} L{x+w/2} {t-16} L{x+w+3} {t+1}" fill="none" stroke="#fff" stroke-width="1.6" stroke-linejoin="round"/>')
        o.append(f'<path d="M{x+w/2} {t-16} L{x+w+3} {t+1} H{x+w/2}Z" fill="#1b2433" opacity=".08"/><circle cx="{x+w/2}" cy="{t-6}" r="3" {glass}/><circle cx="{x+w/2}" cy="{t-6}" r="3" fill="none" stroke="#fff" stroke-width="1"/>')
    # cornice with little brackets
    o.append(f'<rect x="{x-3}" y="{t-1}" width="{w+6}" height="4.5" rx="1.5" {trim}/><rect x="{x-3}" y="{t+3}" width="{w+6}" height="1.2" fill="#1b2433" opacity=".1"/>')
    for bx in range(int(x)+1, int(x + w)-1, 5):
        o.append(f'<rect x="{bx}" y="{t+3.5}" width="2" height="2.6" rx=".5" {trim}/>')
    # bay window column, a touch deeper than the wall
    bw = w * .5; bx = x + (w - bw) / 2
    o.append(f'<rect x="{bx}" y="{t+9}" width="{bw}" height="{h-24}" rx="1.5" {deep}/>')
    o.append(f'<rect x="{bx-1.5}" y="{t+9}" width="{bw+3}" height="2.4" rx="1" {trim}/><rect x="{bx-1.5}" y="{t+9+(h-24)/2-1}" width="{bw+3}" height="2" rx="1" {trim}/>')
    rh = (h - 24) / 2 - 6
    for row in (t + 13, t + 13 + (h - 24) / 2):
        for k, wx in enumerate((bx + 2.2, bx + bw / 2 - 3, bx + bw - 8.2)):
            o.append(f'<rect x="{wx-.9:.1f}" y="{row-.9:.1f}" width="7.8" height="{rh+1.8:.1f}" rx="1.4" {trim}/>'
                     f'<rect x="{wx:.1f}" y="{row:.1f}" width="6" height="{rh:.1f}" rx="1" {glass}/>'
                     f'<path d="M{wx:.1f} {row+rh*.45:.1f} H{wx+6:.1f}" stroke="#fff" stroke-width=".8"/>'
                     f'<rect x="{wx+.7:.1f}" y="{row+.7:.1f}" width="1.8" height="{rh*.35:.1f}" rx=".6" fill="#ffffff" opacity=".5"/>')
    # door with a little hood and steps
    o.append(f'<rect x="{x+3}" y="{base-15}" width="9" height="15" rx="3.5" {ld("#7f8fa8","#3b4458")}/><path d="M{x+1.5} {base-16} H{x+13.5}" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>')
    o.append(f'<rect x="{x+1}" y="{base-3}" width="13" height="1.6" rx=".6" {trim}/><rect x="{x}" y="{base-1.5}" width="15" height="1.6" rx=".6" {trim}/>')
    o.append(f'<rect x="{bx+1}" y="{base-11}" width="{bw-2}" height="11" rx="1.5" {trim} opacity=".85"/><g stroke="#1b2433" stroke-opacity=".12" stroke-width=".7">' + "".join(f'<path d="M{gx:.1f} {base-10} V{base-1}"/>' for gx in [bx+3+k*3 for k in range(int((bw-4)/3))]) + '</g>')
    o.append(f'<rect x="{x+w*.76}" y="{t}" width="{w*.24}" height="{h}" rx="2.5" fill="#1b2433" opacity=".06"/>')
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
    for cx, cy, s in ((190, 40, .9), (420, 58, .7)):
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
 <linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cf4a3c"/><stop offset="1" stop-color="#a8302a"/></linearGradient>
 <linearGradient id="roof" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fbf2df"/><stop offset="1" stop-color="#eadbbd"/></linearGradient>
 <linearGradient id="cabin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4b2f" stop-opacity=".35"/><stop offset="1" stop-color="#7a4b2f" stop-opacity=".08"/></linearGradient>
 <linearGradient id="sunwash" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff1c2" stop-opacity=".35"/><stop offset=".6" stop-color="#fff1c2" stop-opacity="0"/></linearGradient>
 <clipPath id="frame"><rect width="500" height="520" rx="26"/></clipPath>
</defs>
<g clip-path="url(#frame)">
 <rect width="500" height="520" fill="url(#sky)"/>
 <circle cx="70" cy="84" r="120" fill="url(#glow)"/>
 <g opacity=".35" stroke="{var("sun")}" stroke-width="6" stroke-linecap="round">{"".join(f'<path d="M{70+38*math.cos(a):.1f} {84+38*math.sin(a):.1f} L{70+58*math.cos(a):.1f} {84+58*math.sin(a):.1f}"/>' for a in [k*math.pi/6 for k in range(12)])}</g>
 <circle cx="70" cy="84" r="27" fill="{var("sun")}"/><circle cx="70" cy="84" r="20" fill="#ffffff" opacity=".55"/>
 {clouds()}
 <path d="M0 134 C50 108 110 104 170 124 C230 98 300 92 360 112 C410,100 455,108 500,118 V180 H0Z" fill="{var("far1")}"/>
 <path d="M250 150 C310 126 380 122 430 136 C460 128 485 130 500 134 V180 H250Z" fill="{var("far2")}"/>
 <path d="M0 160 C60 146 120 144 190 156 V180 H0Z" fill="{var("far2")}" opacity=".8"/>
 <rect y="120" width="500" height="60" fill="url(#haze)" opacity=".7"/>
 <rect y="166" width="500" height="80" fill="url(#water)"/>
 <g opacity=".22" filter="url(#blur2)"><rect x="113" y="172" width="27" height="40" fill="#c0362c"/><rect x="353" y="172" width="27" height="40" fill="#c0362c"/></g>
 <g stroke="#fff" stroke-opacity=".4" stroke-width="1.2" stroke-linecap="round"><path d="M30 186 H70"/><path d="M200 196 H250"/><path d="M400 184 H430"/><path d="M300 206 H340"/><path d="M90 212 H120"/><path d="M440 214 H470"/></g>
 {bridge()}
 <g fill="{var("fog")}" opacity=".55" filter="url(#blur6)"><ellipse cx="60" cy="176" rx="110" ry="10"/><ellipse cx="260" cy="182" rx="140" ry="9"/><ellipse cx="460" cy="176" rx="100" ry="11"/><ellipse cx="170" cy="194" rx="90" ry="7"/></g>
 <path d="M0 236 C110 212 390 210 500 230 V520 H0Z" fill="url(#hill)"/>
 <path d="M0 236 C110 212 390 210 500 230" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="2"/>
 <rect y="210" width="500" height="310" fill="url(#sunwash)"/>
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

CAR = f"""<g id="car">
 <ellipse cx="0" cy="1" rx="42" ry="6" fill="#1b2433" opacity=".3" filter="url(#blur2)"/>
 <g id="rock">
 <g transform="translate(0 -27)">
  <!-- tin cans on strings behind the car -->
  <g stroke="#8b93a3" stroke-width=".8" fill="none"><path d="M-37 18 Q-46 24 -52 24"/><path d="M-37 16 Q-48 19 -58 20"/></g>
  <rect x="-55" y="21" width="5" height="5" rx="1" fill="#d5dae2" stroke="#8b93a3" stroke-width=".5"/>
  <rect x="-61" y="17" width="5" height="5" rx="1" fill="#d5dae2" stroke="#8b93a3" stroke-width=".5"/>
  <!-- wheels -->
  <circle cx="-22" cy="24" r="4.4" fill="#2e2622"/><circle cx="22" cy="24" r="4.4" fill="#2e2622"/>
  <circle cx="-22" cy="24" r="1.7" fill="#b9bec8"/><circle cx="22" cy="24" r="1.7" fill="#b9bec8"/>
  <!-- inside of the car, a little darker so the riders stand out -->
  <rect x="-36" y="-26" width="72" height="34" fill="#efe3cc"/>
  <rect x="-36" y="-26" width="72" height="34" fill="url(#cabin)"/>
  <!-- chibi Esther: sticker style, even dark brown outline, long wavy brown hair with a side part, big brown eyes, wedding dress, veil and bouquet -->
  <g transform="translate(-11 -3)" stroke-linejoin="round" stroke-linecap="round">
   <path d="M-3 -13 C-14 -10 -17.5 2 -15.5 15 L15.5 15 C17.5 2 14 -10 3 -13 Z" fill="#ffffff" opacity=".7"/>
   <path d="M-10.6 -6 C-13.6 -1 -14.4 4 -13 7.6 C-14.6 9.6 -13.6 12 -12.4 13 C-13 15 -11 16.4 -8.6 15.6 L8.6 15.6 C11 16.4 13 15 12.4 13 C13.6 12 14.6 9.6 13 7.6 C14.4 4 13.6 -1 10.6 -6 Z" fill="#5a382b" stroke="#3b2418" stroke-width="1"/>
   <path d="M-12.4 5 Q-13.6 8 -11.6 10.4 M12.4 5 Q13.6 8 11.6 10.4 M-11 11.6 Q-12 13.4 -10.4 14.6 M11 11.6 Q12 13.4 10.4 14.6" fill="none" stroke="#7d4f3c" stroke-width=".8"/>
   <path d="M-7 9 Q0 6.6 7 9 L8.2 15.2 H-8.2Z" fill="#fffdf8" stroke="#3b2418" stroke-width=".9"/>
   <path d="M-5.4 9.6 Q-2.7 7.8 0 9.8 Q2.7 7.8 5.4 9.6" fill="none" stroke="#d9d0c1" stroke-width=".7"/>
   <ellipse cx="0" cy="-2.4" rx="9.7" ry="9.3" fill="#fde2cc" stroke="#3b2418" stroke-width="1"/>
   <path d="M-9 -4.6 Q0 -2 9 -4.6 L9 -6 Q0 -4.4 -9 -6Z" fill="#f2c4a6" opacity=".55"/>
   <path d="M3 -14.8 C-3 -15 -9.2 -11.6 -10.4 -4 C-10.6 -1.8 -10.4 .4 -9.8 1.6 C-8.6 -3.6 -5.4 -7 -1 -8.8 C1 -9.6 2.6 -11.4 3 -14.8 Z" fill="#5a382b" stroke="#3b2418" stroke-width="1"/>
   <path d="M3 -14.8 C7.4 -14.4 10.8 -10.6 10.6 -4.6 C10.6 -2.6 10.2 -1 9.8 .2 C9.2 -3.6 7.6 -7.2 5.2 -9.2 C4 -10.2 3.2 -12 3 -14.8 Z" fill="#5a382b" stroke="#3b2418" stroke-width="1"/>
   <path d="M-6.8 -10.4 Q-2.8 -13.8 1.6 -13.6" fill="none" stroke="#9a6a52" stroke-width="1.1"/><path d="M5.6 -12.6 Q8 -11 9 -8.4" fill="none" stroke="#9a6a52" stroke-width=".8"/>
   <g stroke="#bfb4a4" stroke-width=".4"><circle cx="-5.6" cy="-11.6" r="1.6" fill="#fff"/><circle cx="-2.4" cy="-13.2" r="1.6" fill="#fff"/><circle cx="1" cy="-13.9" r="1.6" fill="#fff"/><circle cx="4.6" cy="-13.4" r="1.6" fill="#fff"/></g>
   <circle cx="-2.4" cy="-13.2" r=".6" fill="#f2c94c"/><circle cx="4.6" cy="-13.4" r=".6" fill="#f2c94c"/>
   <path d="M-6.2 -4.4 Q-4 -5.8 -1.8 -4.8 M1.8 -4.8 Q4 -5.8 6.2 -4.4" fill="none" stroke="#5a382b" stroke-width="1.15"/>
   <ellipse cx="-3.9" cy="-.6" rx="2.05" ry="2.55" fill="#3b2418"/><ellipse cx="3.9" cy="-.6" rx="2.05" ry="2.55" fill="#3b2418"/>
   <ellipse cx="-3.9" cy="0" rx="1.35" ry="1.6" fill="#7a4a33"/><ellipse cx="3.9" cy="0" rx="1.35" ry="1.6" fill="#7a4a33"/>
   <circle cx="-3.2" cy="-1.5" r=".85" fill="#fff"/><circle cx="4.6" cy="-1.5" r=".85" fill="#fff"/><circle cx="-4.4" cy=".9" r=".38" fill="#fff"/><circle cx="3.4" cy=".9" r=".38" fill="#fff"/>
   <path d="M-6.2 -1.6 Q-3.9 -3.9 -1.6 -1.9 M1.6 -1.9 Q3.9 -3.9 6.2 -1.6" fill="none" stroke="#3b2418" stroke-width="1"/>
   <path d="M-1.4 3.4 Q0 4.6 1.4 3.4" fill="none" stroke="#8c3c3f" stroke-width=".9"/>
   <ellipse cx="-6.6" cy="2.4" rx="2.3" ry="1.3" fill="#f4a0a0" opacity=".7"/><ellipse cx="6.6" cy="2.4" rx="2.3" ry="1.3" fill="#f4a0a0" opacity=".7"/>
   <g transform="translate(-3 9.8)"><path d="M0 0 L-1 5 M0 0 L1.4 5" stroke="#6f9c74" stroke-width=".8"/>
    <g stroke="#3b2418" stroke-width=".5"><circle cx="-1.8" cy="-1" r="1.7" fill="#fff"/><circle cx="1.5" cy="-1.3" r="1.7" fill="#f9d4de"/><circle cx="0" cy="-2.9" r="1.6" fill="#fff4f0"/></g></g>
  </g>
  <!-- chibi Victor: sticker style, swept side-parted black hair, thick brows, rounded square black glasses, happy closed eyes, tux and bow tie -->
  <g transform="translate(11 -3)" stroke-linejoin="round" stroke-linecap="round">
   <path d="M6 10 Q10 4 11.5 -1" stroke="#262a33" stroke-width="2.8" fill="none"/><circle cx="11.9" cy="-3.2" r="1.9" fill="#fde2cc" stroke="#3b2418" stroke-width=".8"/>
   <path d="M-7.6 9 Q0 6.4 7.6 9 L8.6 15.2 H-8.6Z" fill="#2a2e38" stroke="#3b2418" stroke-width=".9"/>
   <path d="M-2.8 7.4 L0 13.4 L2.8 7.4 Q0 6.8 -2.8 7.4Z" fill="#ffffff"/>
   <path d="M-2.8 7.4 L-1 12 L-3.6 9.6Z M2.8 7.4 L1 12 L3.6 9.6Z" fill="#3c414e"/>
   <path d="M-2.4 7.9 L0 8.9 L-2.4 9.9Z M2.4 7.9 L0 8.9 L2.4 9.9Z" fill="#15171c"/><circle cx="0" cy="8.9" r=".65" fill="#15171c"/>
   <circle cx="-5" cy="10.6" r=".9" fill="#ffffff"/>
   <circle cx="-9.7" cy="-.8" r="1.9" fill="#fde2cc" stroke="#3b2418" stroke-width=".9"/><circle cx="9.7" cy="-.8" r="1.9" fill="#fde2cc" stroke="#3b2418" stroke-width=".9"/>
   <ellipse cx="0" cy="-2.4" rx="9.7" ry="9.3" fill="#fde2cc" stroke="#3b2418" stroke-width="1"/>
   <path d="M-9 -4.4 Q0 -1.6 9 -4.4 L9 -6 Q0 -4 -9 -6Z" fill="#f2c4a6" opacity=".55"/>
   <path d="M-10.8 -.6 C-12.6 -8.4 -9.8 -15.8 -2.2 -17.9 C5.8 -19.4 12.2 -14.6 11.4 -6.8 C11.2 -5.2 10.8 -3.8 10.2 -2.4 C9.6 -5.6 8.6 -7.6 7 -8.8 C5 -7.4 2.2 -6.6 -.6 -6.4 L-2.4 -4.6 L-3.8 -6.2 C-6.4 -5.4 -9 -3.2 -10.8 -.6 Z" fill="#23262e" stroke="#3b2418" stroke-width="1"/>
   <path d="M6 -17.2 Q4.4 -12.8 7 -8.8" fill="none" stroke="#121317" stroke-width=".9"/><path d="M-1 -6.4 Q3 -10.6 6 -16.6" fill="none" stroke="#3a3f4b" stroke-width=".7"/>
   <path d="M-6.4 -13.6 Q-1.6 -17 3.2 -16.4" fill="none" stroke="#5f6676" stroke-width="1.3"/><path d="M-7.6 -9.6 Q-5.2 -11.6 -2 -12" fill="none" stroke="#4a5060" stroke-width=".8"/>
   <path d="M-6.6 -5.6 Q-4.2 -6.9 -1.8 -6 M1.8 -6 Q4.2 -6.9 6.6 -5.6" fill="none" stroke="#1d1e22" stroke-width="1.6"/>
   <path d="M-5.6 -.6 Q-4.1 -2.4 -2.6 -.6 M2.6 -.6 Q4.1 -2.4 5.6 -.6" fill="none" stroke="#3b2418" stroke-width="1.05"/>
   <g fill="#ffffff" fill-opacity=".16" stroke="#1d1e22" stroke-width="1.3"><rect x="-7.7" y="-4.2" width="6.7" height="5.6" rx="2.3"/><rect x="1" y="-4.2" width="6.7" height="5.6" rx="2.3"/></g>
   <path d="M-1 -2.4 H1 M-7.7 -2.6 L-9.4 -3 M7.7 -2.6 L9.4 -3" stroke="#1d1e22" stroke-width="1.15" fill="none"/>
   <path d="M-1.7 3.6 Q0 5.1 1.7 3.6" fill="none" stroke="#7a3437" stroke-width=".95"/>
   <ellipse cx="-6.8" cy="3" rx="2.3" ry="1.3" fill="#f4a0a0" opacity=".7"/><ellipse cx="6.8" cy="3" rx="2.3" ry="1.3" fill="#f4a0a0" opacity=".7"/>
  </g>
  <!-- car body: open sides with posts, red lower panel, cream roof -->
  <g fill="#7a4b2f">{"".join(f'<rect x="{x}" y="-26" width="2.6" height="33" rx=".9"/>' for x in (-37, -24.5, 21.9, 34.4))}</g>
  <g fill="#9a6440">{"".join(f'<rect x="{x}" y="-26" width=".8" height="33"/>' for x in (-36.4, -23.9, 22.5, 35))}</g>
  <rect x="-38.5" y="6" width="77" height="16" rx="3" fill="url(#body)" stroke="#5e1d19" stroke-width=".7"/>
  <path d="M-37.5 9 H37.5" stroke="#e0b24e" stroke-width="1.2"/>
  <rect x="-34" y="11.5" width="68" height="7.5" rx="1.6" fill="#9e2c26"/>
  <path d="M-30 15.2 H-8 M8 15.2 H30" stroke="#e0b24e" stroke-width=".6" opacity=".8"/>
  <path d="M0 12.6 c-1.7 -1.9 -4.4 -.4 -2.7 1.9 L0 17.4 L2.7 14.5 c1.7 -2.3 -1 -3.8 -2.7 -1.9z" fill="#fff4f0"/>
  <rect x="-42.5" y="-33" width="85" height="8" rx="4" fill="url(#roof)" stroke="#c9b48c" stroke-width=".6"/>
  <rect x="-27" y="-38.5" width="54" height="6" rx="2" fill="#e8d6b0" stroke="#c9b48c" stroke-width=".5"/>
  <g fill="#a9d2e6">{"".join(f'<rect x="{x}" y="-37.4" width="3.4" height="3.6" rx=".6"/>' for x in range(-24, 25, 6))}</g>
  <g fill="#fff" opacity=".7">{"".join(f'<rect x="{x+.5}" y="-37" width="1" height="1.6" rx=".3"/>' for x in range(-24, 25, 6))}</g>
  <circle cx="0" cy="-40.4" r="2.4" fill="#e9c35a" stroke="#8c6a1c" stroke-width=".5"/><circle cx="-.7" cy="-41.1" r=".7" fill="#fff6d0"/>
  <rect x="36.6" y="-4" width="3.2" height="4.4" rx="1.1" fill="#fff4c2" stroke="#c9a640" stroke-width=".4"/>
  <rect x="-39.8" y="-2" width="2.2" height="3.6" rx=".8" fill="#e8636a"/>
  <path d="M-46 22 H46" stroke="#2e2622" stroke-width="1.7" stroke-linecap="round"/>
 </g>
 </g>
</g>"""

sc = scene()
open(f"{HERE}/preview.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc)}<g transform="translate(250 446) scale(1.35)">{CAR}</g></g></svg>')
open(f"{HERE}/preview-dark.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc, True)}</g></svg>')
tpl = open(f"{HERE}/template.html").read()
import time
open(f"{HERE}/index.html", "w").write(tpl.replace("questions.js?v=BUILD", "questions.js?v=" + str(int(time.time()))).replace("/*SCENEVARS*/", css_vars()).replace("<!--SCENE-->", sc).replace("<!--CAR-->", CAR))
print("built")

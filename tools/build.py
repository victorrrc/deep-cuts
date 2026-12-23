#!/usr/bin/env python3
"""Builds the Deep Cuts page: scene SVG is generated here so it can be previewed as a PNG."""
import math, random, re, sys
random.seed(7)
HERE = sys.argv[1] if len(sys.argv) > 1 else "."

ROAD = ("M340 236 L185 258 Q158 265 185 274 L315 296 Q342 303 315 312 L185 334 Q158 341 185 350 "
        "L315 372 Q342 379 315 388 L185 410 Q158 417 185 426 L250 440 Q268 445 268 452")
EXIT = ROAD + " L268 462 Q270 484 292 484 L620 484"

# light / dark pairs for the scene
C = {
 "sky1": ("#f6d0b4", "#1b2a3c"), "sky2": ("#b9d4e6", "#0a121d"),
 "sun": ("#fff4dc", "#e8eef4"),
 "far1": ("#b9c7c2", "#26384a"), "far2": ("#97aa9b", "#2d4040"),
 "water1": ("#8db1c6", "#183049"), "water2": ("#6a93ab", "#10243a"),
 "fog": ("#ffffff", "#9db2c4"),
 "hill1": ("#dcc8aa", "#3b3532"), "hill2": ("#c2a886", "#28221f"),
 "hedge": ("#567f43", "#2c4429"), "hedge2": ("#6f9a55", "#3a5634"),
 "curb": ("#e4dbd1", "#5a5450"), "brick": ("#a5493a", "#6f3328"), "brickline": ("#7f3428", "#4a201a"),
 "asphalt": ("#4b4c52", "#23252b"), "walk": ("#d8cfc4", "#4b4643"),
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
    colst = ld(col, mix(col, "#17202c", .62))
    t = base - h
    o = [f'<g>']
    o.append(f'<rect x="{x}" y="{t}" width="{w}" height="{h}" {colst}/>')
    if roof == "gable":
        o.append(f'<path d="M{x-3} {t} L{x+w/2} {t-16} L{x+w+3} {t}Z" {colst}/><path d="M{x+w/2} {t-16} L{x+w+3} {t}H{x+w/2}Z" fill="#000" opacity=".16"/>')
        o.append(f'<circle cx="{x+w/2}" cy="{t-7}" r="3" fill="#fff" opacity=".7"/>')
    # cornice with brackets
    o.append(f'<rect x="{x-3}" y="{t-1}" width="{w+6}" height="5" {ld("#ffffff","#8e98a4")}/><rect x="{x-3}" y="{t+3}" width="{w+6}" height="1.5" fill="#000" opacity=".2"/>')
    for bx in range(int(x), int(x + w), 7):
        o.append(f'<rect x="{bx+1}" y="{t+4}" width="2" height="3" fill="#fff" opacity=".7"/>')
    # bay window column
    bw = w * .46; bx = x + (w - bw) / 2
    o.append(f'<path d="M{bx} {t+10} H{bx+bw} V{base-17} H{bx}Z" fill="#fff" opacity=".22"/>')
    for row in (t + 14, t + 14 + (h - 33) / 2):
        rh = (h - 39) / 2
        for k, wx in enumerate((bx + 2, bx + bw / 2 - 3, bx + bw - 8)):
            o.append(f'<rect x="{wx:.1f}" y="{row:.1f}" width="6" height="{rh:.1f}" {ld("#3b5164","#f0c96e")}/>'
                     f'<rect x="{wx:.1f}" y="{row:.1f}" width="2" height="{rh:.1f}" fill="#fff" opacity=".35"/>')
    # door and steps
    o.append(f'<rect x="{x+3}" y="{base-14}" width="8" height="14" fill="#5a3a2e"/><rect x="{x+1}" y="{base-2}" width="12" height="2" fill="#fff" opacity=".6"/>')
    # garage
    o.append(f'<rect x="{bx+2}" y="{base-12}" width="{bw-4}" height="12" fill="#fff" opacity=".55"/>')
    # shadow plane on the right, light edge on the left
    o.append(f'<rect x="{x+w*.72}" y="{t}" width="{w*.28}" height="{h}" fill="#000" opacity=".13"/>')
    o.append(f'<rect x="{x}" y="{t}" width="1.5" height="{h}" fill="#fff" opacity=".4"/>')
    o.append(f'<rect x="{x}" y="{base}" width="{w}" height="3" fill="#000" opacity=".15"/>')
    o.append('</g>')
    return "".join(o)

def houses():
    cols = ["#e9c4a2", "#c9d6c4", "#e4b7b0", "#b9cddb", "#efdcae", "#d5c8e3", "#f0c9a0", "#bcd3c9"]
    o = []; i = 0
    for base in (300, 378, 452):
        for x, w in ((2, 54), (60, 56), (378, 56), (438, 60)):
            h = 60 if base < 452 else 54
            if base == 452 and x == 60: x, w = 62, 50
            o.append(house(x, base, w, h, cols[i % len(cols)], "gable" if i % 3 == 0 else "flat")); i += 1
    # street trees between the rows, light from the left
    for (tx, ty) in ((128, 318), (124, 396), (366, 322), (370, 398), (30, 232+2), (470, 236)):
        o.append(f'<path d="M{tx} {ty} V{ty-10}" stroke="#5b4636" stroke-width="2.5"/>'
                 f'<circle cx="{tx}" cy="{ty-16}" r="10" fill="{var("hedge")}"/><circle cx="{tx-3}" cy="{ty-19}" r="6" fill="{var("hedge2")}"/>')
    return "".join(o)

def path_points(d, n):
    """rough point sampler for the road (lines and quadratics only)"""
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
    for k, (x, y) in enumerate(pts[::2]):
        for side in (-1, 1):
            ox = x + random.uniform(-6, 6); oy = y + side * random.uniform(15, 19)
            o.append(f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{random.uniform(4,6.5):.1f}" fill="{var("hedge2")}"/>')
    flowers = ["#e8577a", "#f3a6bd", "#ffffff", "#e9425a", "#f6c64f"]
    for (x, y) in pts[::1]:
        for side in (-1, 1):
            if random.random() < .55:
                o.append(f'<circle cx="{x+random.uniform(-5,5):.1f}" cy="{y+side*random.uniform(13,20):.1f}" r="{random.uniform(1.4,2.4):.1f}" fill="{random.choice(flowers)}"/>')
    return "".join(o)

def lamps():
    o = []
    for x in (36, 136, 368, 470):
        o.append(f'<path d="M{x} 456 V428" stroke="#3a3a3f" stroke-width="2"/><path d="M{x-4} 428 H{x+4} L{x+2} 421 H{x-2}Z" fill="#3a3a3f"/><circle cx="{x}" cy="426" r="2.2" fill="#ffe9a8"/>')
    return "".join(o)

def scene():
    return f'''
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("sky2")}"/><stop offset="1" stop-color="{var("sky1")}"/></linearGradient>
 <linearGradient id="water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("water1")}"/><stop offset="1" stop-color="{var("water2")}"/></linearGradient>
 <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{var("hill1")}"/><stop offset="1" stop-color="{var("hill2")}"/></linearGradient>
 <clipPath id="frame"><rect width="500" height="520" rx="22"/></clipPath>
</defs>
<g clip-path="url(#frame)">
 <rect width="500" height="520" fill="url(#sky)"/>
 <circle cx="62" cy="96" r="30" fill="{var("sun")}" opacity=".9"/>
 <path d="M0 134 C50 108 110 104 170 124 C230 98 300 92 360 112 C410 98 460 104 500 116 V180 H0Z" fill="{var("far1")}"/>
 <path d="M250 150 C310 126 380 122 430 136 C460 128 485 130 500 134 V180 H250Z" fill="{var("far2")}"/>
 <path d="M0 160 C60 146 120 144 190 156 V180 H0Z" fill="{var("far2")}" opacity=".8"/>
 <rect y="166" width="500" height="80" fill="url(#water)"/>
 <g stroke="#fff" stroke-opacity=".35" stroke-width="1.2" stroke-linecap="round"><path d="M30 186 H70"/><path d="M200 196 H250"/><path d="M400 184 H430"/><path d="M300 206 H340"/><path d="M90 212 H120"/></g>
 {bridge()}
 <g fill="{var("fog")}" opacity=".55"><ellipse cx="60" cy="176" rx="90" ry="9"/><ellipse cx="250" cy="182" rx="120" ry="8"/><ellipse cx="450" cy="176" rx="90" ry="10"/><ellipse cx="170" cy="190" rx="70" ry="6"/></g>
 <path d="M0 236 C110 212 390 210 500 230 V520 H0Z" fill="url(#hill)"/>
 <path d="M0 236 C110 212 390 210 500 230" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="2"/>
 {houses()}
 <path d="{ROAD}" fill="none" stroke="{var("hedge")}" stroke-width="48" stroke-linecap="round" stroke-linejoin="round"/>
 {garden()}
 <path d="{ROAD}" fill="none" stroke="{var("curb")}" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"/>
 <path id="road" d="{ROAD}" fill="none" stroke="{var("brick")}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>
 <path d="{ROAD}" fill="none" stroke="{var("brickline")}" stroke-width="22" stroke-dasharray="1 5" opacity=".55"/>
 <rect y="452" width="500" height="7" fill="{var("walk")}"/>
 <rect y="459" width="500" height="44" fill="{var("asphalt")}"/>
 <rect y="503" width="500" height="17" fill="{var("walk")}"/>
 <path d="M0 481 H500" stroke="#f2c94c" stroke-width="2" stroke-dasharray="14 10"/>
 <g fill="#fff" opacity=".8">{"".join(f'<rect x="{x}" y="462" width="5" height="16"/>' for x in range(236, 300, 10))}</g>
 {lamps()}
 <path id="exit" d="{EXIT}" fill="none"/>
'''

CAR = '''<g id="car">
 <ellipse cx="2" cy="3" rx="18" ry="9" fill="#000" opacity=".25"/>
 <g id="cans" stroke="#6b6b70" stroke-width=".8"><path d="M-17 -3 L-30 -6"/><path d="M-17 3 L-30 6"/><path d="M-17 0 L-33 0"/>
  <rect x="-33" y="-8" width="4" height="4" rx="1" fill="#c8ccd2"/><rect x="-33" y="4" width="4" height="4" rx="1" fill="#c8ccd2"/><rect x="-37" y="-2" width="4" height="4" rx="1" fill="#c8ccd2"/></g>
 <rect x="-17" y="-8.5" width="34" height="17" rx="7" fill="#f7f2ea" stroke="#2c2622" stroke-width=".8"/>
 <rect x="-15" y="-8.5" width="30" height="3" rx="1.5" fill="#fff"/>
 <rect x="-17" y="4.5" width="34" height="4" rx="2" fill="#000" opacity=".1"/>
 <path d="M5 -6.5 Q9 0 5 6.5" fill="none" stroke="#9cc3d6" stroke-width="2.2"/>
 <rect x="-9" y="-6" width="12" height="12" rx="3" fill="#5a3a2e" opacity=".35"/>
 <circle cx="-2" cy="-3.2" r="2.8" fill="#2b211d"/><circle cx="-2" cy="3.2" r="2.8" fill="#2b211d"/>
 <path d="M-4.5 4.5 Q-9 7 -12 3" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>
 <rect x="14" y="-7" width="2.5" height="3" rx="1" fill="#fff4c2"/><rect x="14" y="4" width="2.5" height="3" rx="1" fill="#fff4c2"/>
 <rect x="-17" y="-6" width="1.5" height="3" fill="#e24a3b"/><rect x="-17" y="3" width="1.5" height="3" fill="#e24a3b"/>
</g>'''

sc = scene()
open(f"{HERE}/preview.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc)}<g transform="translate(250 446) rotate(60)">{CAR}</g></g></svg>')
open(f"{HERE}/preview-dark.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 520" width="1000" height="1040">{subst(sc, True)}</g></svg>')
tpl = open(f"{HERE}/template.html").read()
open(f"{HERE}/index.html", "w").write(tpl.replace("/*SCENEVARS*/", css_vars()).replace("<!--SCENE-->", sc).replace("<!--CAR-->", CAR))
print("built")

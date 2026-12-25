"""Little things for guests to notice: Yuumi the cat, the lanterns with the double happiness sign, and number 718 on the car.
Yuumi is drawn from her photo: gray mask and ears, white blaze and muzzle, a dark smudge on the nose, blue eyes, pink collar."""
OL, GRAY, GRAY_D, WHITE = "#3a3330", "#7f7b7c", "#625e60", "#fffaf3"

# her head, about 22 wide, centred on 0 0
HEAD = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path d="M-9.6 -1 L-10.2 -10.6 Q-10 -11.8 -8.8 -11 L-3.2 -7 Q0 -7.9 3.2 -7 L8.8 -11 Q10 -11.8 10.2 -10.6 L9.6 -1 Q11.4 7.6 0 8 Q-11.4 7.6 -9.6 -1Z" fill="{WHITE}" stroke="{OL}" stroke-width="1.1"/>
 <path d="M-9.2 -1 L-9.8 -10.5 Q-9.5 -11.2 -8.8 -10.6 L-3.2 -6.6 L-1.5 -7 Q-1.6 -3 -2.2 0 Q-4.4 3.4 -9.3 4 Q-10 1.6 -9.2 -1Z M9.2 -1 L9.8 -10.5 Q9.5 -11.2 8.8 -10.6 L3.2 -6.6 L1.5 -7 Q1.6 -3 2.2 0 Q4.4 3.4 9.3 4 Q10 1.6 9.2 -1Z" fill="{GRAY}"/>
 <path d="M-8.6 -8.9 L-8.2 -4.9 L-5 -6.6Z M8.6 -8.9 L8.2 -4.9 L5 -6.6Z" fill="#eaa7a4"/>
 <ellipse cx="-4.7" cy="-.3" rx="2.5" ry="2.65" fill="#5fa8e0" stroke="{OL}" stroke-width=".9"/><ellipse cx="4.7" cy="-.3" rx="2.5" ry="2.65" fill="#5fa8e0" stroke="{OL}" stroke-width=".9"/>
 <ellipse cx="-4.5" cy="-.3" rx="1.25" ry="1.9" fill="#1d1a1c"/><ellipse cx="4.5" cy="-.3" rx="1.25" ry="1.9" fill="#1d1a1c"/>
 <circle cx="-5.2" cy="-1.3" r=".7" fill="#fff"/><circle cx="3.8" cy="-1.3" r=".7" fill="#fff"/>
 <path d="M-1.7 2 Q0 .9 1.9 1.7 Q1.9 3.2 0 4 Q-1.4 3.4 -1.7 2Z" fill="#3f3839"/>
 <path d="M0 4 V4.7 M-2 5 Q-.9 6.2 0 4.8 Q.9 6.2 2 5" fill="none" stroke="{OL}" stroke-width=".7"/>
 <path d="M-6.6 3.6 L-12.6 2.6 M-6.6 4.8 L-12.2 5.8 M6.6 3.6 L12.6 2.6 M6.6 4.8 L12.2 5.8" stroke="#fff" stroke-width=".6"/>
</g>'''
def paw(x, y): return f'<rect x="{x-2.3}" y="{y-2.6}" width="4.6" height="5.2" rx="2.2" fill="{WHITE}" stroke="{OL}" stroke-width=".9"/><path d="M{x-.7} {y+.6} V{y+2} M{x+.8} {y+.6} V{y+2}" stroke="{OL}" stroke-width=".45"/>'
# head and paws over an edge, where 0 0 is the middle of that edge
PEEK = f'<g clip-path="url(#ycut)"><g transform="translate(0 -4.6)">{HEAD}</g></g>{paw(-6.4, .4)}{paw(6.4, .4)}'
# sitting up, where 0 0 is the ground under her
SIT = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path class="tail" d="M6.6 -2.2 Q14.4 -1.4 13.2 -7.6 Q12.6 -10.6 14.8 -11.6" fill="none" stroke="{OL}" stroke-width="4.4"/><path class="tail" d="M6.6 -2.2 Q14.4 -1.4 13.2 -7.6 Q12.6 -10.6 14.8 -11.6" fill="none" stroke="{GRAY_D}" stroke-width="2.7"/>
 <path d="M-7.6 0 Q-9.4 -7.6 -4.6 -13 H4.6 Q9.4 -7.6 7.6 0Z" fill="{GRAY}" stroke="{OL}" stroke-width="1.1"/>
 <path d="M-3.9 -.5 Q-5.4 -7 -3.6 -12.4 H3.6 Q5.4 -7 3.9 -.5Z" fill="{WHITE}"/>
 {paw(-2.7, -1.8)}{paw(2.7, -1.8)}
 <path d="M-4.7 -11 Q0 -8.4 4.7 -11" fill="none" stroke="{OL}" stroke-width="2.7"/><path d="M-4.7 -11 Q0 -8.4 4.7 -11" fill="none" stroke="#f08fb0" stroke-width="1.6"/><circle cx="0" cy="-8.9" r="1.1" fill="#f2c94c" stroke="{OL}" stroke-width=".4"/>
 <g transform="translate(0 -18.4)">{HEAD}</g></g>'''

def leaves(var):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{var("hedge2")}"/><circle cx="{x-1.5}" cy="{y-2}" r="{r*.45:.1f}" fill="{var("hedge3")}" opacity=".8"/>' for x, y, r in ((-9, 5.4, 5.6), (9.4, 5, 5.8), (-1, 7.4, 6))) \
        + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="{c}"/>' for x, y, c in ((-5.4, 4, "#f4a7bb"), (5, 5.4, "#fbe3a0"), (12, 1.6, "#ffffff")))

# one spot for each question. The last one is on the roof of the car, so she rides along to the finish
def spots(var):
    at = lambda x, y, s, art: (x, y, f'<g transform="translate({x} {y}) scale({s})">{art}</g>')
    s = [at(88, 238.6, 1, PEEK), at(126.5, 55, .95, SIT), at(143, 424, 1, HEAD + leaves(var)), at(468, 386.4, .78, PEEK)]
    return '<clipPath id="ycut"><rect x="-16" y="-24" width="32" height="24"/></clipPath><g id="yuumi">' + "".join(
        f'<g class="yu" data-x="{x}" data-y="{y}" display="none"><circle cx="{x}" cy="{y-6}" r="20" fill="#fff" fill-opacity="0"/>{a}</g>' for x, y, a in s) + '</g>'
STOWAWAY = f'<g class="yu" display="none"><g transform="translate(15 -38.6) scale(.76)">{SIT}</g></g>'

# the number, once on each side of the heart. shared.js turns the digits back when the car faces left, so they never read backwards
def number(x): return f'<g transform="translate({x} 15.4)"><g class="no"><text y="2.9" text-anchor="middle" font-family="DM Serif Display, Georgia, serif" font-size="8.4" letter-spacing=".3" fill="#f3cf7a">718</text></g></g>'
NUMBER = number(-19) + number(19)

def lantern(x, y, s=1):
    return f'''<g transform="translate({x} {y}) scale({s})"><g class="sway"><circle cy="10" r="13" fill="#ffd98a" opacity=".32" filter="url(#blur3)"/>
 <path d="M0 0 V3" stroke="#6b4a1f" stroke-width=".9"/><ellipse cy="10.4" rx="8" ry="6.8" fill="#d9291f" stroke="#8e1d17" stroke-width=".7"/>
 <path d="M0 3.8 V17 M-3.9 4.6 Q-7 10.4 -3.9 16.2 M3.9 4.6 Q7 10.4 3.9 16.2" fill="none" stroke="#ff7a5e" stroke-opacity=".7" stroke-width=".7"/><ellipse cx="-2.8" cy="8.4" rx="1.8" ry="2.8" fill="#ffb08e" opacity=".55"/>
 <rect x="-3.8" y="2.6" width="7.6" height="2" rx=".8" fill="#eec05a" stroke="#9a6d1d" stroke-width=".4"/><rect x="-3.8" y="16.2" width="7.6" height="2" rx=".8" fill="#eec05a" stroke="#9a6d1d" stroke-width=".4"/>
 <path d="M0 18.2 V21 M-1.4 21 V26 M0 21 V27 M1.4 21 V26" stroke="#eec05a" stroke-width=".9" stroke-linecap="round"/></g></g>'''

def happiness():
    """the double happiness character on an 18 by 18 grid, drawn as strokes so it looks the same on every phone"""
    o = ["M.4 2.2 H17.6", "M.4 11.9 H17.6"]
    for c in (4.6, 13.4):
        o += [f"M{c} 0 V4.7", f"M{c-3} 4.7 H{c+3}", f"M{c-2.7} 6.4 H{c+2.7} V9 H{c-2.7}Z", f"M{c-1.7} 9.2 L{c-1.1} 11.6 M{c+1.7} 9.2 L{c+1.1} 11.6", f"M{c-2.9} 13.8 H{c+2.9} V17.6 H{c-2.9}Z"]
    return " ".join(o)

def lanterns(street):
    y, a, b = street - 144, 127, 377          # two poles, and a line across the last block
    m, dip = (a + b) / 2, 15
    line = lambda x: y + dip * (1 - ((x - m) / (b - a) * 2) ** 2)
    o = "".join(f'<path d="M{x} {street+3} V{y-3}" stroke="#7d2a22" stroke-width="3.2" stroke-linecap="round"/><circle cx="{x}" cy="{y-5}" r="3" fill="#eec05a" stroke="#9a6d1d" stroke-width=".5"/>' for x in (a, b))
    o += f'<path d="M{a} {y} Q{m} {y+2*dip} {b} {y}" fill="none" stroke="#6b4a1f" stroke-width="1.1"/>'
    o += "".join(lantern(x, f"{line(x):.1f}", s) for x, s in ((150, .85), (178, .95), (207, 1.05), (297, 1.05), (326, .95), (354, .85)))
    o += f'''<g transform="translate({m} {line(m):.1f})"><path d="M-9 0 V5 M9 0 V5" stroke="#6b4a1f" stroke-width="1"/><rect x="-17" y="4" width="34" height="34" rx="3" fill="#c9201a" stroke="#eec05a" stroke-width="1.6"/>
 <rect x="-14.4" y="6.6" width="28.8" height="28.8" rx="1.6" fill="none" stroke="#eec05a" stroke-width=".6"/><path transform="translate(-10.8 10.4) scale(1.2)" d="{happiness()}" fill="none" stroke="#ffd873" stroke-width="1.35"/></g>'''
    return f'<g id="lanterns">{o}</g>'

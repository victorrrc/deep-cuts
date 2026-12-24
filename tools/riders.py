"""Chibi Victor and Esther for the cable car. Each is drawn around its own head centre (0, -2.2), head about 21 wide."""
OL = "#3b2418"   # one outline colour and weight for everything
W = "1"
SKIN, SKIN_SH = "#fde2cc", "#f1c3a3"
FACE = "M-10.6 -3 C-10.6 -10 -5.8 -12.2 0 -12.2 C5.8 -12.2 10.6 -10 10.6 -3 C10.6 3.8 6.2 7.8 0 7.8 C-6.2 7.8 -10.6 3.8 -10.6 -3Z"

# Feelings: 0 is the everyday smile. 1 tourist pick keeps it and adds a thumbs up. A good guess swaps the face: 2 local, 3 insider, 4 deep cut.
# Only the everyday face shows by itself. style.css turns on the one that #car data-mood asks for.
def mood(n, art): return f'<g class="m m{n}"{"" if n == 0 else ' display="none"'}>{art}</g>'
def heart(x, y, s, fill="#e23b4e"):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 3.2 C-4.6 -.2 -3.2 -3.6 -1 -3.2 Q-.2 -3 0 -2 Q.2 -3 1 -3.2 C3.2 -3.6 4.6 -.2 0 3.2Z" fill="{fill}"/>'
def grin(w, top, deep):   # an open, laughing mouth with teeth and a tongue
    return (f'<path d="M{-w} {top} Q0 {top+.9} {w} {top} Q{w*.85:.2f} {deep} 0 {deep} Q{-w*.85:.2f} {deep} {-w} {top}Z" fill="#7c2630" stroke="{OL}" stroke-width=".7"/>'
            f'<path d="M{-w*.8:.2f} {top+.35} Q0 {top+1.1} {w*.8:.2f} {top+.35} L{w*.68:.2f} {top+1.15} Q0 {top+1.8} {-w*.68:.2f} {top+1.15}Z" fill="#fff"/>'
            f'<ellipse cx="0" cy="{deep-.75}" rx="{w*.45:.2f}" ry=".7" fill="#f08a8f"/>')
def arm(d, hx, hy, sleeve):   # a raised arm: sleeve path, then the hand
    return f'<path d="{d}" fill="none" stroke="{OL}" stroke-width="5.4"/><path d="{d}" fill="none" stroke="{sleeve}" stroke-width="3.6"/><circle cx="{hx}" cy="{hy}" r="2.4" fill="{SKIN}" stroke="{OL}" stroke-width=".9"/>'

def flower(x, y, s=1.0, petal="#ffffff", mid="#f2c94c"):
    p = "".join(f'<circle cx="{x+1.05*s*__import__("math").cos(a):.2f}" cy="{y+1.05*s*__import__("math").sin(a):.2f}" r="{.78*s:.2f}"/>' for a in [k*1.2566 for k in range(5)])
    return f'<g fill="{petal}" stroke="{OL}" stroke-width=".35">{p}</g><circle cx="{x}" cy="{y}" r="{.55*s:.2f}" fill="{mid}"/>'

TUX = "#2a2e38"
# a closed fist with folded fingers and a short thick thumb, so it can only read as a thumbs up
SLEEVE = "M7 13 Q13.4 14.6 16.2 9"
THUMB = (f'<path d="{SLEEVE}" fill="none" stroke="{OL}" stroke-width="5.4"/><path d="{SLEEVE}" fill="none" stroke="{TUX}" stroke-width="3.6"/>'
    + f'<path d="M14.2 3.2 L14.6 -2.3" stroke="{OL}" stroke-width="4.9"/><rect x="12.3" y="1.2" width="8.6" height="6.9" rx="2.5" fill="{SKIN}" stroke="{OL}" stroke-width=".95"/>'
    + f'<path d="M14.2 4 L14.6 -2.3" stroke="{SKIN}" stroke-width="3.1"/><path d="M17 3 H20.3 M16.8 4.75 H20.4 M17 6.45 H20.1" fill="none" stroke="#c98d6c" stroke-width=".7"/>')
PEACE = "M14 2 L12 -5 M15.4 2 L18.4 -4.6"
V_ARMS = (mood(1, THUMB)
    + mood(2, f'<path d="{PEACE}" fill="none" stroke="{OL}" stroke-width="3.7"/>' + arm("M7.2 12.6 Q13.4 12.6 14.6 6.4", 14.7, 3, TUX)   # a peace sign, two fingers well apart
      + f'<path d="{PEACE}" fill="none" stroke="{SKIN}" stroke-width="2.1"/><path d="M13.4 3.4 Q14.8 4.6 16.2 3.4" fill="none" stroke="#d9a283" stroke-width=".6"/>')
    + mood(4, arm("M7 12.6 Q15 10 15.6 -1.6", 15.8, -4.6, TUX)))           # fist in the air
V_FACE = (mood(0, f'''<path d="M-7 -5.2 Q-4.8 -6.4 -2.4 -5.6 M2.4 -5.6 Q4.8 -6.4 7 -5.2" fill="none" stroke="#15171c" stroke-width="1.7"/>
 <path d="M-6.2 -.4 Q-4.7 -2.2 -3.2 -.4 M3.2 -.4 Q4.7 -2.2 6.2 -.4" fill="none" stroke="{OL}" stroke-width="1.1"/>
 <path d="M-2 4.2 Q0 5.8 2 4.2" fill="none" stroke="#7a3437" stroke-width="1"/>''')
 + mood(2, f'''<path d="M-7 -5.4 Q-4.8 -6.8 -2.4 -5.8 M2.4 -5.8 Q4.8 -6.8 7 -5.4" fill="none" stroke="#15171c" stroke-width="1.7"/>
 <circle cx="-4.6" cy="-.6" r="1.75" fill="#15171c"/><circle cx="4.8" cy="-.6" r="1.75" fill="#15171c"/><circle cx="-4" cy="-1.3" r=".62" fill="#fff"/><circle cx="5.4" cy="-1.3" r=".62" fill="#fff"/>
 {grin(3, 3.5, 6.5)}''')
 + mood(3, f'''<path d="M-7.2 -6.9 Q-4.8 -9 -2.4 -7.8 M2.4 -7.8 Q4.8 -9 7.2 -7.2" fill="none" stroke="{SKIN}" stroke-width="3.4"/>
 <path d="M-7.2 -7.2 Q-4.8 -9 -2.4 -7.8 M2.4 -7.8 Q4.8 -9 7.2 -7.2" fill="none" stroke="#15171c" stroke-width="1.7"/>
 <circle cx="-4.7" cy="-.7" r="2.35" fill="#fff"/><circle cx="4.7" cy="-.7" r="2.35" fill="#fff"/><circle cx="-4.6" cy="-.6" r="1.05" fill="#15171c"/><circle cx="4.8" cy="-.6" r="1.05" fill="#15171c"/>
 <ellipse cx="0" cy="4.9" rx="1.55" ry="1.95" fill="#7c2630" stroke="{OL}" stroke-width=".7"/><ellipse cx="0" cy="5.9" rx=".85" ry=".6" fill="#f08a8f"/>''')
 + mood(4, f'''<path d="M-7.2 -5.8 Q-4.8 -7.4 -2.4 -6 M2.4 -6 Q4.8 -7.4 7.2 -5.8" fill="none" stroke="#15171c" stroke-width="1.7"/>
 <path d="M-6.3 -2 L-3.4 -.6 L-6.3 .8 M6.3 -2 L3.4 -.6 L6.3 .8" fill="none" stroke="{OL}" stroke-width="1.15"/>
 {grin(3.9, 2.9, 7)}'''))
V_TEARS = mood(4, "".join(f'<path d="M{x} 1.6 C{x-1.7} 4 {x-1.4} 5.6 {x} 5.6 C{x+1.4} 5.6 {x+1.7} 4 {x} 1.6Z" fill="#7cc7f0" stroke="#3f8fbf" stroke-width=".45"/>' for x in (-9, 9)))

VICTOR = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path d="M-8.4 16 L-8.4 12 Q-8.4 7.6 -3.8 7.1 L3.8 7.1 Q8.4 7.6 8.4 12 L8.4 16Z" fill="#2a2e38" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-3 7.2 L0 14.6 L3 7.2Z" fill="#ffffff" stroke="{OL}" stroke-width=".6"/>
 <path d="M-3 7.2 L-1.2 12.6 L-4.2 10Z M3 7.2 L1.2 12.6 L4.2 10Z" fill="#3c414e" stroke="{OL}" stroke-width=".5"/>
 <path d="M-2.7 7.9 L0 9 L-2.7 10.1Z M2.7 7.9 L0 9 L2.7 10.1Z" fill="#15171c"/><circle cx="0" cy="9" r=".75" fill="#15171c"/>
 <circle cx="-5.6" cy="11" r="1" fill="#ffffff" stroke="{OL}" stroke-width=".35"/>
 {V_ARMS}
 <circle cx="-10.5" cy="-1.6" r="2.3" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/><circle cx="10.5" cy="-1.6" r="2.3" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-10.8 -2.4 Q-10 -1.4 -10.8 -.6 M10.8 -2.4 Q10 -1.4 10.8 -.6" fill="none" stroke="#d9a283" stroke-width=".6"/>
 <path d="{FACE}" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-9.4 -5.8 Q0 -3.4 9.4 -5.8 L9.2 -7.2 Q0 -5 -9.2 -7.2Z" fill="{SKIN_SH}" opacity=".6"/>
 <path d="M-10.9 -1.6 L-10.5 -6.4 C-11.3 -11 -8.6 -14.4 -4 -15.2 C0 -15.9 5 -15.7 8.2 -14.1 C10.9 -12.5 11.7 -9 11 -5.4 L10.7 -1.6 L9.7 -2.4 L9.4 -6.8
   C8.6 -8.4 7.4 -9.2 6.4 -9.4 C5.6 -8.2 4.8 -7.4 3.6 -7 C3.4 -8.2 2.6 -9.2 1.6 -9.6 C.4 -8 -1.6 -6.8 -3.8 -6.2 C-3.4 -7.4 -3.6 -8.4 -4.2 -9.2 C-5.6 -7.4 -7.4 -6 -9.6 -4.6 L-9.7 -2.4 Z" fill="#23262e" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-7.4 -12.6 Q-3.4 -14.8 1.6 -14.4" fill="none" stroke="#6a7284" stroke-width="1.2"/>
 <path d="M-6.4 -9.6 Q-4.4 -11.2 -1.6 -11.6 M.6 -10 Q2.4 -11.6 4.6 -12" fill="none" stroke="#4a5162" stroke-width=".7"/>
 {V_FACE}
 <g fill="#ffffff" fill-opacity=".15" stroke="#15171c" stroke-width="1.35"><rect x="-8.1" y="-3.4" width="6.8" height="5.4" rx="2.3"/><rect x="1.3" y="-3.4" width="6.8" height="5.4" rx="2.3"/></g>
 <path d="M-1.3 -1.8 H1.3 M-8.1 -1.6 L-9.9 -2 M8.1 -1.6 L9.9 -2" stroke="#15171c" stroke-width="1.2" fill="none"/>
 <path d="M-.5 2.6 Q0 3 .5 2.6" fill="none" stroke="#d9a283" stroke-width=".6"/>
 <ellipse cx="-7.4" cy="3.4" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".65"/><ellipse cx="7.4" cy="3.4" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".65"/>
 {V_TEARS}
</g>'''

BOUQUET = f'''<path d="M0 0 L-1 4.4 M0 0 L1.4 4.4" stroke="#6f9c74" stroke-width=".8"/>{flower(-1.7,-.8,.8)}{flower(1.5,-1,.8,"#f9d4de")}{flower(0,-2.6,.75,"#fff4f0")}'''
DRESS = "#fffdf8"
E_ARMS = mood(4, arm("M-7 12.6 Q-15 10 -15.8 -.6", -16, -3.4, DRESS) + f'<g transform="translate(-16 -6.4) scale(1.45)">{BOUQUET}</g>')   # the bouquet goes up
E_FACE = (mood(0, f'''<path d="M-7.2 -4.2 Q-4.8 -5.7 -2.4 -4.6 M2.4 -4.6 Q4.8 -5.7 7.2 -4.2" fill="none" stroke="#4a2f27" stroke-width="1.25"/>
<ellipse cx="-4.4" cy=".3" rx="2.35" ry="2.85" fill="{OL}"/><ellipse cx="4.4" cy=".3" rx="2.35" ry="2.85" fill="{OL}"/>
<ellipse cx="-4.4" cy="1" rx="1.55" ry="1.85" fill="#7a4a33"/><ellipse cx="4.4" cy="1" rx="1.55" ry="1.85" fill="#7a4a33"/>
<circle cx="-3.6" cy="-.8" r=".95" fill="#fff"/><circle cx="5.2" cy="-.8" r=".95" fill="#fff"/><circle cx="-5" cy="1.9" r=".42" fill="#fff"/><circle cx="3.8" cy="1.9" r=".42" fill="#fff"/>
<path d="M-7 -.9 Q-4.4 -3.6 -1.8 -1.2 M1.8 -1.2 Q4.4 -3.6 7 -.9" fill="none" stroke="{OL}" stroke-width="1.1"/>
<path d="M-6.9 -1.1 L-7.5 -1.5 M6.9 -1.1 L7.5 -1.5" stroke="{OL}" stroke-width=".6"/>
<path d="M-1.4 4.6 Q0 5.8 1.4 4.6" fill="none" stroke="#8c3c3f" stroke-width=".95"/>''')
 + mood(2, f'''<path d="M-7.2 -4.6 Q-4.8 -6.1 -2.4 -5 M2.4 -5 Q4.8 -6.1 7.2 -4.6" fill="none" stroke="#4a2f27" stroke-width="1.25"/>
 <path d="M-6.9 1.2 Q-4.5 -2.8 -2.1 1.2 M2.1 1.2 Q4.5 -2.8 6.9 1.2" fill="none" stroke="{OL}" stroke-width="1.5"/><path d="M-6.8 .8 L-7.9 .1 M6.8 .8 L7.9 .1" stroke="{OL}" stroke-width=".7"/>
 {grin(2.7, 3.6, 6.5)}''')
 + mood(3, f'''<path d="M-7.2 -6.2 Q-4.8 -8 -2.4 -6.8 M2.4 -6.8 Q4.8 -8 7.2 -6.2" fill="none" stroke="#4a2f27" stroke-width="1.25"/>
 <ellipse cx="-4.5" cy="-.3" rx="2.75" ry="3.3" fill="#fff" stroke="{OL}" stroke-width=".9"/><ellipse cx="4.5" cy="-.3" rx="2.75" ry="3.3" fill="#fff" stroke="{OL}" stroke-width=".9"/>
 <circle cx="-4.4" cy="0" r="1.6" fill="#5b3322"/><circle cx="4.6" cy="0" r="1.6" fill="#5b3322"/><circle cx="-3.8" cy="-.7" r=".6" fill="#fff"/><circle cx="5.2" cy="-.7" r=".6" fill="#fff"/>
 <path d="M-7.1 -1.9 L-8.1 -2.7 M7.1 -1.9 L8.1 -2.7" stroke="{OL}" stroke-width=".7"/>
 <ellipse cx="0" cy="5.2" rx="1.35" ry="1.7" fill="#7c2630" stroke="{OL}" stroke-width=".7"/>''')
 + mood(4, f'''<path d="M-7.2 -5.2 Q-4.8 -6.7 -2.4 -5.6 M2.4 -5.6 Q4.8 -6.7 7.2 -5.2" fill="none" stroke="#4a2f27" stroke-width="1.25"/>
 {heart(-4.6, -.3, 1.05)}{heart(4.6, -.3, 1.05)}<circle cx="-5.8" cy="-1.8" r=".6" fill="#fff" opacity=".9"/><circle cx="3.4" cy="-1.8" r=".6" fill="#fff" opacity=".9"/>
 {grin(3.6, 3.3, 7.1)}'''))
# the bouquet stays in her lap unless she is waving it, and a surprise brings both hands to her cheeks
E_FRONT = (f'<g class="lap" transform="translate(-3.6 11.6)">{BOUQUET}</g>'
 + mood(3, "".join(f'<path d="M{x*1.05:.2f} 15 L{x} 8.4" stroke="{OL}" stroke-width="4.6"/><path d="M{x*1.05:.2f} 15 L{x} 8.4" stroke="{DRESS}" stroke-width="3"/><ellipse cx="{x*.98:.2f}" cy="5.6" rx="2" ry="2.5" fill="{SKIN}" stroke="{OL}" stroke-width=".85"/>' for x in (-7.4, 7.4))))

# little marks around their heads, in the car's own coordinates
def bang(x, y, r): return f'<g transform="translate({x} {y}) rotate({r})"><path d="M0 -4.4 L0 1" stroke="#fff" stroke-width="4.4"/><circle cy="4.4" r="2.2" fill="#fff"/><path d="M0 -4.4 L0 1" stroke="#c0362c" stroke-width="2.5"/><circle cy="4.4" r="1.35" fill="#c0362c"/></g>'
def spark(x, y, s): return f'<path transform="translate({x} {y}) scale({s})" d="M0 -4 Q.6 -.6 4 0 Q.6 .6 0 4 Q-.6 .6 -4 0 Q-.6 -.6 0 -4Z" fill="#f2c94c" stroke="#fff" stroke-width=".7"/>'
MARKS = (mood(2, spark(-29, -17, 1.05) + spark(-24.6, -21.4, .6) + spark(30, -20, .8))
 + mood(3, '<g stroke-linecap="round">' + bang(-29.4, -15.5, -16) + bang(29.4, -15.5, 16) + '</g>'))
HEARTS = mood(4, "".join(f'<g class="up" style="animation-delay:{d}s">{heart(x, y, s, c)}</g>' for x, y, s, d, c in
 ((-24, -47, 1.7, 0, "#e23b4e"), (-7, -52, 1.25, .5, "#f07f97"), (12, -48, 1.9, .25, "#e23b4e"), (28, -51, 1.3, .75, "#f07f97"))))

ESTHER = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path d="M-4 -14 C-15 -11 -18 2 -16.5 16 L16.5 16 C18 2 15 -11 4 -14 Z" fill="#ffffff" opacity=".65"/>
 <path d="M-10.8 -7 C-13.4 -2 -13.6 2 -12.6 5 C-14.6 7 -14.4 10 -13 11.6 C-14.8 13.4 -14 15.8 -11.6 16 L11.6 16 C14 15.8 14.8 13.4 13 11.6 C14.4 10 14.6 7 12.6 5 C13.6 2 13.4 -2 10.8 -7 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-12.8 5.6 Q-14.2 8.4 -12.2 10.6 M-12.6 12 Q-13.6 14 -12 15.2 M12.8 5.6 Q14.2 8.4 12.2 10.6 M12.6 12 Q13.6 14 12 15.2" fill="none" stroke="#8a5a45" stroke-width=".8"/>
 <path d="M-8 16 L-8 12 Q-8 7.8 -3.6 7.3 L3.6 7.3 Q8 7.8 8 12 L8 16Z" fill="#fffdf8" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-4.6 7.5 Q-2.3 10.4 0 8.6 Q2.3 10.4 4.6 7.5" fill="#fde2cc" stroke="{OL}" stroke-width=".6"/>
 <path d="M-6 11.6 Q0 10.6 6 11.6" fill="none" stroke="#d9d0c1" stroke-width=".7"/>
 {E_ARMS}
 <path d="{FACE}" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-9.4 -5.8 Q0 -3.4 9.4 -5.8 L9.2 -7.2 Q0 -5 -9.2 -7.2Z" fill="{SKIN_SH}" opacity=".6"/>
 <path d="M3.4 -15.6 C-3.6 -16 -10.6 -12.6 -11.2 -4.6 C-11.3 -2.6 -11 -.6 -10.4 .8 C-9.4 -3.8 -6.2 -7.4 -1.6 -9.2 C1 -10.2 2.8 -12.2 3.4 -15.6 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M3.4 -15.6 C8.2 -15.2 11.6 -11.2 11.3 -5 C11.2 -3 10.9 -1.2 10.4 .2 C9.8 -3.8 8.2 -7.6 5.6 -9.6 C4.2 -10.8 3.5 -12.6 3.4 -15.6 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-7.6 -11 Q-3.4 -14.6 1.6 -14.6" fill="none" stroke="#a7745a" stroke-width="1.2"/><path d="M6 -13.4 Q8.6 -11.6 9.6 -8.6" fill="none" stroke="#a7745a" stroke-width=".9"/>
 {flower(-7.2, -12.2, .95)}{flower(-4.6, -14.2, .85, "#f9d4de")}{flower(-1.8, -15.1, .75)}
 {E_FACE}
 <ellipse cx="-7.4" cy="3.6" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".7"/><ellipse cx="7.4" cy="3.6" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".7"/>
 {E_FRONT}
</g>'''

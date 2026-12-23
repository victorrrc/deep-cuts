"""Chibi Victor and Esther for the cable car. Each is drawn around its own head centre (0, -2.2), head about 21 wide."""
OL = "#3b2418"   # one outline colour and weight for everything
W = "1"
SKIN, SKIN_SH = "#fde2cc", "#f1c3a3"
FACE = "M-10.6 -3 C-10.6 -10 -5.8 -12.2 0 -12.2 C5.8 -12.2 10.6 -10 10.6 -3 C10.6 3.8 6.2 7.8 0 7.8 C-6.2 7.8 -10.6 3.8 -10.6 -3Z"

def flower(x, y, s=1.0, petal="#ffffff", mid="#f2c94c"):
    p = "".join(f'<circle cx="{x+1.05*s*__import__("math").cos(a):.2f}" cy="{y+1.05*s*__import__("math").sin(a):.2f}" r="{.78*s:.2f}"/>' for a in [k*1.2566 for k in range(5)])
    return f'<g fill="{petal}" stroke="{OL}" stroke-width=".35">{p}</g><circle cx="{x}" cy="{y}" r="{.55*s:.2f}" fill="{mid}"/>'

VICTOR = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path d="M-8.4 16 L-8.4 12 Q-8.4 7.6 -3.8 7.1 L3.8 7.1 Q8.4 7.6 8.4 12 L8.4 16Z" fill="#2a2e38" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-3 7.2 L0 14.6 L3 7.2Z" fill="#ffffff" stroke="{OL}" stroke-width=".6"/>
 <path d="M-3 7.2 L-1.2 12.6 L-4.2 10Z M3 7.2 L1.2 12.6 L4.2 10Z" fill="#3c414e" stroke="{OL}" stroke-width=".5"/>
 <path d="M-2.7 7.9 L0 9 L-2.7 10.1Z M2.7 7.9 L0 9 L2.7 10.1Z" fill="#15171c"/><circle cx="0" cy="9" r=".75" fill="#15171c"/>
 <circle cx="-5.6" cy="11" r="1" fill="#ffffff" stroke="{OL}" stroke-width=".35"/>
 <circle cx="-10.5" cy="-1.6" r="2.3" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/><circle cx="10.5" cy="-1.6" r="2.3" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-10.8 -2.4 Q-10 -1.4 -10.8 -.6 M10.8 -2.4 Q10 -1.4 10.8 -.6" fill="none" stroke="#d9a283" stroke-width=".6"/>
 <path d="{FACE}" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-9.4 -5.8 Q0 -3.4 9.4 -5.8 L9.2 -7.2 Q0 -5 -9.2 -7.2Z" fill="{SKIN_SH}" opacity=".6"/>
 <path d="M-10.9 -1.6 L-10.5 -6.4 C-11.3 -11 -8.6 -14.4 -4 -15.2 C0 -15.9 5 -15.7 8.2 -14.1 C10.9 -12.5 11.7 -9 11 -5.4 L10.7 -1.6 L9.7 -2.4 L9.4 -6.8
   C8.6 -8.4 7.4 -9.2 6.4 -9.4 C5.6 -8.2 4.8 -7.4 3.6 -7 C3.4 -8.2 2.6 -9.2 1.6 -9.6 C.4 -8 -1.6 -6.8 -3.8 -6.2 C-3.4 -7.4 -3.6 -8.4 -4.2 -9.2 C-5.6 -7.4 -7.4 -6 -9.6 -4.6 L-9.7 -2.4 Z" fill="#23262e" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-7.4 -12.6 Q-3.4 -14.8 1.6 -14.4" fill="none" stroke="#6a7284" stroke-width="1.2"/>
 <path d="M-6.4 -9.6 Q-4.4 -11.2 -1.6 -11.6 M.6 -10 Q2.4 -11.6 4.6 -12" fill="none" stroke="#4a5162" stroke-width=".7"/>
 <path d="M-7 -5.2 Q-4.8 -6.4 -2.4 -5.6 M2.4 -5.6 Q4.8 -6.4 7 -5.2" fill="none" stroke="#15171c" stroke-width="1.7"/>
 <path d="M-6.2 -.4 Q-4.7 -2.2 -3.2 -.4 M3.2 -.4 Q4.7 -2.2 6.2 -.4" fill="none" stroke="{OL}" stroke-width="1.1"/>
 <g fill="#ffffff" fill-opacity=".15" stroke="#15171c" stroke-width="1.35"><rect x="-8.1" y="-3.4" width="6.8" height="5.4" rx="2.3"/><rect x="1.3" y="-3.4" width="6.8" height="5.4" rx="2.3"/></g>
 <path d="M-1.3 -1.8 H1.3 M-8.1 -1.6 L-9.9 -2 M8.1 -1.6 L9.9 -2" stroke="#15171c" stroke-width="1.2" fill="none"/>
 <path d="M-.5 2.6 Q0 3 .5 2.6" fill="none" stroke="#d9a283" stroke-width=".6"/>
 <path d="M-2 4.2 Q0 5.8 2 4.2" fill="none" stroke="#7a3437" stroke-width="1"/>
 <ellipse cx="-7.4" cy="3.4" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".65"/><ellipse cx="7.4" cy="3.4" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".65"/>
</g>'''

ESTHER = f'''<g stroke-linejoin="round" stroke-linecap="round">
 <path d="M-4 -14 C-15 -11 -18 2 -16.5 16 L16.5 16 C18 2 15 -11 4 -14 Z" fill="#ffffff" opacity=".65"/>
 <path d="M-10.8 -7 C-13.4 -2 -13.6 2 -12.6 5 C-14.6 7 -14.4 10 -13 11.6 C-14.8 13.4 -14 15.8 -11.6 16 L11.6 16 C14 15.8 14.8 13.4 13 11.6 C14.4 10 14.6 7 12.6 5 C13.6 2 13.4 -2 10.8 -7 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-12.8 5.6 Q-14.2 8.4 -12.2 10.6 M-12.6 12 Q-13.6 14 -12 15.2 M12.8 5.6 Q14.2 8.4 12.2 10.6 M12.6 12 Q13.6 14 12 15.2" fill="none" stroke="#8a5a45" stroke-width=".8"/>
 <path d="M-8 16 L-8 12 Q-8 7.8 -3.6 7.3 L3.6 7.3 Q8 7.8 8 12 L8 16Z" fill="#fffdf8" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-4.6 7.5 Q-2.3 10.4 0 8.6 Q2.3 10.4 4.6 7.5" fill="#fde2cc" stroke="{OL}" stroke-width=".6"/>
 <path d="M-6 11.6 Q0 10.6 6 11.6" fill="none" stroke="#d9d0c1" stroke-width=".7"/>
 <path d="{FACE}" fill="{SKIN}" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-9.4 -5.8 Q0 -3.4 9.4 -5.8 L9.2 -7.2 Q0 -5 -9.2 -7.2Z" fill="{SKIN_SH}" opacity=".6"/>
 <path d="M3.4 -15.6 C-3.6 -16 -10.6 -12.6 -11.2 -4.6 C-11.3 -2.6 -11 -.6 -10.4 .8 C-9.4 -3.8 -6.2 -7.4 -1.6 -9.2 C1 -10.2 2.8 -12.2 3.4 -15.6 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M3.4 -15.6 C8.2 -15.2 11.6 -11.2 11.3 -5 C11.2 -3 10.9 -1.2 10.4 .2 C9.8 -3.8 8.2 -7.6 5.6 -9.6 C4.2 -10.8 3.5 -12.6 3.4 -15.6 Z" fill="#5a382b" stroke="{OL}" stroke-width="{W}"/>
 <path d="M-7.6 -11 Q-3.4 -14.6 1.6 -14.6" fill="none" stroke="#a7745a" stroke-width="1.2"/><path d="M6 -13.4 Q8.6 -11.6 9.6 -8.6" fill="none" stroke="#a7745a" stroke-width=".9"/>
 {flower(-7.2, -12.2, .95)}{flower(-4.6, -14.2, .85, "#f9d4de")}{flower(-1.8, -15.1, .75)}
 <path d="M-7.2 -4.2 Q-4.8 -5.7 -2.4 -4.6 M2.4 -4.6 Q4.8 -5.7 7.2 -4.2" fill="none" stroke="#4a2f27" stroke-width="1.25"/>
 <ellipse cx="-4.4" cy=".3" rx="2.35" ry="2.85" fill="{OL}"/><ellipse cx="4.4" cy=".3" rx="2.35" ry="2.85" fill="{OL}"/>
 <ellipse cx="-4.4" cy="1" rx="1.55" ry="1.85" fill="#7a4a33"/><ellipse cx="4.4" cy="1" rx="1.55" ry="1.85" fill="#7a4a33"/>
 <circle cx="-3.6" cy="-.8" r=".95" fill="#fff"/><circle cx="5.2" cy="-.8" r=".95" fill="#fff"/><circle cx="-5" cy="1.9" r=".42" fill="#fff"/><circle cx="3.8" cy="1.9" r=".42" fill="#fff"/>
 <path d="M-7 -.9 Q-4.4 -3.6 -1.8 -1.2 M1.8 -1.2 Q4.4 -3.6 7 -.9" fill="none" stroke="{OL}" stroke-width="1.1"/>
 <path d="M-6.9 -1.1 L-7.5 -1.5 M6.9 -1.1 L7.5 -1.5" stroke="{OL}" stroke-width=".6"/>
 <path d="M-1.4 4.6 Q0 5.8 1.4 4.6" fill="none" stroke="#8c3c3f" stroke-width=".95"/>
 <ellipse cx="-7.4" cy="3.6" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".7"/><ellipse cx="7.4" cy="3.6" rx="2.5" ry="1.4" fill="#f4a0a0" opacity=".7"/>
 <g transform="translate(-3.6 11.6)"><path d="M0 0 L-1 4.4 M0 0 L1.4 4.4" stroke="#6f9c74" stroke-width=".8"/>{flower(-1.7,-.8,.8)}{flower(1.5,-1,.8,"#f9d4de")}{flower(0,-2.6,.75,"#fff4f0")}</g>
</g>'''

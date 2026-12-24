const ROUNDS = window.DEEP_CUTS_ROUNDS || []; /* questions live in questions.js */
const TIER = ["Stuck at the top","Tourist pick","Local","Insider","Deep cut"];
/* Points: tourist pick 1, local 2, insider 3, deep cut 4.
   Final ranks scale with the number of rounds and sit 2 points apart (Victor, Dec 23: "easier to move up").
   With 4 rounds (16 points) they start at 0, 4, 6, 8, 10 and 12. To rename the top rank, change TOP_RANK only. */
const NR = ROUNDS.length, MAX = NR*4, at = share => Math.round(MAX*share);
const TOP_RANK = "Honorary Cao";
const RANKS = [[0,"New friend","You are just getting to know them. The reception is a great place to start."],
  [at(.25),"Good company","You know the big stuff. Pull up a chair and ask for a story."],
  [at(.375),"Certified local","You know them well. A solid run."],
  [at(.5),"Good neighbor","Close enough to borrow sugar."],
  [at(.625),"Inner circle","Woah. You know the turns most people miss."],
  [at(.75),TOP_RANK,"You know the deep cuts. You are basically family."]];
const rankFor = sc => [...RANKS].reverse().find(x => sc >= x[0]);
const DRIVE_OFF_AT = RANKS[4][0]; /* Inner circle or better: the car drives off and comes back for a victory lap */
const STOP = [0.03,0.3,0.55,0.8,1]; /* share of the street driven for each tier; 4 drives off */

const $ = id => document.getElementById(id);
const card = $("card"), stage = document.querySelector(".deck");
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* ---------- card pieces ---------- */
/* the red ticket stub: where you are, and the points from each stop so far */
const stub = (label, tiers, now) => `<div class="stub"><span>${label}</span><ol class="stops" aria-label="Points so far: ${sum(tiers)}">${ROUNDS.map((_,k) =>
  `<li class="${k<tiers.length?"on":k===now?"now":""}">${k<tiers.length?tiers[k]:""}</li>`).join("")}</ol></div>`;
const pts = t => `<span class="pts t${t}">${t?"+"+t:"0"}</span>`;
const same = (a,b) => a.trim().toLowerCase() === b.trim().toLowerCase();
function verdict(t, guess, hit){
  return `<p class="verdict t${t}">${pts(t)}${t===4?"Deep cut!":TIER[t]}</p>`
    + (hit ? `${same(guess, hit.show)?"":`<p>You said <b>${esc(guess)}</b>.</p>`}<div class="ans t${t}"><b>${esc(hit.show)}</b>${esc(hit.fact)}</div>`
      : t ? `<p>You guessed <b>${esc(guess)}</b>.</p>` : `<p><b>${esc(guess)}</b> is not on the list, so the cable car stayed put.</p>`);
}
/* the answer key, deepest first. Big families of answers fold into one line */
function keyHtml(r, you){
  return [4,3,2,1].map(t => { const all = r.tiers.filter(x => x.t===t); if(!all.length) return "";
    const groups = {}; all.filter(x => x.group && x.show!==you).forEach(x => (groups[x.group] = groups[x.group] || []).push(esc(x.show)));
    return `<div class="t${t}"><p class="rankhead">${TIER[t]}<span>${t} point${t>1?"s":""}</span></p><ul class="list">${all.filter(x => !x.group || x.show===you).map(x =>
      `<li class="${x.show===you?"you":""}"><b>${esc(x.show)}</b><span>${esc(x.fact)}</span></li>`).join("")}</ul>${Object.entries(groups).map(([g,l]) =>
      `<details class="more"><summary>${esc(g)} (${l.length})</summary><p>${l.join(", ")}</p></details>`).join("")}</div>`; }).join("");
}
const ladder = rk => `<ol class="ladder">${[...RANKS].map((x,i) => { const end = RANKS[i+1] ? RANKS[i+1][0]-1 : MAX;
  return `<li class="${x===rk?"you":""}"${x===rk?' aria-current="true"':""}><span>${x[1]}</span><span>${x[0]} to ${end}</span></li>`; }).reverse().join("")}</ol>`;
const sum = a => a.reduce((s,t) => s+t, 0);
/* on a phone, come back up to the street when a result lands */
const toTop = () => { if(scrollY > 40) scrollTo({top:0, behavior:reduce?"auto":"smooth"}); };

/* ---------- scene ---------- */
const road = $("road"), exit = $("exit"), car = $("car");
const RL = road.getTotalLength(), XL = exit.getTotalLength();
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
/* stops are little San Francisco street signs */
const sign = (x, y, name) => { const w = name.length*5.9 + 14;
  return `<g class="sign" transform="translate(${x.toFixed(0)} ${y.toFixed(0)})"><path d="M0 0 V19" stroke="#5b6476" stroke-width="2"/><rect x="${(-w/2).toFixed(1)}" y="-8" width="${w.toFixed(1)}" height="16" rx="2.5"/><text y="3.8" text-anchor="middle">${name}</text></g>`; };
$("labels").innerHTML = [1,2,3].map(t => { const p = road.getPointAtLength(RL*STOP[t]), right = p.x >= 255;
  return sign(p.x + (right?1:-1)*(TIER[t].length*2.95 + 30), p.y-8, TIER[t]); }).join("") + sign(462, 446, TIER[4]);
function lenFor(t){ return t===4 ? XL : RL*STOP[t]; }
const SZ = 1.35; /* cable car size on the scene */
/* camera: the whole hill while a question is open, then it zooms in and follows the cable car */
const svgEl = car.ownerSVGElement, TOP = -84, FULL = {x:0, y:TOP, w:500, h:604}, ZOOM_W = 230;
let cam = {...FULL}, camGoal = "full", camRaf = 0, camT = 0, anim = 0, carAt = 0, arriveTier = null;
function camTarget(){
  if(camGoal !== "car") return FULL;
  const a = exit.getPointAtLength(Math.max(0, Math.min(carAt, XL-1)));
  const w = ZOOM_W, h = w*FULL.h/FULL.w;
  return {x: Math.max(0, Math.min(500-w, a.x - w/2)), y: Math.max(TOP, Math.min(520-h, a.y - h*.58)), w, h};
}
function camTick(now){
  /* time-based easing so it glides the same on any phone; sideways it follows more lazily than up and down,
     so the zig-zag of the street does not swing the view */
  const t = camTarget(), dt = camT ? Math.min(.05, (now-camT)/1000) : .016; camT = now;
  const ease = tau => reduce ? 1 : 1 - Math.exp(-dt/tau);
  const fast = camGoal === "car" && carAt > RL;
  const kx = ease(fast ? .35 : .9), ky = ease(fast ? .3 : .55), kw = ease(.6);
  cam = {x: cam.x+(t.x-cam.x)*kx, y: cam.y+(t.y-cam.y)*ky, w: cam.w+(t.w-cam.w)*kw, h: cam.h+(t.h-cam.h)*kw};
  const done = Math.abs(t.x-cam.x)+Math.abs(t.y-cam.y)+Math.abs(t.w-cam.w) < .15;
  if(done) cam = {...t};
  /* never look past the edge of the picture while it zooms */
  cam.x = Math.max(0, Math.min(500-cam.w, cam.x)); cam.y = Math.max(TOP, Math.min(520-cam.h, cam.y));
  svgEl.setAttribute("viewBox", `${cam.x.toFixed(2)} ${cam.y.toFixed(2)} ${cam.w.toFixed(2)} ${cam.h.toFixed(2)}`);
  if(done){ camRaf = 0; camT = 0; } else camRaf = requestAnimationFrame(camTick);
}
function camTo(goal){ camGoal = goal; stage.classList.toggle("zoom", goal === "car"); $("labels").style.opacity = goal === "car" ? 0 : 1; if(!camRaf) camRaf = requestAnimationFrame(camTick); }
function place(len){
  const L = Math.max(0, Math.min(len, XL - 1));
  const a = exit.getPointAtLength(L);
  /* drawn from the side, so it stays upright. It looks a little behind and ahead to face the way it is going,
     narrows as it swings round each hairpin instead of flipping, and tilts gently with the slope */
  const p0 = exit.getPointAtLength(Math.max(0, L-12)), p1 = exit.getPointAtLength(Math.min(XL-1, L+12));
  const dx = p1.x-p0.x, dy = p1.y-p0.y;
  const sx = (dx < 0 ? -1 : 1) * Math.max(.3, Math.min(1, Math.abs(dx)/14));
  const ang = Math.max(-10, Math.min(10, Math.atan2(dy, Math.abs(dx)+.001)*180/Math.PI));
  if(camGoal === "car" && !camRaf) camRaf = requestAnimationFrame(camTick);
  car.setAttribute("transform", `translate(${a.x.toFixed(1)} ${a.y.toFixed(1)}) scale(${(sx*SZ).toFixed(3)} ${SZ}) rotate(${ang.toFixed(1)})`);
}
function confetti(){
  if(reduce) return;
  const cols = ["#c0362c","#f2c94c","#ffffff","#e8577a","#7fb3d5"];
  $("confetti").innerHTML = Array.from({length:46},(_,i)=>{
    const dx = -(20+Math.random()*300), dy = -(40+Math.random()*230), r = Math.round(Math.random()*540-270);
    return `<rect class="cf" x="486" y="478" width="6" height="9" rx="1" fill="${cols[i%cols.length]}" style="--dx:${dx.toFixed(0)}px;--dy:${dy.toFixed(0)}px;--r:${r}deg;animation-delay:${(Math.random()*.25).toFixed(2)}s"/>`; }).join("");
}
/* when the cable car stops: a ring pulses out, the bell rings, and the car rocks on its springs */
function tag(x, y, name){
  if(!name) return "";
  const w = name.length*7.4 + 24;
  return `<g class="tag"><g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><rect x="${(-w/2).toFixed(1)}" y="-13" width="${w.toFixed(1)}" height="23" rx="11.5" fill="#fffaf2" stroke="#2a1c17" stroke-opacity=".18"/><text y="3" text-anchor="middle">${name}</text></g></g>`;
}
function arrive(){
  if(reduce) return;
  const a = exit.getPointAtLength(Math.max(0, Math.min(carAt, XL-1)));
  $("fx").innerHTML = `<circle class="ping" cx="${a.x.toFixed(1)}" cy="${(a.y-30).toFixed(1)}" r="34"/>`;
  $("fx2").innerHTML = arriveTier == null ? "" : tag(a.x, a.y-112, TIER[arriveTier]) + `<text class="ding" x="${(a.x+52).toFixed(0)}" y="${(a.y-70).toFixed(0)}" text-anchor="middle">ding ding</text>`;
  const rock = $("rock"), t0 = performance.now();
  const sway = now => { const k = (now-t0)/700; if(k>=1){ rock.removeAttribute("transform"); return; }
    rock.setAttribute("transform", `translate(${(Math.sin(k*Math.PI*3)*2.2*(1-k)).toFixed(2)} 0)`); anim = requestAnimationFrame(sway); };
  anim = requestAnimationFrame(sway);
}
function clearFx(){ for(const id of ["confetti","fx","fx2"]) $(id).innerHTML = ""; }
function drive(to){
  cancelAnimationFrame(anim); clearFx();
  const from = carAt, off = to >= XL - 1;
  /* a normal stop rolls slowly for suspense; a deep cut is quicker so it never drags */
  const dur = reduce ? 0 : (off ? 2300 : 1300 + Math.abs(to-from)*4.2), t0 = performance.now();
  /* a normal stop creeps into place; a deep cut speeds up and keeps going off the screen */
  const ease = off ? (x => 1 - Math.cos(x*Math.PI/2)) : (x => x<.5 ? 4*x*x*x : 1-((-2*x+2)**3)/2);
  const tick = now => { const k = dur ? Math.max(0, Math.min(1,(now-t0)/dur)) : 1; carAt = from + (to-from)*ease(k); place(carAt);
    if(k<1) anim = requestAnimationFrame(tick);
    else if(off){ camTo("full"); confetti(); if(arriveTier == null) parade(); } /* pull back to the whole hill once the car is gone */
    else if(to > 0) arrive(); };
  anim = requestAnimationFrame(tick);
}
function atTop(){ cancelAnimationFrame(anim); clearFx(); carAt = 0; place(0); }
/* Inner circle or better brings the couple back for a victory lap along the bottom street */
function parade(){
  const t0 = performance.now() + (reduce ? 0 : 500), x1 = 200;
  const roll = now => { const k = reduce ? 1 : Math.max(0, Math.min(1, (now-t0)/2600)), e = 1-(1-k)**3;
    car.setAttribute("transform", `translate(${(-80 + (x1+80)*e).toFixed(1)} 480) scale(${SZ})`);
    if(k<1) anim = requestAnimationFrame(roll); };
  anim = requestAnimationFrame(roll);
}
/* a small flag stays at every stop you have earned */
function flags(tiers){
  $("pins").innerHTML = tiers.map((t,k) => { if(!t) return "";
    const q = t===4 ? {x:300+k*13, y:462} : road.getPointAtLength(RL*STOP[t]);
    return `<g transform="translate(${(t===4?q.x:q.x+(k-1)*9).toFixed(1)} ${q.y.toFixed(1)})"><path d="M0 0 V-22" stroke="#fff" stroke-width="2"/><path d="M0 -22 L14 -18 L0 -14Z" fill="var(--acc)"/></g>`; }).join("");
}

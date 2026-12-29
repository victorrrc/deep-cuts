const ROUNDS = window.DEEP_CUTS_ROUNDS || []; /* questions live in questions.js */
const TIER = ["Stuck at the top","Tourist pick","Local","Insider","Deep cut"];
/* Points: tourist pick 1, local 2, insider 3, deep cut 4.
   Final ranks scale with the number of rounds and sit 2 or 3 points apart (Victor, Dec 23: "easier to move up", "more generous still").
   With 5 rounds (20 points) they start at 0, 3, 6, 8, 11 and 13. With 4 rounds (16 points): 0, 3, 5, 7, 9 and 11.
   To rename the top rank, change TOP_RANK only. */
const NR = ROUNDS.length, MAX = NR*4, at = share => Math.round(MAX*share);
const TOP_RANK = "Honorary Cao";
const RANKS = [[0,"New friend","You are just getting to know them. The reception is a great place to start."],
  [at(.16),"Good company","You know the big stuff. Pull up a chair and ask for a story."],
  [at(.3),"Certified local","You know them well. A solid run."],
  [at(.41),"Good neighbor","Close enough to borrow sugar."],
  [at(.55),"Inner circle","Woah. You know the turns most people miss."],
  [at(.66),TOP_RANK,"You know the deep cuts. You are basically family."]];
const rankFor = sc => [...RANKS].reverse().find(x => sc >= x[0]);
const DRIVE_OFF_AT = RANKS[4][0]; /* Inner circle or better: the car drives off and comes back for a victory lap */
/*STOPS*/

const $ = id => document.getElementById(id);
const card = $("card"), stage = document.querySelector(".deck");
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* ---------- card pieces ---------- */
/* the red ticket stub: where you are, and the points from each stop so far */
const stub = (label, tiers, now, punched) => `<div class="stub"><span>${label}</span><ol class="stops" aria-label="Points so far: ${sum(tiers)}">${ROUNDS.map((_,k) =>
  `<li class="${k<tiers.length?"on":k===now?"now":""}${punched && k===tiers.length-1?" punch":""}">${k<tiers.length?tiers[k]:""}</li>`).join("")}</ol></div>`;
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
/* how far the next rank is, for the last screen */
const toNext = sc => { const n = RANKS.find(x => x[0] > sc); if(!n) return "";
  const d = n[0]-sc; return `<p class="note">${d} point${d>1?"s":""} away from ${n[1]}.</p>`; };
/* a new question on a computer: the keyboard goes straight to the answer box. A phone waits for a tap, so the street stays in view */
const focusAnswer = () => { if(matchMedia("(pointer:fine)").matches) $("g").focus({preventScroll:true}); };
/* on a phone, come back up to the street when a result lands */
const toTop = () => { if(scrollY > 40) scrollTo({top:0, behavior:reduce?"auto":"smooth"}); };

/* ---------- scene ---------- */
const road = $("road"), exit = $("exit"), car = $("car");
const RL = road.getTotalLength(), XL = exit.getTotalLength();
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
/* stops are little San Francisco street signs */
const sign = (x, y, name) => { const w = name.length*5.9 + 14;
  return `<g class="sign" transform="translate(${x.toFixed(0)} ${y.toFixed(0)})"><path d="M0 0 V19" stroke="#5b6476" stroke-width="2"/><rect x="${(-w/2).toFixed(1)}" y="-8" width="${w.toFixed(1)}" height="16" rx="2.5"/><text y="3.8" text-anchor="middle">${name}</text></g>`; };
$("labels").innerHTML = [1,2,3].map(t => { const p = road.getPointAtLength(RL*BEND[t]);
  return sign(p.x + TIER[t].length*2.95 + 26, p.y-6, TIER[t]); }).join("") + sign(462, STREET-6, TIER[4]);
function lenFor(t){ return t===4 ? XL : RL*STOP[t]; }
/* where the car parks for a final score: never on a hairpin, where it would be seen end on */
function parkAt(sc){
  let L = RL*(0.03 + 0.95*sc/MAX);
  const flat = l => Math.abs(exit.getPointAtLength(l+12).x - exit.getPointAtLength(l-12).x) > 21;
  while(L < RL-40 && !(flat(L) && flat(L-14) && flat(L+14))) L += 5;
  return L;
}
/* how the two of them feel: 1 tourist pick, 2 local, 3 insider, 4 deep cut, anything else the everyday smile */
function feel(t){ if(t >= 1) car.dataset.mood = t; else delete car.dataset.mood; }
/* Yuumi hides in a new spot for each question, and on the last one she rides on the roof. Tap her and she says so */
const YUUMI = [...document.querySelectorAll(".yu")]; /* the four spots on the hill, then the roof */
let aboard = false;
function hideYuumi(i){
  const k = i >= NR-1 ? YUUMI.length-1 : i % (YUUMI.length-1);
  aboard = k === YUUMI.length-1;
  YUUMI.forEach((g,j) => j === k ? g.removeAttribute("display") : g.setAttribute("display","none"));
}
YUUMI.forEach(g => g.addEventListener("click", () => {
  const m = g.dataset.x ? null : car.getAttribute("transform").match(/-?[\d.]+/g).map(Number);
  const x = m ? m[0] + 20*Math.sign(m[2]) : +g.dataset.x, y = m ? m[1]-124 : g.dataset.y-32;
  $("fx2").innerHTML = `<text class="ding meow" x="${clamp(x,24,476)}" y="${y}" text-anchor="middle">meow</text>`;
}));
/* the number on the side of the car always reads forward */
const faceNumber = dir => car.querySelectorAll(".no").forEach(n => n.setAttribute("transform", `scale(${dir} 1)`));
const PACE = 1.9; /* milliseconds per step of road on a normal stop: higher is slower */
const SZ = 1.35; /* cable car size on the scene */
/* camera: "top" is the bridge and the first bends while a question is open. "car" zooms in and rides along,
   "ride" follows at full width, and "bottom" is the flat street,
   "cheer" is a closer look at the two of them back on that street */
const svgEl = car.ownerSVGElement, title = document.querySelector(".title"), TOP = -84, W = 500, H = 604, ZOOM_W = 250, CHEER_W = 300, PARK = 200;
let cam = {x:0, y:TOP, w:W, h:H}, camGoal = "top", camRaf = 0, camT = 0, anim = 0, carAt = 0, arriveTier = null;
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
function camTarget(){
  if(camGoal === "top") return {x:0, y:TOP, w:W, h:H};
  if(camGoal === "bottom") return {x:0, y:BOTTOM-H, w:W, h:H};
  if(camGoal === "cheer") return {x:PARK-CHEER_W/2, y:BOTTOM-CHEER_W*H/W, w:CHEER_W, h:CHEER_W*H/W};
  const a = exit.getPointAtLength(clamp(carAt, 0, XL-1)), w = camGoal === "car" ? ZOOM_W : W, h = w*H/W;
  return {x: clamp(a.x - w/2, 0, W-w), y: clamp(a.y - h*(camGoal === "car" ? .52 : .56), TOP, BOTTOM-h), w, h};
}
function camTick(now){
  /* time-based easing so it glides the same on any phone; sideways it follows more lazily than up and down,
     so the zig-zag of the street does not swing the view */
  const t = camTarget(), dt = camT ? Math.min(.05, (now-camT)/1000) : .016; camT = now;
  const ease = tau => reduce ? 1 : 1 - Math.exp(-dt/tau);
  const fast = camGoal === "car" && carAt > RL;
  const kx = ease(fast ? .35 : .9), ky = ease(camGoal === "car" ? .2 : fast ? .3 : .5), kw = ease(.6);
  cam = {x: cam.x+(t.x-cam.x)*kx, y: cam.y+(t.y-cam.y)*ky, w: cam.w+(t.w-cam.w)*kw, h: cam.h+(t.h-cam.h)*kw};
  const done = Math.abs(t.x-cam.x)+Math.abs(t.y-cam.y)+Math.abs(t.w-cam.w) < .15;
  if(done) cam = {...t};
  /* never look past the edge of the picture while it zooms */
  cam.x = clamp(cam.x, 0, W-cam.w); cam.y = clamp(cam.y, TOP, BOTTOM-cam.h);
  svgEl.setAttribute("viewBox", `${cam.x.toFixed(2)} ${cam.y.toFixed(2)} ${cam.w.toFixed(2)} ${cam.h.toFixed(2)}`);
  title.style.opacity = clamp(1 - (cam.y-TOP)/45 - (W-cam.w)/60, 0, 1).toFixed(2); /* the title belongs to the sky */
  if(done){ camRaf = 0; camT = 0; } else camRaf = requestAnimationFrame(camTick);
}
function camTo(goal){ camGoal = goal; $("labels").style.opacity = goal === "car" ? 0 : 1; if(!camRaf) camRaf = requestAnimationFrame(camTick); }
function place(len){
  const L = Math.max(0, Math.min(len, XL - 1));
  const a = exit.getPointAtLength(L);
  /* drawn from the side, so it stays upright. It looks a little behind and ahead to face the way it is going,
     narrows as it swings round each hairpin instead of flipping, and tilts gently with the slope */
  const p0 = exit.getPointAtLength(Math.max(0, L-12)), p1 = exit.getPointAtLength(Math.min(XL-1, L+12));
  const dx = p1.x-p0.x, dy = p1.y-p0.y;
  const sx = (dx < 0 ? -1 : 1) * Math.max(.3, Math.min(1, Math.abs(dx)/14));
  const ang = Math.max(-10, Math.min(10, Math.atan2(dy, Math.abs(dx)+.001)*180/Math.PI));
  if((camGoal === "car" || camGoal === "ride") && !camRaf) camRaf = requestAnimationFrame(camTick);
  faceNumber(sx < 0 ? -1 : 1);
  car.setAttribute("transform", `translate(${a.x.toFixed(1)} ${a.y.toFixed(1)}) scale(${(sx*SZ).toFixed(3)} ${SZ}) rotate(${ang.toFixed(1)})`);
}
function confetti(){
  if(reduce) return;
  const cols = ["#c0362c","#f2c94c","#ffffff","#e8577a","#7fb3d5"];
  $("confetti").innerHTML = Array.from({length:46},(_,i)=>{
    const dx = -(20+Math.random()*300), dy = -(40+Math.random()*230), r = Math.round(Math.random()*540-270);
    return `<rect class="cf" x="486" y="${STREET+26}" width="6" height="9" rx="1" fill="${cols[i%cols.length]}" style="--dx:${dx.toFixed(0)}px;--dy:${dy.toFixed(0)}px;--r:${r}deg;animation-delay:${(Math.random()*.25).toFixed(2)}s"/>`; }).join("");
}
/* when the cable car stops: a ring pulses out, the bell rings, and the car rocks on its springs */
function tag(x, y, name){
  if(!name) return "";
  const w = name.length*7.4 + 24;
  return `<g class="tag"><g transform="translate(${x.toFixed(1)} ${y.toFixed(1)})"><rect x="${(-w/2).toFixed(1)}" y="-13" width="${w.toFixed(1)}" height="23" rx="11.5" fill="#fffaf2" stroke="#2a1c17" stroke-opacity=".18"/><text y="3" text-anchor="middle">${name}</text></g></g>`;
}
function arrive(){
  feel(arriveTier);
  if(reduce) return;
  const a = exit.getPointAtLength(Math.max(0, Math.min(carAt, XL-1)));
  $("fx").innerHTML = `<circle class="ping" cx="${a.x.toFixed(1)}" cy="${(a.y-30).toFixed(1)}" r="34"/>`;
  $("fx2").innerHTML = arriveTier == null ? "" : tag(a.x, a.y-(aboard?130:112), TIER[arriveTier]) + `<text class="ding" x="${(a.x+52).toFixed(0)}" y="${(a.y-70).toFixed(0)}" text-anchor="middle">ding ding</text>`;
  const rock = $("rock"), t0 = performance.now();
  const sway = now => { const k = (now-t0)/700; if(k>=1){ rock.removeAttribute("transform"); return; }
    rock.setAttribute("transform", `translate(${(Math.sin(k*Math.PI*3)*2.2*(1-k)).toFixed(2)} 0)`); anim = requestAnimationFrame(sway); };
  anim = requestAnimationFrame(sway);
}
function clearFx(){ for(const id of ["confetti","fx","fx2"]) $(id).innerHTML = ""; }
let hurry = false, rideNo = 0;
/* done runs once, when the car has stopped or, for a deep cut, when it leaves the road. step runs on every frame before that */
function drive(to, done, step){
  cancelAnimationFrame(anim); clearFx(); hurry = false;
  const from = carAt, off = to >= XL - 1, no = ++rideNo;
  let cheering = false;
  const land = wait => { const f = done; done = null; if(!f) return;
    if(wait) setTimeout(() => { if(no === rideNo) f(); }, wait); else f(); };
  feel(0);
  /* a normal stop rolls slowly for suspense; a deep cut is quicker so it never drags */
  const dur = reduce ? 0 : (off ? 3000 : 1300 + Math.abs(to-from)*PACE), t0 = performance.now();
  /* a normal stop creeps into place; a deep cut speeds up and keeps going off the screen */
  const ease = off ? (x => 1 - Math.cos(x*Math.PI/2)) : (x => x<.5 ? 4*x*x*x : 1-((-2*x+2)**3)/2);
  const tick = now => { const k = dur && !hurry ? Math.max(0, Math.min(1,(now-t0)/dur)) : 1; carAt = from + (to-from)*ease(k); place(carAt);
    /* past the last stop there is only one place left to go, so the two of them start cheering */
    if(off && !cheering && carAt > RL*STOP[3]){ cheering = true; feel(arriveTier); }
    if(k<1 && done){ step?.(carAt); if(off && carAt >= RL) land(hurry ? 0 : 250); }
    if(k<1) anim = requestAnimationFrame(tick);
    else if(off){ land(0); camTo("bottom"); confetti(); parade(); } /* pull back to the street once the car is gone, and bring them back cheering */
    else { if(to > 0) arrive(); step?.(carAt); land(reduce || hurry ? 0 : 450); } }; /* one beat for the bell before the card turns */
  anim = requestAnimationFrame(tick);
}
/* back to the top of the hill: it climbs the road again, unless it already drove off */
function atTop(now){
  cancelAnimationFrame(anim); clearFx(); feel(0); hideYuumi(S.i); rideNo++;
  const from = carAt, t0 = performance.now();
  if(now || reduce || from < 1 || from > RL){ carAt = 0; place(0); return; }
  const dur = 450 + from*.35;
  const climb = now => { const k = Math.max(0, Math.min(1,(now-t0)/dur)); carAt = from*(1 - (k<.5 ? 2*k*k : 1-(-2*k+2)**2/2)); place(carAt);
    if(k<1) anim = requestAnimationFrame(climb); };
  anim = requestAnimationFrame(climb);
}
/* ---------- the reveal waits for the ride ----------
   While the car rolls, the card shows only the answer and which stops are behind it. The points land when the car does.
   A screen reader hears the result once, when it is final (aria-busy). */
const quiet = on => on ? card.setAttribute("aria-busy","true") : card.removeAttribute("aria-busy");
const along = L => { let k = 0; while(k < 4 && L >= RL*STOP[k+1] - .5) k++; /* 0 to 4 stops passed, and how far to the next */
  const a = k ? RL*STOP[k] : 0, b = k < 4 ? RL*STOP[k+1] : L + 1; return [k, k + (L-a)/(b-a)]; };
let landedAt = 0;
const justLanded = () => performance.now() - landedAt < 250; /* a press meant for "Skip the ride" never hits the button that replaces it */
function roll(head, guess, t, landed){
  arriveTier = t; toTop();
  if(reduce){ drive(lenFor(t)); landed(); return; }
  quiet(true);
  card.innerHTML = `${head}<h2 class="said">${esc(guess)}</h2><ol class="route" aria-hidden="true">${TIER.slice(1).map((n,k) => `<li class="t${k+1}">${n}</li>`).join("")}</ol>
    <div class="row"><button class="ghost" id="sk">Skip the ride</button></div>`;
  const route = card.querySelector(".route"), stops = [...route.children];
  $("sk").addEventListener("click", () => { hurry = true; });
  $("sk").focus({preventScroll:true, focusVisible:false});
  cancelAnimationFrame(anim); carAt = 0; place(0);
  drive(lenFor(t), () => { landedAt = performance.now(); quiet(false); landed(); }, L => {
    const [n, x] = along(L);
    route.style.setProperty("--go", clamp((x-.5)/4 + (x<1 ? (1-x)*.125 : 0), 0, 1).toFixed(4));
    stops.forEach((s,k) => s.classList.toggle("on", k < n)); });
}
/* the last ride: the score climbs with the car and the rank changes as it passes each one */
function finalRide(sc){
  arriveTier = null; atTop(true); camTo("ride");
  const off = sc >= DRIVE_OFF_AT, to = off ? XL : parkAt(sc), end = off ? RL : to;
  if(reduce) return drive(to);
  const name = card.querySelector(".rank"), num = card.querySelector(".score b");
  const show = n => { name.textContent = rankFor(n)[1]; num.textContent = n; };
  quiet(true); card.classList.add("counting"); show(0);
  drive(to, () => { quiet(false); show(sc); card.classList.remove("counting"); }, L => show(Math.min(sc, Math.floor(sc*L/end))));
}
/* a deep cut, or a final rank of Inner circle or better, brings the couple back for a lap along the bottom street */
function parade(){
  feel(4); faceNumber(1); if(arriveTier === 4) camTo("cheer");
  const t0 = performance.now() + (reduce ? 0 : 500), x1 = PARK;
  const roll = now => { const k = reduce ? 1 : Math.max(0, Math.min(1, (now-t0)/2600)), e = 1-(1-k)**3;
    car.setAttribute("transform", `translate(${(-80 + (x1+80)*e).toFixed(1)} ${STREET+28}) scale(${SZ})`);
    if(k<1) anim = requestAnimationFrame(roll); };
  anim = requestAnimationFrame(roll);
}
/* a small flag stays at every stop you have earned. The newest one is planted when the car gets there */
function flags(tiers, planted){
  $("pins").innerHTML = tiers.map((t,k) => { if(!t) return "";
    const q = t===4 ? {x:300+k*13, y:STREET+10} : road.getPointAtLength(RL*STOP[t]);
    return `<g transform="translate(${(t===4?q.x:q.x+(k-1)*9).toFixed(1)} ${q.y.toFixed(1)})"><g${planted && k===tiers.length-1?' class="plant"':""}><path d="M0 0 V-22" stroke="#fff" stroke-width="2"/><path d="M0 -22 L14 -18 L0 -14Z" fill="var(--acc)"/></g></g>`; }).join("");
}

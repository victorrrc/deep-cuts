/* ---------- the public game: nothing is saved or sent ---------- */
let S = {i:0, picks:[], phase:"ask", peek:[], tries:[]};
const tiers = () => S.picks.map(p => p ? p.t : 0);

let moved = false; /* true once the guest has played, so the page never grabs the keyboard on arrival */
function render(rolling){
  quiet(false); card.classList.remove("counting");
  flags(rolling ? tiers().slice(0, S.i) : tiers());
  if(S.phase==="done") return renderDone();
  const r = ROUNDS[S.i], label = `Question ${S.i+1} of ${NR}`;
  camTo(S.phase==="reveal" ? "car" : "top");
  if(S.phase==="ask"){
    atTop();
    card.innerHTML = `${stub(label, tiers(), S.i)}<h2><label for="g">${esc(r.q)}</label></h2>
      <form id="f"><input id="g" maxlength="60" ${r.type==="number"?`type="number" inputmode="decimal" step="${r.step||1}" placeholder="Years"`:'type="text" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="One answer"'} enterkeyhint="go" required><button>Let it roll</button></form>
      <p class="note">${esc(r.hint)}${S.i?"":" The deeper your answer, the farther the cable car rolls."}</p>`;
    $("f").addEventListener("submit", e => { e.preventDefault(); answer($("g").value); });
    if(moved) focusAnswer(); moved = true;
    return;
  }
  if(S.phase==="confirm"){
    const pd = S.pending;
    card.innerHTML = `${stub(label, tiers(), S.i)}<h2>Did you mean ${esc(pd.tr)}?</h2><p>You typed <b>${esc(pd.guess)}</b>.</p>
      <div class="row"><button class="ghost" id="no">No, keep mine</button><button id="yes">Yes</button></div>`;
    const finish = take => { const tr = r.tiers.find(x => x.show===pd.tr);
      S.picks[S.i] = take && tr ? {guess:tr.show, t:tr.t, show:tr.show} : {guess:pd.guess, t:0, show:null};
      delete S.pending; S.phase = "reveal"; save(); render(true); };
    $("yes").addEventListener("click", () => finish(true));
    $("no").addEventListener("click", () => finish(false));
    $("yes").focus({preventScroll:true, focusVisible:false});
    return;
  }
  const p = S.picks[S.i];
  if(rolling) return roll(stub(label, tiers().slice(0, S.i), S.i), p.show || p.guess, p.t, () => reveal(true));
  arriveTier = p.t; drive(lenFor(p.t)); reveal();
}

function reveal(landed){
  const r = ROUNDS[S.i], label = `Question ${S.i+1} of ${NR}`, p = S.picks[S.i];
  const peeked = !!S.peek[S.i], canRetry = p.t<4 && !peeked, last = S.i === NR-1;
  flags(tiers(), landed);
  const hit = p.show ? r.tiers.find(x => x.show===p.show) : null, off = r.type==="number" ? Math.abs(Number(p.guess)-r.answer) : 0;
  const key = r.type==="text" ? keyHtml(r, p.show)
    : `<div class="ans t4"><b>${r.answer} ${esc(r.unit)}</b>${esc(r.fact)}</div><p class="note">${off<0.005?"You were spot on.":`You were ${Math.round(off*100)/100} off.`}</p>`;
  card.innerHTML = `${stub(label, tiers(), S.i, landed)}${verdict(p.t, p.guess, hit)}
    ${canRetry?`<p class="note" id="rn">You can guess again until you open the answers.</p>`:""}
    <div class="row">${canRetry?`<button class="ghost" id="ga">Guess again</button>`:""}<button id="nx">${last?"See my rank":"Next question"}</button></div>
    <details class="key"${peeked?" open":""}><summary>${r.type==="text"?"See every answer":"See the answer"}</summary>${key}</details>`;
  /* opening the answers ends this round's guesses, so nobody retries with the key in view */
  card.querySelector(".key").addEventListener("toggle", e => { if(!e.target.open || S.peek[S.i]) return;
    S.peek[S.i] = true; save(); $("ga")?.remove(); $("rn")?.remove(); });
  $("ga")?.addEventListener("click", () => { if(justLanded()) return; S.picks.length = S.i; S.phase = "ask"; save(); render(); });
  $("nx").addEventListener("click", () => { if(justLanded()) return; if(last) S.phase = "done"; else { S.i++; S.phase = "ask"; } save(); render(); toTop(); });
  $("nx").focus({preventScroll:true, focusVisible:false});
}

function answer(raw){
  const r = ROUNDS[S.i], v = String(raw).trim().slice(0,60); if(!v) return;
  S.tries[S.i] = (S.tries[S.i]||0) + 1;
  let t = 0, show = null;
  if(r.type==="text"){ const m = matchText(r, v);
    if(m.near){ S.pending = {guess:v, tr:m.near.show}; S.phase = "confirm"; save(); render(); return; }
    if(m.hit){ t = m.hit.t; show = m.hit.show; } }
  else { const x = Number(v), off = Math.abs(x - r.answer);
    /* a band is either a range (min to max) or a distance from the answer (within) */
    const b = r.bands.find(b => b.min!=null ? x >= b.min-1e-9 && x <= b.max+1e-9 : off <= b.within); t = b ? b.t : 0; }
  S.picks[S.i] = {guess:v, t, show};
  S.phase = "reveal"; save(); render(true);
}

function renderDone(){
  const sc = sum(tiers()), rk = rankFor(sc);
  const tries = k => (S.tries[k]||1)>1 ? `, ${S.tries[k]} guesses` : "";
  /* the shared text has the score only, never the answers */
  const share = `Cao Far Can You Go? ${rk[1]}, ${sc} of ${MAX} points.\n${S.picks.map((p,k) => `${k+1}. ${TIER[p.t]}${tries(k)}`).join("\n")}\n${location.origin + location.pathname}`;
  card.innerHTML = `${stub("Your rank", tiers())}<h2 class="rank">${esc(rk[1])}</h2><p class="score"><b>${sc}</b> of ${MAX} points</p><div class="after"><p>${esc(rk[2])}</p>${toNext(sc)}</div>
    <ol class="recap">${S.picks.map((p,k) => `<li>${pts(p.t)}<div><b>${esc(p.show || p.guess)}${ROUNDS[k].type==="number"?" "+esc(ROUNDS[k].unit):""}</b><br><span>${TIER[p.t]}${tries(k)}</span></div></li>`).join("")}</ol>
    <div class="row"><button class="ghost" id="ag">Play again</button><button id="cp">Share my rank</button></div>
    <p class="note" id="nt" role="status"></p><pre id="sh" hidden>${esc(share)}</pre>
    <h3>All the ranks</h3>${ladder(rk)}`;
  finalRide(sc);
  $("cp").addEventListener("click", async () => {
    if(navigator.share && matchMedia("(pointer:coarse)").matches){ try { await navigator.share({text:share}); return; } catch(e){ if(e.name==="AbortError") return; } }
    try { await navigator.clipboard.writeText(share); $("nt").textContent = "Copied. Paste it in the group chat."; }
    catch { $("sh").hidden = false; const s = getSelection(), rg = document.createRange(); rg.selectNodeContents($("sh")); s.removeAllRanges(); s.addRange(rg); $("nt").textContent = "Selected. Copy it from your phone's menu."; }
  });
  $("ag").addEventListener("click", () => { S = {i:0, picks:[], phase:"ask", peek:[], tries:[]}; moved = true; save(); render(); toTop(); });
}

function save(){ window.claude?.hot?.snapshot?.(() => S); }
function start(d){
  if(d && Array.isArray(d.picks) && Array.isArray(d.tries)) S = d;
  render();
}
window.claude?.hot?.ready ? window.claude.hot.ready(start) : start(window.claude?.hot?.data);

/* ---------- the public game: nothing is saved or sent ---------- */
let S = {i:0, picks:[], phase:"ask", peek:[], tries:[]};
const tiers = () => S.picks.map(p => p ? p.t : 0);

function render(){
  flags(tiers());
  if(S.phase==="done") return renderDone();
  const r = ROUNDS[S.i], label = `Question ${S.i+1} of ${NR}`;
  camTo(S.phase==="reveal" ? "car" : "full");
  if(S.phase==="ask"){
    atTop();
    card.innerHTML = `${stub(label, tiers(), S.i)}<h2><label for="g">${esc(r.q)}</label></h2>
      <form id="f"><input id="g" maxlength="60" ${r.type==="number"?`type="number" inputmode="decimal" step="${r.step||1}" placeholder="Years"`:'type="text" autocomplete="off" autocapitalize="off" placeholder="One answer"'} required><button>Let it roll</button></form>
      <p class="note">${esc(r.hint)}${S.i?"":" The deeper your answer, the farther the cable car rolls."}</p>`;
    $("f").addEventListener("submit", e => { e.preventDefault(); answer($("g").value); });
    return;
  }
  if(S.phase==="confirm"){
    const pd = S.pending;
    card.innerHTML = `${stub(label, tiers(), S.i)}<h2>Did you mean ${esc(pd.tr)}?</h2><p>You typed <b>${esc(pd.guess)}</b>.</p>
      <div class="row"><button class="ghost" id="no">No, keep mine</button><button id="yes">Yes</button></div>`;
    const finish = take => { const tr = r.tiers.find(x => x.show===pd.tr);
      S.picks[S.i] = take && tr ? {guess:tr.show, t:tr.t, show:tr.show} : {guess:pd.guess, t:0, show:null};
      delete S.pending; S.phase = "reveal"; save(); render(); };
    $("yes").addEventListener("click", () => finish(true));
    $("no").addEventListener("click", () => finish(false));
    $("yes").focus({preventScroll:true, focusVisible:false});
    return;
  }
  const p = S.picks[S.i], peeked = !!S.peek[S.i], canRetry = p.t<4 && !peeked, last = S.i === NR-1;
  arriveTier = p.t; toTop(); drive(lenFor(p.t));
  const hit = p.show ? r.tiers.find(x => x.show===p.show) : null, off = r.type==="number" ? Math.abs(Number(p.guess)-r.answer) : 0;
  const key = r.type==="text" ? keyHtml(r, p.show)
    : `<div class="ans t4"><b>${r.answer} ${esc(r.unit)}</b>${esc(r.fact)}</div><p class="note">${off<0.005?"You were spot on.":`You were ${Math.round(off*100)/100} off.`}</p>`;
  card.innerHTML = `${stub(label, tiers(), S.i)}${verdict(p.t, p.guess, hit)}
    ${canRetry?`<p class="note" id="rn">You can guess again until you open the answers.</p>`:""}
    <div class="row">${canRetry?`<button class="ghost" id="ga">Guess again</button>`:""}<button id="nx">${last?"See my rank":"Next question"}</button></div>
    <details class="key"${peeked?" open":""}><summary>${r.type==="text"?"See every answer":"See the answer"}</summary>${key}</details>`;
  /* opening the answers ends this round's guesses, so nobody retries with the key in view */
  card.querySelector(".key").addEventListener("toggle", e => { if(!e.target.open || S.peek[S.i]) return;
    S.peek[S.i] = true; save(); $("ga")?.remove(); $("rn")?.remove(); });
  $("ga")?.addEventListener("click", () => { S.picks.length = S.i; S.phase = "ask"; save(); render(); });
  $("nx").addEventListener("click", () => { if(last) S.phase = "done"; else { S.i++; S.phase = "ask"; } save(); render(); toTop(); });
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
  S.phase = "reveal"; save(); render();
}

function renderDone(){
  camTo("full"); arriveTier = null; atTop();
  const sc = sum(tiers()), rk = rankFor(sc);
  drive(sc >= DRIVE_OFF_AT ? XL : RL*(0.03 + 0.95*sc/MAX));
  const tries = k => (S.tries[k]||1)>1 ? `, ${S.tries[k]} guesses` : "";
  /* the shared text has the score only, never the answers */
  const share = `Cao Far Can You Go? ${rk[1]}, ${sc} of ${MAX} points.\n${S.picks.map((p,k) => `${k+1}. ${TIER[p.t]}${tries(k)}`).join("\n")}\n${location.origin + location.pathname}`;
  card.innerHTML = `${stub("Your rank", tiers())}<p class="rank">${esc(rk[1])}</p><p class="score">${sc} of ${MAX} points</p><p>${esc(rk[2])}</p>
    <ol class="recap">${S.picks.map((p,k) => `<li>${pts(p.t)}<div><b>${esc(p.show || p.guess)}${ROUNDS[k].type==="number"?" "+esc(ROUNDS[k].unit):""}</b><br><span>${TIER[p.t]}${tries(k)}</span></div></li>`).join("")}</ol>
    <div class="row"><button class="ghost" id="ag">Play again</button><button id="cp">Share my rank</button></div>
    <p class="note" id="nt" role="status"></p><pre id="sh" hidden>${esc(share)}</pre>
    <h3>All the ranks</h3>${ladder(rk)}`;
  $("cp").addEventListener("click", async () => {
    if(navigator.share && matchMedia("(pointer:coarse)").matches){ try { await navigator.share({text:share}); return; } catch(e){ if(e.name==="AbortError") return; } }
    try { await navigator.clipboard.writeText(share); $("nt").textContent = "Copied. Paste it in the group chat."; }
    catch { $("sh").hidden = false; const s = getSelection(), rg = document.createRange(); rg.selectNodeContents($("sh")); s.removeAllRanges(); s.addRange(rg); $("nt").textContent = "Selected. Copy it from your phone's menu."; }
  });
  $("ag").addEventListener("click", () => { S = {i:0, picks:[], phase:"ask", peek:[], tries:[]}; save(); render(); toTop(); });
}

function save(){ window.claude?.hot?.snapshot?.(() => S); }
function start(d){
  if(d && Array.isArray(d.picks) && Array.isArray(d.tries)) S = d;
  render();
}
window.claude?.hot?.ready ? window.claude.hot.ready(start) : start(window.claude?.hot?.data);

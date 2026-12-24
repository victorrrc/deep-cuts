/* keeps letters in any script, so Chinese, Korean and Vietnamese answers work too */
const norm = s => s.toLowerCase().replace(/['’`]/g,"").replace(/đ/g,"d").normalize("NFKD").replace(/[\u0300-\u036f]/g,"").replace(/[^\p{L}\p{N} ]/gu," ").replace(/\b(the|a|an)\b/g," ").replace(/\s+/g," ").trim();
const CJK = /[\u1100-\u11ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]/;
const lev = (a,b) => { const d = Array.from({length:a.length+1},(_,i)=>[i]); for(let j=1;j<=b.length;j++) d[0][j]=j;
  for(let i=1;i<=a.length;i++) for(let j=1;j<=b.length;j++) d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));
  return d[a.length][b.length]; };

function matchText(r, raw){
  const g = norm(raw); if(!g) return {};
  const byDepth = [...r.tiers].sort((x,y)=>y.t-x.t);
  let part = null;
  for(const tr of byDepth) for(const a of tr.alias){ const n = norm(a);
    if(g===n) return {hit:tr};
    if(a[0]==="=") continue; /* "=holiday": counts only as the whole answer, so "holiday dinner" does not hit it */
    if(!part && (CJK.test(n) ? g.replace(/ /g,"").includes(n.replace(/ /g,"")) : n.length>3 && (" "+g+" ").includes(" "+n+" "))) part = tr; }
  /* a small typo (1 to 3 letters off) becomes a suggestion, and the guest decides.
     Short answers allow fewer changes, so "tea" never turns into "sf": up to 5 letters 1, up to 8 letters 2, longer 3 */
  let best = null, bestD = 99;
  for(const tr of byDepth) for(const a of tr.alias){ const n = norm(a);
    if(a[0]==="=" || CJK.test(n) || n.length<4 || Math.abs(n.length-g.length)>3) continue;
    const d = lev(g,n), max = n.length<=5 ? 1 : n.length<=8 ? 2 : 3;
    if(d<=max && d<bestD){ best = tr; bestD = d; } }
  /* a word match ("martini") counts, unless a deeper answer is only a typo away ("esspresso martini") */
  if(part) return best && best.t>part.t ? {near:best} : {hit:part};
  return best ? {near:best} : {};
}


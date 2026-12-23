// Checks every new answer lands on the rank Victor gave, on both copies of the matcher.
// Run: node tools/answers.test.js tools/template.html questions.js
const fs=require('fs'), path=process.argv[2], qpath=process.argv[3];
require(qpath); const R=globalThis.DEEP_CUTS_ROUNDS;
let src=fs.readFileSync(path,'utf8');
let m;
let SG=null; if(path.endsWith('.js')){ globalThis.window=globalThis; globalThis.module={exports:{}}; new Function('module','exports',src)(globalThis.module,globalThis.module.exports); SG=globalThis.CAO_SCORING; }
const code = path.endsWith('.js') ? null : src.slice(src.indexOf('const norm ='), src.indexOf('/* scene */'));
const matchText2 = code ? new Function(code.replace(/const \$ =[^\n]*\n/,'')+';return matchText;')() : null;
const MT = matchText2 || ((r,g)=>{ throw 'no'; });
const cases = [
 [0,"Costanoa",3],[0,"costanoa glamping",3],[0,"Ming Kee",3],[0,"mingkee",3],[0,"Tartine",4],[0,"glamping",0],[0,"Filoli",4],
 [1,"Vietnamese iced coffee",3],[1,"cà phê sữa đá",3],[1,"ca phe sua da",3],[1,"iced coffee",1],[1,"coffee",1],[1,"ca phe",1],
 [1,"decaf espresso martini",4],[1,"espresso martini",4],[1,"martini",2],[1,"beer",2],[1,"White Claw",2],[1,"white claws",2],[1,"hard seltzer",2],
 [1,"diet pepsi",0],[1,"Pepsi",0],[1,"pepsi zero",0],[1,"百事可乐",0],[1,"Diet Coke",4],[1,"diet cokes",4],[1,"coke light",4],[1,"soda",0],[1,"pop",0],[1,"Coke Zero",4],[1,"Coca-Cola",4],[1,"coke",4],[1,"coke zero sugar",4],
 [1,"Li Po's mai tai slushy",4],[1,"mai tai",2],[1,"HeyTea",3],[1,"hey tea",3],[1,"喜茶",3],[1,"boba",2],[1,"milk tea",2],[1,"aeropress",3],
 [2,"golf",2],[2,"tennis",2],[2,"pickleball",2],[2,"mahjong",3],[2,"cooking",3],[2,"learning vietnamese",3],
 [2,"3d printing",3],[2,"printing",3],[2,"bambu",3],[2,"bambu p2s",4],[2,"3d printing with the Bambu P2S",4],[2,"p2s",4],[2,"running",1],[2,"ai dramas",4],[2,"k dramas",1],
];
let bad=0;
for(const [ri,g,want] of cases){
  let got;
  if(matchText2){ const r=MT(R[ri],g); got=r.hit?r.hit.t:(r.near?'near'+r.near.t:0); }
  else { const r=(SG.scoreGuess||globalThis.scoreGuess)(R[ri],g,true); got=r.t; }
  if(got!==want){ bad++; console.log('FAIL',ri,JSON.stringify(g),'got',got,'want',want); }
}
console.log(path.split('/').pop(), bad? bad+' failed':'all '+cases.length+' pass');

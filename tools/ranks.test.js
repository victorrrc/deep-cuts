// Checks the final rank at every boundary score and where the car drives off.
// Run: node tools/ranks.test.js $PWD/index.html
const fs=require('fs'); const f=process.argv[2];
const src=fs.readFileSync(f,'utf8'); const a=src.indexOf('const NR = ROUNDS.length'), b=src.indexOf('const DRIVE_OFF_AT'), e=src.indexOf('\n',b);
const load=n=>new Function('ROUNDS',src.slice(a,e)+';return {RANKS,DRIVE_OFF_AT};')(Array(n).fill(0));
/* where each rank starts, by number of questions, and the first score with a victory lap */
const names=["New friend","Good company","Certified local","Good neighbor","Inner circle","Honorary Cao"];
const want={5:[0,3,6,8,11,13], 4:[0,3,5,7,9,11]};
let bad=0;
for(const [n,starts] of Object.entries(want)){ const {RANKS,DRIVE_OFF_AT}=load(+n);
  for(let s=0;s<=n*4;s++){ const got=[...RANKS].reverse().find(x=>s>=x[0])[1], w=names[starts.filter(x=>s>=x).length-1]; if(got!==w){bad++;console.log('FAIL',n,'questions, score',s,got,w);} }
  if(DRIVE_OFF_AT!==starts[4]){bad++;console.log('FAIL drive off',n,DRIVE_OFF_AT);}
  console.log(n+' questions: starts '+RANKS.map(x=>x[0]).join(',')+', lap from '+DRIVE_OFF_AT); }
console.log(bad? bad+' failed':'ranks ok');
process.exit(bad?1:0);

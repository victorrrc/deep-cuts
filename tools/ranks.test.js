// Checks the final rank at every boundary score and where the car drives off.
// Run: node tools/ranks.test.js $PWD/index.html
const fs=require('fs'); const f=process.argv[2];
const src=fs.readFileSync(f,'utf8'); const a=src.indexOf('const NR = ROUNDS.length'), b=src.indexOf('const DRIVE_OFF_AT'), e=src.indexOf('\n',b);
const {RANKS,DRIVE_OFF_AT}=new Function('ROUNDS',src.slice(a,e)+';return {RANKS,DRIVE_OFF_AT};')([1,2,3,4]);
const want={0:"New friend",2:"New friend",3:"Good company",4:"Good company",5:"Certified local",6:"Certified local",7:"Good neighbor",8:"Good neighbor",9:"Inner circle",10:"Inner circle",11:"Honorary Cao",16:"Honorary Cao"};
let bad=0; for(const [s,w] of Object.entries(want)){ const r=[...RANKS].reverse().find(x=>+s>=x[0])[1]; if(r!==w){bad++;console.log('FAIL',s,r,w);} }
if(DRIVE_OFF_AT!==9){bad++;console.log('FAIL drive off',DRIVE_OFF_AT);}
console.log(bad? bad+' failed':'ranks ok, drive off at '+DRIVE_OFF_AT+', starts '+RANKS.map(x=>x[0]).join(','));
process.exit(bad?1:0);

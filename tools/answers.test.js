// Checks every new answer lands on the rank Victor gave, on both copies of the matcher.
// Run: node tools/answers.test.js $PWD/index.html $PWD/questions.js
const fs=require('fs'), path=process.argv[2], qpath=process.argv[3];
require(qpath); const R=globalThis.DEEP_CUTS_ROUNDS;
let src=fs.readFileSync(path,'utf8');
let m;
let SG=null; if(path.endsWith('.js')){ globalThis.window=globalThis; globalThis.module={exports:{}}; new Function('module','exports',src)(globalThis.module,globalThis.module.exports); SG=globalThis.CAO_SCORING; }
const code = path.endsWith('.js') ? null : src.slice(src.indexOf('const norm ='), src.indexOf('const ROUNDS ='));
const matchText2 = code ? new Function(code.replace(/const \$ =[^\n]*\n/,'')+';return matchText;')() : null;
const MT = matchText2 || ((r,g)=>{ throw 'no'; });
const cases = [
 [1,"OLIPOP",4],[1,"oli pop",4],[1,"fizzy water",1],[2,"Yuumi",2],[2,"Yuumo",2],[2,"Yumi",2],
 [2,"3D printing cable organizers",4],[2,"cable management",4],
 [0,"Costanoa",3],[0,"costanoa glamping",3],[0,"Ming Kee",3],[0,"mingkee",3],[0,"Tartine",4],[0,"glamping",0],[0,"Filoli",4],[0,"Seattle",2],[0,"vegas",2],[0,"Las Vegas NV",2],[0,"Boston MA",2],[0,"Orlando",2],[0,"Orlando, Florida",2],[0,"Tampa FL",2],[0,"tampa bay",2],
 [0,"Gainesville",2],[0,"Gainesville Florida",2],[0,"University of Florida",2],[0,"UF",2],[0,"Gators",2],[0,"florida",2],
 [0,"Holiday",4],[0,"Holiday, FL",4],[0,"holiday florida",4],[0,"holiday dinner",0],[0,"holiday dinners at Ming Kee",3],[0,"Ming Kee holiday dinner",3],[0,"New Port Richey",4],[0,"newport richey fl",4],[0,"new port richie",4],[0,"port richey",4],[0,"npr",4],[0,"Honolulu",2],[0,"Hawaii",2],[0,"Oahu",2],[0,"waikiki",2],[0,"夏威夷",2],[0,"21st Amendment",4],[0,"21st amendment brewery",4],[0,"twenty first amendment",4],[0,"21A",4],[0,"21st ammendment",4],[0,"San Jose",2],[0,"sj",2],[0,"San Jose, CA",2],[0,"Alameda",2],[0,"Berkeley",2],[0,"berkley",2],[0,"Oakland",2],[0,"oakland ca",2],[0,"Kiraku Berkeley",4],[0,"kiraku in berkeley",4],[0,"bay area",1],[0,"east bay",0],
 [1,"Vietnamese iced coffee",3],[1,"cà phê sữa đá",3],[1,"ca phe sua da",3],[1,"iced coffee",1],[1,"coffee",1],[1,"ca phe",1],
 [1,"decaf espresso martini",4],[1,"espresso martini",4],[1,"martini",2],[1,"beer",2],[1,"White Claw",2],[1,"white claws",2],[1,"hard seltzer",2],
 [1,"diet pepsi",0],[1,"Pepsi",0],[1,"pepsi zero",0],[1,"百事可乐",0],[1,"Diet Coke",4],[1,"diet cokes",4],[1,"coke light",4],[1,"soda",1],[1,"pop",1],[1,"Coke Zero",4],[1,"Coca-Cola",4],[1,"coke",4],[1,"coke zero sugar",4],
 [1,"Li Po's mai tai slushy",3],[1,"mai tai",2],[1,"HeyTea",3],[1,"hey tea",3],[1,"喜茶",3],[1,"boba",2],[1,"soju",2],[1,"Hite",2],[1,"cass",2],[1,"Tsingtao",2],[1,"333",2],[1,"saigon beer",2],[1,"green tea",2],[1,"jasmine tea",2],[1,"oolong",2],[1,"wulong",2],
 [1,"soy milk",2],[1,"sugarcane juice",2],[1,"nước mía",2],[1,"coconut water",2],[1,"korean drink",2],[1,"chinese tea",2],[1,"rice wine",2],
 [1,"makgeolli",4],[1,"makegoli",4],[1,"막걸리",4],[1,"baijiu",3],[1,"baiju",3],[1,"moutai",3],[1,"maotai",3],[1,"茅台",3],[1,"bokbunja",3],[1,"baekseju",3],[1,"sikhye",3],[1,"sujeonggwa",3],
 [1,"banana milk",4],[1,"binggrae",4],[1,"milkis",3],[1,"Milkis soda",3],[0,"holidy",0],[1,"pu-erh",4],[1,"chrysanthemum tea",3],[1,"wang lao ji",3],[1,"sour plum drink",3],[1,"shaoxing wine",3],[1,"rượu đế",3],[1,"ruou nep",3],
 [1,"trà đá",3],[1,"soda chanh",3],[1,"ruou",2],[1,"rượu",2],[1,"water",2],[1,"wine",0],[1,"tra sen",3],[1,"egg coffee",3],
 [1,"diet soda",1],[1,"tea",1],[1,"milk",0],[1,"juice",0],[1,"jasmine milk tea",2],[1,"oolong milk tea",2],[1,"tsingtao beer",2],[1,"mai tai",2],[1,"mao tai",3],[1,"milk tea",2],[1,"aeropress",3],
 [2,"golf",2],[2,"tennis",2],[2,"pickleball",2],[2,"mahjong",3],[2,"cooking",3],[2,"learning vietnamese",3],
 [2,"3d printing",3],[2,"printing",3],[2,"bambu",3],[2,"bambu p2s",4],[2,"3d printing with the Bambu P2S",4],[2,"p2s",4],[2,"running",2],[2,"ai dramas",4],[2,"k dramas",1],
 /* Dec 23 re-sort */
 [0,"Presidio",1],[0,"golden gate club",1],[0,"HL Peninsula",2],[0,"Taiwan",2],[0,"taipei",2],[0,"Seoul",2],[0,"Kyoto",2],[0,"Saigon",2],[0,"da nang",2],[0,"Hoi An",3],[0,"city hall",3],[0,"filoli gardens in woodside",4],
 [0,"UC Berkeley",2],[0,"UCB",2],[0,"Cal",2],[0,"cal berkeley",2],[0,"uc berkley",2],[0,"University of California, Berkeley",2],[0,"Boston University",2],[0,"BU",2],[0,"B.U.",2],[0,"Boston U",2],[0,"UFL",2],[0,"U of F",2],[0,"california",1],[0,"cali",1],[0,"boston",2],[0,"sf",1],
 [0,"alamo square",1],[0,"alamo",4],[0,"alamo drafthouse",4],[0,"Dolores Park",1],[0,"home",1],[0,"good luck to them",0],[0,"cinderella castle",0],[0,"laundromat",4],[0,"San Tung",4],[0,"golden boy",4],[0,"golden gate fortune cookie factory",4],[0,"golden gate bridge",1],
 [1,"kahlua",3],[1,"vodka and kahlua",3],[1,"white russian",3],[1,"booze",1],[1,"cocktails",2],[1,"mai tai slushie",3],[1,"iced tea",1],[1,"trà đá",3],[1,"soda chanh",3],[1,"coconut water",2],[1,"sparkling water",1],
 [2,"coffee",2],[2,"aeropress",2],[2,"marathon",3],[2,"running marathons",3],[2,"SF marathon",3],[2,"trail running",3],[2,"jogging",2],[2,"gadgets",3],[2,"smart home",3],[2,"esp32",4],[2,"electronics",4],[2,"soldering",4],[2,"eating out",1],[2,"food",1],[2,"wedding planning",1],
 [2,"hiking",1],[2,"nails",3],[2,"Disney",2],[2,"marvel",2],[2,"pokemon",3],[2,"dj",3],[2,"photography",2],
 /* round 5, dance party music (proposed ranks) */
 [4,"Skrillex",2],[4,"skrilex",2],[4,"DJ Skrillex",2],[4,"The Chainsmokers",2],[4,"chain smokers",2],[4,"Martin Garrix",2],[4,"garrix",2],[4,"avicii",2],[4,"Avici",2],[4,"levels",2],[4,"Porter Robinson",3],[4,"porter",3],[4,"John Summit",3],[4,"disco lines",3],[4,"Knock2",3],[4,"knock 2",3],[4,"Gryffin",3],[4,"griffin",3],[4,"dabin",3],[4,"Audien",3],[4,"paramore",3],[4,"still into you",3],[4,"BRLLNT",4],[4,"brllnt",4],[4,"brilliant",4],[4,"brllnt remix",4],[4,"Skrillex BRLLNT edit",4],[4,"Bangarang BRLLNT edit",4],[4,"netted",4],[4,"contraband",4],[4,"Still Into You NETTED remix",4],[4,"Taylor Swift",0],[4,"Beyonce",0],[4,"Drake",0],[4,"Bruno Mars",0],[4,"Calvin Harris",0],[4,"Zedd",0],[4,"Illenium",0],[4,"Kygo",0],[4,"Marshmello",0],[4,"David Guetta",0],[4,"BTS",0],[4,"Blackpink",0],[4,"Bad Bunny",0],[4,"Adele",0],[4,"Daft Punk",0],[4,"Odesza",0],[4,"Fisher",0],[4,"Fred again",0],[4,"Tiesto",0],[4,"Diplo",0],[4,"Deadmau5",0],[4,"Alesso",0],[4,"John Legend",0],[4,"John Mayer",0],[4,"Robin",0],[4,"Summer Walker",0],[4,"edm",0],[4,"house music",0],[4,"the dj",0],[4,"Aldwin",0],[4,"Porter Cable",0],[4,"brilliant idea",0],[4,"idk",0],[4,"a lot of levels",0],
];
// Guests should be able to type any displayed answer verbatim.
R.forEach((round, i) => {
  if (round.type === "text") {
    for (const item of round.tiers) cases.push([i, item.show, item.t]);
  }
});
let bad=0;
for(const [ri,g,want] of cases){
  let got;
  if(matchText2){ const r=MT(R[ri],g); got=r.hit?r.hit.t:(r.near?'near'+r.near.t:0); }
  else { const r=(SG.scoreGuess||globalThis.scoreGuess)(R[ri],g,true); got=r.t; }
  if(got!==want){ bad++; console.log('FAIL',ri,JSON.stringify(g),'got',got,'want',want); }
}
console.log(path.split('/').pop(), bad? bad+' failed':'all '+cases.length+' pass');

if (bad) process.exitCode = 1;

/* ===== How Cao Can You Go? question bank =====
   This is the only file you need to edit to change questions and answers.
   Keep 3 rounds for the scoring scale (max 12 points); more rounds also work.
   type "text": guests type an answer. Each tier lists the answers it accepts.
   Tier 1 = tourist pick (obvious), 2 = local, 3 = insider, 4 = deep cut (rarest).
   show: the answer as guests see it in the reveal. fact: one line under it.
   alias: every spelling you will accept. Lowercase, no punctuation needed.
   A guess that contains an alias also counts ("filoli gardens in woodside" hits Filoli).
   A guess that is 1 letter off an alias (2 for long ones) gets a "Did you mean...?" prompt, never an automatic pass.
   type "number": closest guess wins. Bands say how close counts for each tier. */
window.DEEP_CUTS_ROUNDS = [
  { type:"text",
    q:"Name a place that matters to Victor and Esther.",
    hint:"One answer. Think beyond the obvious.",
    tiers:[
      {t:1, show:"San Francisco", fact:"Home base.",
        alias:["san francisco","sf","s f","the city","city by the bay","bay area","the bay","san fran","sanfran","sanfrancisco","frisco","san fransisco","san fransico","san francsico","san francisco california","california","cali","norcal","northern california",
               "golden gate bridge","golden gate","ggb","lombard street","lombard","fishermans wharf","pier 39","chinatown","golden gate park","twin peaks","painted ladies",
               "旧金山","舊金山","三藩市","三藩","샌프란시스코"]},
      {t:2, show:"The Presidio", fact:"Ceremony in the chapel garden, reception at the Golden Gate Club.",
        alias:["presidio","the presidio","presido","precidio","presideo","presidio sf","golden gate club","gg club","presidio chapel","chapel garden","presidio chapel garden","the chapel","wedding venue","the venue","wedgewood","wedgewood presidio","wedgwood"]},
      {t:2, show:"HL Peninsula", fact:"Where the Chinese banquet happens on Jul 16.",
        alias:["hl peninsula","hl peninsula restaurant","hl peninsula pearl","hl","h l","hl restaurant","peninsula restaurant","south san francisco","south sf","so sf","ssf","dubuque","banquet hall","the banquet","chinese banquet","banquet","dim sum place"]},
      {t:2, show:"Seoul", fact:"First stop on their next big trip.",
        alias:["seoul","seoul korea","korea","south korea","hapjeong","hongdae","hongik","yeonnam","incheon","首尔","首爾","汉城","韩国","韓國","서울","한국"]},
      {t:2, show:"Vietnam", fact:"Saigon and Da Nang are on their next big trip.",
        alias:["vietnam","viet nam","saigon","sai gon","ho chi minh","ho chi minh city","hcmc","hcm","da nang","danang","越南","西贡","西貢","岘港","峴港","베트남"]},
      {t:3, show:"SF City Hall", fact:"Where they got legally married on Dec 8, 2026.",
        alias:["city hall","sf city hall","san francisco city hall","city hall sf","cityhall","courthouse","the courthouse","city hall rotunda","rotunda","市政厅","市政廳","市政府","시청"]},
      {t:3, show:"Hoi An", fact:"Where they plan to have wedding outfits tailored.",
        alias:["hoi an","hoian","hoi an vietnam","hoi an ancient town","ancient town","会安","會安","호이안"]},
      {t:3, show:"University of Florida", fact:"Victor's alma mater. Go Gators.",
        alias:["university of florida","uf","u of f","florida","gainesville","gators","florida gators","the swamp","佛罗里达","佛羅里達"]},
      {t:4, show:"Filoli", fact:"Where Victor proposed.",
        alias:["filoli","filoli gardens","filoli garden","filoli estate","filoli historic house","filoli house","filolli","filolie","philoli","fillolli","fililo","woodside","woodside ca","proposal spot","where he proposed","菲洛利"]}
    ]},
  { type:"text",
    q:"Name a drink you could catch them making at home.",
    hint:"One answer. The more specific, the deeper.",
    tiers:[
      {t:1, show:"Coffee", fact:"A safe bet.",
        alias:["coffee","coffe","cofee","joe","cup of coffee","cup of joe","java","caffeine","drip coffee","black coffee","iced coffee","hot coffee","morning coffee","ca phe","cafe","咖啡","커피"]},
      {t:2, show:"Cocktails", fact:"Getting warmer.",
        alias:["cocktail","cocktails","mixed drink","mixed drinks","drinks","alcohol","booze","vodka","kahlua","kalua","coffee liqueur","martini","martinis","vodka kahlua","kahlua and vodka","white russian","black russian","鸡尾酒","雞尾酒","马提尼","馬丁尼","칵테일"]},
      {t:2, show:"Espresso", fact:"Close. Theirs is made in an AeroPress.",
        alias:["espresso","expresso","espresso shot","espresso shots","shot of espresso","double shot","latte","lattes","americano","cappuccino","cortado","浓缩咖啡","濃縮咖啡","拿铁","拿鐵","에스프레소","라떼"]},
      {t:2, show:"Pour-over coffee", fact:"Victor even 3D printed a pour-over filter holder.",
        alias:["pour over","pourover","pour over coffee","pour overs","v60","hario","chemex","filter coffee","手冲","手沖"]},
      {t:3, show:"AeroPress coffee", fact:"Victor is serious about his AeroPress.",
        alias:["aeropress","aero press","aeropress coffee","aeropress espresso","areopress","airpress","air press","aeropres","aerospress","aero","hoffmann","hoffman","hoffmann method","james hoffmann","prismo","爱乐压","愛樂壓"]},
      {t:3, show:"Coffee cocktail", fact:"So close. Which one, though?",
        alias:["coffee cocktail","coffee cocktails","boozy coffee","spiked coffee","irish coffee","coffee and vodka"]},
      {t:4, show:"Espresso martini", fact:"Their Friday ritual, made with the AeroPress.",
        alias:["espresso martini","espresso martinis","expresso martini","expresso martinis","espressotini","espresso tini","espresso marty","espresso martinee","coffee martini","espresso vodka","vodka espresso","espresso and vodka","vodka and espresso","espresso with vodka","aeropress espresso martini","aeropress martini","friday martini","friday espresso martini","espresso martini friday","em","浓缩马提尼","濃縮馬丁尼","咖啡马提尼","咖啡馬丁尼","意式浓缩马提尼","에스프레소 마티니"]}
    ]},
  { type:"number",
    q:"By the time Victor and Esther say \u201cI do\u201d on July 18, 2027, how many years will they have been together?",
    hint:"Enter your guess to 1 decimal place, like 6.7 years.",
    answer:9.02, unit:"years", step:"0.1",
    fact:"9.02 years, which is 9 years and 6 days.",
    /* generous: 9.0 counts as a deep cut, within about 4 months is insider, within a year is local */
    bands:[{t:4,within:0.05},{t:3,within:0.35},{t:2,within:1.05},{t:1,within:2.55}]}
];

/* Spare rounds you can swap in. Each fact below is something Victor has said; check the wording first.
   - Name a member of their household.  Tiers: Victor or Esther (1), a cat (2), Yuumi (4).
   - Where did Victor propose?  Tiers: a garden (2), Woodside (3), Filoli (4).
   - Name one of Victor's hobbies.  Tiers: running (1), coffee (1), DJing (2), Pokemon cards (3), 3D printing (3).
   - How many years together when they got engaged on Aug 23, 2025?  Number round, answer about 7.1.
*/

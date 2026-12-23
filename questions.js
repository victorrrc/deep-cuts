/* ===== Deep Cuts question bank =====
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
        alias:["san francisco","sf","s f","the city","city by the bay","bay area","the bay","san fran","sanfran","frisco","san francisco california","california","norcal"]},
      {t:2, show:"The Presidio", fact:"Ceremony in the chapel garden, reception at the Golden Gate Club.",
        alias:["presidio","the presidio","golden gate club","presidio chapel","chapel garden","presidio chapel garden","wedgewood","wedgewood presidio"]},
      {t:2, show:"HL Peninsula", fact:"Where the Chinese banquet happens on Jul 16.",
        alias:["hl peninsula","hl peninsula restaurant","hl","peninsula restaurant","south san francisco","south sf","ssf","banquet hall","the banquet"]},
      {t:2, show:"Seoul", fact:"First stop on their next big trip.",
        alias:["seoul","korea","south korea","hapjeong"]},
      {t:3, show:"SF City Hall", fact:"Where they got legally married on Dec 8, 2026.",
        alias:["city hall","sf city hall","san francisco city hall","courthouse","the courthouse","city hall rotunda"]},
      {t:3, show:"Hoi An", fact:"Where they plan to have wedding outfits tailored.",
        alias:["hoi an","hoian","vietnam","viet nam"]},
      {t:4, show:"Filoli", fact:"Where Victor proposed.",
        alias:["filoli","filoli gardens","filoli garden","filoli estate","filoli historic house","woodside"]}
    ]},
  { type:"text",
    q:"Name a drink you could catch them making at home.",
    hint:"One answer. The more specific, the deeper.",
    tiers:[
      {t:1, show:"Coffee", fact:"A safe bet.",
        alias:["coffee","joe","cup of coffee","cup of joe","java","caffeine","drip coffee","iced coffee","hot coffee"]},
      {t:2, show:"Cocktails", fact:"Getting warmer.",
        alias:["cocktail","cocktails","mixed drink","mixed drinks","drinks","vodka","kahlua","coffee liqueur","martini","martinis","vodka kahlua"]},
      {t:2, show:"Espresso", fact:"Close. Theirs is made in an AeroPress.",
        alias:["espresso","espresso shot","espresso shots","shot of espresso","latte","americano"]},
      {t:2, show:"Pour-over coffee", fact:"Victor even 3D printed a pour-over filter holder.",
        alias:["pour over","pourover","pour over coffee","v60"]},
      {t:3, show:"AeroPress coffee", fact:"Victor is serious about his AeroPress.",
        alias:["aeropress","aero press","aeropress coffee","aeropress espresso","hoffmann","hoffmann method","james hoffmann","prismo"]},
      {t:4, show:"Espresso martini", fact:"Their Friday ritual, made with the AeroPress.",
        alias:["espresso martini","espresso martinis","espressotini","espresso tini","espresso marty","aeropress espresso martini","friday martini","friday espresso martini","espresso martini friday"]}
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

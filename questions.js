/* ===== Deep Cuts question bank =====
   This is the only file you need to edit to change questions and answers.
   Keep 3 rounds for the scoring scale (max 12 points); more rounds also work.
   type "text": guests type an answer. Each tier lists the answers it accepts.
   Tier 1 = tourist pick (obvious), 2 = local, 3 = insider, 4 = deep cut (rarest).
   alias: every spelling you will accept. Lowercase, no punctuation needed.
   A guess that is 1 letter off an alias (2 for long ones) gets a "Did you mean...?" prompt, never an automatic pass.
   type "number": closest guess wins. Bands say how close counts for each tier. */
window.DEEP_CUTS_ROUNDS = [
  { type:"text",
    q:"Name a place that matters to Victor and Esther.",
    hint:"One answer. Think beyond the obvious.",
    tiers:[
      {t:1, show:"San Francisco", fact:"Home base.", alias:["san francisco","sf","the city","bay area","san fran","frisco"]},
      {t:2, show:"The Presidio", fact:"Where the big wedding happens.", alias:["presidio","golden gate club","presidio chapel"]},
      {t:3, show:"SF City Hall", fact:"Where they got married on Dec 8, 2026.", alias:["city hall","sf city hall","san francisco city hall"]},
      {t:4, show:"Filoli", fact:"Where Victor proposed.", alias:["filoli","filoli gardens","filoli garden","woodside"]}
    ]},
  { type:"text",
    q:"Name a drink you could catch them making at home.",
    hint:"One answer. The more specific, the deeper.",
    tiers:[
      {t:1, show:"Coffee", fact:"A safe bet.", alias:["coffee","joe","cup of coffee"]},
      {t:2, show:"Cocktails", fact:"Getting warmer.", alias:["cocktail","cocktails","drinks","vodka","kahlua"]},
      {t:3, show:"AeroPress coffee", fact:"Victor is serious about his AeroPress.", alias:["aeropress","aero press","aeropress coffee","hoffmann aeropress"]},
      {t:4, show:"Espresso martini", fact:"Their Friday ritual, made with the AeroPress.", alias:["espresso martini","espresso martinis","espressotini","espresso tini"]}
    ]},
  { type:"number",
    q:"By the time Victor and Esther say \u201cI do\u201d on July 18, 2027, how many years will they have been together?",
    hint:"Enter your guess to 1 decimal place, like 6.7 years.",
    answer:9.02, unit:"years", step:"0.1",
    fact:"9.02 years, which is 9 years and 6 days.",
    /* generous: 9.0 counts as a deep cut, within about 4 months is insider, within a year is local */
    bands:[{t:4,within:0.05},{t:3,within:0.35},{t:2,within:1.05},{t:1,within:2.55}]}
];

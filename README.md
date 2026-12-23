# Cao Deep Can You Go?

A 3-round guest game for Victor and Esther's wedding, about how deep a cut you know. Guests answer questions about the couple, and a getaway car drives down a crooked San Francisco street. Easy answers stop partway down the hill. A deep cut drives all the way down and off into the city.

Nothing a guest types is saved or sent anywhere. Each guest sees only their own score.

## Edit the questions

Open `questions.js` and edit it on GitHub (pencil icon). That is the only file you need.

- **Text rounds:** each answer has a tier (1 tourist pick, 2 local, 3 insider, 4 deep cut) and an `alias` list of every spelling to accept.
- **Number rounds:** set `answer` and the `bands` for how close counts for each tier.
- A guess 1 letter off an alias (2 for long ones) gets a "Did you mean...?" prompt. Anything else that is not in the list scores 0.

Commit the change and the site updates in about a minute.

## Scoring

1 to 4 points per round, 12 max. Ranks: 0 to 2 Day-tripper, 3 to 5 Weekend visitor, 6 to 8 Certified local, 9 to 11 Inner circle, 12 Deep-cut legend. A score of 9 or more drives the car off the screen.

## Art changes

`tools/build.py` builds `index.html` from `tools/template.html` and draws the scene. Run `python3 tools/build.py tools` and copy `tools/index.html` to the root.

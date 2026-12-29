# Cao Far Can You Go?

A five-question guest game for Victor and Esther's wedding, about how deep a cut you know. A little cable car rolls down a crooked San Francisco street. Easy answers stop partway down the hill. A deep cut rolls all the way down and off into the city.

Nothing a guest types is saved or sent anywhere. Each guest sees only their own score.

## Edit the answers

Open `questions.js` on GitHub and press the pencil. That is the only file you need. Answers are grouped by question, then by rank, and the notes at the top explain each field. Commit the change and the site updates in about a minute.

| Rank | Points | What belongs here |
| --- | --- | --- |
| Tourist pick | 1 | Anyone could guess it |
| Local | 2 | Big trips, cities, everyday favorites |
| Insider | 3 | A story, or a specific pick |
| Deep cut | 4 | Only the closest people, or an answer with a proper name |

A guess a letter or so off gets a "Did you mean...?" prompt. Anything else that is not on the list scores 0.

## Final ranks (20 points)

0 to 2 New friend, 3 to 5 Good company, 6 to 7 Certified local, 8 to 10 Good neighbor, 11 to 12 Inner circle, 13 to 20 Honorary Cao (TOP_RANK in tools/shared.js). From 11 points the cable car rolls off and comes back for a victory lap. The cutoffs scale if you add or remove a question.

## Change the look

Everything in `tools/` builds `index.html`. Edit there, not in `index.html`.

- `style.css` colors, type and layout
- `shared.js` card pieces, ranks and the moving scene
- `site.js` the game flow, `match.js` how guesses are matched
- `build.py` draws the street (change `LEGS` or `LEG_Y` at the top for a longer or shorter road), `riders.py` draws the two of you and your reactions: a thumbs up for tourist pick, a grin and a peace sign for local, surprise for insider, cheering for a deep cut
- `details.py` little things for guests to notice: Yuumi hides in a new spot each question (tap her) and rides on the roof for the last one, the car is number 718, and red lanterns with a 囍 sign hang over the last block

Run `python3 tools/build.py`, then check the answers with `node tools/answers.test.js $PWD/index.html $PWD/questions.js` and the ranks with `node tools/ranks.test.js $PWD/index.html`. To play the whole page in a real browser, run `node tools/play.test.js` (needs Playwright; the top of the file has the options).

The card waits for the car: the points, the ticket stub and the flag land when it stops. `PACE` in `shared.js` sets how slowly it rolls.

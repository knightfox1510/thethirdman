# NZ v IND, 2nd Test, Hagley Oval: end of Day 4, and the Day 5 chase (analysis, 30 Nov 2026)

Source: the owner's manual Cricinfo capture of match 1539443 (Day 3 + Day 4 balls: 770 deliveries of NZ's second innings and India's chase, with line, length, shot, control, wagon zone and commentary text) plus the Day 3 capture for the first two innings. Every batter's runs and every bowler's runs-conceded in the ball table reproduce the scorecard (asserted in `analysis/nz2_day4.py`). Chase history and rates: Cricsheet men's Tests (partial: use as a baseline, never for "first/only/never"). Weather: a forecast model (Open-Meteo, Christchurch, 1 Dec 2026), saved in `data/provenance/nz2_day5_forecast_openmeteo.json`. Figures: `data/provenance/nz2_day4_figures.json`; ball table `data/cricinfo/nz2_day4_balls.csv`.

## The position
- **NZ 356 and 307/5 declared (75 overs, lead 417). India 246 and 115/1 after 51.6 overs. India need 303, nine wickets in hand, 90 overs on Day 5 if the rain allows.**
- Day 4 belonged to Ravindra (120 off 174, 14 fours, 2 sixes) and Mitchell (76* off 111: **5 off 38 on Day 3, 71 off 71 on Day 4**). NZ scored **174 off 174 balls (6.00 an over) on Day 4**, 124 of them before lunch; overs 46-60: 62 runs (4.13), overs 61-75: **112 runs (8.00), four sixes, then the declaration**. Mitchell took 31 off 28 balls from Sundar; Ravindra took 60 off 47 from Brar (Brar went for 77 in 14 overs, no wicket).
- India's openers survived 17 overs (43 for the first wicket, 107 balls) before Jaiswal, 22 (55), cut Smith to the keeper. Rahul 50* (145 balls; the fifty came in 139, his third-slowest in Tests) and Padikkal 36* (113) added **72 in 207 balls**, 2.09 an over.

## What the chase looks like so far
| | Balls | Runs | Rate | Dots | Not in control |
|---|---|---|---|---|---|
| Overs 1-17 | 108 | 43 | 2.39 | 78.7% | 22.2% |
| Overs 18-35 | 108 | 32 | 1.78 | 84.3% | 6.5% |
| Overs 36-52 | 96 | 40 | 2.50 | 75.0% | 5.2% |
| **Whole chase** | **312** | **115** | **2.21** | **79.5%** | **11.5%** |

- **By ball age:** the new ball did the damage: overs 1-10 had **27.3% of balls not in control**; from over 26 on, **4.5%**. The ball got old and the pitch went flat (the Day 4 live commentary says as much). NZ's best spell is gone until the second new ball.
- **By length:** good length 86 balls at **1.26 an over**; full 76 balls 2.68; short of a length 93 balls 2.26 (the wicket); short 53 balls 2.26. Outside off: 239 of 312 balls at 1.83 an over.
- **Bowlers:** Duffy 10-4-12-0 (87% dots, 3.3% not in control), Jamieson 14-5-28-0 (**17.9% not in control, the one dangerous bowler**), Henry 11-4-24-0 (18.2%), Smith 11-3-26-1, Phillips 6-0-21-0 (3.5 an over: the soft option). No spinner has been tried (Ravindra bowled 3 overs on Day 2).
- **Batters:** Rahul left 23 balls, Padikkal 40 (35% of his balls). Padikkal faced **34 short and 35 short-of-length balls out of 113** and scored 25 off them; he survived two lbw reviews (Jamieson 18.4, Henry 24.1) and his edge-rate is 5.3%, the lowest on the field. Rahul: 50 off 144 legal balls, false shots 13.9%, 17 of his 50 runs came through the cover region (zone 6).
- **Short-pitched bowling is now regulated:** Jamieson was officially warned for over-shoulder-height bowling in the 41st over (commentary at 40.5); 42 of his 84 balls were short or short of a length. NZ bowled 24, 42, 31, 34 and 15 short/short-of-length balls (Henry, Jamieson, Smith, Duffy, Phillips): 146 of 312, 47%. The warning is the first and final one; a second would bring a suspension for the rest of the innings (Law 41.6 of the 2017 Code; **re-check the clause number in the 2026 edition before it is named**).

## The pitch
- Commentary mentions in the chase (315 balls): bounce 19, spin/turn 19 (the words also appear in non-spin senses such as "turned down", so this is not evidence of turn), seam 6, swing 5, low/skiddy 2. In NZ's second innings: bounce 29 over two days, seam 8. **Reading: a flat deck that still offers occasional extra bounce, a wobble-seam delivery that keeps beating the bat, and almost no sideways movement for the old ball.** Pace speeds quoted: Brar averaged 139.2 (n=28), Bumrah 130.9 (n=26), Henry 126.7 (n=7) in the chase: Henry is down on NZ's usual pace.
- **Cricinfo's own point:** "Not much in the wicket that will get you wickets unless the batters make mistakes." Same view on the live ticker: "the deck is not providing any support for the pacers".

## The new ball
- India bat 51.6 overs into an old ball. The second new ball is due at 80 overs: **28 more overs**, about an hour and fifty minutes of play. That is **before or just after lunch on Day 5** (play starts 11:00 local; 28 overs is about two sessions' worth of the first two hours).
- In Cricsheet men's Test chases of 300+ since 2001-02, the wicket rate for overs 81-95 is **0.171 an over against 0.114 for overs 66-80: 1.5 times higher**. The first ten overs of this chase had the most false shots (27%). **The 80-95 window is where India are most likely to lose wickets** and where NZ have to attack.
- NZ have used three reviews in this chase already (an umpire's call on Jaiswal, two lbw on Padikkal, none successful): reviews are an NZ constraint now.

## Weather, Day 5 (1 December), Christchurch
Forecast model, hourly, local time: rain probability **47% at 09:00, 69% at 10:00, 81% at 11:00 (the start), 87-95% from 12:00 to 15:00, 96-100% from 16:00 to 19:00**. Rain totals are light until mid-afternoon (0.1-0.5 mm an hour 09:00-15:00), then **2.3 mm at 16:00 and about 3.5 mm in total 16:00-19:00**. Cloud 79-100% from 11:00; temperature 15-16 C falling to 11 C in the evening; wind 16-23 km/h. The live ticker also says rain is forecast around post-lunch. **Reading: play likely starts, with interruptions; the heavy rain arrives late afternoon, so roughly 45-65 overs are realistic. A single forecast model: re-check on the morning.** Under the playing rules a day can be extended to make up lost time (overs lost to rain are made up to 98 overs where light allows); do not claim a number for tomorrow.

## The numbers: how likely is each result?
Overs needed: 303 off 90 overs is 3.37 an over; off 75 is 4.04; off 60 is 5.05; off 45 is 6.73. India are scoring 2.21: **at that pace 303 would take 137 overs.**
- **History (Cricsheet men's Tests, partial):** sides chasing 350+ won 10 of 269, drew 43, lost 216. For 400+: 2 of 186 won, 23 drawn. **Sides at most two down after 50 overs of a 350+ chase: 52 cases, 4 won, 19 drawn, 29 lost; at most one down: 17 cases, 1 won, 7 drawn, 9 lost.** Among drawn 350+ chases, the median was 95 overs faced.
- **Simulation (our own model, illustrative):** nine wickets, 303 to get, wickets as a Poisson process with the new-ball bump at over 80 (x1.5, 15 overs), runs as Poisson. Rate sets: this innings (2.23 an over, wickets shrunk to 0.054 an over), history (3.01 an over, 0.113 wickets an over: all pitches, all states: pessimistic for a flat deck), and the mid-point. 20,000 runs each:

| Overs bowled | India win | Draw (this innings' rates / mid / history) | NZ win (same order) |
|---|---|---|---|
| 90 | 0.0-0.8% | 91% / 57% / 22% | 9% / 43% / 77% |
| 75 | 0% | 96% / 74% / 41% | 4% / 26% / 59% |
| 60 | 0% | 99% / 88% / 65% | 1% / 12% / 36% |
| 45 | 0% | 100% / 96% / 85% | 0% / 4% / 15% |

**Reading: India win: under 1% on any rates. A draw is the likeliest outcome in every rain-affected case (about 9 in 10 with the mid rates and 60 overs); a full 90 overs puts it near evens on the mid-point rates.** India's win needs the rate to roughly double (2.2 to 3.4+) with no collapse: Rahul's strike rate is 34.7 and Padikkal's 31.9.

## Do India have batters to chase?
In the match so far: Jurel 88 (170), Rahul 25 and 50*, Padikkal 21 (20) and 36*, Gill 17 (29), Pant 23 (39, one six), Sundar 10 (60), Akash Deep 29 (52), Brar 10 (46), Kamboj 0 (5), Bumrah 4* (17). Gill (17 off 29) and Pant (23 off 39) scored at about 3.5 an over; Jurel proved the tail resists. **The batting is deep enough to bat out the day; it has not shown it can score 303 in 90 overs against this attack.** A chase becomes live only if India are about 100 ahead of the rate by lunch (around 100-110 by lunch for no more than one wicket): Day 5 starts at 115/1 with 303 to get, so a lunch checkpoint of roughly **200/1 after ~30 overs** keeps 3.4 an over alive; anything slower and the chase should be dropped.

## How India should play (illustrative plan, for the board scene)
1. **Bat time, not runs, until lunch.** Let Duffy and Henry bowl; take the loose balls from Phillips and the short ones from Smith (Padikkal pulls and cuts short balls: 12 of his 36).
2. **Protect the pair through the new ball** (the 80-95 window): Rahul and Padikkal are the two with the lowest edge-rates in the innings (Rahul 13.9%, Padikkal 5.3%); do not bring Gill or Pant in during the 1.5x hazard unless forced.
3. **Make the short-pitched ban work for you:** Jamieson cannot keep bowling short; he is the only NZ bowler who is beating the bat (17.9% not in control) and he has to pitch it up now.
4. **Pant or Gill as the counter-punch only if the rain clears and India reach 200 for one by the second interval.**

## What NZ must do
Nine wickets in about 50-65 overs on a flat deck: the old ball has no threat (4.5% false shots from over 26), so the plan is the new ball at 80, plus the short ball within the warning (no more than the umpires allow), plus Sundar-style drift for Padikkal. Reviews: NZ have burned several already. Spin has not been used on a fifth-day deck; Ravindra and Phillips are the options.

## WTC points and the final (cycle 2025-27)
Table as of 25 Nov 2026 (includes the 1st Test draw, not this Test), points = 12 for a win, 4 for a draw, PCT = points / (12 x Tests played); the top two play the final at The Oval, 8-12 June 2027. South Africa 77.78% (9 Tests, 5 left), Australia 69.23% (13, 9 left), **New Zealand 66.67% (7), India 50.00% (12: 5 W, 4 L, 3 D, 72 points)**, England 38.54%. India's remaining Tests: **this one, then five at home against Australia (January-March 2027)**: six Tests, 72 points available.
| Result of this Test | India (PCT) | India's ceiling if they then beat Australia 5-0 | NZ (PCT) |
|---|---|---|---|
| India win (+12) | 53.85% | **66.67%** | 58.33% |
| Draw (+4 each) | 48.72% | **62.96%** | 62.50% |
| India lose (+0) | 46.15% | **61.11%** | 70.83% |
- **India cannot qualify without a near-sweep of Australia, whatever happens here.** Even a win now leaves them needing to win the home series 4-0 or better (4-1 after a win: 61.1%, 3-2: 55.6%). Our cycle model (20,000 runs, strengths from the cycle to date) gives India a ~1% chance to finish in the top two overall; ~0.2% after a loss, ~0.8% after a draw, ~4% after a win. **If India then win the five Tests: 52.8% to finish top two after a loss here, 85.7% after a draw, 95.6% after a win.** So the draw keeps the sweep path 86% alive; a loss here cuts it to 53%; a win would add only another ten points.
- **For NZ** (66.67% now): a win lifts them to 70.83% and a draw drops them to 62.50% (they still face four Tests in Australia first).

## Should India go all in?
Short answer: no. Expected WTC points for India in this Test (win 12, draw 4, loss 0) under three plans, 20,000 runs per case, mid-point wicket rates, new-ball bump at over 80, rain scenarios 45 / 60 / 75 / 90 overs weighted 20 / 40 / 25 / 15 (rain from midday, heavy 15:00-19:00):
| Plan | Win | Draw | Loss | Expected points |
|---|---|---|---|---|
| Bat for time (2.2 an over) | ~0% | 82% | 18% | **3.3** |
| Attack only while the chase is alive (adaptive) | 0.2% | 78% | 21% | **3.2** |
| All in from ball one (3.8 an over) | 0.5% | 14% | 86% | **0.6** |
With a full 90 overs, all-in wins 2.3% of the time and loses 98%. **A win is worth +8 points over a draw; a loss costs 4. All in turns a likely draw into a likely loss to buy a 0-2% win**, and still leaves the Australia series as the real route to the final. The sensible play is to bat for the draw, keep the chase as a free option (attack only if the required rate drops under about 4.6 with five wickets in hand), and take the 4 points: they are the difference between a 63% and a 61% ceiling, and a draw leaves the sweep path at 86%.

## Facts to verify before they are voiced (single-source today)
- The Day 3 and Day 4 numbers come from the owner's capture only (no match report was indexed when searched): re-check 307/5 d, lead 417, 115/1, Rahul 50*, Padikkal 36* against a report before upload.
- "Third-slowest Test fifty for Rahul (139 balls)" appears on the live ticker and in the owner's record list; use only if a second source confirms.
- "India's longest fourth-innings stay in New Zealand: 96.3 overs, Auckland 2014 (lost by 40 chasing 407, all out 366)": two scorecard-style sources give 96.3 and one lists 81; **left out of the script until an official scorecard settles it**.
- "India's highest chase 403 (Port of Spain 1976) and best Day 5 total 329/7 at the Gabba 2020/21": from the owner's record list only; not used.
- Jamieson's warning: the live commentary says "warned officially" at 40.5; "Law 41.6" is from the owner's note, with the 2026 clause number unchecked.
- WTC table: a reference page updated to 25 Nov 2026 (partly read in summary): India 12 Tests, 72 points, 50.00% and NZ 7 Tests, 56 points, 66.67% agree with the earlier Test 1 documents; the other teams' numbers, remaining fixtures and the cycle model are to be re-checked against the official table before any number is voiced. "South Africa qualified for the final" is a summary claim: not used.
- Weather: one forecast model plus the live ticker's "rain forecast around post lunch": say "rain is forecast from around lunch" only.

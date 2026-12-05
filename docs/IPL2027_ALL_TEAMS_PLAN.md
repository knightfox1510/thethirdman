# IPL 2027 auction previews: plan for all ten teams (5 Dec 2026)

Status: research done, nothing built except Mumbai (Ep24, posted private). Method follows the Mumbai reel: not only how the team did in 2026, but who LEFT, who ARRIVED (trades), what the squad now lacks, what it can AFFORD, and who in the OFFICIAL pool fits, checked on IPL 2024-26, last-12-month T20I and (where we have it) domestic form.

Inputs and scripts (all re-runnable):
- `analysis/ipl2027_squads.py` -> `data/ipl2027/squads.json`: post-retention squads (Yahoo/Willow list of 17 Nov plus IPL trade releases). Every squad + open slots = 25. Purses and slots: Yahoo, Sportskeeda, cricketnews, indtoday (four outlets agree). MI's purse is 30.25 after the BCCI slot-valuation rule (used in Ep24).
- `analysis/ipl2027_pool.py` -> `data/ipl2027/pool.json`: the official list of 3 Dec (282 players, base price, caps, set, 2026 team and matches).
- `analysis/ipl2027_all_teams.py` -> `data/provenance/ipl2027_all_teams.json` and `ipl2027_pool_stats.json`: 2026 league ranks by phase, share of 2026 overs lost to departures, role capacity of the new squad (2025-26 balls bowled/faced by the players now on the squad, so trades are counted), IPL 2024-26 stats for pool players.
- `analysis/ipl2027_pool_t20i.py` -> `data/provenance/ipl2027_pool_t20i.json`: last-12-month T20I (117 matches involving India, SL, SA, NZ, ENG, AUS, AFG, WI, ZIM). Pakistan, Bangladesh and associate-only matches are not covered; a player with no entry may simply not have played those teams.
- `analysis/ipl2027_fit.py` -> `data/provenance/ipl2027_fit.json`.
- Domestic: only the Syed Mushtaq Ali leaderboards the owner pasted (`data/provenance/smat2026_mi_candidates.json`, single source, label "small samples"). More needed for the uncapped picks (see "What I still need").

Capacity index: 1.00 = an average squad's workload in that role (balls in 2025-26 vs league average per team). Under 0.70 = a hole. Quality = economy / strike rate of those balls vs the league. This is OUR MODEL, an opinion, never a price prediction.

## Names the outlets mention that are NOT in the official pool (do not name as targets)
Mitchell Owen, George Linde, Matthew Breetzke, Lockie Ferguson, Mitchell Starc, Travis Head, Matthew Short, Matt Henry, Mustafizur Rahman, Ben Duckett, Akash Madhwal, Jacob Bethell, Rehan Ahmed, Liam Livingstone (traded to CSK), Kamindu Mendis, David Payne, Pyla Avinash. (Outlet "what they need" pieces name several of these.)

## League-wide story (the scarcity map)
- Five teams are under 0.70 on new-ball or death pace (CSK 0.48/0.43, DC 0.32/0.27, KKR 0.62/0.68, LSG 0.40/0.37, PBKS 0.66/0.81), MI 0.88 on the new ball.
- The pool has FOUR bowlers with 100+ IPL powerplay balls at better than the league economy (9.87): Boult 8.41, Chahar 8.74, Umesh Yadav 8.82, Deshpande 9.50. Death overs (league 10.93): Boult 9.63, Avesh 10.04, Unadkat 10.31, Pathirana 10.33.
- Spin is just as thin: Theekshana 7.90 (180 middle-over balls) is the only spinner clearly better than the league 8.86 besides Rachin (small); Hasaranga 9.00, Ghazanfar 9.04, Markande 11.50.
- Openers: only Fraser-McGurk (206.9 powerplay SR) and Nissanka (169.1) beat the league clearly; Porel 150.4, Karun Nair 159.7 on 72 balls.
- Uncapped / cheap batters who beat the league in the middle or at the death: Shahrukh Khan (169.5 / 175.8), Nitish Rana (160.5 mid), Karun Nair (168.3 mid on 60 balls).
- Content: one league Short "Six teams, four new-ball bowlers" (scarcity map) ties the ten reels together.

## Team by team
Format for each: purse / slots / overseas slots, 2026 league rank (1 best of 10) bowling PP-mid-death and batting PP-mid-death, what left, what arrived, remaining gaps, can they afford, shortlist (pool only), photos.

### 1. LSG - biggest purse, empty new ball (RECOMMENDED NEXT)
- Rs 47.45 cr, 7 slots, 3 overseas. 2026: bowl 1-9-9, bat 5-10-9.
- Left: Shami (180 powerplay balls, now RR), Avesh, Siddharth (RR), Nortje, Hasaranga, Breetzke, Linde; Pant (DC) 45 death balls, Himmat Singh. 43% of 2026 powerplay overs and 38% of death overs gone.
- Arrived: Kuldeep Yadav (spin is fine: 1.13), Sam Curran, Arjun Tendulkar. Curran helps quantity, not the new-ball hole.
- Gaps now: new-ball pace 0.40, death pace 0.37, finisher 0.87 (Pant gone). Also a captain.
- Fit and afford: can pay for two premium pacers AND a finisher. Boult (8.41 PP, 9.63 death), Pathirana (death 10.33; T20I last 12 months 7.62 PP, 7.30 death on small samples), Avesh buy-back (death 10.04 on 282 balls but 12.00 in the powerplay), Chahar (8.74 PP), cheap: Muzarabani (T20I PP 6.47 on 217 balls, base 0.75), Umesh Yadav (8.82 PP, base 1). Finisher: Hetmyer (T20I mid 200 SR on 207 balls; IPL death 154 on 169), Shahrukh.
- Wild: Stokes as captain? (a 2nd team for the Stokes angle).
- Photos (new): Avesh Khan, Umesh Yadav, Muzarabani, Nicholas Pooran, Mitchell Marsh. Have: Boult, Pathirana, Chahar, Hetmyer, Shahrukh, Curran, Kuldeep, Pant.

### 2. GT - smallest purse, one real hole
- Rs 8.75 cr, 3 slots, 2 overseas. 2026: bowl 3-3-8, bat 7-6-10.
- Left: almost nothing (Shahrukh, Ishant, Wood, Esterhuizen). Arrived: Harshal Patel.
- Gaps now: capacity is full everywhere (>= 0.98); the issue is QUALITY at the death: bat death 159.1 vs league 170.8 (10th), death bowling 8th.
- Fit and afford: three cheap bids. Shahrukh buy-back (death 175.8, mid 169.5; base 0.30), Nitish Rana (mid 160.5, death 250 on 16 balls; base 0.50), Swapnil Singh/Wadhera as cheap options. Overseas: Esterhuizen (their release; T20I death SR 221.7 on 23 balls, base 0.75), Jacobs (T20I death 173.7 on 38). Hetmyer is likely out of reach on 8.75 cr (11 cr last season, one outlet).
- Story: "How GT can fix its death overs for 8.75 crore".
- Photos (new): Shubman Gill, Rashid Khan, Jos Buttler, Mohammed Siraj, Kagiso Rabada. Have: Shahrukh, Rana, Jacobs, Hetmyer, Harshal.

### 3. KKR - the most holes, the most money after LSG
- Rs 41.65 cr, 8 slots, 3 overseas. 2026: bowl 6-1-2 (a top-2 death attack), bat 9-8-5.
- Left: Rahane (150 powerplay balls, retired), Rachin, Pathirana, Muzarabani, Mustafizur, Tripathi, Dahiya, Saini, Umran. 32% of powerplay batting gone.
- Arrived: none (only retained). Kept Green, Narine, Seifert, Allen, Rinku, Varun.
- Gaps now: openers 0.46, middle bat 0.61, death bat 0.65, new-ball pace 0.62.
- Fit and afford: Fraser-McGurk (206.9 PP SR on 144 balls; T20I 178.6 on 28), Nissanka (169.1; T20I 141.4 on 237), Daryl Mitchell (T20I PP 192.3, mid 154.5/134; IPL mid 156.2), Porel (150.4 PP / 139.4 mid, uncapped, 0.40), Nitish Rana (mid 160.5). Pace: Boult (they want Eden swing, one outlet), Pathirana buy-back (they released him at Rs 18 cr).
- Affordability: they can buy two premium names and still fill 6 slots at 0.3 to 1 cr.
- Photos (new): Fraser-McGurk, Karun Nair, Cameron Green, Sunil Narine, Rinku Singh. Have: Nissanka, Mitchell, Porel, Rana, Boult, Pathirana, Hope.

### 4. SRH - lost Head, spin is the hole
- Rs 40.15 cr, 7 slots, 3 overseas. 2026: bowl 10-7-1, bat 2-1-4.
- Left: Head (198 powerplay balls, opted out), Unadkat, Coetzee, Mavi, Payne, Madushanka. 40% of powerplay batting gone.
- Arrived: Natarajan, Khaleel Ahmed, Nathan Ellis (swap), Livingstone and Edwards traded out. Pace capacity is back to 1.02 but QUALITY is average (9.96 vs 9.87), so the 10th-ranked powerplay attack is not fixed.
- Gaps now: spin 0.45 (and quality 9.85 vs 8.86, the worst in the league), opener 0.60, finisher 0.84.
- Fit and afford: Theekshana (IPL 7.90 on 180 mid balls, T20I mid 7.27 on 151, base 1 cr) is the data's best fit; Hasaranga (T20I mid 8.41 on 204); Mujeeb (T20I PP 7.08 on 156). Opener: Fraser-McGurk, Nissanka, Mitchell, Hope. Hetmyer for the finisher.
- Photos (new): Theekshana, Mujeeb Ur Rahman, Abhishek Sharma, Heinrich Klaasen, Pat Cummins. Have: Hasaranga, Natarajan, Khaleel, Ellis, Hetmyer, Nissanka, Hope, Mitchell.

### 5. DC - pace and openers gone, four overseas slots
- Rs 39.50 cr, 9 slots, 4 overseas (most flexible). 2026: bowl 5-10-3, bat 10-7-3.
- Left: Starc (not in the pool, opted out), Natarajan (to SRH), Kuldeep (LSG), Nissanka (139 PP balls), Rana, Porel, Karun Nair, Duckett, Chameera. 55% of powerplay batting and 45% of death overs gone.
- Arrived: Pant (LSG), Zeeshan Ansari (SRH). Kept Rahul, Axar, Stubbs, Miller.
- Gaps now: death pace 0.27, new-ball pace 0.32, openers 0.46, spin 0.79.
- Fit and afford: with 9 slots at 4.4 cr each, DC can chase a premium opener AND a premium pacer. Nissanka, Porel buy-backs; Boult, Chahar, Pathirana, Avesh; spin: Theekshana or Mujeeb.
- Photos (new): Axar Patel, KL Rahul, Tristan Stubbs, Karun Nair (shared with KKR). Have: Pant, Porel, Nissanka, Rana, Ansari, Boult, Chahar, Pathirana.

### 6. CSK - Dhoni gone, a new-ball and death hole
- Rs 28.05 cr, 6 slots, 2 overseas. 2026: bowl 4-2-6, bat 6-9-6.
- Left: Khaleel (78 PP balls, SRH), Spencer Johnson, Henry, Short, Prashant Veer (39 death balls), Madhwal. 36% of powerplay overs gone.
- Arrived: Sanju Samson (from RR), Livingstone, Edwards. Jadeja went to RR.
- Gaps now: death pace 0.43, new-ball pace 0.48, finisher 0.67.
- Fit and afford: Chahar (8.74 PP, a CSK homecoming), Boult, Pathirana (outlet pairing), Avesh; finisher: Hetmyer, Shahrukh, Wadhera. Rs 28 cr over 6 slots, only 2 overseas: one premium pacer at most, plus cheap Indian depth.
- Photos (new): Sanju Samson, Ruturaj Gaikwad, Noor Ahmad, Spencer Johnson (buy-back), Prashant Veer. Have: Chahar, Boult, Pathirana, Hetmyer, Shahrukh, Livingstone, Khaleel.

### 7. PBKS - the Arshdeep problem
- Rs 18.60 cr, 6 slots, 2 overseas. 2026: bowl 9-6-10, bat 3-3-1 (best death batting in the league).
- Left: Arshdeep (156 PP balls, 79 death balls) to MI, Ferguson, Wadhera, Owen. 40% of powerplay overs gone. Arrived: Hardik (all-rounder, not the new-ball answer).
- Gaps now: new-ball 0.66, spin 0.78; quality: PP economy 11.17 vs 9.87, death 12.32 vs 10.93.
- Fit and afford: on 18.6 cr one premium (Chahar at 8.74, or Boult) plus cheap pacers: Umesh Yadav (8.82, base 1), Deshpande (9.50), Unadkat (10.31 death), Muzarabani; spin Theekshana.
- Story: "They traded their only good bowler".
- Photos (new): Shreyas Iyer, Yuzvendra Chahal, Marco Jansen, Priyansh Arya. Have: Hardik, Arshdeep, Shashank.

### 8. RR - swapped Samson for Jadeja, did it fix anything?
- Rs 27.05 cr, 6 slots, 3 overseas. 2026: bowl 7-8-5, bat 1-4-7.
- Left: Samson (CSK), Deshpande (48 PP, 48 death balls), Hetmyer (19 death balls), Milne, Maphaka. Arrived: Jadeja, Shami, Siddharth.
- Gaps now: nothing under 0.90; quality: spin 9.29 vs 8.86 (still below league), death pace 11.41 vs 10.93, death batting 164.4 vs 170.8.
- Fit and afford: a finisher (Hetmyer buy-back: T20I middle-overs SR 200 on 207 balls, IPL death 154; Shahrukh; Wadhera), death pace (Deshpande buy-back, Avesh, Pathirana, Coetzee).
- Photos (new): Ravindra Jadeja, Yashasvi Jaiswal, Riyan Parag, Jofra Archer. Have: Shami, Siddharth, Hetmyer, Shahrukh, Vaibhav.

### 9. RCB - defending champions, almost nothing to fix
- Rs 14.15 cr, 5 slots, 1 overseas. 2026: bowl 2-4-4, bat 4-2-2. Every role at 0.95 or above.
- Left: Bethell (61 PP balls), Swapnil Singh, Mangesh Yadav, Gleeson. Arrived: none.
- Story: "What does a champion buy?" Depth only; small purse and one overseas slot. Candidates: Swapnil Singh and Mangesh Yadav buy-backs (0.30), Umesh Yadav, Theekshana as a spin cover.
- Weakest as a standalone reel; fold into a "who barely needs anything" beat or a league Short.
- Photos (new): Rajat Patidar, Josh Hazlewood, Phil Salt, Tim David, Swapnil Singh, Mangesh Yadav. Have: Kohli.

### 10. MI - done (Ep24, posted private 5 Dec).

## Recommended build order
1. LSG (money plus empty pace, the Stokes captain angle). 2. KKR (most holes). 3. DC (four overseas slots, losing both phases). 4. SRH (Head gone, spin). 5. PBKS (the Arshdeep trade). 6. CSK. 7. GT. 8. RR. 9. RCB (or a combined "who barely needs anything" Short). Plus the league-wide scarcity Short.

## What I still need from the owner
1. Photos (list below), kit-clear, one per person, send in batches by team.
2. Domestic form for the uncapped picks: paste Cricinfo SMAT 2026 (and Vijay Hazare if wanted) leaderboards: Most runs (top 30), Highest strike rates (min 100 runs), Most wickets (top 30), Best economy. Pasted text is fine; no scraping needed.
3. A choice of backdrop city per team (default night; dusk hook).

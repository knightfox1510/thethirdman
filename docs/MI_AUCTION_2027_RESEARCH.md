# Mumbai Indians, IPL 2027 mini-auction: research notes (5 Dec 2026)

Status: research only, nothing built. Facts below come from the web (Yahoo/Cricket News, Crex, cricketnews.com, Cricinfo headline) and need a second-source check before they go into a video. Analytics come from the Sportmonks cache (data/ipl_balls.pkl; super overs excluded).

## Auction facts
- Wed 16 Dec 2026, ITC Grand Goa, 11:00 IST. 282 shortlisted (1,220 registered), 39 sets, set 1 = capped batters (Jacobs, Mitchell, Hetmyer ...). Combined purse about 297.95 cr, 66 slots, 25 overseas. Squad max 25, cap 130 cr. RTM not mentioned.
- MI: 16 retained, 9 slots open, 2 overseas open (6 overseas retained). Purse 32.60 cr after retentions, declared 30.25 cr on 25 Nov (BCCI slot-valuation rule after Pandya trade; capped four valued at 61 cr vs 58.65 cr salaries). Release counts conflict between sources (9 vs 13 vs 14): avoid the number.
- Retained (cr): Bumrah 18, Arshdeep 18 (trade from PBKS; Hardik left in the same deal), Suryakumar 16.35, Rohit 16.30, Tilak 8, Dhir 5.25, Jacks 5.25, Rutherford 2.6, Santner 2, Thakur 2, Rickelton 1, de Kock 1, Bosch 0.75, Bawa 0.3, Ashwani 0.3, Raghu 0.3. Total 97.40.
- Released: Boult 12.5, Chahar 9.25, Ghazanfar 4.8, Maharaj 0.75, Minz, Lomror, Markande and others.
- MI finished 9th in IPL 2026 (4 wins in 14). Pollard replaced Jayawardene as head coach (one source).

## Named targets (budget ranges are one outlet's estimates, label as such)
- Overseas spin: Hasaranga 8-11.5, Rehan Ahmed 3.5-6, Ghazanfar 2.5-4.5.
- Overseas pace: Pathirana 10-13.5, Nortje 5-7.5, Coetzee 3-5, Boult 5-7. Others in pool: Spencer Johnson, Sonny Baker, Beardman, Milne, Forrester, Duan Jansen.
- Indian bat/keeper: Porel 4-6.5, Wadhera 4.5-7, Shahrukh 3.5-5.5, Rana 2.5-4.5, Tejasvi Dahiya, Uday Saharan, Yash Dhull.
- Indian pace: Madhwal 1.5-3, Deshpande 2.5-4.5, Avesh, Akash Deep, Raj Limbani.
- Indian spin: Prashant Veer 2.5-4.5, Yeswanth, Shivam Shukla, Arab Gul.
- Base prices (cricketnews): Boult, Pathirana, Nortje, Hasaranga, Stokes 2 cr; Coetzee 2 cr; Ghazanfar 1.5; Deshpande 1; Porel 0.40; Avesh 2.

## Our data findings (2026 season, league ranks of 10)
- MI bowling economy: powerplay 10.77 (8th), middle 9.38 (5th), death 11.00 (7th). MI batting run rate: powerplay 9.26 (8th), middle 9.34 (5th), death 10.24 (8th).
- Myth to test: "middle order must play spin better". MI scored 148.0 against spin in 2026, 4th of 10 (league best Punjab 174.0). The articles' spin-batting need is not borne out; the bowling phases are the leak.
- Hardik (2024-26, 175 death balls) SR 154.3 at the death; Dhir 193.5 (153), Tilak 211.3 (151). Finisher gap vs Hardik is overstated by the articles on our numbers.
- Powerplay bowlers 2024-26: Boult 8.41 econ, 22 wkts in 456 balls; Chahar 8.74 (423); Deshpande 9.50 (264); Avesh 12.00 (185); Nortje 12.22 (54). League powerplay 9.70.
- Death bowlers: Boult 9.63 (175 balls, 17 wkts), Pathirana 10.33 (209, 17 wkts), Deshpande 11.13 (199, 19 wkts), Avesh 10.04 (282, 21), Madhwal 14.35 (69), Nortje 16.93 (73). League death 10.92.
- Spin: Hasaranga middle 9.00 (216 balls, 8 wkts, 2025 only); Ghazanfar 9.04 middle (138), 2026 only. League middle 9.03.
- Batters 2024-26 SR: Porel 149.2 (spin 128.7, pp 150.4); Wadhera 137.8 (spin 142.0, mid 137.9); Shahrukh 168.0 (spin 159.1, death 175.8); Nitish Rana 152.7 (spin 163.8); Karun Nair 163.6.
- Boult is the data's best fit for the powerplay slot and was released by MI; Pathirana the best death fit.
- Not in cache: Rehan Ahmed, Bevon Jacobs, Uday Saharan, Ben Stokes (no IPL since 2023).

## Official auction list check (BCCI list dated 3 Dec 2026, owner-supplied PDF; 282 players)
Columns read as: Test/ODI/T20I caps, career IPL matches, 2026 IPL team, 2026 IPL matches, base price (lakh).
- NOT in the pool (do not name as targets): Akash Madhwal, Rehan Ahmed, Abdul Samad, Sameer Rizvi, Suyash Sharma, DS Rathi, MP Yadav (Delhi), SK Rasheed, A Tomar.
- In the pool: Hasaranga (Set 2, 2 cr, 37 IPL games, 0 IPL matches in 2026), Stokes (Set 2, 2 cr, 45 IPL games, no 2026 team), Pathirana (Set 4, 2 cr, 33 games, 1 match in 2026), Boult (Set 4, 2 cr, 125 games, 5 matches in 2026), Nortje (Set 4, 2 cr, 49 games, 1 in 2026), Chahar (Set 4, 2 cr, 8 in 2026), Deshpande (Set 4, 1 cr, 7 in 2026), Avesh (Set 4, 2 cr), Coetzee (Set 19, 2 cr, 0 in 2026), Ghazanfar (Set 5, 1.5 cr, 11 in 2026), Arab Gul (Set 5, 0.75 cr, leg spin, capped).
- Uncapped Indians in the pool: Porel (UWK1 Set 8, 0.40 cr, 35 IPL games), Dahiya (UWK1 Set 8, 24, WK, 0.30), Ravi Singh (WK, LHB, 0.30), Azharuddeen (WK, 33, 0.30), Dhull (Set 6, 0.30), Saharan (Set 6, 0.30), Nitish Rana (Set 6, 0.50, 129 IPL games), Shahrukh Khan (Set 6, 0.30), Lomror (Set 6, 0.40), Wadhera (Set 7 all-rounder, 0.30, 44 IPL games), Prashant Veer (Set 7, 21), Manvanth Kumar (Set 7), Himateja (Set 13), Yeswanth (USP1 Set 10, leg spin, 22), Shivam Shukla (Set 10, leg spin), Satvik Deswal (Set 10), Markande (Set 10, 0.30), Limbani (UFA1 Set 9, 0.30), SN Raju (Set 9), Puthur (Set 17), Praveen Dubey (Set 35), Mangesh Yadav (RCB 2026, Set 14).
- Set order matters: Set 4 (pace) and Set 5 (spin) come before the uncapped sets 6 to 10.
- Availability caveat: Hasaranga, Pathirana, Nortje, Coetzee played 0 or 1 IPL matches in 2026, so our 2021-25 numbers are not recent form.

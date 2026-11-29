# NZ v IND, 2nd Test, Day 3 (29 Nov 2026): vertical storyboard and script (DRAFT for approval, 29 Nov 2026)

IG reel, ~160 s, 13 scenes, ~395 words. Same look as the Day 1 reel (Replay Room, ElevenLabs voice). Day 2 gets one short scene, as you said. Nothing is voiced or rendered until you approve.

Source: your manual capture of match 1539443 (lite extension): 1,514 deliveries over all three innings and the live page's scorecards. Every batter's runs and every bowler's runs-conceded in the ball table reproduce the capture's own scorecard (asserted in `analysis/nz2_day3.py`). A second source could not be found yet (the match is too new to be indexed), so I will re-check the headline numbers when reports appear, and no claim rests on one source. No hedging phrases ("in our records/archive") appear in the voice-over or on screen (owner rule, 29 Nov 2026). Tables: `data/provenance/nz2_day3_figures.json`; ball table `data/cricinfo/nz2_day3_balls.csv`.

## What the manual capture holds (your question)
Yes, it is enough for a good video. It has: every ball of all three innings with line, length, shot, control flag and wagon zone (1,514 deliveries), the commentary text for each ball (chances, reviews, some speeds), and from the live page the full scorecard of each innings (batters, bowlers with maidens, partnerships, fall of wickets, DRS reviews, extras), the playing XIs, and the head-to-head list. It does **not** have the Statistics tab (bowling speed charts, session splits) or the separate Full Scorecard page, but their content is already inside the live page data, so the analysis does not miss anything we use. Two small gaps: speeds exist only where commentators quoted them, and Day 2 detail is thin (we only use its totals).

## Facts locked (all asserted in code)
- **Day 2 (28 Nov) recap:** New Zealand 246/5 to 356 all out in 116.3 overs (110 runs, five wickets; Blundell 89, Akash Deep 5/99). India reached 116/6 after 45.6 overs: यशस्वी जायसवाल bowled by Henry for 0 off 6, then देवदत्त पडिक्कल 21, शुभमन गिल 17, रिषभ पंत 23, के एल राहुल 25 and वॉशिंगटन सुंदर 10 all gone.
- **Day 3 (29 Nov), India:** 116/6 to **246 all out in 86.1 overs**, 130 runs for four wickets (241 balls, 3.24 an over, 19 fours, no sixes), trailing by 110. **ध्रुव जुरेल 88 (170 balls, 14 fours)**, last man out, c Blundell b Jamieson. He began the day on 7 (45 balls on Day 2); 81 off 124 on Day 3. His fifty came off 99 balls at 66.4 overs, India 199/8. Partnerships: 12 (91 balls) with Sundar, 1 with Kamboj, 46 (74) with आकाश दीप, **64 (126) with गुरनूर ब्रार**, 19 (34) with बुमराह (4*). Jamieson 4/69 off 25.1 (7 maidens), Henry 2/58, Duffy 2/57, Smith 2/54.
- **How Jurel did it:** 31 of his 169 legal balls (18%) were flagged not in control, 20 of them on good length (69 balls, only 15 runs), 15 against Jamieson (58 balls, 20 runs). He scored 35 off 44 full balls and 33 off 54 back-of-a-length balls. Pull: 16 off 11. Straight drive: 8 off 5. Dropped by third slip (Nicholls) at 44.4 on Day 2. Left alone 30 balls (0 runs).
- **Day 3, New Zealand 2nd innings:** **133/3 in 46 overs** (276 balls, 2.89 an over, 12 fours), lead **243**. Latham b Bumrah 8 (chopped on, 6.1), Nicholls c&b Bumrah 22 (17.3), Conway c Jaiswal b Sundar 51 (32.1, one-handed dive at backward point). Ravindra 46* (84), Mitchell 5* (38 balls). Bumrah 12-1-34-2, Sundar 10-3-14-1 (60 balls, 81.7% dots, no boundary), Prasidh 10-0-29-0, Brar 8-0-30-0, Kamboj 6-2-25-0.
- **Where the runs went:** pace 3.31 an over, Sundar 1.40. Good length 103 balls at 1.34 an over (2 wickets); back of a length 72 balls at 4.25. Ravindra edged three times in one over off Brar when there was only one slip (33.1, 33.3, 33.6); Conway was put down at first slip off Bumrah at 19.4.
- **Ground (checked against two sources: Hagley ball tables and match reports):** highest successful Test chase at Hagley is 285 (New Zealand v Sri Lanka, March 2023); Australia chased 279 in March 2024. West Indies' 457/6 in December 2025 was a draw, not a chase win. No "first/never" claims beyond these.

## Photos you shared (please confirm who is who)
1. Fielder in sunglasses leaping with the ball in his hand: **Jaiswal after the Conway catch** (c Jaiswal b Sundar, 32.1).
2. **Bumrah** pointing up after a wicket (Latham or Nicholls).
3. New Zealand batter playing off the front foot, fielder crouching behind him: used for the **Conway cut that Rahul put down at first slip** (19.4) if that is Conway.
4. Indian batter looking back at the broken stumps, two New Zealand fielders: **Jaiswal bowled by Henry, 0** (Day 2). If it is someone else, tell me.
5. Batter saluting with the bat: **Jurel's fifty**.
Rights: you said you hold them; cut-outs and crops go on our own backgrounds. Sponsor logos on the shirts stay as worn (no overlay).

## Script (13 scenes)
**1. lab_big: 88**
> A hundred and sixteen for six. A hundred and ten behind. And then ध्रुव जुरेल made eighty-eight.

**2. stats: DAY TWO IN TEN SECONDS**
> Day two, quickly. New Zealand added a hundred and ten for their last five wickets, three fifty-six. India lost six for a hundred and sixteen, यशस्वी जायसवाल bowled for nought.

**3. timeline: SEVEN OFF FORTY-FIVE**
> जुरेल began day three on seven, off forty-five balls. Dropped at third slip on day two. Beaten again and again by Kyle Jamieson, and still there.

**4. photohero (Jurel salute): FIFTY**
> Fifty, off ninety-nine balls. India were a hundred and ninety-nine for eight, and he saluted.

**5. bars: THE PARTNERSHIPS**
> Forty-six with आकाश दीप. Sixty-four with गुरनूर ब्रार, over a hundred and twenty balls. Nineteen with जसप्रीत बुमराह. Three stands, a hundred and twenty-nine runs.

**6. lab_compare: GOOD LENGTH VS FULL**
> Good length was the problem: sixty-nine balls, fifteen runs, twenty times not in control. Pitch it fuller, and he took thirty-five off forty-four.

**7. wagon: WHERE HE SCORED**
> Straight drives, eight runs off five balls. Pulls, sixteen off eleven. Fourteen fours, not one six.

**8. statement: 246 ALL OUT**
> India all out for two forty-six, a hundred and ten behind. The last four wickets gave them a hundred and thirty.

**9. photohero (Bumrah): THE CHOP-ON**
> Then the ball. जसप्रीत बुमराह, sixth over: back of a length, outside off, chopped on. टॉम लेथम gone for eight. Then Nicholls, caught and bowled.

**10. photohero (Jaiswal catch): THE BLINDER**
> डेवन कॉनवे reached fifty, and then went for a cover drive. यशस्वी जायसवाल at backward point, one hand, full stretch.

**11. board (one slip): WHAT HAPPENED NEXT**
> रचिन रवींद्र edged three times in one over, with only one slip in place. None carried. वॉशिंगटन सुंदर, ten overs for fourteen. Not one boundary.

**12. stats: WHERE IT STANDS**
> New Zealand, a hundred and thirty-three for three, lead of two forty-three. The highest successful chase at Hagley is two eighty-five, by New Zealand against Sri Lanka in twenty twenty-three. Australia chased two seventy-nine there in twenty twenty-four.

**13. poll + cta: YOUR CALL**
> Can India chase it? Comment one for yes, two for a draw, three for no. Subscribe, and we will break down every day like this.

## Open items for you
- Confirm the photo assignments above.
- Name check (voice_lint) before build: पडिक्कल and the New Zealand names: I will add Kamboj, Prasidh, Ravindra, Conway, Latham, Nicholls, Jamieson, Henry, Duffy to NAMES if missing.
- Any Day 3 detail you want cut for time, or the Day 2 scene dropped entirely.

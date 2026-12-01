"""Writes specs/nz_ind_2nd_test_day5_result.json: The Replay Room Ep 13, NZ v IND 2nd Test, Day 5 and the series ('Rain has the final say': the 58 minutes, the chase in one chart, the series in numbers, the WTC cost and who takes the last final place). VERTICAL (~150 s).
Storyboard: docs/NZ_TEST2_DAY5_RESULT_SCRIPT.md. Data: the owner's Cricinfo exports (Day 4 ball table; Day 5 from the saved commentary text and result line), analysis/nz2_wtc.py. No source named and no hedge phrase; model outputs are labelled MODEL ESTIMATE.   python3 make_nz2_day5_result.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, voice_lint
from variants import YT_CTA
W = json.load(open("data/provenance/nz2_wtc_figures.json")); df = pd.read_csv("data/cricinfo/nz2_day4_balls.csv"); i4 = df[df.inn == 4]
cum = i4.groupby("ov").runs.sum().cumsum(); assert int(cum.iloc[-1]) == 115 and int(cum.index.max()) == 52
d5 = [(54, 121), (55, 122), (57, 132), (59, 132), (63, 148), (64, 149), (65, 150), (65.67, 150)]          # India's score after the overs that carry a summary in the saved Day 5 commentary (over 65.4 is the last ball before the rain)
need = lambda o: 115 + (o - 52) * 303 / 90; gap = round(need(65.67) - 150)
assert gap == 11 and 150 - 115 == 35 and round(35 / 13.67, 2) == 2.56
assert (356 + 246 + 307 + 150, 10 + 10 + 5 + 1) == (1059, 26) and round((1327 + 1059) / (24 + 26), 2) == 47.72 and 1327 + 1059 == 2386
assert round(100 * 76 / 156, 2) == 48.72 and round(100 * 60 / 96, 2) == 62.5
cy = W["cycle"]; fin = cy["IND_draw"]["top2"]; seq = cy["IND_draw_then_5_0"]["top2"]
assert (round(fin["AUS"]), round(fin["NZ"]), round(fin["IND"])) == (69, 30, 1) and round(seq["IND"]) == 86
IN = "data/licensed/in/"
HOOK = {"type": "stats", "head": {"t": "58 MINUTES", "sub": "NZ V IND · 2ND TEST · DAY 5"}, "tiles": [{"v": "13.4", "l": "OVERS BOWLED ON THE LAST DAY", "c": "ink"}, {"v": "35", "l": "RUNS · NO WICKET", "c": "gold"}, {"v": "150/1", "l": "INDIA, CHASING 418", "c": "red"}]}
RAIN = {"type": "photocard", "kicker": "DAY 5 · 11:58 AM", "title": "Covers on.", "img": IN + "nz5_rain.webp", "crop_short": (0, 0, 1200, 800), "tag": "INDIA 115/1 TO 150/1", "name": "HAGLEY OVAL", "mono": "58 MINUTES OF PLAY", "caption": "Drizzle at 65.3 overs; the covers came on at 11:58", "chip": "303", "chip_sub": "NEEDED AT THE START OF THE DAY"}
STAND = {"type": "photocard", "kicker": "THE UNBROKEN STAND", "title": "107.", "img": IN + "nz5_padikkal.webp", "crop_short": (0, 0, 1280, 853), "tag": "PADIKKAL 59* (152) · RAHUL 62* (185)", "name": "DEVDUTT PADIKKAL", "mono": "36 TO 59 ON THE LAST DAY", "caption": "Rahul went from 50 to 62; Padikkal from 36 to 59", "chip": "150/1", "chip_sub": "INDIA AT 65.4 OVERS"}
pts_i = [(0, 0)] + [(int(o), int(v)) for o, v in cum.items()] + d5; pts_n = [(52, 115), (65.67, round(need(65.67), 1))]
CHART = {"type": "line", "head": {"t": "THE CHASE IN ONE CHART", "sub": "INDIA'S RUNS AFTER EACH OVER · NEEDED PACE FROM OVER 52"}, "ymin": 0, "ymax": 170, "xmin": 0, "xmax": 70, "yticks": [0, 50, 100, 150], "xticks": [(0, "0"), (20, "20"), (40, "40"), (60, "60")], "ylabel": "RUNS",
         "series": [{"name": "INDIA", "color": "ink", "points": pts_i, "at": 0.1, "dur": 0.5}, {"name": "NEEDED", "color": "gold", "points": pts_n, "at": 0.62, "dur": 0.25}], "note": "11 RUNS BEHIND 3.37 AN OVER AFTER 13.4 OVERS ON DAY 5"}
TROPHY = {"type": "photocard", "kicker": "THE SERIES · 0-0", "title": "Shared.", "img": IN + "nz5_trophy.webp", "crop_short": (0, 0, 1280, 853), "tag": "LATHAM AND GILL WITH THE TROPHY", "name": "TWO TESTS, TWO DRAWS", "mono": "NZ 356 & 307/5D · IND 246 & 150/1", "caption": "Tom Latham: the forecast was right", "chip": "0-0", "chip_sub": "THE SERIES"}
NUM = {"type": "stats", "head": {"t": "THE SERIES IN NUMBERS", "sub": "BOTH TESTS"}, "tiles": [{"v": "2,386", "l": "RUNS", "c": "ink"}, {"v": "50", "l": "WICKETS", "c": "gold"}, {"v": "47.72", "l": "RUNS PER WICKET", "c": "red"}]}
POS = {"type": "photocard", "kicker": "PLAYER OF THE SERIES", "title": "223 runs.", "img": IN + "nz4_425951.webp", "crop_short": (0, 0, 1280, 853), "tag": "KL RAHUL", "name": "KL RAHUL", "mono": "HIS FIRST TEST HUNDRED IN NEW ZEALAND", "caption": "A century in Wellington, then 25 and 62 not out", "chip": "223", "chip_sub": "RUNS IN THE SERIES"}
POM = {"type": "photocard", "kicker": "PLAYER OF THE MATCH", "title": "120.", "img": IN + "nz4_425952.webp", "crop_short": (0, 200, 1280, 1053), "tag": "RAVINDRA 120 (174) · 14 FOURS · 2 SIXES", "name": "RACHIN RAVINDRA", "mono": "DAY 4 · HIS SIXTH TEST HUNDRED", "caption": "The hundred that set India 418", "chip": "6", "chip_sub": "TEST HUNDREDS"}
COST = {"type": "stats", "head": {"t": "THE WTC COST", "sub": "AFTER THE DRAW · SOUTH AFRICA HAVE QUALIFIED"}, "tiles": [{"v": "48.72%", "l": "INDIA", "c": "red"}, {"v": "62.50%", "l": "NEW ZEALAND", "c": "ink"}, {"v": "62.96%", "l": "INDIA'S CEILING AFTER 5-0 V AUSTRALIA", "c": "gold"}]}
ROAD = {"type": "bars", "head": {"t": "INDIA'S ROAD", "sub": "IF INDIA THEN WIN ALL 5 V AUSTRALIA · MODEL ESTIMATE"}, "max": 100, "dec": 0, "items": [{"label": "FINAL: TOP-TWO CHANCE", "value": round(seq["IND"]), "color": "gold"}, {"label": "NEW ZEALAND'S", "value": round(seq["NZ"]), "color": "ink"}]}
LAST = {"type": "bars", "head": {"t": "THE LAST FINAL PLACE", "sub": "CHANCE OF A TOP-TWO FINISH · MODEL ESTIMATE"}, "max": 100, "dec": 0, "items": [{"label": "AUSTRALIA", "value": round(fin["AUS"]), "color": "gold"}, {"label": "NEW ZEALAND", "value": round(fin["NZ"]), "color": "ink"}, {"label": "INDIA", "value": round(fin["IND"]), "color": "red"}]}
POLL = {"type": "list", "head": {"t": "YOUR CALL", "sub": "WAS A DRAW FAIR? COMMENT 1, 2 OR 3"}, "items": [{"h": "1 · YES", "d": "a fair 0-0", "c": "gold", "cue": "one"}, {"h": "2 · NEW ZEALAND", "d": "were better", "cue": "two"}, {"h": "3 · INDIA", "d": "were better", "cue": "three"}]}
short = [
    {"vo": "Fifty-eight minutes. Thirteen point four overs. Thirty-five runs, no wicket. Then the covers came on, and they never came off.", "scene": HOOK},
    {"vo": "India woke up needing three hundred and three, with nine wickets in hand, and a day of rain forecast. At eleven fifty-eight, the players walked off at Hagley Oval.", "scene": RAIN},
    {"vo": "के एल राहुल, sixty-two not out. देवदत्त पडिक्कल, fifty-nine. An unbroken stand of a hundred and seven, against a ball that was sixty-five overs old.", "scene": STAND},
    {"vo": "The chase in one chart. India scored at two point two one an over for fifty-two overs, then two point five six on the last morning. To win in ninety overs, they needed three point three seven. After thirteen overs on day five, they were eleven runs behind that pace. We said a draw was the most likely result, and the rain came within the hour.", "scene": CHART},
    {"vo": "Two Tests, two draws, and a shared trophy. Tom Latham said the forecast was right.", "scene": TROPHY},
    {"vo": "Two thousand three hundred and eighty-six runs. Fifty wickets. Forty-seven point seven two runs a wicket: a series for batters, on pitches that went to sleep.", "scene": NUM},
    {"vo": "के एल राहुल, player of the series, with two hundred and twenty-three runs. His first Test hundred in New Zealand came in Wellington.", "scene": POS},
    {"vo": "रचिन रवींद्र: a hundred and twenty on day four, off a hundred and seventy-four balls, and player of the match.", "scene": POM},
    {"vo": "The cost. India finish the draw on forty-eight point seven two per cent, New Zealand on sixty-two point five. South Africa are already through.", "scene": COST},
    {"vo": "India's road: five Tests at home against Australia. Win all five, and our model gives them about an eighty-six per cent chance of the final. Even a clean sweep leaves it partly in New Zealand's hands.", "scene": ROAD},
    {"vo": "And the second final place? Our model: Australia, about sixty-nine per cent. New Zealand, thirty. India, one. Australia and New Zealand meet in Perth in a week.", "scene": LAST},
    {"vo": "Was a draw fair? Comment one, yes. Two, New Zealand were better. Three, India were better.", "scene": POLL},
    dict(YT_CTA, vo="Subscribe, and we'll break down the next series the same way."),
]
SRC = ["Day 5 and the result (NZ v IND, 2nd Test, Hagley Oval, Christchurch, 1 December 2026): the channel owner's ESPNcricinfo export of match 1539443: the saved Day 5 commentary text (over summaries and scores to over 65.4, the result line, the player awards) and the Day 4 ball-by-ball table (analysis/nz2_day4.py). Series totals are the sum of both Tests' scorecards: 1,327 runs for 24 wickets in the 1st Test and 1,059 for 26 in the 2nd.",
       "World Test Championship 2025-27 table and fixtures as of 25 November 2026 (Wikipedia, citing the ICC and ESPNcricinfo) with this draw added: India 76 points from 13 Tests (48.72%), New Zealand 60 from 8 (62.50%), South Africa qualified. The top-two chances are our own simulation (analysis/nz2_wtc.py), shown as model estimates.",
       "Photographs: the channel owner's licensed images. The chart is a diagram of the ball-by-ball and over-summary data, not a broadcast graphic."]
TAGS = ["India vs New Zealand", "India vs New Zealand 2nd Test", "NZ vs IND 2nd Test Day 5", "Hagley Oval", "World Test Championship", "WTC 2027 final", "KL Rahul", "Devdutt Padikkal", "Rachin Ravindra", "Border-Gavaskar Trophy", "cricket analysis", "The Third Man"]
DS = "India vs New Zealand, 2nd Test at Hagley Oval, Day 5: rain has the final say and the series ends 0-0. India 150 for 1 chasing 418, the unbroken stand of 107, the series in numbers, KL Rahul's player of the series, Rachin Ravindra's player of the match, what the draw costs India and New Zealand in the World Test Championship, and who takes the last place in the final. #INDvNZ #IndiaVsNewZealand #WTC"
spec = {"slug": "nz_ind_2nd_test_day5_result", "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "replay", "tag": "THE REPLAY ROOM", "tagsub": "NZ V IND · 2ND TEST · DAY 5",
        "files": {"long": "_unused", "short": "x"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "thumb": {"kicker": "NZ V IND · 2ND TEST · DAY 5", "lines": [{"t": "RAIN HAS THE"}, {"t": "FINAL SAY", "c": "gold"}], "hero": "0-0", "herosize": 280},
        "ig_cover": {"lines": [{"t": "RAIN HAS THE"}, {"t": "FINAL SAY", "c": "gold"}], "sub": "2ND TEST · DAY 5", "hero": "0-0"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Rain Has the Final Say, Series Ends 0-0 | India vs New Zealand 2nd Test Day 5 #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/nz_ind_2nd_test_day5_result.json", "w"), ensure_ascii=False, indent=1)
print("words", sum(len(s["vo"].split()) for s in short), "|", voice_lint.check_spec(spec, ("short",)) or "lint clean", "| chars", sum(len(s["vo"]) for s in short))

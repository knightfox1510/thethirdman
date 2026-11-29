"""Writes specs/nz_ind_2nd_test_day3.json: The Replay Room Ep 12, NZ v IND 2nd Test Day 3 ('Jurel: 88 from 116 for 6'), owner's photos. VERTICAL (~160 s). Storyboard: docs/NZ_TEST2_DAY3_SCRIPT.md.
Data: analysis/nz2_day3.py (the owner's manual Cricinfo capture of match 1539443). No source named and no hedge phrase ("in our records") on screen or in the voice-over (owner rules).   python3 make_nz2_day3.py"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd, voice_lint
from variants import YT_CTA
O = json.load(open("data/provenance/nz2_day3_figures.json")); df = pd.read_csv("data/cricinfo/nz2_day3_balls.csv")
J = O["jurel"]; N2 = O["nz2"]; NB = O["nz2_bowlers"]; BL = O["nz2_by_length"]
assert (J["runs"], J["balls"], J["fours"], J["day2_runs"], J["day2_balls"], J["day3_runs"], J["day3_balls"]) == (88, 169, 14, 7, 45, 81, 124)
assert (O["day3_ind"]["runs"], O["day3_ind"]["wkts"]) == (130, 4) and (N2["runs"], N2["wkts"]) == (133, 3) and O["lead"] == {"first_innings_lead": 110, "now": 243}
assert (O["day2_nz"]["runs"], O["day2_nz"]["wkts"], O["day2_ind"]["runs"], O["day2_ind"]["wkts"]) == (110, 5, 116, 6) and O["jurel_fifty"] == {"over": 66.4, "balls": 99, "day": 3}
bl = J["by_length"]; assert (bl["GOOD_LENGTH"]["balls"], bl["GOOD_LENGTH"]["runs"], bl["GOOD_LENGTH"]["ctl2"], bl["FULL"]["balls"], bl["FULL"]["runs"]) == (69, 15, 20, 44, 35)
assert [tuple(p[:2]) for p in O["ind_partnerships"][7:]] == [(46, 74), (64, 126), (19, 34)]
assert (NB["JJ Bumrah"]["overs"], NB["JJ Bumrah"]["conceded"], NB["JJ Bumrah"]["wkts"], NB["Washington Sundar"]["overs"], NB["Washington Sundar"]["conceded"]) == (12.0, 34, 2, 10.0, 14)
ju = df[(df.inn == 2) & (df.bat == "DC Jurel") & (df.bat_runs > 0)]
pts = [[round(math.degrees(math.atan2(180 - r.wx, r.wy - 180)), 1), int(r.bat_runs), "f" if r.four == 1 else "n"] for _, r in ju.iterrows()]
off = sum(1 for p in pts if 25 < p[0] < 180 and p[1] > 0); leg = sum(1 for p in pts if -180 < p[0] < -25); st = len(pts) - off - leg
IN = "data/licensed/in/"
HOOK = {"type": "stats", "head": {"t": "88 FROM 116/6", "sub": "NZ V IND · 2ND TEST · DAY 3"}, "tiles": [{"v": "116/6", "l": "INDIA, 110 BEHIND, WHEN DAY 3 BEGAN", "c": "ink"}, {"v": "88", "l": "DHRUV JUREL, LAST MAN OUT", "c": "red"}, {"v": "130", "l": "RUNS FOR THE LAST FOUR WICKETS", "c": "gold"}]}
DAY2 = {"type": "photocard", "kicker": "DAY 2 · 28 NOVEMBER", "title": "116/6.", "img": IN + "nz3_jaiswal_bowled.webp", "crop_short": (0, 0, 1280, 853), "tag": "JAISWAL B HENRY 0 (6)", "name": "INDIA, DAY 2", "mono": "NZ 356 ALL OUT · IND 116/6", "caption": "New Zealand added 110 for their last five wickets; India lost six", "chip": "356", "chip_sub": "NEW ZEALAND ALL OUT"}
TIME = {"type": "timeline", "head": {"t": "DHRUV JUREL'S INNINGS", "sub": "INDIA'S SECOND INNINGS"}, "events": [{"y": "DAY 2", "t": "7 off 45 balls · dropped at third slip"}, {"y": "DAY 3", "t": "81 off 124 balls"}, {"y": "50", "t": "99 balls · India 199/8", "hl": True}]}
FIF = {"type": "photocard", "kicker": "THE FIFTY · OVER 66.4", "title": "Saluted.", "img": IN + "nz3_jurel_salute.webp", "crop_short": (0, 0, 1280, 853), "tag": "FIFTY OFF 99 BALLS", "name": "DHRUV JUREL", "mono": "88 (170) · 14 FOURS · 0 SIXES", "caption": "India were 199 for 8 when he reached it", "chip": "99", "chip_sub": "BALLS TO FIFTY"}
PAR = {"type": "bars", "head": {"t": "THE LAST THREE STANDS", "sub": "RUNS ADDED WITH JUREL AT THE CREASE"}, "max": 70, "dec": 0, "items": [{"label": "AKASH DEEP · 74 BALLS", "value": 46, "color": "ink"}, {"label": "GURNOOR BRAR · 126 BALLS", "value": 64, "color": "gold"}, {"label": "BUMRAH · 34 BALLS", "value": 19, "color": "ink"}]}
LEN = {"type": "bars", "head": {"t": "HOW JUREL SCORED", "sub": "RUNS PER OVER FACED, BY LENGTH"}, "max": 5, "dec": 2, "items": [{"label": "GOOD LENGTH · 69 BALLS", "value": round(6 * 15 / 69, 2), "color": "ink"}, {"label": "BACK OF A LENGTH · 54 BALLS", "value": round(6 * 33 / 54, 2), "color": "ink"}, {"label": "FULL · 44 BALLS", "value": round(6 * 35 / 44, 2), "color": "gold"}]}
WAG = {"type": "wagon", "head": {"t": "WHERE HE SCORED", "sub": "EVERY SCORING SHOT · ILLUSTRATIVE"}, "pts": pts, "batter_top": True, "chips": [(str(leg), "LEG SIDE"), (str(st), "STRAIGHT"), (str(off), "OFF SIDE")], "footnote": "ZONES FROM THE BALL-BY-BALL WAGON DATA · 88 RUNS, 14 FOURS"}
OUT = {"type": "statement", "kicker": "INDIA ALL OUT · 246", "lines": [{"t": "110 BEHIND."}, {"t": "NOT 200 BEHIND.", "c": "gold"}], "sub": "The last four wickets added 130 runs."}
BUM = {"type": "photocard", "kicker": "NEW ZEALAND 2ND INNINGS", "title": "Chopped on.", "img": IN + "nz3_bumrah.webp", "crop_short": (0, 100, 1280, 953), "tag": "LATHAM B BUMRAH 8 · OVER 6.1", "name": "JASPRIT BUMRAH", "mono": "12-1-34-2", "caption": "Back of a length, outside off, chopped onto the stumps; then Nicholls, caught and bowled", "chip": "22/1", "chip_sub": "NEW ZEALAND"}
CATCH = {"type": "photocard", "kicker": "OVER 32.1", "title": "Blinder.", "img": IN + "nz3_jaiswal_catch.webp", "crop_short": (0, 130, 1280, 983), "tag": "CONWAY C JAISWAL B SUNDAR 51", "name": "YASHASVI JAISWAL", "mono": "BACKWARD POINT", "caption": "A cover drive, a dive to the left, one hand", "chip": "93/3", "chip_sub": "NEW ZEALAND"}
SLIP = {"type": "photocard", "kicker": "OVER 19.4", "title": "Put down.", "img": IN + "nz3_conway_slip.webp", "crop_short": (0, 0, 1280, 853), "tag": "CONWAY CUT · DROPPED AT FIRST SLIP", "name": "DEVON CONWAY", "mono": "OFF BUMRAH", "caption": "A hard cut, over Rahul's head at first slip", "chip": "1", "chip_sub": "DROPPED CHANCE"}
EDG = {"type": "list", "head": {"t": "ONE SLIP, THREE EDGES", "sub": "RAVINDRA OFF BRAR · OVER 33"}, "items": [{"h": "33.1 · THICK EDGE, DRIVE", "d": "through between keeper and slip", "c": "gold", "cue": "one"}, {"h": "33.3 · TOP EDGE, PULL", "d": "fine on the leg side, no one there", "cue": "two"}, {"h": "33.6 · LEADING EDGE", "d": "drops short, ball over", "cue": "three"}]}
SUN = {"type": "stats", "head": {"t": "SUNDAR'S TEN", "sub": "NEW ZEALAND 2ND INNINGS"}, "tiles": [{"v": "10-3-14-1", "l": "WASHINGTON SUNDAR", "c": "red"}, {"v": "82%", "l": "DOT BALLS (60 BALLS)", "c": "gold"}, {"v": "0", "l": "BOUNDARIES CONCEDED", "c": "ink"}]}
WHERE = {"type": "stats", "head": {"t": "WHERE IT STANDS", "sub": "NZ V IND · 2ND TEST · END OF DAY 3"}, "tiles": [{"v": "133/3", "l": "NEW ZEALAND, 46 OVERS", "c": "ink"}, {"v": "243", "l": "THE LEAD", "c": "red"}, {"v": "285", "l": "HIGHEST SUCCESSFUL CHASE AT HAGLEY (NZ V SL, 2023)", "c": "gold"}]}
POLL = {"type": "list", "head": {"t": "YOUR CALL", "sub": "CAN INDIA CHASE IT? COMMENT 1, 2 OR 3"}, "items": [{"h": "1 · YES", "d": "India win", "c": "gold", "cue": "one"}, {"h": "2 · A DRAW", "d": "Day 5 holds", "cue": "two"}, {"h": "3 · NO", "d": "New Zealand win", "cue": "three"}]}
short = [
    {"vo": "A hundred and sixteen for six. A hundred and ten behind. And then ध्रुव जुरेल made eighty-eight.", "scene": HOOK},
    {"vo": "Day two, quickly. New Zealand added a hundred and ten for their last five wickets, three fifty-six all out. India lost six for a hundred and sixteen, यशस्वी जायसवाल bowled for nought.", "scene": DAY2},
    {"vo": "जुरेल began day three on seven, off forty-five balls. Dropped at third slip on day two, beaten again and again by Kyle Jamieson, and still there.", "scene": TIME},
    {"vo": "Fifty, off ninety-nine balls. India were a hundred and ninety-nine for eight, and he saluted.", "scene": FIF},
    {"vo": "Forty-six with आकाश दीप. Sixty-four with गुरनूर ब्रार, over a hundred and twenty balls. Nineteen with जसप्रीत बुमराह. Three stands, a hundred and twenty-nine runs.", "scene": PAR},
    {"vo": "Good length was the problem: sixty-nine balls, fifteen runs, twenty times not in control. Pitch it fuller, and he took thirty-five off forty-four.", "scene": LEN},
    {"vo": "Straight drives, eight runs off five balls. Pulls, sixteen off eleven. Fourteen fours, not one six.", "scene": WAG},
    {"vo": "India, all out for two forty-six. A hundred and ten behind. The last four wickets gave them a hundred and thirty.", "scene": OUT},
    {"vo": "Then the ball. जसप्रीत बुमराह, sixth over: back of a length, outside off, chopped on. टॉम लेथम gone for eight. Then Nicholls, caught and bowled.", "scene": BUM},
    {"vo": "डेवन कॉनवे reached fifty, and then went for a cover drive. यशस्वी जायसवाल, at backward point: one hand, full stretch.", "scene": CATCH},
    {"vo": "Conway had been lucky. Nineteenth over, a hard cut off बुमराह, and the catch went over के एल राहुल's head at first slip. Down.", "scene": SLIP},
    {"vo": "रचिन रवींद्र edged three times in one over, with only one slip in place. None carried. वॉशिंगटन सुंदर, ten overs for fourteen: not one boundary.", "scene": EDG},
    {"vo": "New Zealand, a hundred and thirty-three for three. Lead, two forty-three. The highest successful chase at Hagley is two eighty-five, New Zealand against Sri Lanka, twenty twenty-three.", "scene": WHERE},
    {"vo": "Can India chase it? Comment one, yes. Two, a draw. Three, no.", "scene": POLL},
    dict(YT_CTA, vo="Subscribe, and we'll break down Day four the same way."),
]
SRC = ["The day (NZ v IND, 2nd Test, Hagley Oval, Christchurch, 29 November 2026; Day 2 recap 28 November): the channel owner's ESPNcricinfo ball-by-ball capture of match 1539443 (1,514 deliveries across three innings: line, length, shot, control, wagon zone; the commentary text; the live page's scorecards, partnerships and fall of wickets). Every batter's runs and every bowler's runs conceded in the ball table reproduce the scorecard (asserted in analysis/nz2_day3.py). Day boundaries are cut by timestamp (UTC+13).",
       "Hagley Oval record chase: ESPNcricinfo and news reports of New Zealand's two-wicket win over Sri Lanka chasing 285 (March 2023); Australia chased 279 there in March 2024.",
       "The wagon wheel is a diagram of the ball-by-ball wagon coordinates, not a broadcast graphic. Photographs: the channel owner's licensed images."]
TAGS = ["India vs New Zealand", "India vs New Zealand 2nd Test", "NZ vs IND 2nd Test Day 3", "Hagley Oval", "Dhruv Jurel", "Jasprit Bumrah", "Yashasvi Jaiswal", "Washington Sundar", "Kyle Jamieson", "cricket analysis", "The Third Man"]
DS = "India vs New Zealand, 2nd Test at Hagley Oval, Day 3 analysis: Dhruv Jurel's 88 from 116 for 6 (last four wickets 130 runs, stands of 46, 64 and 19), how Jamieson's good length beat him and the full ball paid, Jaiswal's one-handed catch to dismiss Conway, Bumrah's two wickets, Ravindra's three edges with one slip, and New Zealand's 133 for 3 and lead of 243 at stumps. #INDvNZ #IndiaVsNewZealand #2ndTest"
spec = {"slug": "nz_ind_2nd_test_day3", "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "replay", "tag": "THE REPLAY ROOM", "tagsub": "NZ V IND · 2ND TEST · DAY 3",
        "files": {"long": "_unused", "short": "x"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "thumb": {"kicker": "NZ V IND · 2ND TEST · DAY 3", "lines": [{"t": "88 FROM"}, {"t": "116/6", "c": "gold"}], "hero": "88", "herosize": 280},
        "ig_cover": {"lines": [{"t": "88 FROM"}, {"t": "116/6", "c": "gold"}], "sub": "2ND TEST · DAY 3", "hero": "88"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Jurel: 88 From 116 for 6 | India vs New Zealand 2nd Test Day 3 #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/nz_ind_2nd_test_day3.json", "w"), ensure_ascii=False, indent=1)
print("words", sum(len(s["vo"].split()) for s in short), "|", voice_lint.check_spec(spec, ("short",)) or "lint clean", "| chars", sum(len(s["vo"]) for s in short), "| chips", leg, st, off, len(pts))

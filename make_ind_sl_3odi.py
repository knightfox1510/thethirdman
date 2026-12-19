"""Builds specs/ind_sl_3odi_replay.json: The Replay Room Ep18 Short 'India vs Sri Lanka 3rd ODI: 312 chased for one wicket' (Ahmedabad, 19 Dec 2026).
All figures from the Cricinfo + Cricbuzz scorecards, statistics tab and Roshan Gede's stats list supplied by the channel owner as screenshots/text (owner: scoreboard is accurate; no on-screen labels). Animated open-loop format (psl_scenes)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("ind_sl_3odi_replay"); SC = "scorecard_owner"
for k, v in (("SL total", 311), ("India total", 314), ("India wkts", 1), ("Gill runs", 172), ("Gill balls", 157), ("Gill fours", 22), ("Gill sixes", 3), ("Kohli runs", 107), ("Kohli balls", 111), ("Kohli fours", 9), ("Kohli sixes", 0), ("stand", 273), ("Rohit", 25), ("K Mendis", 108), ("Shanaka", 79), ("mid IND", 187), ("mid SL", 135), ("fours IND", 36), ("fours SL", 23), ("bdry runs IND", 162), ("bdry runs SL", 140)): c.check(k, v, {SC: v}, scope="archive")
assert 73 + 187 + 54 == 314 and 63 + 135 + 113 == 311 and 187 - 135 == 52 and 3113 - 2906 == 207
assert 22 * 4 + 3 * 6 == 106 and 172 - 106 == 66 and 9 * 4 == 36 and 107 - 36 == 71
F = "data/licensed/ref/frames/"; B = "data/licensed/ref/psl_bg/"; KI = "INDIA v SRI LANKA · 3RD ODI · AHMEDABAD"
def sc(k, lines, bg=None, frames=None, n=0, dim=.2, q=("open", "open", "open"), sfx=None, **kw):
    d = {"type": "psl", "k": k, "kicker": KI, "lines": lines, "dim": dim, "q": list(q), "qs": ["HOW?", "WHOSE KNOCK?", "WHAT RECORD?"], "qt": [.1, .2, .3],
         "sfx": sfx or [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.0}]}
    if frames: d.update(frames=F + frames, n=n, fps=25)
    else: d["photo"] = B + bg + ".jpg"
    d.update(kw); return d
O = ("open", "open", "open"); fi = "n"; fp = "p"
short = [
 {"vo": "Sri Lanka scored three eleven. India lost one wicket. Three questions. How did they do it? Whose knock mattered more? And what did Kohli just pass? The answers are at the end.",
  "scene": sc("score", [{"t": "312 CHASED."}, {"t": "ONE WICKET.", "c": "gold"}], frames="s3_hook", n=163, dim=0, qt=[6.4, 7.9, 9.0],
              nums=[["SRI LANKA", "311/5", (255, 170, 60), .6], ["INDIA", "314/1", (110, 160, 255), 1.6]], stamp="WON BY 9 WICKETS", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .6}, {"kind": "stamp", "at": 4.2}])},
 {"vo": "Sri Lanka were good. कुसल मेंडिस hit a hundred. शनाका made seventy-nine not out, off sixty-one. But the middle overs belonged to India. One eighty-seven runs, with no wicket lost. Sri Lanka lost four, for one thirty-five.",
  "scene": sc("duel", [{"t": "WHERE IT"}, {"t": "WAS WON", "c": "gold"}], bg="plain", rows=[["POWERPLAY · INDIA 1 DOWN", 73, 63, 200, fi, fi], ["MIDDLE OVERS · INDIA 0 DOWN · SL 4 DOWN", 187, 135, 200, fi, fi], ["FINAL OVERS · SL 1 DOWN", 54, 113, 200, fi, fi]], stamp=[5.5, "187 FOR NO LOSS"])},
 {"vo": "रोहित fell for twenty-five. Then शुभमन गिल and कोहली put on two seventy-three, and were never separated. It is India's highest stand in any ODI chase. Third highest in history, level with the New Zealand pair.",
  "scene": sc("stand", [{"t": "THE STAND"}, {"t": "NOBODY BROKE", "c": "gold"}], frames="s3_stand", n=140, dim=.25)},
 {"vo": "गिल. One seventy-two, not out. Off a hundred and fifty-seven balls. Twenty-two fours. His third one-fifty score this year, a first for any batter in a calendar year. And the most by a captain.",
  "scene": sc("gill", [{"t": "GILL"}, {"t": "NOT OUT", "c": "gold"}], frames="s3_gill", n=150, dim=.3)},
 {"vo": "कोहली. One oh seven, off one eleven. His twelfth ODI hundred against Sri Lanka, more than against any other team. His own ten against the West Indies come next. He said, I got into a template, to rotate strike early.",
  "scene": sc("kohli", [{"t": "KOHLI"}, {"t": "THE TEMPLATE", "c": "gold"}], frames="s3_kohli", n=181, dim=.3)},
 {"vo": "Time for the answers. One. How? India hit thirty-six fours to twenty-three, and took the middle overs by fifty-two runs.",
  "scene": sc("duel", [{"t": "ANSWER"}, {"t": "ONE", "c": "gold"}], bg="plain2", q=("now", "open", "open"), rows=[["FOURS", 36, 23, 40, fi, fi], ["RUNS IN BOUNDARIES", 162, 140, 170, fi, fi], ["DOT BALLS", 38, 44, 50, fp, fp]], stamp=[4.6, "+52 IN THE MIDDLE"])},
 {"vo": "Two. Whose knock mattered more? Both. गिल found the boundaries, a hundred and six runs in fours and sixes. कोहली ran, seventy-one runs between the wickets.",
  "scene": sc("split", [{"t": "ANSWER"}, {"t": "TWO", "c": "gold"}], bg="plain", q=("done", "now", "open"), rows=[["GILL · 172*", 106, 66, 172], ["KOHLI · 107*", 36, 71, 107]])},
 {"vo": "Three. What did he pass? Nothing yet. Kohli has two thousand nine hundred and six runs against Sri Lanka, third on the all-time list for any opponent. Two hundred and seven short of तेंदुलकर.",
  "scene": sc("runs", [{"t": "ANSWER"}, {"t": "THREE", "c": "gold"}], bg="close", q=("done", "done", "now"))},
 YT_CTA]
SRC = ["India v Sri Lanka, 3rd ODI, Ahmedabad, 19 Dec 2026: scorecards (Sri Lanka 311/5 in 50; India 314/1 in 47.2, won by 9 wickets), partnerships, fall of wickets, scoring breakdown by phase, fours/sixes/dot-ball splits: ESPNcricinfo and Cricbuzz scoreboards supplied by the channel owner.",
       "Records (273* Gill-Kohli: India's highest ODI chase stand, previous best 255; 273* Conway-Ravindra 2023, 282* Amla-de Kock 2017, 286 Jayasuriya-Tharanga 2006; most 150-plus scores as captain; first three 150-plus ODI scores in a calendar year; 12th ODI hundred v Sri Lanka, most against any opponent; most runs against an opponent): stats list by Roshan Gede (ESPNcricinfo) supplied by the channel owner.",
       "Kohli's post-match quote: ESPNcricinfo post-match report supplied by the channel owner. Broadcast clips and photos supplied by the channel owner (rights confirmed by the owner)."]
TAGS = ["India vs Sri Lanka", "India vs Sri Lanka 3rd ODI", "IND vs SL 3rd ODI", "Shubman Gill 172", "Virat Kohli 107", "India vs Sri Lanka ODI series", "Gill Kohli 273", "The Replay Room"]
DS = ("India vs Sri Lanka, 3rd ODI analysis: India chased Sri Lanka's 311/5 in 47.2 overs for the loss of one wicket at Ahmedabad on 19 December 2026. Shubman Gill 172 not out (157 balls, 22 fours, 3 sixes) and Virat Kohli 107 not out (111) added 273 unbeaten, India's highest stand in an ODI chase. "
      "How India won the middle overs (187/0 against 135/4), whose knock mattered more, and where Kohli stands among the all-time run-scorers against Sri Lanka.\n\nSources: ESPNcricinfo, Cricbuzz.\n\n#INDvSL #IndiaVsSriLanka #3rdODI #ShubmanGill #ViratKohli")
spec = {"slug": "ind_sl_3odi_replay", "theme": "lab", "captions": "lab", "series": "replay", "tag": "THE REPLAY ROOM", "tagsub": "INDIA v SRI LANKA · 3RD ODI",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "3RD ODI", "lines": [{"t": "312 CHASED."}, {"t": "ONE WICKET", "c": "gold"}], "hero": "273*", "herosize": 420},
        "ig_cover": {"lines": [{"t": "312 CHASED."}, {"t": "ONE WICKET", "c": "gold"}], "sub": "GILL 172* · KOHLI 107*", "hero": "273*"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "India vs Sri Lanka - 3rd ODI Analysis | How 312 Was Chased for One Wicket #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ind_sl_3odi_replay.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

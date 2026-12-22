"""Builds specs/ind_sl_1t20i_replay.json: The Replay Room Ep19 Short 'India vs Sri Lanka 1st T20I: 96 in the powerplay' (Rajkot, 22 Dec 2026).
Ball table from the Cricinfo capture (data/cricinfo/ind_sl_1t20i_2026_balls.csv); result lines, records (25 wins v SL, most v one opponent) from the stats list and live blurbs supplied by the channel owner.
Animated open-loop format (psl_scenes)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import voice_lint
from dataops import verify as V
from variants import YT_CTA
d = pd.read_csv("data/cricinfo/ind_sl_1t20i_2026_balls.csv"); d["legal"] = (d.wides.fillna(0) == 0) & (d.noballs.fillna(0) == 0)
I, S = d[d.inning == 2], d[d.inning == 1]
ph = lambda g, a, b: g[(g.over_no >= a) & (g.over_no <= b)]
c = V.Claims("ind_sl_1t20i_replay"); SC = "scorecard_owner"
chk = lambda k, v: c.check(k, int(v), {SC: int(v)}, scope="archive")
assert I.runs.sum() == 169 and S.runs.sum() == 168 and I.wicket.sum() == 5 and S.wicket.sum() == 8 and I.legal.sum() == 99
pp_i, pp_s = ph(I, 1, 6), ph(S, 1, 6); mid_i, mid_s = ph(I, 7, 15), ph(S, 7, 15); end_i, end_s = ph(I, 16, 20), ph(S, 16, 20)
assert (pp_i.runs.sum(), pp_s.runs.sum(), mid_i.runs.sum(), mid_s.runs.sum(), end_i.runs.sum(), end_s.runs.sum()) == (96, 58, 56, 75, 17, 35)
assert (int(pp_i.wicket.sum()), int(pp_s.wicket.sum()), int(mid_i.wicket.sum()), int(mid_s.wicket.sum())) == (1, 2, 4, 3) and end_i.legal.sum() == 9
ov2 = I[I.over_no == 2]; assert ov2.runs.tolist() == [6, 6, 6, 6, 4, 4] and ov2.bowler.iloc[0] == "Maheesh Theekshana" and (ov2.batter == "Abhishek Sharma").all()
cum = I.runs.cumsum(); lb = I.legal.cumsum(); assert lb[cum >= 50].iloc[0] == 15
bnd = lambda g: int((g.four * 4 + g.six * 6).sum()); assert (bnd(pp_i), bnd(pp_s), int(pp_i.six.sum()), int(pp_s.six.sum())) == (84, 48, 8, 2)
dots = lambda g: int(((g.runs == 0) & g.legal).sum()); assert (dots(pp_i), dots(pp_s)) == (10, 16)
ax = S[S.bowler == "Axar Patel"]; assert (ax.runs.sum(), int(ax.wicket.sum()), int(ax.legal.sum())) == (27, 4, 24)
assert S.runs.cumsum()[S.overs == 8.6].iloc[0] == 94 and 168 - 94 == 74
v = I[I.batter == "Vaibhav Sooryavanshi"]; assert (v.bat_runs.sum(), v.legal.sum(), int(v.four.sum()), int(v.six.sum())) == (23, 9, 2, 2)
for k, val in (("India total", 169), ("SL total", 168), ("India powerplay", 96), ("SL powerplay", 58), ("over runs", 32), ("Axar runs", 27), ("Axar wkts", 4), ("India wins v SL T20I", 25), ("matches", 35)): chk(k, val)
F = "data/licensed/ref/t20_bg/"; B = "data/licensed/ref/psl_bg/"; KI = "INDIA v SRI LANKA · 1ST T20I · RAJKOT"
def sc(k, lines, bg=None, photo=None, dim=.2, q=("open", "open", "open"), sfx=None, **kw):
    dd = {"type": "psl", "k": k, "kicker": KI, "lines": lines, "dim": dim, "q": list(q), "qs": ["HOW?", "WHY SHORT?", "WHAT RECORD?"], "qt": [.1, .2, .3],
          "sfx": sfx or [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.0}]}
    dd["photo"] = (F + photo + ".jpg") if photo else (B + bg + ".jpg")
    dd.update(kw); return dd
O = ("open", "open", "open"); fi = "n"
short = [
 {"vo": "India chased one sixty-eight with twenty-one balls to spare. Three questions. How did they hit ninety-six in the powerplay? Why did Sri Lanka fall short? And what record did India just extend? The answers are at the end.",
  "scene": sc("score", [{"t": "ONE POWERPLAY."}, {"t": "NINETY-SIX.", "c": "gold"}], photo="hook", dim=0, sx=790, sy=1440, qt=[6.8, 8.2, 9.6],
              nums=[["SRI LANKA", "168/8", (255, 170, 60), .6], ["INDIA", "169/5", (110, 160, 255), 1.6]], stamp="WON BY 5 WICKETS", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .6}, {"kind": "stamp", "at": 4.2}])},
 {"vo": "Sri Lanka's powerplay was fifty-eight for two. India's was ninety-six for one. Then the middle overs flipped. India, fifty-six for four. Sri Lanka, seventy-five for three. It was won in the first six overs.",
  "scene": sc("duel", [{"t": "WHERE IT"}, {"t": "WAS WON", "c": "gold"}], photo="toss", dim=.8, rows=[["POWERPLAY · IND 1 DOWN · SL 2 DOWN", 96, 58, 100, fi, fi], ["MIDDLE OVERS · IND 4 DOWN · SL 3 DOWN", 56, 75, 100, fi, fi], ["LAST OVERS · INDIA NEEDED 9 BALLS", 17, 35, 100, fi, fi]], stamp=[5.5, "96 FOR ONE"])},
 {"vo": "The second over did it. अभिषेक शर्मा against थीक्षणा. Six, six, six, six, four, four. Thirty-two runs. India were fifty up in fifteen balls.",
  "scene": sc("over", [{"t": "THE OVER"}, {"t": "THAT DID IT", "c": "gold"}], photo="abhi", dim=.3, bl=[6, 6, 6, 6, 4, 4], stamp=[4.2, "50 IN 15 BALLS"], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crack", "at": .6}, {"kind": "crack", "at": 1.15}, {"kind": "crack", "at": 1.7}, {"kind": "crack", "at": 2.25}, {"kind": "stamp", "at": 4.2}])},
 {"vo": "वैभव सूर्यवंशी, on his India home debut, made twenty-three off nine balls. Two fours, two sixes. He fell in the third over. But the damage was done.",
  "scene": sc("card", [{"t": "THE DEBUT"}, {"t": "CAMEO", "c": "gold"}], photo="vaibhav", dim=.42, big=23, sub="OFF 9 BALLS · HOME DEBUT", tl=[["2", "FOURS", 1.8], ["2", "SIXES", 2.3], ["255.6", "STRIKE RATE", 2.8]], stamp=[4.0, "OUT IN THE 3RD OVER"])},
 {"vo": "Then India slowed. ईशान किशन, अभिषेक and श्रेयस went in three overs, from the eighth to the tenth. A hundred and fifteen for two became one twenty-one for four. But the chase was already safe.",
  "scene": sc("card", [{"t": "THEN IT"}, {"t": "SLOWED", "c": "gold"}], photo="ishan", dim=.35, big="3 WKTS", bsz=210, sub="IN 3 OVERS · OVERS EIGHT TO TEN", tl=[["115/2", "ISHAN OUT", 1.8], ["117/3", "ABHISHEK OUT", 2.5], ["121/4", "IYER OUT", 3.2]], stamp=[4.8, "STILL SAFE"])},
 {"vo": "Time for the answers. One. How? Eighty-four of the ninety-six came in boundaries. Eight sixes in six overs. Sri Lanka's whole powerplay had two.",
  "scene": sc("duel", [{"t": "ANSWER"}, {"t": "ONE", "c": "gold"}], photo="ishan2", dim=.75, q=("now", "open", "open"), rows=[["POWERPLAY BOUNDARY RUNS", 84, 48, 100, fi, fi], ["POWERPLAY SIXES", 8, 2, 10, fi, fi], ["POWERPLAY DOT BALLS", 10, 16, 20, fi, fi]], stamp=[4.6, "+36 IN BOUNDARIES"])},
 {"vo": "Two. Why did Sri Lanka fall short? अक्षर पटेल. Four overs, twenty-seven runs, four wickets, two of them in the second over. कमिंडु मेंडिस took them to ninety-four for three after nine. Then they managed seventy-four in eleven. अभिषेक said, twenty to thirty runs short.",
  "scene": sc("bowl", [{"t": "ANSWER"}, {"t": "TWO", "c": "gold"}], photo="axar", dim=.5, q=("done", "now", "open"), fig=[4, 27], sub="AXAR PATEL · 4 OVERS", rows=[["OVER 2", "NISSANKA", 1.6], ["OVER 2", "KUSAL MENDIS", 2.2], ["OVER 12", "SHANAKA", 2.8], ["OVER 14", "UDARA", 3.4]], stamp=[5.0, "94/3 → 168/8"])},
 {"vo": "Three. What record? India's twenty-fifth T-twenty win over Sri Lanka, in thirty-five matches. No side has beaten another more often in T-twenty internationals. Next is Pakistan, with twenty-four against New Zealand.",
  "scene": sc("wins", [{"t": "ANSWER"}, {"t": "THREE", "c": "gold"}], photo="sl", dim=.75, q=("done", "done", "now"), mx=25, rows=[["INDIA V SRI LANKA · 35 MATCHES", 25, 1, .4], ["PAKISTAN V NEW ZEALAND · 50 MATCHES", 24, 0, 1.0], ["NEW ZEALAND V PAKISTAN · 50 MATCHES", 23, 0, 1.6]], stamp=[3.8, "MOST WINS VS ONE OPPONENT", "T20 INTERNATIONALS"])},
 YT_CTA]
SRC = ["India v Sri Lanka, 1st T20I, Niranjan Shah Stadium, Rajkot, 22 Dec 2026 (India won by 5 wickets, 21 balls remaining; Sri Lanka 168/8, India 169/5 in 16.3): ball-by-ball (phases, boundaries, dot balls, bowlers, fall of wickets) from the ESPNcricinfo match capture supplied by the channel owner; over-by-over totals and live notes (powerplay 96/1, 32-run second over, 50 in 2.3 overs) from Cricbuzz live text supplied by the channel owner.",
       "Records (India's 25th T20I win over Sri Lanka in 35 matches, most wins against one opposition; Pakistan 24 and New Zealand 23 against each other in 50; includes Super Over wins): ESPNcricinfo stats by Deepu Narayanan, supplied by the channel owner.",
       "Abhishek Sharma's post-match quote: ESPNcricinfo post-match report supplied by the channel owner. Photos supplied by the channel owner (rights confirmed by the owner)."]
TAGS = ["India vs Sri Lanka", "India vs Sri Lanka 1st T20I", "IND vs SL 1st T20I", "Abhishek Sharma", "Vaibhav Sooryavanshi", "Axar Patel", "India vs Sri Lanka T20I series", "India powerplay 96", "The Replay Room"]
DS = ("India vs Sri Lanka, 1st T20I analysis: India chased Sri Lanka's 168/8 in 16.3 overs at Rajkot on 22 December 2026 and won by five wickets with 21 balls to spare. Abhishek Sharma hit 32 off one Maheesh Theekshana over (6, 6, 6, 6, 4, 4) and India reached 96/1 in the powerplay. "
      "How India won the powerplay, why Sri Lanka finished 20 to 30 runs short, and the record India extended: 25 T20I wins over Sri Lanka, the most against any one opponent.\n\nSources: ESPNcricinfo, Cricbuzz.\n\n#INDvSL #IndiaVsSriLanka #1stT20I #AbhishekSharma")
spec = {"slug": "ind_sl_1t20i_replay", "theme": "lab", "captions": "lab", "series": "replay", "tag": "THE REPLAY ROOM", "tagsub": "INDIA v SRI LANKA · 1ST T20I",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "1ST T20I", "lines": [{"t": "96 IN THE"}, {"t": "POWERPLAY", "c": "gold"}], "hero": "96/1", "herosize": 420},
        "ig_cover": {"lines": [{"t": "96 IN THE"}, {"t": "POWERPLAY", "c": "gold"}], "sub": "ABHISHEK · 32 IN ONE OVER", "hero": "96/1"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "India vs Sri Lanka - 1st T20I Analysis | How India Hit 96 in the Powerplay #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ind_sl_1t20i_replay.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

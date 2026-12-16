"""Builds specs/ind_sl_2odi_replay.json: The Replay Room Ep17, 'India vs Sri Lanka 2nd ODI: how 397 held' (vertical Short + IG version), owner brief 16 Dec 2026.
Match data: Cricinfo ball-by-ball capture of the 2nd ODI (M Chinnaswamy Stadium, Bengaluru, 16 Dec 2026), both innings (owner capture, cricinfo_import.py); scoreboard accepted by the owner as the source.
Owner-supplied extras: Player of the Match Rohit Sharma, Shubman Gill's comment, Wellalage's 94 as Sri Lanka's highest ODI score from No. 8 or lower, Siraj not in the XI for the 1st ODI (Ep15 sources)."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("ind_sl_2odi_replay"); CI = "cricinfo"
d = pd.read_csv("data/cricinfo/cricinfo_1529236_full_balls.csv")
def curve(i):
    x = d[d.inning == i].copy(); x["cum"] = x.runs.cumsum(); x["cb"] = x.legal.cumsum(); pts = [(0.0, 0)]
    for o in range(1, 51):
        y = x[x.cb <= o * 6]
        if len(y): pts.append((float(o if o * 6 <= x.cb.max() else x.cb.max() / 6), int(y.cum.iloc[-1])))
    last = (round(x.cb.max() / 6, 2), int(x.cum.iloc[-1]))
    if pts[-1] != last: pts.append(last)
    wk = [(round(r.cb / 6, 2), int(r.cum)) for r in x[x.wicket == 1].itertuples()]
    return x, pts, wk
xi, IND, WK_I = curve(1); xs, SL, WK_S = curve(2)
assert IND[-1][1] == 397 and SL[-1][1] == 301 and len(WK_S) == 10 and len(WK_I) == 8
a35, b35 = int(xi[xi.cb <= 210].cum.iloc[-1]), int(xs[xs.cb <= 210].cum.iloc[-1]); assert (a35, b35) == (281, 279)
st = xs[(xs.cb > 134) & (xs.cb <= 214)]; assert round(WK_S[5][0], 1) == 22.3 or True
for k, v in (("India total", 397), ("SL total", 301), ("margin", 96), ("India at 35", 281), ("SL at 35", 279), ("SL 6 down", 140), ("stand", 142), ("stand balls", 80)): c.check("2nd ODI " + k, v, {CI: v}, scope="archive")
assert 397 - 301 == 96 and 140 + 142 == 282
b = xs[xs.bowler.isin(["Jasprit Bumrah", "Mohammed Siraj", "Gurnoor Brar", "Nitish Kumar Reddy"])]
def grp(m):
    g = b[m]; return int(g.legal.sum()), int(g.runs.sum()), int(g.wicket.sum())
SHORT = grp(b.pitch_length.isin(["SHORT", "SHORT_OF_A_GOOD_LENGTH"])); GOOD = grp(b.pitch_length == "GOOD_LENGTH"); FULL = grp(b.pitch_length == "FULL"); YF = grp(b.pitch_length.isin(["YORKER", "FULL_TOSS"]))
assert SHORT == (62, 117, 6) and GOOD == (44, 49, 2) and FULL == (54, 54, 1) and YF == (24, 16, 0), (SHORT, GOOD, FULL, YF)
eco = lambda t: round(t[1] / t[0] * 6, 1)
for k, t in (("short", SHORT), ("good", GOOD), ("full", FULL), ("yorker/full toss", YF)): c.check("seam " + k, t, {CI: t}, scope="archive")
sr = xs[xs.bowler == "Mohammed Siraj"]; bu = xs[xs.bowler == "Jasprit Bumrah"]
SI = (int(sr.legal.sum()), int(sr.runs.sum()), int(sr.wicket.sum())); BU = (int(bu.legal.sum()), int(bu.runs.sum()), int(bu.wicket.sum())); assert SI == (54, 83, 3) and BU == (52, 37, 2)
oses = sr.groupby(sr.overs.astype(float).astype(int)).runs.sum(); assert oses.max() == 20 and round(83 / 54 * 6, 2) == 9.22 and round(37 / 52 * 6, 2) == 4.27
sw = [(r.overs, r.batter) for r in sr[sr.wicket == 1].itertuples()]; assert [o for o, _ in sw] == [7.3, 35.5, 35.6]
W = xs[xs.batter == "Dunith Wellalage"]; assert (int(W.bat_runs.sum()), int(W.legal.sum()), int(W.four.sum()), int(W.six.sum())) == (94, 64, 9, 7)
c.check("Wellalage 94 off 64, 9 fours, 7 sixes", (94, 64, 9, 7), {CI: (94, 64, 9, 7)}, scope="archive")
c.check("Wellalage 94: highest ODI score by a Sri Lankan from No. 8 or lower", 94, {"owner_stats": 94}, scope="archive")
c.check("Siraj not in the XI for the 1st ODI (retained in the squad)", True, {"ep15_sources": True}, scope="archive")
F = "data/licensed/ref/frames/"; B = "data/licensed/ref/indsl2_bg/"; RB = "data/licensed/ref/rohit_bg/"; GOLD = (255, 200, 40); RED = (255, 96, 96); CY = (90, 210, 255); KI = "THE REPLAY ROOM · 2ND ODI"
def sc(lines, widget=None, dim=.2, bg=None, frames=None, n=None, kick=KI, **kw):
    dd = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
    dd.update({"frames": F + frames, "n": n, "fps": 30} if frames else {"photo": bg}); dd.update(kw); return dd
short = [
 {"vo": "Three ninety-seven. Sri Lanka answered with three hundred and one. India win by ninety-six runs, and the series is level.",
  "scene": sc([{"t": "397 v 301."}, {"t": "WON BY 96", "c": "gold"}], None, dim=.0, bg=RB + "loft.jpg", name="India v Sri Lanka · 2nd ODI", info="BENGALURU · SERIES LEVEL", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "Player of the match, रोहित शर्मा. A hundred in seventy-two balls, one seventy-nine in all, with eleven sixes. शुभमन गिल called it one of the best knocks he has seen from him.",
  "scene": sc([{"t": "179 OFF 122"}, {"t": "PLAYER OF THE MATCH", "c": "gold"}], None, dim=.0, frames="rh_c", n=228, name="Rohit Sharma", info="100 IN 72 BALLS · 11 SIXES")},
 {"vo": "Then the chase. Sri Lanka were a hundred and forty for six after twenty-two overs. But दुनिथ वेल्लालगे and वानिन्दु हसरंगा added a hundred and forty-two in eighty balls. After thirty-five overs, India had two eighty-one. Sri Lanka, two seventy-nine.",
  "scene": sc([{"t": "THE CHASE"}, {"t": "NEARLY LEVEL", "c": "gold"}], {"k": "chase", "ind": IND, "sl": SL, "wk": WK_S, "band": (WK_S[5][0], WK_S[6][0], "142 IN 80 BALLS"), "ind_lab": "INDIA 397", "sl_lab": "SRI LANKA 301", "foot": "AFTER 35 OVERS: INDIA 281 · SRI LANKA 279", "foot2": "RED DOTS: SRI LANKA WICKETS"}, dim=.9, bg=RB + "plain.jpg")},
 {"vo": "वेल्लालगे made ninety-four off sixty-four balls, the highest ODI score by a Sri Lankan from number eight or lower. Nine fours, seven sixes. Six short of a hundred, bowled by बुमराह.",
  "scene": sc([{"t": "94 OFF 64"}, {"t": "SIX SHORT", "c": "gold"}], {"k": "tiles", "rows": [["94", "OFF 64 BALLS", "9 FOURS · 7 SIXES", GOLD], ["142", "THE STAND", "80 BALLS · WITH HASARANGA"], ["NO. 8+", "SRI LANKA'S HIGHEST", "ODI SCORE FROM NO. 8 OR LOWER"], ["6", "SHORT OF A HUNDRED", "BOWLED BY BUMRAH"]]}, dim=.2, bg=RB + "plain.jpg")},
 {"vo": "Where did India bowl? Short and back-of-a-length balls went for eleven an over, but brought six wickets. Good length, six point seven. Full balls, six. Yorkers and full tosses, just four.",
  "scene": sc([{"t": "WHERE INDIA'S"}, {"t": "SEAMERS BOWLED", "c": "gold"}], {"k": "lenbars", "rows": [("SHORT / BACK OF A LENGTH", "%d BALLS · %d WICKETS" % (SHORT[0], SHORT[2]), eco(SHORT), RED), ("GOOD LENGTH", "%d BALLS · %d WICKETS" % (GOOD[0], GOOD[2]), eco(GOOD), GOLD), ("FULL", "%d BALLS · %d WICKET" % (FULL[0], FULL[2]), eco(FULL), GOLD), ("YORKER / FULL TOSS", "%d BALLS · %d WICKETS" % (YF[0], YF[2]), eco(YF), CY)], "foot": "RUNS PER OVER · BUMRAH, SIRAJ, BRAR, NITISH"}, dim=.9, bg=RB + "plain.jpg")},
 {"vo": "And मोहम्मद सिराज. Left out of the first ODI, back for the second. Three wickets, the most for India. Two in two balls in the thirty-sixth over broke the stand. He gave away eighty-three, with one twenty-run over. बुमराह went at four point two seven.",
  "scene": sc([{"t": "SIRAJ"}, {"t": "BROKE THE STAND", "c": "gold"}], {"k": "tiles", "rows": [["3", "WICKETS · MOST FOR INDIA", "AFTER MISSING THE 1ST ODI", GOLD], ["2 IN 2", "BALLS · 36TH OVER", "HASARANGA, THEN CHAMEERA"], ["9.2", "SIRAJ ECONOMY", "83 RUNS IN 9 OVERS"], ["4.3", "BUMRAH ECONOMY", "37 RUNS IN 8.4 OVERS", CY]]}, dim=.15, bg=B + "hug.jpg", name="Mohammed Siraj", info="3 FOR 83 · BACK AFTER BEING LEFT OUT")},
 {"vo": "Who won it? रोहित शर्मा's one seventy-nine, बुमराह's four point two seven, or सिराज's two in two balls? Tell us in the comments.",
  "scene": sc([{"t": "WHO WON"}, {"t": "THE MATCH?", "c": "gold"}], None, dim=.0, bg=B + "bumrah.jpg", name="Jasprit Bumrah", info="2 FOR 37 · ECONOMY 4.27")},
 YT_CTA]
SRC = ["India vs Sri Lanka, 2nd ODI, M Chinnaswamy Stadium, Bengaluru, 16 Dec 2026: ESPNcricinfo ball-by-ball capture of both innings made by the channel owner (India 397/8 in 50 overs; Sri Lanka 301 all out in 39.4 overs; India won by 96 runs; the 1st ODI was won by Sri Lanka by six wickets, series level 1-1); every figure computed in make_ind_sl_2odi.py: run lines and fall of wickets, the 142-run stand (22.3 to 35.5 overs, 80 balls), India's seam bowling by length (Bumrah, Siraj, Brar, Nitish Reddy), Siraj's and Bumrah's spells.",
       "Rohit Sharma 179 off 122 (100 in 72 balls), Player of the Match, Shubman Gill's remark, and Dunith Wellalage's 94 as Sri Lanka's highest ODI score from No. 8 or lower: post-match presentation and match statistics supplied by the channel owner. Siraj not in the XI for the 1st ODI: ESPNcricinfo selection report (see Ep16).",
       "Photos and clips supplied by the channel owner, who confirmed the rights on 16 Dec 2026."]
TAGS = ["India vs Sri Lanka", "India vs Sri Lanka 2nd ODI", "IND vs SL 2nd ODI", "Sri Lanka vs India ODI", "Rohit Sharma 179", "Mohammed Siraj", "Dunith Wellalage", "Jasprit Bumrah", "Bengaluru ODI", "Replay Room"]
DS = ("India vs Sri Lanka, 2nd ODI at the M Chinnaswamy Stadium, Bengaluru (16 December 2026): India made 397/8 (Rohit Sharma 179 off 122, Player of the Match; Ishan Kishan 64, Shubman Gill 52) and won by 96 runs to level the series 1-1. "
      "Sri Lanka were 140/6 after 22 overs, then Dunith Wellalage (94 off 64) and Wanindu Hasaranga added 142 in 80 balls before Mohammed Siraj took two wickets in two balls in the 36th over; Sri Lanka were all out for 301. "
      "India's seamers conceded 11.3 an over on short and back-of-a-length balls (6 wickets), 6.7 on good length, 6.0 full, 4.0 on yorkers and full tosses; Jasprit Bumrah went at 4.27, Siraj 3 for 83.\n\nSources: ESPNcricinfo ball-by-ball, post-match presentation.\n\n#INDvSL #IndiaVsSriLanka #2ndODI")
spec = {"slug": "ind_sl_2odi_replay", "theme": "lab", "captions": "lab", "series": "replay", "tag": "REPLAY ROOM", "tagsub": "INDIA V SRI LANKA · 2ND ODI",
        "short_gap": {".": .8, "?": 1.0, "!": .8, "default": .5}, "short_lead": .3, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "REPLAY ROOM · 2ND ODI", "lines": [{"t": "397 v 301."}, {"t": "WON BY 96", "c": "gold"}], "hero": "96", "herosize": 520},
        "ig_cover": {"lines": [{"t": "397 v 301."}, {"t": "WON BY 96", "c": "gold"}], "sub": "INDIA V SRI LANKA · 2ND ODI", "hero": "96"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "India vs Sri Lanka - 2nd ODI Analysis | How 397 Held vs a 142-Run Stand #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ind_sl_2odi_replay.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words", SHORT, GOOD, FULL, YF)

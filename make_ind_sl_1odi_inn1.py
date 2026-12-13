"""Builds specs/ind_sl_1odi_inn1.json: The Replay Room Ep15, India vs Sri Lanka 1st ODI, India's first innings (vertical Short + IG version; no long).
Ball table: data/cricinfo/cricinfo_1529235_balls.csv (our Cricinfo capture, match 1529235). Totals/centuries cross-checked against Crex (340/10 in 49.5) and press agency reports (IANS/ANI/NationPress: Kohli 136, Rohit 116, 230 stand, Asitha Fernando 4-72)."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
d = pd.read_csv("data/cricinfo/cricinfo_1529235_balls.csv"); i = d[d.inning == 1].reset_index(drop=True); cum = i.runs.cumsum()
def bat(n): k = i[i.batter == n]; return int(k.bat_runs.sum()), int(k.legal.sum()), int(k.four.sum()), int(k.six.sum())
K, R = bat("Virat Kohli"), bat("Rohit Sharma"); tot = int(i.runs.sum()); wk = i[i.wicket == 1]
g = wk.iloc[0]; gi = wk.index[0]; kk = wk.index[1]; ri = wk.index[2]
stand = int(cum[kk] - cum[gi]); sc3 = int(cum[ri]); lastw = int(len(wk) - 3); last_runs = tot - sc3
af = i[(i.bowler == "Asitha Fernando")]; afw = int(af.wicket.sum()); afr = int(af.runs.sum())
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
c = V.Claims("ind_sl_1odi_inn1"); CI, CX, PR = "cricinfo", "crex", "press"
c.check("India first-innings total", tot, {CI: tot, CX: 340, PR: 340}); c.check("India wickets", int(len(wk)), {CI: int(len(wk)), CX: 10, PR: 10})
c.check("Kohli runs", K[0], {CI: K[0], PR: 136}); c.check("Kohli balls", K[1], {CI: K[1], PR: 96}); c.check("Rohit runs", R[0], {CI: R[0], PR: 116}); c.check("Rohit balls", R[1], {CI: R[1], PR: 108})
c.check("second-wicket stand", stand, {CI: stand, PR: 230}); c.check("Asitha Fernando wickets", afw, {CI: afw, PR: 4}); c.check("Asitha Fernando runs", afr, {CI: afr, PR: 72})
c.check("score when third wicket fell", sc3, {CI: sc3}, scope="archive")
assert (K[0], K[1], K[2], K[3], R[0], R[1]) == (136, 96, 14, 6, 116, 108) and tot == 340 and stand == 230 and sc3 == 276 and lastw == 7 and last_runs == 64 and (afw, afr) == (4, 72)
PAIR, HELM = "data/licensed/cut/ind_pair_running_1odi.png", "data/licensed/cut/ind_batter_helmet_1odi.png"
def clip(fr, n, kick, lines, big, sub, name, info): return {"type": "fullclip", "frames": "data/licensed/ref/frames/" + fr, "n": n, "fps": 30, "kicker": kick, "lines": lines, "big": big, "big_sub": sub, "name": name, "info": info, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
def play(img, kick, lines, big, sub, name, info, **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": img, "big": big, "big_sub": sub, "name": name, "info": info, "buyers": [], "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
KI = "INDIA vs SRI LANKA · 1ST ODI"
short = [
 {"vo": f"{w(sc3).capitalize()} for three. Then all out for {w(tot)}. India's innings at Visakhapatnam, in one minute.",
  "scene": clip("roar", 240, KI, [{"t": "276 FOR 3,"}, {"t": "ALL OUT 340", "c": "gold"}], "340", "ALL OUT", "INDIA'S INNINGS", "VISAKHAPATNAM · 13 DEC 2026")},
 {"vo": f"It began badly. शुभमन गिल was gone in the second over, for two. Four for one. Then विराट कोहली and रोहित शर्मा came together.",
  "scene": play(PAIR, KI, [{"t": "FOUR FOR"}, {"t": "ONE", "c": "gold"}], "4/1", "GILL OUT, 1.4", "THE START", "GILL 2 (7)", scale=1.0)},
 {"vo": f"They added {w(stand)} for the second wicket. Two hundred and thirty, and Sri Lanka had no answer for most of the afternoon.",
  "scene": play(PAIR, KI, [{"t": "THE 230"}, {"t": "STAND", "c": "gold"}], "230", "SECOND WICKET", "KOHLI + ROHIT", "NO ANSWER FROM SRI LANKA", scale=1.05, dx=0)},
 {"vo": f"विराट कोहली made {w(K[0])}, off {w(K[1])} balls. {w(K[2]).capitalize()} fours and {w(K[3])} sixes. Faster than a run a ball, from the first over to the last.",
  "scene": clip("k136", 372, KI, [{"t": "KOHLI,"}, {"t": "136 OFF 96", "c": "gold"}], "136", "OFF 96 BALLS", "VIRAT KOHLI", "14 FOURS · 6 SIXES")},
 {"vo": f"रोहित शर्मा made {w(R[0])}, off {w(R[1])}. Thirteen fours, four sixes. The pair of them, two hundreds in one innings.",
  "scene": clip("r116", 270, KI, [{"t": "ROHIT,"}, {"t": "116 OFF 108", "c": "gold"}], "116", "OFF 108 BALLS", "ROHIT SHARMA", "13 FOURS · 4 SIXES")},
 {"vo": f"At two hundred and seventy-six for three, India were heading for four hundred. Instead, the last seven wickets fell for just {w(last_runs)} runs.",
  "scene": {"type": "lab_big_text", "kicker": "THEN THE COLLAPSE", "lines": ["[276 for 3.]", "Seven wickets for 64.", "All out for 340."]}},
 {"vo": f"असिथा फ़र्नांडो finished with {w(afw)} for {w(afr)}, and took the last three wickets. Three hundred and forty, a big total, but not the one it should have been.",
  "scene": play(PAIR, KI, [{"t": "HEADING FOR"}, {"t": "400?", "c": "gold"}], "7/64", "LAST SEVEN WKTS", "THE FINISH", "FERNANDO 4 FOR 72", scale=1.0)},
 {"vo": "Can Sri Lanka chase three hundred and forty-one? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "THE CHASE", "lines": ["Needs [341.]", "Can Sri Lanka do it?", "Comment below."]}},
 YT_CTA]
SRC = ["Ball-by-ball (line, length, shot, control) from our own capture of the ESPNcricinfo match pages for the 1st ODI, Visakhapatnam, 13 Dec 2026 (match 1529235); every figure computed in make_ind_sl_1odi_inn1.py.",
       "India 340 all out in 49.5 overs: ESPNcricinfo and Crex (https://crex.com/cricket-live-score/ind-vs-sl-1st-odi-sri-lanka-tour-of-india-2026-match-updates-11AQ). Kohli 136 (96), Rohit Sharma 116 (108), 230-run second-wicket stand, Asitha Fernando 4-72: IANS (https://ianslive.in/1st-odi-kohli-rohit-tons-power-india-to-340-before-sri-lanka-fight-back--20261213181218), ANI (https://www.aninews.in/news/sports/cricket/ind-vs-sl-1st-odi-rohit-virat-centuries-power-india-to-340-against-sri-lanka20261213181941/) and NationPress (https://www.nationpress.com/sports/kohli-rohit-tons-lift-india-to-340-vs-sl).",
       "Photos and match clips supplied by the owner (rights confirmed by the owner); clip audio not used."]
TAGS = ["India vs Sri Lanka", "India vs Sri Lanka 1st ODI", "IND vs SL 1st ODI", "Sri Lanka tour of India 2026", "Virat Kohli", "Rohit Sharma", "Asitha Fernando", "Visakhapatnam ODI", "Replay Room"]
DS = ("India vs Sri Lanka, 1st ODI at Visakhapatnam: India's innings in one minute. Shubman Gill out early (4 for 1), then Virat Kohli (136 off 96) and Rohit Sharma (116 off 108) added 230 for the second wicket. From 276 for 3, India lost their last seven wickets for 64 and were all out for 340 in 49.5 overs; Asitha Fernando took 4 for 72.\n\n"
      "Sources: ESPNcricinfo match capture and Crex (340 all out), IANS, ANI and NationPress match reports (individual figures, the stand). Photos supplied by the channel owner.\n\n#INDvSL #IndiaVsSriLanka #1stODI")
spec = {"slug": "ind_sl_1odi_inn1", "theme": "lab", "captions": "lab", "series": "replay", "tag": "REPLAY ROOM", "tagsub": "1ST ODI · INDIA INNINGS",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "INDIA vs SRI LANKA · 1ST ODI", "lines": [{"t": "276 FOR 3."}, {"t": "ALL OUT 340", "c": "gold"}], "hero": "340", "herosize": 520},
        "ig_cover": {"lines": [{"t": "276 FOR 3."}, {"t": "ALL OUT 340", "c": "gold"}], "sub": "INDIA vs SRI LANKA · 1ST ODI", "hero": "340"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Kohli 136, Rohit 116, Then Collapse | India vs Sri Lanka 1st ODI #Shorts", "description": DS, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ind_sl_1odi_inn1.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

"""Builds specs/rohit_back_to_back_2026.json: Stat Check Ep3, 'Rohit Sharma: 116, then 179' (India v Sri Lanka 1st and 2nd ODI; vertical Short + IG version), owner brief 16 Dec 2026.
Match data: Cricinfo ball-by-ball captures of the 1st ODI (Visakhapatnam, 13 Dec) and the 2nd ODI (M Chinnaswamy Stadium, Bengaluru, 16 Dec), via cricinfo_import.py (owner captures).
Career figures: ESPNcricinfo Statsguru ODI table pasted by the owner on 14 Dec 2026 (36 hundreds after the 1st ODI), plus the 2nd-ODI hundred = 37th. Three ODI doubles (209 Bengaluru 2013, 264 Kolkata 2014, 208* Mohali 2017): checked on the web (Cricket.com.au, Deccan Chronicle).
Backdrops: owner's 1st-ODI hundred clip (portrait), the 2nd-ODI broadcast clips (owner, rights confirmed in chat 16 Dec 2026) cropped to portrait, and the owner's photos."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("rohit_back_to_back_2026"); CI, WEB = "cricinfo", "web"
d1 = pd.read_csv("data/cricinfo/cricinfo_1529235_balls.csv"); d2 = pd.read_csv("data/cricinfo/cricinfo_1529236_balls.csv")
def inn(d, who, i):
    r = d[(d.inning == i) & d.batter.str.contains(who)].copy(); r["cb"] = r.legal.cumsum(); r["cr"] = r.bat_runs.cumsum(); return r
r1 = inn(d1, "Rohit", 1); r2 = inn(d2, "Rohit", 1)
R1 = dict(runs=int(r1.bat_runs.sum()), balls=int(r1.legal.sum()), f=int(r1.four.sum()), s=int(r1.six.sum()), h=int(r1[r1.cr >= 100].cb.min()))
R2 = dict(runs=int(r2.bat_runs.sum()), balls=int(r2.legal.sum()), f=int(r2.four.sum()), s=int(r2.six.sum()), h=int(r2[r2.cr >= 100].cb.min()), bnd=int((r2.four * 4 + r2.six * 6).sum()))
assert R1 == dict(runs=116, balls=108, f=13, s=4, h=98), R1
assert R2 == dict(runs=179, balls=122, f=16, s=11, h=72, bnd=130), R2
for k, v in R1.items(): c.check("1st ODI Rohit " + k, v, {CI: v}, scope="archive")
for k, v in R2.items(): c.check("2nd ODI Rohit " + k, v, {CI: v}, scope="archive")
assert 98 - 72 == 26 and 200 - 179 == 21 and 36 + 1 == 37
c.check("Rohit ODI hundreds after the 2nd ODI", 37, {CI: 36 + 1}, scope="archive"); c.check("Rohit ODI double hundreds", 3, {"cricketcomau": 3, "deccanchronicle": 3}, scope="archive")
c.check("Rohit doubles: 209 (Bengaluru 2013), 264 (Kolkata 2014), 208* (Mohali 2017)", (209, 264, 208), {"cricketcomau": (209, 264, 208), "deccanchronicle": (209, 264, 208)}, scope="archive")
pts = [[int(x), int(y), "s" if s else ("f" if f else "n")] for x, y, s, f, rn in zip(r2.wagon_x, r2.wagon_y, r2.six, r2.four, r2.bat_runs) if rn > 0]
assert len(pts) == 69 and sum(1 for p in pts if p[2] == "s") == 11
F = "data/licensed/ref/frames/"; B = "data/licensed/ref/rohit_bg/"; GOLD = (255, 200, 40); KI = "STAT CHECK · ROHIT SHARMA"
def sc(lines, widget=None, dim=.2, bg=None, frames=None, n=None, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
    d.update({"frames": F + frames, "n": n, "fps": 30} if frames else {"photo": B + bg + ".jpg"}); d.update(kw); return d
short = [
 {"vo": "रोहित शर्मा. One sixteen. Then one seventy-nine. Back to back hundreds against Sri Lanka.",
  "scene": sc([{"t": "116, THEN"}, {"t": "179", "c": "gold"}], None, dim=.0, frames="rh_a", n=240, name="Rohit Sharma", info="BACK-TO-BACK HUNDREDS · VS SRI LANKA", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "First ODI. One sixteen off one hundred and eight balls. Thirteen fours, four sixes. The hundred took ninety-eight balls.",
  "scene": sc([{"t": "1ST ODI"}, {"t": "116 OFF 108", "c": "gold"}], None, dim=.0, frames="rh_b", n=420, name="13 fours · 4 sixes", info="HUNDRED IN 98 BALLS")},
 {"vo": "Second ODI, बेंगलुरु. The hundred came in seventy-two balls. Twenty-six balls faster. And he did not stop.",
  "scene": sc([{"t": "100 OFF 72"}, {"t": "26 BALLS FASTER", "c": "gold"}], None, dim=.0, frames="rh_c", n=228, name="2nd ODI · Bengaluru", info="THE HUNDRED CAME IN 72 BALLS")},
 {"vo": "One seventy-nine off one twenty-two balls. Sixteen fours, eleven sixes. A hundred and thirty runs came in boundaries.",
  "scene": sc([{"t": "EVERY RUN,"}, {"t": "MAPPED", "c": "gold"}], {"k": "wagon", "pts": pts, "legend": [("SIX", (255, 96, 96)), ("FOUR", GOLD), ("OTHER", (150, 190, 255))], "foot": "130 OF 179 IN BOUNDARIES"}, dim=.9, bg="plain")},
 {"vo": "But he missed another double hundred, by twenty-one runs. It is his fourth-highest ODI score. His first double, two hundred and nine, came at this very ground, the चिन्नास्वामी, in twenty thirteen. His last was in twenty seventeen.",
  "scene": sc([{"t": "21 RUNS SHORT"}, {"t": "OF A FOURTH", "c": "gold"}], {"k": "ladder", "rows": [("2013 · BENGALURU", "209 V AUSTRALIA · FIRST DOUBLE", "209"), ("2014 · KOLKATA", "264 V SRI LANKA · HIGHEST EVER", "264"), ("2017 · MOHALI", "208* V SRI LANKA · THIRD DOUBLE", "208*"), ("2026 · BENGALURU", "179 V SRI LANKA · TODAY", "179")], "total": "FOURTH-HIGHEST ODI SCORE"}, dim=.55, bg="pull")},
 {"vo": "It was his thirty-seventh ODI hundred. Three doubles already, more than anyone. Will he get a fourth before he retires? Tell us in the comments.",
  "scene": sc([{"t": "WILL HE GET"}, {"t": "A FOURTH?", "c": "gold"}], None, dim=.0, bg="arms", name="Rohit Sharma", info="37TH ODI HUNDRED · THREE DOUBLES SO FAR")},
 YT_CTA]
SRC = ["Rohit Sharma's innings in the 1st ODI (Visakhapatnam, 13 Dec 2026: 116 off 108, 13 fours, 4 sixes, hundred in 98 balls) and the 2nd ODI (M Chinnaswamy Stadium, Bengaluru, 16 Dec 2026: 179 off 122, 16 fours, 11 sixes, hundred in 72 balls, 130 runs in boundaries) and the wagon wheel: ESPNcricinfo ball-by-ball captures made by the channel owner, processed with our own tools.",
       "Career hundreds (36 after the 1st ODI, 37 after the 2nd): ESPNcricinfo Statsguru ODI table captured by the channel owner on 14 Dec 2026.",
       "His three ODI double hundreds (209 v Australia, Bengaluru, Nov 2013; 264 v Sri Lanka, Kolkata, Nov 2014; 208* v Sri Lanka, Mohali, Dec 2017) and that he is the only batter with three: Cricket.com.au, 'Rohit makes history with third ODI double' https://www.cricket.com.au/news/3286265/rohit-makes-history-with-third-odi-double ; Deccan Chronicle https://www.deccanchronicle.com/sports/cricket/141217/209-264-208-watch-all-3-rohit-sharma-odi-double-hundreds-here.html . 'Fourth-highest ODI score': from his highest scores against each opponent in the same Statsguru table.",
       "Match clips (1st ODI hundred; 2nd ODI hundred and 155* moments, cropped to portrait) and photos supplied by the channel owner, who confirmed the rights on 16 Dec 2026."]
TAGS = ["Rohit Sharma", "Rohit Sharma 179", "Rohit Sharma 116", "Rohit Sharma back to back hundreds", "India vs Sri Lanka 2nd ODI", "India vs Sri Lanka ODI", "IND vs SL 2nd ODI", "Rohit Sharma double hundred", "Rohit Sharma 37th ODI hundred", "Stat Check"]
DS = ("Rohit Sharma, India vs Sri Lanka: 116 in the 1st ODI and 179 in the 2nd ODI at the M Chinnaswamy Stadium, Bengaluru (16 December 2026). Back-to-back hundreds: 116 off 108 balls (13 fours, 4 sixes) and 179 off 122 (16 fours, 11 sixes), with the hundred in 72 balls, 26 faster than in the first match. 130 of the 179 came in boundaries. "
      "He fell 21 short of a fourth ODI double hundred (209 in 2013 at the same ground, 264 in 2014, 208* in 2017). It was his 37th ODI hundred.\n\nSources: ESPNcricinfo, Cricket.com.au, Deccan Chronicle.\n\n#RohitSharma #INDvSL #IndiaVsSriLanka #2ndODI")
spec = {"slug": "rohit_back_to_back_2026", "theme": "lab", "captions": "lab", "series": "statcheck", "tag": "STAT CHECK", "tagsub": "ROHIT SHARMA · 116, THEN 179",
        "short_gap": {".": .8, "?": 1.0, "!": .8, "default": .5}, "short_lead": .3, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "STAT CHECK · ROHIT SHARMA", "lines": [{"t": "116, THEN 179."}, {"t": "21 SHORT", "c": "gold"}], "hero": "179", "herosize": 520},
        "ig_cover": {"lines": [{"t": "116, THEN 179."}, {"t": "21 SHORT", "c": "gold"}], "sub": "ROHIT SHARMA · BACK-TO-BACK HUNDREDS", "hero": "179"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Rohit Sharma: 116, Then 179 | India vs Sri Lanka 2nd ODI #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/rohit_back_to_back_2026.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

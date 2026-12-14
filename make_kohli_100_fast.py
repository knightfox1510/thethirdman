"""Builds specs/kohli_road_to_100_fast.json: Stat Check Ep2 (vertical Short + IG version), 'Can Virat Kohli reach 100 international hundreds before the 2027 World Cup?'
Optimistic angle (owner brief, 14 Dec 2026). Career figures: ESPNcricinfo Statsguru (Tests+ODIs+T20Is) captured by the owner on 14 Dec 2026, after the 1st ODI v Sri Lanka at Visakhapatnam (13 Dec).
Fixture ladder (owner: use the one fixture list supplied; West Indies and South Africa are expected, not confirmed). Backdrops: the owner's Kohli photos and the 1st-ODI clip frames (data/licensed/ref)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
# ---- Cricinfo career table (owner capture) ----
ALL = dict(mat=571, inns=637, runs=28749, avg=52.75, h=87, f=149)
TEST = dict(mat=123, runs=9230, h=30, hs="254*", avg=46.85); ODI = dict(mat=323, inns=310, runs=15331, h=56, avg=58.51, sr=94.77, hs=183); T20 = dict(runs=4188, h=1, hs="122*", avg=48.69)
assert TEST["h"] + ODI["h"] + T20["h"] == ALL["h"] == 87 and TEST["runs"] + ODI["runs"] + T20["runs"] == ALL["runs"]
BAT2, BAT2_AVG = 45, 64.70                       # 2nd match innings: hundreds, average
WC = dict(mat=37, runs=1795, h=5, avg=59.83)
YEARS = [(2008, 0), (2009, 1), (2010, 3), (2011, 4), (2012, 8), (2013, 6), (2014, 8), (2015, 4), (2016, 7), (2017, 11), (2018, 11), (2019, 7), (2020, 0), (2021, 0), (2022, 2), (2023, 8), (2024, 1), (2025, 3), (2026, 3)]
assert sum(h for _, h in YEARS) == ALL['h'] == 87 and max(h for _, h in YEARS) == 11
Y2017, Y2018 = 11, 11                            # hundreds in a calendar year (2017, 2018)
S2526 = dict(mat=9, h=3, avg=88.00); S2627 = dict(inns=8, h=2)
SL = [("SRI LANKA", "DEC 2026 · REMAINING", 2), ("ZIMBABWE", "JAN 2027", 3), ("ASIA CUP", "JUN-JUL 2027 · TILL THE FINAL", 7), ("WEST INDIES", "JUL-AUG 2027 · EXPECTED", 3), ("SOUTH AFRICA", "SEP 2027 · EXPECTED", 6), ("WORLD CUP", "OCT-NOV 2027 · TILL THE FINAL", 13)]
LEFT = sum(r[2] for r in SL); NEED = 100 - ALL["h"]
rate_career = ODI["inns"] / ODI["h"]; extra_career = LEFT / rate_career; extra_best = LEFT / (S2526["mat"] / S2526["h"])
assert LEFT == 34 and NEED == 13 and abs(rate_career - 5.54) < .01 and round(ALL["h"] + extra_career) == 93 and round(ALL["h"] + extra_best) == 98
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    if n < 1000:
        h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
    th, r = divmod(n, 1000); return w(th) + " thousand" + (" " + (w(r) if r < 100 else w(r)) if r else "")
c = V.Claims("kohli_road_to_100_fast"); CI, PR = "cricinfo", "press"
c.check("Kohli 1st ODI runs", 136, {CI: 136, PR: 136}); c.check("Kohli 1st ODI balls", 96, {CI: 96, PR: 96})
c.check("Kohli international hundreds", 87, {CI: 87}, scope="archive"); c.check("Kohli ODI hundreds", 56, {CI: 56}, scope="archive")
GOLD = (255, 200, 40); MUTE = (205, 215, 240)
assert (16 + 13 + 10) == 39
KB = "data/licensed/ref/kohli_bg/"; FR = "data/licensed/ref/frames/k136"; KI = "STAT CHECK · VIRAT KOHLI"
def sc(bg, lines, widget=None, dim=.35, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
    d.update({"frames": FR, "n": 372, "fps": 30} if bg == "clip" else {"photo": KB + bg + ".jpg"}); d.update(kw); return d
short = [
 {"vo": f"{w(ALL['h']).capitalize()} international hundreds. Thirteen to go. Can विराट कोहली reach one hundred before the World Cup?",
  "scene": sc("arms", [{"t": "87 HUNDREDS,"}, {"t": "13 TO GO", "c": "gold"}], {"k": "big", "t": "87", "sub": "INTERNATIONAL HUNDREDS", "bar": {"n": 87, "of": 100, "label": "13 TO GO"}}, dim=.10)},
 {"vo": f"Yesterday at Visakhapatnam, {w(136)}, off {w(96)} balls. Number {w(ALL['h'])}. Only सचिन तेंदुलकर has more, with one hundred.",
  "scene": sc("clip", [{"t": "KOHLI,"}, {"t": "136 OFF 96", "c": "gold"}], {"k": "big", "t": "136", "sub": "OFF 96 BALLS · VISAKHAPATNAM", "foot": "HUNDRED NUMBER 87"}, dim=.05)},
 {"vo": "Up to thirty-four matches are left before the World Cup final. Sri Lanka, Zimbabwe, the Asia Cup, West Indies, South Africa, and the World Cup itself.",
  "scene": sc("clip", [{"t": "THE ROAD,"}, {"t": "MATCH BY MATCH", "c": "gold"}], {"k": "ladder", "rows": SL, "total": "UP TO 34 MATCHES"}, dim=.75)},
 {"vo": "Thirteen in thirty-four is one every two and a half matches. Last season, he made one in every three. And he has made eleven in a calendar year, twice.",
  "scene": sc("kiss", [{"t": "STEEP?"}, {"t": "NOT FOR HIM", "c": "gold"}], {"k": "tiles", "rows": [["1 in 2.6", "WHAT HE NEEDS", "13 IN 34 MATCHES", MUTE], ["1 in 3", "LAST SEASON", "3 IN 9 · AVG 88"], ["2 in 8", "THIS SEASON", "INNINGS SO FAR"], ["11", "IN ONE YEAR", "TWICE: 2017, 2018"]]}, dim=.6)},
 {"vo": "On his career rate, he gets to ninety-three. On last season's pace, ninety-eight.",
  "scene": sc("walk", [{"t": "93 TO 98"}, {"t": "ON THE ODDS", "c": "gold"}], {"k": "big", "t": "93-98", "sub": "HUNDREDS BY THE WORLD CUP FINAL", "bar": {"n": 98, "of": 100, "label": "2 SHORT AT BEST · 7 AT WORST"}}, dim=.45)},
 {"vo": "Our call: a stretch, but not a fantasy. Will he get there? Tell us in the comments.",
  "scene": sc("arms", [{"t": "POSSIBLE?"}, {"t": "YOUR CALL", "c": "gold"}], {"k": "stamp", "t": "POSSIBLE", "col": GOLD, "lines": ["A STRETCH, NOT A FANTASY", "100 BY THE WORLD CUP?"]}, dim=.3)},
 YT_CTA]
SRC = ["Career figures (Tests+ODIs+T20Is: 571 matches, 28,749 runs, 87 hundreds; ODI 56 hundreds; Tests 30; T20Is 1; batting second, calendar-year, opposition, host-country and season splits): ESPNcricinfo Statsguru, captured by the channel owner on 14 Dec 2026 after the 1st ODI at Visakhapatnam.",
       "Visakhapatnam, 13 Dec 2026: Kohli 136 (96): IANS, ANI, NationPress match reports and our own Cricinfo ball-by-ball capture (see ind_sl_1odi_inn1).",
       "Remaining matches (Sri Lanka 2, Zimbabwe 3, Asia Cup up to 7, West Indies 3, South Africa 6, World Cup up to 13 = up to 34): one fixture list supplied by the channel owner; West Indies and South Africa dates are expected, not confirmed.",
       "Tendulkar 100 international hundreds (51 Test, 49 ODI): ICC and BCCI records. Kohli the ODI-hundreds record holder (56, ahead of Tendulkar's 49).",
       "Photos and match-clip frames supplied by the owner (rights confirmed by the owner); clip audio not used. Projection (93 and 98) is our arithmetic: 34 matches at his ODI career rate (one hundred per 5.5 innings) and at his 2025-26 rate (3 in 9)."]
TAGS = ["Virat Kohli", "Virat Kohli 100 hundreds", "Kohli 87 centuries", "Kohli 100th century", "Kohli century record", "India vs Sri Lanka", "ODI World Cup 2027", "Kohli vs Tendulkar", "Stat Check"]
DS = ("Virat Kohli has 87 international hundreds after his 136 off 96 balls in the 1st ODI against Sri Lanka at Visakhapatnam. Can he reach 100 before the 2027 World Cup? He needs 13 more in up to 34 matches (Sri Lanka 2, Zimbabwe 3, Asia Cup up to 7, West Indies 3, South Africa 6, World Cup up to 13; West Indies and South Africa dates are expected). "
      "On his ODI career rate he reaches about 93; on last season's pace (3 hundreds in 9 matches) about 98. Career records: 28,749 international runs, 56 ODI hundreds (the record), 30 Test hundreds, 5 World Cup hundreds, 11 hundreds in a calendar year twice (2017, 2018).\n\n"
      "Sources: ESPNcricinfo career statistics, IANS, ANI, NationPress; fixture list as supplied by the channel. Projection is our own arithmetic.\n\n#ViratKohli #Kohli100 #INDvSL #ODIWorldCup2027")
spec = {"slug": "kohli_road_to_100_fast", "theme": "lab", "captions": "lab", "series": "statcheck", "tag": "STAT CHECK", "tagsub": "KOHLI · ROAD TO 100 · QUICK",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "STAT CHECK · VIRAT KOHLI", "lines": [{"t": "87 HUNDREDS."}, {"t": "13 TO GO", "c": "gold"}], "hero": "87", "herosize": 520},
        "ig_cover": {"lines": [{"t": "87 HUNDREDS."}, {"t": "13 TO GO", "c": "gold"}], "sub": "VIRAT KOHLI · ROAD TO 100", "hero": "87"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Virat Kohli: 100 Hundreds in 60 Seconds | Stat Check Ep 2 #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/kohli_road_to_100_fast.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

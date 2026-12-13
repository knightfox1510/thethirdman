"""Builds specs/ind_sl_1odi_analysis.json: The Replay Room Ep16, India vs Sri Lanka 1st ODI, where it went wrong for India (vertical, about 170 s, YouTube Short + IG version).
Ball table: data/cricinfo/ind_sl_1odi_balls.csv (our Cricinfo captures of match 1529235: innings 1 from the first capture, innings 2 from the full capture).
Headline facts cross-checked with Crex, VAVEL and press reports (Tribune, Deccan Chronicle, India TV, NewsX); chase history with ICC/Outlook/Al Jazeera for the 430 chase."""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
d = pd.read_csv("data/cricinfo/ind_sl_1odi_balls.csv"); i = d[d.inning == 1].reset_index(drop=True); j = d[d.inning == 2].reset_index(drop=True)
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, p=1):
    a, b = f"{x:.{p}f}".split("."); return w(int(a)) + " point " + " ".join(ONES[int(ch)] for ch in b)
def bat(df, n): k = df[df.batter == n]; return int(k.bat_runs.sum()), int(k.legal.sum()), int(k.four.sum()), int(k.six.sum())
def ovf(s): a, b = str(s).split("."); return int(a) + int(b) / 6
# ---------------------------------------------------------------- numbers
tot1, tot2 = int(i.runs.sum()), int(j.runs.sum()); lb2 = int(j.legal.sum()); spare = 300 - lb2
KO, RO = bat(i, "Virat Kohli"), bat(i, "Rohit Sharma"); ME, RA = bat(j, "Kusal Mendis"), bat(j, "Pavan Rathnayake")
wk1 = i[i.wicket == 1]; wk2 = j[j.wicket == 1]; c1 = i.runs.cumsum(); c2 = j.runs.cumsum()
stand2 = int(c1[wk1.index[1]] - c1[wk1.index[0]]); sc3 = int(c1[wk1.index[2]]); last7 = tot1 - sc3
stand3 = int(c2[wk2.index[2]] - c2[wk2.index[1]]); st3_balls = int(j.legal[wk2.index[1] + 1:wk2.index[2] + 1].sum()); sl_at2 = int(c2[wk2.index[1]])
def econ(df, names): x = df[df.bowler.isin(names)]; return round(x.runs.sum() / x.legal.sum() * 6, 1), int(x.runs.sum()), int(x.legal.sum())
EB, EP, EN = econ(j, ["Jasprit Bumrah"]), econ(j, ["Kuldeep Yadav", "Ravindra Jadeja"]), econ(j, ["Arshdeep Singh", "Gurnoor Brar", "Nitish Kumar Reddy"])
def phase(df, lo, hi): y = df[(df.over_no >= lo) & (df.over_no <= hi)]; l = y[y.legal == 1]; return round(y.runs.sum() / y.legal.sum() * 6, 2), round(((l.four + l.six) > 0).mean() * 100, 1)
M1, M2 = phase(i, 11, 40), phase(j, 11, 40)
fs1 = round((i[i.legal == 1].control == 2).mean() * 100, 1); fs2 = round((j[j.legal == 1].control == 2).mean() * 100, 1)
x3 = j[j.bowler.isin(["Arshdeep Singh", "Gurnoor Brar", "Nitish Kumar Reddy"]) & (j.legal == 1)]; full3 = x3.pitch_length.isin(["FULL", "FULL_TOSS", "YORKER"])
fullrpb, goodrpb = round(x3.runs[full3].mean(), 1), round(x3.runs[x3.pitch_length == "GOOD_LENGTH"].mean(), 1)
kcum = i.bat_runs.where(i.batter == "Virat Kohli", 0).cumsum(); rcum = i.bat_runs.where(i.batter == "Rohit Sharma", 0).cumsum()
k_drop = int(kcum[i[i.overs == 6.5].index[0]]); r_ix = i[i.overs == 21.4].index[0]; r_before = int(rcum[r_ix] - i.bat_runs[r_ix])
pace = j[j.batter.isin(["Kusal Mendis", "Pavan Rathnayake"]) & ~j.bowler.isin(["Kuldeep Yadav", "Ravindra Jadeja"])]; spin = j[j.batter.isin(["Kusal Mendis", "Pavan Rathnayake"]) & j.bowler.isin(["Kuldeep Yadav", "Ravindra Jadeja"])]
rp, rs = round(pace.bat_runs.sum() / pace.legal.sum(), 1), round(spin.bat_runs.sum() / spin.legal.sum(), 1)
# ---------------------------------------------------------------- claims
c = V.Claims("ind_sl_1odi_analysis"); CI, CX, PR, ICC = "cricinfo", "crex", "press", "icc"
c.check("India total", tot1, {CI: tot1, CX: 340, PR: 340}); c.check("Sri Lanka total", tot2, {CI: tot2, PR: 345}); c.check("balls to spare", spare, {CI: spare, PR: 47}); c.check("Sri Lanka wickets lost", len(wk2), {CI: len(wk2), PR: 4})
c.check("Kohli runs", KO[0], {CI: KO[0], PR: 136}); c.check("Rohit runs", RO[0], {CI: RO[0], PR: 116}); c.check("second-wicket stand", stand2, {CI: stand2, PR: 230})
c.check("Mendis runs", ME[0], {CI: ME[0], PR: 123}); c.check("Mendis balls", ME[1], {CI: ME[1], PR: 95}); c.check("Rathnayake runs", RA[0], {CI: RA[0], PR: 119}); c.check("Rathnayake balls", RA[1], {CI: RA[1], PR: 87})
c.check("third-wicket stand", stand3, {CI: stand3, PR: 243}); c.check("third-wicket stand balls", st3_balls, {CI: st3_balls, PR: 174})
c.check("Sri Lanka chase of 430 vs England, Oct 2026", 430, {ICC: 430, PR: 430})
for k, v in (("bumrah economy", EB[0]), ("spin economy", EP[0]), ("other seamers economy", EN[0]), ("India middle overs rpo", M1[0]), ("SL middle overs rpo", M2[0]), ("India boundary ball %", M1[1]), ("SL boundary ball %", M2[1]), ("India false shot %", fs1), ("SL false shot %", fs2), ("full-ball runs per ball, 3 seamers", fullrpb), ("good-length runs per ball, 3 seamers", goodrpb), ("last seven wickets runs", last7)):
    c.check(k, v, {CI: v}, scope="archive")
assert (tot1, tot2, spare, last7, sc3) == (340, 345, 47, 64, 276) and KO[:4] == (136, 96, 14, 6) and RO[:2] == (116, 108) and (ME[0], ME[1], RA[0], RA[1]) == (123, 95, 119, 87) and (stand2, stand3, st3_balls, sl_at2) == (230, 243, 174, 51)
assert (EB[0], EP[0], EN[0]) == (5.6, 7.2, 10.4) and (M1[0], M2[0]) == (7.0, 8.67) and (fs1, fs2) == (17.4, 17.4) and (k_drop, r_before) == (14, 64) and (fullrpb, goodrpb) == (2.4, 1.1) and (EN[1], EN[2]) == (179, 103)
# ---------------------------------------------------------------- chart data
def cum_by_over(df, n):
    pts = [0]
    for o in range(1, n + 1): pts.append(int(df[df.over_no <= o].runs.sum()))
    return pts
A = cum_by_over(i, 50); B = cum_by_over(j, 42) + [tot2]
WA = [round(ovf(o), 2) for o in wk1.overs]; WB = [round(ovf(o), 2) for o in wk2.overs]
WAG = [[int(r.wagon_x), int(r.wagon_y), int(r.bat_runs)] for r in j[j.batter.isin(["Kusal Mendis", "Pavan Rathnayake"]) & (j.bat_runs > 0)].itertuples()]
PB = [[r.pitch_line, r.pitch_length, "wicket" if r.wicket else ("false" if r.control == 2 else "ok")] for r in j[j.bowler.isin(["Arshdeep Singh", "Gurnoor Brar", "Nitish Kumar Reddy"]) & (j.legal == 1)].itertuples()]
FR = "data/licensed/ref/frames/"
def clip(fr, n, kick, lines, big, sub, name, info): return {"type": "fullclip", "frames": FR + fr, "n": n, "fps": 30, "kicker": kick, "lines": lines, "big": big, "big_sub": sub, "name": name, "info": info, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
KI = "INDIA vs SRI LANKA · 1ST ODI"
short = [
 {"vo": f"{w(tot1).capitalize()}. Two centuries. And India still lost, by six wickets, with {w(spare)} balls to spare. So what went wrong?",
  "scene": clip("roar", 240, KI, [{"t": "340. TWO TONS."}, {"t": "STILL LOST.", "c": "gold"}], "47", "BALLS TO SPARE", "WHAT WENT WRONG?", "VISAKHAPATNAM · 13 DEC 2026")},
 {"vo": f"It was not the batting. विराट कोहली, {w(KO[0])}. रोहित शर्मा, {w(RO[0])}. {w(stand2).capitalize()} together, and {w(sc3)} for three.",
  "scene": clip("fistbump", 1, KI, [{"t": "THE BATTING"}, {"t": "WAS FINE", "c": "gold"}], "230", "SECOND WICKET", "KOHLI + ROHIT", "136 AND 116 · 276 FOR 3")},
 {"vo": f"Then seven wickets fell for {w(last7)} runs. India's line flattens. Sri Lanka's never does.",
  "scene": {"type": "ind_worm", "kicker": "RUNS, OVER BY OVER", "title": "[Seven for 64.]", "a": A, "b": B, "wa": WA, "wb": WB, "labels": ["India", "Sri Lanka"], "ymax": 360, "n": 50, "colors": [[24, 92, 200], [20, 32, 84]], "target": 341, "target_label": "TARGET 341", "ends": ["340", "345"], "notes": [[50, 150, "India, overs 41 to 50:"], [50, 105, "61 runs, 7 wickets"]]}},
 {"vo": f"India got breaks too. विराट कोहली survived an LBW shout on umpire's call, then was dropped on {w(k_drop)}. He made {w(KO[0] - k_drop)} more.",
  "scene": clip("k136", 372, KI, [{"t": "KOHLI: A LIFE"}, {"t": "ON 14", "c": "gold"}], "14", "DROPPED, THEN 136", "VIRAT KOHLI", "LBW: UMPIRE'S CALL · CATCH DROPPED")},
 {"vo": f"रोहित शर्मा, on {w(r_before)}, pulled to the boundary. The fielder's foot touched the rope: not out, a six. He went on to {w(RO[0])}.",
  "scene": clip("rohit_up", 1, KI, [{"t": "ROHIT: FOOT"}, {"t": "ON THE ROPE", "c": "gold"}], "6", "NOT OUT, A SIX", "ROHIT SHARMA", "ON 64 · WENT ON TO 116")},
 {"vo": f"The bowlers were outscored, not unlucky. जसप्रीत बुमराह, {dec(EB[0])} an over. The spinners, {dec(EP[0])}. The other three seamers, {dec(EN[0])}.",
  "scene": {"type": "lab_vs", "kicker": "ECONOMY · SRI LANKA'S INNINGS", "title": "Bumrah, then [the rest.]", "max": 12, "items": [{"label": "Bumrah · 9 ov", "v": EB[0], "text": f"{EB[0]:.1f}", "c": [24, 92, 200]}, {"label": "Kuldeep + Jadeja · 16 ov", "v": EP[0], "text": f"{EP[0]:.1f}", "c": [24, 92, 200]}, {"label": "Arshdeep + Brar + Reddy · 17 ov", "v": EN[0], "text": f"{EN[0]:.1f}", "c": "red"}]}},
 {"vo": f"Did India miss मोहम्मद सिराज? He was in the squad, and he sat out. The other three seamers gave away {w(EN[1])} runs in seventeen overs.",
  "scene": {"type": "lab_big_text", "kicker": "THE SIRAJ QUESTION", "lines": ["Did India [miss Siraj?]", "He was in the squad.", "He sat out."]}},
 {"vo": f"They bowled full. Good length went for about a run a ball, full for {dec(fullrpb)}. शुभमन गिल said it himself: runs leaked at the other end.",
  "scene": {"type": "lab_pitch", "kicker": "ARSHDEEP, BRAR, REDDY · 103 BALLS", "title": "Full, and [punished.]", "pitch_balls": PB, "from": .25, "to": .8}},
 {"vo": f"Overs eleven to forty: India {w(7)} an over, Sri Lanka {dec(M2[0], 2)}.",
  "scene": {"type": "lab_vs", "kicker": "OVERS 11 TO 40 · RUNS PER OVER", "title": "[The middle] was the match.", "max": 10, "items": [{"label": "India", "v": M1[0], "text": f"{M1[0]:.1f}", "c": [24, 92, 200]}, {"label": "Sri Lanka", "v": M2[0], "text": f"{M2[0]:.2f}", "c": [20, 32, 84]}]}},
 {"vo": f"Not luck: both sides were beaten or mistimed on {dec(fs1)} percent of balls. Sri Lanka hit almost one in four for a boundary. India, one in seven.",
  "scene": {"type": "lab_vs", "kicker": "BALLS HIT FOR FOUR OR SIX · OVERS 11 TO 40", "title": "Same mistakes, [more boundaries.]", "max": 30, "items": [{"label": "India", "v": M1[1], "text": f"{M1[1]:.0f}%", "c": [24, 92, 200]}, {"label": "Sri Lanka", "v": M2[1], "text": f"{M2[1]:.0f}%", "c": [20, 32, 84]}]}},
 {"vo": f"Sri Lanka were {w(sl_at2)} for two, गुरनूर बराड़ having both openers. Then कुसल मेंडिस and पवन रत्नायके: {w(stand3)} for the third wicket, off {w(st3_balls)} balls.",
  "scene": clip("sl_celebrate", 1, KI, [{"t": "THE 243"}, {"t": "STAND", "c": "gold"}], "243", "THIRD WICKET", "SRI LANKA", "51 FOR 2 · 174 BALLS")},
 {"vo": f"{w(ME[0]).capitalize()}, and {w(RA[0])}. Thirty-four fours and five sixes. Pace went at {dec(rp)} runs a ball, and spin at better than one.",
  "scene": {"type": "lab_wagon", "kicker": "MENDIS AND RATHNAYAKE · EVERY SCORING SHOT", "title": "Nowhere [safe.]", "wagon_shots": WAG, "from": .15, "to": .85}},
 {"vo": "It is Sri Lanka's second-highest successful chase in one-day cricket, behind the four hundred and thirty against England in October. And it came with forty-seven balls to spare.",
  "scene": {"type": "lab_big_text", "kicker": "SRI LANKA'S CHASES", "lines": ["[430] v England, Oct.", "[341] v India, today.", "47 balls to spare."]}},
 {"vo": "रोहित शर्मा and विराट कोहली made the World Cup case. The bowling made another: India need more than one जसप्रीत बुमराह. Who bowls with him? Tell us below.",
  "scene": clip("r116", 270, KI, [{"t": "THE BATTING:"}, {"t": "SORTED", "c": "gold"}], "?", "WHO BOWLS WITH BUMRAH", "WORLD CUP 2027", "COMMENT BELOW")},
 YT_CTA]
BGS = {2: "city", 5: "india", 6: "india", 7: "city", 8: "city", 9: "city", 11: "sl", 12: "hero_sl"}
for k, bg in BGS.items(): short[k]["scene"] = {"type": "mt", "bg": bg, "step": [k, len(short)], "inner": short[k]["scene"]}
SRC = ["Ball-by-ball (line, length, shot, control, wagon wheel) from our own captures of the ESPNcricinfo match pages for the 1st ODI, Visakhapatnam, 13 Dec 2026 (match 1529235), including the ball-by-ball commentary text (the LBW umpire's call, the drop at third man, the catch where the fielder's foot touched the boundary rope); every figure computed in make_ind_sl_1odi_analysis.py.",
       "Result and scores: India 340 all out in 49.5 overs; Sri Lanka 345/4 in 42.1 overs, won by six wickets with 47 balls remaining; Kusal Mendis 123 (95) and Pavan Rathnayake 119 (87), 243 for the third wicket; Kohli 136 (96), Rohit 116 (108): ESPNcricinfo, Crex (https://crex.com/cricket-live-score/ind-vs-sl-1st-odi-sri-lanka-tour-of-india-2026-match-updates-11AQ), VAVEL (https://www.vavel.com/en/cricket/2026/12/13/1283508-india-vs-sri-lanka-1st-odi-cricket-live-latest-score-wickets-and-updates.html), The Tribune (https://www.tribuneindia.com/news/sports/ind-vs-sl-1st-odi-rathnayake-mendis-steal-ro-kos-shine-sri-lanka-beat-india-by-six-wickets), India TV (https://www.indiatvnews.com/sports/cricket/sri-lanka-s-kusal-mendis-pavan-rathnayake-hammer-india-in-vizag-as-hosts-fail-to-defend-340-2026-12-13-1061768), Deccan Chronicle (https://www.deccanchronicle.com/sports/ind-vs-sl-kohli-rohit-tons-go-in-vain-as-sri-lanka-beat-india-by-6-wickets-in-1st-odi-2013578), IANS (https://ianslive.in/1st-odi-kohli-rohit-tons-power-india-to-340-before-sri-lanka-fight-back--20261213181218).",
       "Sri Lanka's 430 chase against England, Rawalpindi, 22 Oct 2026 (second-highest successful ODI chase; the 341 chase is their second-highest): ICC (https://www.icc-cricket.com/news/sri-lanka-pull-off-a-monumental-odi-chase-against-england), Al Jazeera (https://www.aljazeera.com/sports/2026/10/22/sri-lanka-beat-england-to-overcome-harry-brook-hitting-fastest-200-in-odis), Outlook India.",
       "Shubman Gill on leaking runs at the other end: post-match press conference as reported by ESPNcricinfo. Mohammed Siraj was retained in India's ODI squad (ESPNcricinfo selection report) and not in the XI. Economy, scoring rate, boundary share and mistimed/beaten share are our own analysis of the capture (innings 1 and 2; legal balls; 'beaten or mistimed' = ESPNcricinfo's control flag).",
       "Photos and match clips supplied by the owner (rights confirmed by the owner); clip audio not used."]
TAGS = ["India vs Sri Lanka", "India vs Sri Lanka 1st ODI", "IND vs SL 1st ODI", "Sri Lanka tour of India 2026", "Kusal Mendis", "Pavan Rathnayake", "Virat Kohli", "Rohit Sharma", "Jasprit Bumrah", "Mohammed Siraj", "Visakhapatnam ODI", "Replay Room"]
DS = ("India vs Sri Lanka, 1st ODI at Visakhapatnam: where did 340 go wrong? India made 340 with centuries from Virat Kohli (136) and Rohit Sharma (116), and still lost by six wickets with 47 balls to spare. Kusal Mendis (123) and Pavan Rathnayake (119) put on 243 for the third wicket. We look at the over-by-over run lines, the bowling split (Bumrah 5.6 an over, the spinners 7.2, the other three seamers 10.4), the middle overs (India 7.0, Sri Lanka 8.67), the lengths India bowled, the lifelines India's batters got, and the Siraj question.\n\n"
      "Sources: ESPNcricinfo match capture, Crex, VAVEL, The Tribune, India TV, Deccan Chronicle and IANS (result and scores); ICC and Al Jazeera (Sri Lanka's 430 chase). Photos and clips supplied by the channel owner. Charts are our own analysis.\n\n#INDvSL #IndiaVsSriLanka #1stODI")
spec = {"slug": "ind_sl_1odi_analysis", "theme": "lab", "captions": "lab", "series": "replay", "tag": "REPLAY ROOM", "tagsub": "1ST ODI · WHAT WENT WRONG",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "INDIA vs SRI LANKA · 1ST ODI", "lines": [{"t": "340. TWO TONS."}, {"t": "STILL LOST.", "c": "gold"}], "hero": "47", "herosize": 520},
        "ig_cover": {"lines": [{"t": "340. TWO TONS."}, {"t": "STILL LOST.", "c": "gold"}], "sub": "INDIA vs SRI LANKA · 1ST ODI", "hero": "47"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Where India Lost 340 vs Sri Lanka | India vs Sri Lanka 1st ODI #Shorts", "description": DS, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ind_sl_1odi_analysis.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")

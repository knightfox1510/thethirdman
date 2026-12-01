"""Writes specs/nz_ind_series_review_long.json: The Replay Room Ep 14, the India v New Zealand Test series (0-0), YouTube long (~10 min). Storyboard: docs/NZ_SERIES_REVIEW_LONG_SCRIPT.md.
Most paragraphs REUSE narration that already exists (the same text, so the cached ElevenLabs audio is re-used and no credits are spent): the Day 5 result Short, the Day 1 and Day 3 Shorts and the 1st Test long. New paragraphs are the series connectors.
Data: the two Tests' scorecards (owner's Cricinfo captures), analysis/nz2_wtc.py, the earlier day analyses. No source named, no hedge phrase on screen or in the voice-over; model outputs are labelled MODEL ESTIMATE.   python3 make_nz_series_review.py"""
import json, os, sys, copy, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from variants import YT_CTA
SP = {s: json.load(open(f"specs/{s}.json")) for s in ("nz_ind_2nd_test_day5_result", "nz_ind_2nd_test_day3", "nz_ind_2nd_test_day1", "nz_ind_1st_test_long")}
def R(slug, fmt, prefix, patch=None, chapter=None):
    hit = [x for x in SP[slug][fmt] if x["vo"].startswith(prefix)]; assert len(hit) == 1, (slug, prefix, len(hit))
    it = copy.deepcopy(hit[0]); it.pop("chapter", None); it["scene"].pop("chapter", None)
    if patch: it["scene"].update(patch)
    if chapter: it["chapter"] = chapter
    return it
def N(vo, scene, chapter=None):
    it = {"vo": vo, "scene": scene}
    if chapter: it["chapter"] = chapter
    return it
# ---- series figures, summed from both scorecards (and asserted)
bat = collections.defaultdict(lambda: dict(runs=0, outs=0, inns=0)); bow = collections.defaultdict(lambda: dict(b=0, r=0, w=0)); tot = [0, 0]; sixes = collections.Counter(); fours = collections.Counter(); nb = collections.Counter(); latham = []
for f in ("nz_ind_1st_test_full", "nz_ind_2nd_test_full"):
    d = json.load(open(f"data/cricinfo/{f}.json")); sc = d["pages"]["full-scorecard"]["props"]["appPageProps"]["data"]; c = (sc.get("data") or sc).get("content") or sc.get("content")
    for i in c["innings"]:
        tm = i["team"]["name"]; tot[0] += i["runs"]; tot[1] += i["wickets"]; sixes[tm] += i.get("sixes") or 0; fours[tm] += i.get("fours") or 0; nb["India" if tm == "New Zealand" else "New Zealand"] += i.get("noballs") or 0
        for b in i["inningBatsmen"]:
            if b["runs"] is None: continue
            n = b["player"]["name"]; bat[n]["runs"] += b["runs"]; bat[n]["inns"] += 1; bat[n]["outs"] += ((b.get("dismissalText") or {}).get("short") not in ("not out", None))
            if n == "TWM Latham": latham.append((b["runs"], (b.get("dismissalText") or {}).get("long") or ""))
        for b in i["inningBowlers"]:
            n = b["player"]["name"]; ov = b["overs"]; bow[n]["b"] += int(ov) * 6 + round((ov - int(ov)) * 10); bow[n]["r"] += b["conceded"]; bow[n]["w"] += b["wickets"]
assert tot == [2386, 50] and round(tot[0] / tot[1], 2) == 47.72
assert [bat[n]["runs"] for n in ("HM Nicholls", "KL Rahul", "GD Phillips", "R Ravindra", "DC Jurel", "D Padikkal")] == [244, 223, 190, 172, 166, 160] and round(bat["KL Rahul"]["runs"] / bat["KL Rahul"]["outs"], 1) == 111.5
assert [bow[n]["w"] for n in ("Akash Deep", "JJ Bumrah", "A Kamboj", "KA Jamieson", "NG Smith", "Washington Sundar")] == [8, 7, 6, 5, 4, 4]
assert (sixes["India"], sixes["New Zealand"], fours["New Zealand"], fours["India"], nb["India"], nb["New Zealand"]) == (16, 5, 135, 111, 22, 23)
assert [r for r, _ in latham] == [0, 0, 59, 8] and sum(1 for _, h in latham if "Bumrah" in h) == 3
W = json.load(open("data/provenance/nz2_wtc_figures.json")); O = json.load(open("data/provenance/nz2_day4_figures.json"))
assert round(W["this_test"]["IND"]["win"]["pct"]) == 54 and round(W["this_test"]["NZ"]["NZ win"]["pct"]) == 71 and round(O["sim_mid"]["90_overs"]["nz_win"]) == 43 and round(O["sim_mid"]["90_overs"]["draw"]) == 57
IN = "data/licensed/in/"
long = [
    N("Five days in Wellington. Five days in Christchurch. And not one result. This is how India and New Zealand ended level, and what it costs them both.", {"type": "statement", "kicker": "INDIA V NEW ZEALAND · THE TEST SERIES", "lines": [{"t": "0-0."}, {"t": "NOT ONE RESULT.", "c": "gold"}], "sub": "Two Tests, 2,386 runs, 50 wickets"}, chapter="The series"),
    R("nz_ind_2nd_test_day5_result", "short", "Two Tests, two draws, and a shared trophy"),
    R("nz_ind_2nd_test_day5_result", "short", "Two thousand three hundred and eighty-six runs"),
    N("Seven innings. New Zealand three sixty-eight and two thirty-nine for five in Wellington. India seven twenty for nine. Then in Christchurch, New Zealand three fifty-six and three oh seven for five, India two forty-six and a hundred and fifty for one.",
      {"type": "bars", "head": {"t": "THE SEVEN INNINGS", "sub": "RUNS · BOTH TESTS"}, "max": 720, "dec": 0, "items": [{"label": "WELLINGTON · NZ 1ST", "value": 368, "color": "ink"}, {"label": "WELLINGTON · IND", "value": 720, "color": "gold"}, {"label": "WELLINGTON · NZ 2ND", "value": 239, "color": "ink"}, {"label": "CHRISTCHURCH · NZ 1ST", "value": 356, "color": "ink"}, {"label": "CHRISTCHURCH · IND 1ST", "value": 246, "color": "gold"}, {"label": "CHRISTCHURCH · NZ 2ND", "value": 307, "color": "ink"}, {"label": "CHRISTCHURCH · IND 2ND", "value": 150, "color": "gold"}]}),
    R("nz_ind_1st_test_long", "long", "New Zealand three sixty-eight. India seven twenty for nine declared", chapter="Two draws, two stories"),
    R("nz_ind_1st_test_long", "long", "Day four. India declare on seven twenty for nine", patch={"caption": "A hundred, brought up with a six."}),
    R("nz_ind_1st_test_long", "long", "Blundell fell to a review. Then the wall"),
    N("New Zealand batted a hundred and twenty overs at under two runs an over, and the draw was theirs.", {"type": "stats", "head": {"t": "THE WALL", "sub": "NEW ZEALAND'S SECOND INNINGS · WELLINGTON"}, "tiles": [{"v": "120", "l": "OVERS BATTED", "c": "ink"}, {"v": "1.99", "l": "RUNS AN OVER", "c": "gold"}, {"v": "239/5", "l": "NEW ZEALAND AT THE END", "c": "red"}]}),
    N("Christchurch was the opposite. New Zealand declared with a lead of four hundred and seventeen.", {"type": "stats", "head": {"t": "THE DECLARATION", "sub": "CHRISTCHURCH · DAY 4"}, "tiles": [{"v": "307/5", "l": "NEW ZEALAND DECLARED", "c": "ink"}, {"v": "417", "l": "THE LEAD", "c": "gold"}, {"v": "418", "l": "INDIA'S TARGET", "c": "red"}]}),
    R("nz_ind_2nd_test_day5_result", "short", "India woke up needing three hundred and three"),
    R("nz_ind_2nd_test_day5_result", "short", "Fifty-eight minutes. Thirteen point four overs"),
    N("The series batters. Henry Nicholls, two forty-four. Rahul, two twenty-three. Glenn Phillips, a hundred and ninety. Rachin Ravindra, one seventy-two. Dhruv Jurel, a hundred and sixty-six in two innings. Devdutt Padikkal, a hundred and sixty.",
      {"type": "bars", "head": {"t": "THE BATTERS", "sub": "RUNS IN THE SERIES"}, "max": 250, "dec": 0, "items": [{"label": "HENRY NICHOLLS", "value": 244, "color": "ink"}, {"label": "KL RAHUL", "value": 223, "color": "gold"}, {"label": "GLENN PHILLIPS", "value": 190, "color": "ink"}, {"label": "RACHIN RAVINDRA", "value": 172, "color": "ink"}, {"label": "DHRUV JUREL", "value": 166, "color": "gold"}, {"label": "DEVDUTT PADIKKAL", "value": 160, "color": "gold"}]}, chapter="The batters"),
    R("nz_ind_2nd_test_day5_result", "short", "के एल राहुल, player of the series"),
    N("Five hundreds, in five different innings. Rahul, Pant, Nicholls, Phillips, Ravindra.", {"type": "list", "head": {"t": "FIVE HUNDREDS", "sub": "THE SERIES"}, "items": [{"h": "KL RAHUL · 136", "d": "Wellington", "c": "gold", "cue": "rahul"}, {"h": "RISHABH PANT · 128", "d": "Wellington", "c": "gold", "cue": "pant"}, {"h": "HENRY NICHOLLS · 175*", "d": "Wellington", "cue": "nicholls"}, {"h": "GLENN PHILLIPS · 118", "d": "Wellington", "cue": "phillips"}, {"h": "RACHIN RAVINDRA · 120", "d": "Christchurch", "cue": "ravindra"}]}),
    R("nz_ind_2nd_test_day3", "short", "A hundred and sixteen for six. A hundred and ten behind"),
    R("nz_ind_2nd_test_day5_result", "short", "के एल राहुल, sixty-two not out"),
    R("nz_ind_1st_test_long", "long", "Day two began on two forty-three for five"),
    N("Christchurch repeated it. A hundred and ten for four became three fifty-six. Both times, the lower order made India bowl again.", {"type": "bars", "head": {"t": "THE RESCUE ACTS", "sub": "NEW ZEALAND'S FIRST INNINGS"}, "max": 400, "dec": 0, "items": [{"label": "WELLINGTON · 70/5 TO", "value": 368, "color": "gold"}, {"label": "CHRISTCHURCH · 110/4 TO", "value": 356, "color": "gold"}]}),
    N("India hit sixteen sixes. New Zealand hit five. But New Zealand hit a hundred and thirty-five fours to India's hundred and eleven.", {"type": "stats", "head": {"t": "SIXES AND FOURS", "sub": "THE SERIES"}, "tiles": [{"v": "16 v 5", "l": "SIXES · INDIA V NEW ZEALAND", "c": "gold"}, {"v": "111 v 135", "l": "FOURS · INDIA V NEW ZEALAND", "c": "ink"}]}),
    N("The bowlers. Akash Deep, eight wickets, at twenty-five apiece. Jasprit Bumrah, seven. Anshul Kamboj, six. Kyle Jamieson, five. Nathan Smith and Washington Sundar, four each.",
      {"type": "bars", "head": {"t": "THE BOWLERS", "sub": "WICKETS IN THE SERIES"}, "max": 8, "dec": 0, "items": [{"label": "AKASH DEEP", "value": 8, "color": "gold"}, {"label": "JASPRIT BUMRAH", "value": 7, "color": "gold"}, {"label": "ANSHUL KAMBOJ", "value": 6, "color": "gold"}, {"label": "KYLE JAMIESON", "value": 5, "color": "ink"}, {"label": "NATHAN SMITH", "value": 4, "color": "ink"}, {"label": "WASHINGTON SUNDAR", "value": 4, "color": "gold"}]}, chapter="The bowlers"),
    R("nz_ind_1st_test_long", "long", "Over one."),
    N("Bumrah got Latham three times in four innings. Nought, nought, and eight.", {"type": "photocard", "kicker": "BUMRAH V LATHAM", "title": "3 in 4.", "img": IN + "nz3_bumrah.webp", "crop_short": [0, 100, 1280, 953], "tag": "LATHAM: 0, 0, 59, 8", "name": "JASPRIT BUMRAH", "mono": "BOWLED, CAUGHT BEHIND, BOWLED", "caption": "Latham's four innings of the series", "chip": "3", "chip_sub": "DISMISSALS IN 4 INNINGS"}),
    N("Akash Deep took five for ninety-nine in Christchurch, and finished as the leading wicket-taker of the series, with eight.", {"type": "photocard", "kicker": "THE LEADING WICKET-TAKER", "title": "8 wickets.", "img": IN + "nz2_india_celebrate.webp", "crop_short": [0, 150, 1280, 1003], "tag": "5 FOR 99 · CHRISTCHURCH", "name": "AKASH DEEP", "mono": "8 WICKETS AT 24.9", "caption": "The best of India's attack on both pitches", "chip": "8", "chip_sub": "WICKETS"}),
    N("India bowled twenty-two no-balls. New Zealand bowled twenty-three. Two attacks that could not keep their front foot behind the line.", {"type": "stats", "head": {"t": "THE NO-BALLS", "sub": "THE SERIES"}, "tiles": [{"v": "22", "l": "BOWLED BY INDIA", "c": "gold"}, {"v": "23", "l": "BOWLED BY NEW ZEALAND", "c": "ink"}]}),
    R("nz_ind_2nd_test_day1", "short", "India's good-length balls went for one point four seven", chapter="The pitches and the plan"),
    R("nz_ind_2nd_test_day1", "short", "Now look where the edges went"),
    R("nz_ind_2nd_test_day1", "short", "Then one turned and bounced"),
    N("India bowled first in both Tests, and New Zealand were rescued both times. A pitch that gave India a morning gave them nothing more.", {"type": "statement", "kicker": "THE TOSS", "lines": [{"t": "INDIA BOWLED FIRST."}, {"t": "TWICE.", "c": "gold"}], "sub": "New Zealand: 70/5 and 110/4, then 368 and 356"}),
    N("Tom Latham declared at three oh seven for five, with a lead of four hundred and seventeen and a day to play. Shubman Gill called it bold.", {"type": "stats", "head": {"t": "THE BOLD DECLARATION", "sub": "CHRISTCHURCH · DAY 4"}, "tiles": [{"v": "75", "l": "OVERS FACED, 307/5", "c": "ink"}, {"v": "4.09", "l": "RUNS AN OVER", "c": "gold"}, {"v": "417", "l": "THE LEAD", "c": "red"}]}),
    N("Our model: with a full ninety overs, New Zealand were about forty-three per cent to win, a draw fifty-seven, and India a fraction of one.", {"type": "bars", "head": {"t": "IF THE RAIN HADN'T COME", "sub": "DAY 5 · 90 OVERS · MODEL ESTIMATE"}, "max": 100, "dec": 0, "items": [{"label": "NEW ZEALAND WIN", "value": 43, "color": "gold"}, {"label": "DRAW", "value": 57, "color": "ink"}, {"label": "INDIA WIN", "value": 0, "color": "red"}]}),
    R("nz_ind_2nd_test_day5_result", "short", "The cost. India finish the draw", patch={"type": "bars", "head": {"t": "THE WTC TABLE", "sub": "AFTER THE DRAW · SOUTH AFRICA HAVE QUALIFIED"}, "max": 80, "dec": 2, "items": [{"label": "SOUTH AFRICA", "value": 77.78, "color": "ink"}, {"label": "AUSTRALIA", "value": 69.23, "color": "ink"}, {"label": "NEW ZEALAND", "value": 62.5, "color": "gold"}, {"label": "INDIA", "value": 48.72, "color": "red"}]}, chapter="The WTC cost"),
    N("A win would have lifted India to fifty-four per cent, and New Zealand to seventy-one. The draw cost each of them eight points.", {"type": "stats", "head": {"t": "WHAT A WIN WAS WORTH", "sub": "WTC POINTS PERCENTAGE"}, "tiles": [{"v": "53.85%", "l": "INDIA, IF THEY HAD WON", "c": "gold"}, {"v": "70.83%", "l": "NEW ZEALAND, IF THEY HAD WON", "c": "ink"}, {"v": "8", "l": "POINTS A DRAW COST EACH", "c": "red"}]}),
    R("nz_ind_2nd_test_day5_result", "short", "India's road: five Tests at home against Australia"),
    R("nz_ind_2nd_test_day5_result", "short", "And the second final place?", chapter="What next"),
    R("nz_ind_2nd_test_day5_result", "short", "Was a draw fair?"),
    dict(YT_CTA, vo="Subscribe, and we'll break down the next series the same way."),
]
for it in long:
    if it["scene"].get("chapter"): it["chapter"] = it["scene"].pop("chapter")
SRC = ["Both Tests (NZ v IND, Basin Reserve, Wellington, 19-23 November 2026; Hagley Oval, Christchurch, 27 November-1 December 2026): the channel owner's ESPNcricinfo exports of matches 1539442 and 1539443 (scorecards, partnerships, fall of wickets, ball-by-ball). Series totals are summed from the seven scorecards (2,386 runs, 50 wickets, 47.72 a wicket); leaders are summed across both Tests.",
       "World Test Championship 2025-27 table after the draw (ICC table as published by ESPNcricinfo): South Africa 77.78%, Australia 69.23%, New Zealand 62.50%, India 48.72%. The win, draw and final-qualification chances are our own simulation (analysis/nz2_wtc.py, analysis/nz2_day4.py), shown as model estimates.",
       "Earlier day-by-day analyses and their sources (Wellington days 1-5, Christchurch days 1, 3, 4 and 5): analysis/nz_day*.py, nz2_day*.py. Photographs: the channel owner's licensed images."]
TAGS = ["India vs New Zealand", "India vs New Zealand Test series", "IND vs NZ Tests", "New Zealand vs India Test series 2026", "Basin Reserve", "Hagley Oval", "KL Rahul", "Dhruv Jurel", "Rachin Ravindra", "Henry Nicholls", "Jasprit Bumrah", "Akash Deep", "World Test Championship", "WTC 2027 final", "cricket analysis", "The Third Man"]
DL = ("India vs New Zealand, Test series analysis (Wellington and Christchurch, November-December 2026): two draws, 2,386 runs, 50 wickets and five hundreds. How India nearly won in Wellington and New Zealand nearly won in Christchurch, the batters and bowlers of the series, the pitches, the bold declaration, 58 minutes of rain on the last day, and what the 0-0 costs India and New Zealand in the World Test Championship.\n\n"
      "CHAPTERS are listed below. YOUR CALL: was a draw fair? Comment 1 yes, 2 New Zealand were better, 3 India were better.\n\nMethod: scorecards and ball-by-ball for both Tests; the win and final-qualification percentages are our own model estimates.\n\n#INDvNZ #IndiaVsNewZealand #WTC #TestCricket")
spec = {"slug": "nz_ind_series_review_long", "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "replay", "tag": "THE REPLAY ROOM", "tagsub": "NZ V IND · TEST SERIES REVIEW",
        "files": {"long": "x", "short": "_unused"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "thumb": {"kicker": "NZ V IND · TEST SERIES", "lines": [{"t": "TWO DRAWS."}, {"t": "NO RESULT.", "c": "gold"}], "hero": "0-0", "herosize": 420}, "sources": SRC, "long": long,
        "yt": {"long": {"title": "India vs New Zealand - Test Series Analysis | Two Draws, Fifty Wickets and 58 Minutes of Rain", "description": DL, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/nz_ind_series_review_long.json", "w"), ensure_ascii=False, indent=1)
reuse = sum(1 for it in long if any(it["vo"] == x["vo"] for s in SP.values() for f in ("short", "long") for x in s.get(f, [])))
print("long words", sum(len(s["vo"].split()) for s in long), "scenes", len(long), "reused paragraphs", reuse, "| chars new", sum(len(s["vo"]) for s in long if not any(s["vo"] == x["vo"] for sp in SP.values() for f in ("short", "long") for x in sp.get(f, []))), "|", voice_lint.check_spec(spec, ("long",)) or "lint clean")

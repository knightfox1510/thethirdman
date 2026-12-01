"""Writes specs/gambhir_reality_check.json: Data Stories Ep 17, 'Gambhir's Test record: the reality check' (VERTICAL Instagram reel, ~2:45).
Press-conference clips (owner-confirmed rights, cropped to remove all logos/credits) are pre-cut into out/gambhir_clips/ and pre-seeded into the narration cache so the clip's own audio plays.
Storyboard: docs/GAMBHIR_REALITY_CHECK.md + docs/storyboards/gambhir_reality_storyboard.html. Numbers asserted below from the owner's Cricinfo captain table and series list. No source named, no hedge.   python3 make_gambhir_reality.py"""
import json, os, sys, subprocess, hashlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from variants import YT_CTA
SRC = "/root/.claude/uploads/0e6d8023-8d7b-5fe3-9abc-6751d93064e2/1461a0f3-taJGukcV1C72-Zkh.mp4"
SLUG = "gambhir_reality_check"
# ---- data (captain table pasted by the owner; series list data/reference/india_test_series_cricinfo_2026-12-01.json)
CAP = {"Kohli": (68, 40, 17, 11), "Dhoni": (60, 27, 18, 15), "Ganguly": (49, 21, 13, 15), "Rohit": (24, 12, 9, 3), "Gill": (13, 6, 3, 4), "Dravid": (25, 8, 6, 11), "Azharuddin": (47, 14, 14, 19)}
for k, (m, w, l, d) in CAP.items(): assert m == w + l + d, k
pct = lambda a, b: round(100 * a / b, 1)
assert (pct(40, 68), pct(12, 24), pct(27, 60), pct(21, 49), pct(6, 13)) == (58.8, 50.0, 45.0, 42.9, 46.2)
assert (round(40 / 17, 2), round(21 / 13, 2), round(27 / 18, 2)) == (2.35, 1.62, 1.5)           # table prints 1.610 for Ganguly (rounded from 1.615): say one point six two
assert (pct(11, 68), pct(15, 60), pct(15, 49)) == (16.2, 25.0, 30.6)
COACH = {"Kumble": (17, 12, 1, 4), "Shastri": (43, 25, 13, 5), "Dravid": (24, 14, 7, 3), "Gambhir": (24, 9, 10, 5)}
for k, (m, w, l, d) in COACH.items(): assert m == w + l + d, k
assert (pct(12, 17), pct(25, 43), pct(14, 24), pct(9, 24)) == (70.6, 58.1, 58.3, 37.5) and 14 - 9 == 5
R = json.load(open("data/reference/india_test_series_cricinfo_2026-12-01.json")); N = [r["name"] for r in R]
ix = lambda s: [i for i, x in enumerate(N) if s in x][0]
nz = [r for r in R if "India in New Zealand" in r["name"]]
assert (len(nz), sum(r["winner"] == "India" for r in nz), sum(r["winner"] == "drawn" for r in nz), sum(r["winner"] not in ("India", "drawn") for r in nz)) == (11, 2, 3, 6)
assert [r["season"] for r in nz if r["winner"] == "India"] == ["1967/68", "2008/09"] and [r["season"] for r in nz if r["winner"] == "drawn"] == ["1975/76", "1993/94", "2026/27"]
eng_draws = [r["season"] for r in R if ("India in England" in r["name"] or "(India in England)" in r["name"]) and r["winner"] == "drawn"]
assert eng_draws == ["2002", "2021-2022", "2025"]
K = R[ix("(India in Australia), 2014/15"):ix("Pataudi Trophy (India in England), 2021-2022") + 1]
home = [r for r in K if r["where"] == "home"]; away = [r for r in K if r["where"] == "away"]
assert (len(home), sum(r["winner"] == "India" for r in home)) == (13, 13)
assert (len(away), sum(r["winner"] == "India" for r in away), sum(r["winner"] not in ("India", "drawn") for r in away)) == (13, 6, 5)
big = [r for r in K if r["winner"] == "India" and r["w_wins"] - r["l_wins"] >= 3]; assert len(big) == 5 and len(K) == 27 and [r["where"] for r in big].count("away") == 1
D = R[ix("Border-Gavaskar Trophy (Australia in India), 2008/09"):ix("Pataudi Trophy (India in England), 2014") + 1]
assert (len(D), sum(r["w_wins"] - r["l_wins"] >= 3 and r["winner"] == "India" for r in D), len([r for r in D if r["where"] == "home"]), sum(r["winner"] == "India" for r in D if r["where"] == "home")) == (21, 1, 11, 9)
G = R[ix("Bangladesh in India Test Series, 2024/25"):]; assert (len(G), sum(r["winner"] == "India" for r in G), sum(r["winner"] not in ("India", "drawn") for r in G)) == (9, 4, 3)
assert 5 + 4 == 9 and 10 - 5 == 5 and round(100 * 76 / 156, 2) == 48.72
# ---- clips: (start, end, text)
CLIPS = [(0.0, 8.3, "So-called great captains have come here and I've lost the series, and a young captain has come here and dominated most of the sessions in these two Test matches."),
         (16.2, 22.4, "People talk that this Test team is struggling. That is the kind of narrative people want to create."),
         (28.85, 34.7, "Tell me how many captains in the past have gone to England and come to New Zealand and drawn a series?")]
CD = "out/gambhir_clips"; FPS = 30
def cut(k, t0, t1):
    d = f"{CD}/c{k}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", SRC, "-vf", f"crop=600:702:690:75,scale=760:890,fps={FPS}", "-q:v", "3", f"{d}/f%04d.jpg"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", SRC, "-ac", "1", "-ar", "44100", f"{d}/a.wav"], check=True)
    return len([f for f in os.listdir(d) if f.endswith(".jpg")])
def clip(k, kicker, tag, chip):
    t0, t1, q = CLIPS[k]; n = cut(k, t0, t1)
    return {"vo": q, "clip": k, "scene": {"type": "vclip", "kicker": kicker, "tag": tag, "frames": f"{CD}/c{k}", "n": n, "fps": FPS, "quote": '"' + q.replace("I've lost", "I've lost") + '"', "chip": chip}}
CTAG = "GAUTAM GAMBHIR · AFTER THE 0-0"
bar = lambda l, v, c="ink": {"label": l, "value": v, "color": c}
short = [
    clip(0, "THE PRESS CONFERENCE · 1 DEC 2026", CTAG, "HE NAMED NO ONE"),
    {"vo": "After a nil-nil series in New Zealand, गौतम गंभीर pointed at the so-called great captains, naming nobody. So we checked every captain India has had, and the coaches.",
     "scene": {"type": "stats", "head": {"t": "THE REALITY CHECK", "sub": "INDIA'S TEST CAPTAINS AND COACHES"}, "tiles": [{"v": "40", "l": "KOHLI'S WINS AS CAPTAIN", "c": "gold"}, {"v": "9-10-5", "l": "INDIA UNDER GAMBHIR · W-L-D", "c": "red"}, {"v": "24", "l": "TESTS AS HEAD COACH", "c": "ink"}]}},
    {"vo": "His claims, checked. One Test series win in New Zealand since nineteen seventy-six: true. Draws in England and New Zealand: true. Only शुभमन गिल has drawn both: true.",
     "scene": {"type": "list", "head": {"t": "HIS CLAIMS", "sub": "CHECKED"}, "items": [{"h": "ONE NZ SERIES WIN SINCE 1976", "d": "India won there in 2008/09", "c": "gold", "cue": "one"}, {"h": "DREW IN ENGLAND · 2025", "d": "2-2, Anderson-Tendulkar Trophy", "cue": "two"}, {"h": "DREW IN NEW ZEALAND · 2026/27", "d": "0-0, two Tests", "cue": "three"}]}},
    {"vo": "But India's eleven series in New Zealand: two wins, three draws, six defeats. A draw is their second-best result there.",
     "scene": {"type": "bars", "head": {"t": "INDIA IN NEW ZEALAND", "sub": "ELEVEN TEST SERIES"}, "max": 6, "dec": 0, "items": [bar("DEFEATS", 6, "red"), bar("DRAWS", 3, "gold"), bar("WINS", 2)]}},
    {"vo": "Every India Test captain. विराट कोहली: forty wins. महेंद्र सिंह धोनी, twenty-seven. सौरव गांगुली, twenty-one.",
     "scene": {"type": "bars", "head": {"t": "TEST WINS AS CAPTAIN", "sub": "INDIA'S TOP FIVE"}, "max": 40, "dec": 0, "items": [bar("KOHLI", 40, "gold"), bar("DHONI", 27), bar("GANGULY", 21), bar("AZHARUDDIN", 14), bar("ROHIT", 12)]}},
    {"vo": "Of the captains with twenty Tests or more, कोहली wins fifty-eight point eight per cent. रोहित शर्मा, fifty. धोनी, forty-five. गांगुली, forty-three.",
     "scene": {"type": "bars", "head": {"t": "TEST WIN % AS CAPTAIN", "sub": "20 TESTS OR MORE · GILL HAS 13"}, "max": 60, "dec": 1, "items": [bar("KOHLI", 58.8, "gold"), bar("ROHIT", 50.0), bar("GILL", 46.2, "red"), bar("DHONI", 45.0), bar("GANGULY", 42.9)]}},
    {"vo": "And he did it with fire. Only sixteen per cent of विराट कोहली's Tests were drawn. Under धोनी, twenty-five. For many fans, he brought the aggression and the passion back to Test cricket, the thing people say is missing today.",
     "scene": {"type": "bars", "head": {"t": "TESTS DRAWN", "sub": "SHARE OF EACH CAPTAIN'S TESTS"}, "max": 35, "dec": 1, "items": [bar("KOHLI", 16.2, "gold"), bar("DHONI", 25.0), bar("GANGULY", 30.6)]}},
    {"vo": "At home, India won every Test series in his years: thirteen out of thirteen. Under धोनी, nine out of eleven.",
     "scene": {"type": "stats", "head": {"t": "HOME SERIES", "sub": "THE KOHLI YEARS · 2014-2022"}, "tiles": [{"v": "13/13", "l": "SERIES WON AT HOME", "c": "gold"}, {"v": "9/11", "l": "THE DHONI YEARS", "c": "ink"}]}},
    {"vo": "Abroad, it was mixed: six series won, five lost, two drawn. Two wins in Australia, but defeats in South Africa, England and New Zealand.",
     "scene": {"type": "bars", "head": {"t": "AWAY SERIES", "sub": "THE KOHLI YEARS · 13 SERIES"}, "max": 6, "dec": 0, "items": [bar("WON", 6, "gold"), bar("LOST", 5, "red"), bar("DRAWN", 2)]}},
    {"vo": "Series won by three Tests or more: five in the कोहली years, one in धोनी's.",
     "scene": {"type": "stats", "head": {"t": "SERIES WON BY 3+ TESTS", "sub": "HOME AND AWAY"}, "tiles": [{"v": "5", "l": "KOHLI YEARS · OF 27 SERIES", "c": "gold"}, {"v": "1", "l": "DHONI YEARS · OF 21 SERIES", "c": "ink"}]}},
    {"vo": "Now the coaches. अनिल कुंबले, seventy per cent. रवि शास्त्री, fifty-eight. राहुल द्रविड़, fifty-eight. गौतम गंभीर, thirty-seven point five.",
     "scene": {"type": "bars", "head": {"t": "TEST WIN % BY HEAD COACH", "sub": "SINCE 2016"}, "max": 75, "dec": 1, "items": [bar("KUMBLE", 70.6), bar("DRAVID", 58.3), bar("SHASTRI", 58.1), bar("GAMBHIR", 37.5, "red")]}},
    {"vo": "Nine wins, ten defeats, five draws. In ten years, the only India Test coach to lose more than he has won.",
     "scene": {"type": "stats", "head": {"t": "UNDER GAMBHIR", "sub": "24 TESTS · JULY 2024 ON"}, "tiles": [{"v": "9", "l": "WINS", "c": "gold"}, {"v": "10", "l": "DEFEATS", "c": "red"}, {"v": "5", "l": "DRAWS", "c": "ink"}]}},
    clip(1, "HIS ANSWER", CTAG, "9 WINS · 10 DEFEATS · 5 DRAWS"),
    {"vo": "The home fortress cracked: New Zealand, nought-three, South Africa, nought-two. Five wins in ten home Tests.",
     "scene": {"type": "stats", "head": {"t": "HOME AND AWAY", "sub": "UNDER GAMBHIR"}, "tiles": [{"v": "5/10", "l": "HOME TESTS WON", "c": "ink"}, {"v": "4/14", "l": "AWAY TESTS WON", "c": "red"}, {"v": "2", "l": "HOME SERIES LOST", "c": "gold"}]}},
    {"vo": "India are fourth in the Test Championship, on forty-eight point seven two per cent. Even a five-nil sweep of Australia leaves the final in doubt.",
     "scene": {"type": "stats", "head": {"t": "WORLD TEST CHAMPIONSHIP", "sub": "2025-27 · INDIA"}, "tiles": [{"v": "4TH", "l": "ON THE TABLE", "c": "red"}, {"v": "5-4-4", "l": "13 TESTS · W-L-D", "c": "ink"}, {"v": "48.72%", "l": "POINTS PERCENTAGE", "c": "gold"}]}},
    clip(2, "THE QUESTION", CTAG, "DRAWN BOTH: SHUBMAN GILL"),
    {"vo": "Is he right? On the draws, yes. On the record, the struggle is real. विराट कोहली's India played to win. Harsh, or fair?",
     "scene": {"type": "statement", "kicker": "THE VERDICT", "lines": [{"t": "HALF TRUE."}, {"t": "THE RECORD DECIDES.", "c": "gold"}], "sub": "Draws: fair. Test wins under Gambhir: 9 in 24."}},
    dict(YT_CTA, vo="Subscribe, and we'll check the next claim the same way."),
]
SRCS = ["Captains' Test records (matches, won, lost, draw) and the list of India's Test series results: the channel owner's ESPNcricinfo captures (1 December 2026). Head coaches' Test records and the 2025-27 World Test Championship table: the same list, with Business Standard (1 December 2026) and the ICC table. Series home/away splits, 'series won by three Tests or more' and the Kohli-era and Dhoni-era series windows are our own counts from the series list (data/reference/india_test_series_cricinfo_2026-12-01.json, analysis/gambhir_reality.py).",
        "Press conference clip: the channel owner's file (rights confirmed by the owner); cropped to the speaker, quotations as spoken. Gambhir named no one in the quoted remarks.",
        "Not tested here: 'dominated most of the sessions'."]
TAGS = ["Gautam Gambhir", "Virat Kohli", "India Test captains", "India Test coach", "Gambhir press conference", "India vs New Zealand", "India Test record", "Test cricket", "World Test Championship", "cricket analysis", "The Third Man"]
DS = "Gautam Gambhir's 'so-called great captains' remark checked against the Test record: every India Test captain, Virat Kohli's win rate and appetite for a result, home and away series, the head coaches since 2016 and India's World Test Championship position. #GautamGambhir #ViratKohli #TestCricket"
spec = {"slug": SLUG, "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "data", "tag": "DATA STORIES", "tagsub": "GAMBHIR · THE REALITY CHECK",
        "files": {"long": "_unused", "short": "x"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "ig_cover": {"lines": [{"t": "THE REALITY"}, {"t": "CHECK", "c": "gold"}], "sub": "GAMBHIR V THE RECORD", "hero": "9-10-5"},
        "thumb": {"kicker": "GAMBHIR · TEST RECORD", "lines": [{"t": "THE REALITY"}, {"t": "CHECK", "c": "gold"}], "hero": "9-10-5", "herosize": 240},
        "sources": SRCS, "short": short, "yt": {"short": {"title": "Gambhir's Test Record: The Reality Check | India vs New Zealand #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open(f"specs/{SLUG}.json", "w"), ensure_ascii=False, indent=1)
# ---- pre-seed the clips' own audio into the narration cache
import engine
od = f"out/{SLUG}/short/vo"; os.makedirs(od, exist_ok=True)
old = json.load(open(f"{od}/meta.json")) if os.path.exists(f"{od}/meta.json") else []
for i, e in enumerate(spec["short"]):
    if "clip" not in e: continue
    k = e["clip"]; t0, t1, _ = CLIPS[k]; dur = t1 - t0; ws = e["vo"].split()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{CD}/c{k}/a.wav", "-b:a", "192k", f"{od}/p{i}.mp3"], check=True)
    shutil.copyfile(f"{CD}/c{k}/a.wav", f"{od}/b{i}.wav")
    words = [{"w": w, "s": dur * j / len(ws), "e": dur * (j + 1) / len(ws)} for j, w in enumerate(ws)]
    m = {"hash": hashlib.md5((e["vo"] + engine.VOICE + str(engine.TEMPO["short"])).encode()).hexdigest(), "dur": dur, "words": words, "bv": engine.BREATH_V, "words_raw": words, "dur_raw": dur}
    while len(old) <= i: old.append({})
    old[i] = m
json.dump(old, open(f"{od}/meta.json", "w"), ensure_ascii=False)
print("words", sum(len(s["vo"].split()) for s in short if "clip" not in s), "| lint:", voice_lint.check_spec(spec, ("short",)) or "clean")

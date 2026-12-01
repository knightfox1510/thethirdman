"""Writes specs/gambhir_coaches_check.json: Data Stories Ep 18, 'Gambhir against every India Test coach since 2016' (coaches-only version) (VERTICAL Instagram reel, ~2:45).
Press-conference clips (owner-confirmed rights, cropped to remove all logos/credits) are pre-cut into out/gambhir_clips/ and pre-seeded into the narration cache so the clip's own audio plays.
Storyboard: docs/GAMBHIR_REALITY_CHECK.md + docs/storyboards/gambhir_reality_storyboard.html. Numbers asserted below from the owner's Cricinfo captain table and series list. No source named, no hedge.   python3 make_gambhir_reality.py"""
import json, os, sys, subprocess, hashlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from variants import YT_CTA
SRC = "/root/.claude/uploads/0e6d8023-8d7b-5fe3-9abc-6751d93064e2/1461a0f3-taJGukcV1C72-Zkh.mp4"
SLUG = "gambhir_coaches_check"
# ---- data: head-coach Test records (owner's table; home/away splits as supplied, Kumble and Gambhir re-derived from the series list)
COACH = {"Kumble": (17, 12, 1, 4), "Shastri": (43, 25, 13, 5), "Dravid": (24, 14, 7, 3), "Gambhir": (24, 9, 10, 5)}
for k, (m, w, l, d) in COACH.items(): assert m == w + l + d, k
pct = lambda a, b: round(100 * a / b, 1)
assert [pct(c[1], c[0]) for c in COACH.values()] == [70.6, 58.1, 58.3, 37.5] and [pct(c[2], c[0]) for c in COACH.values()] == [5.9, 30.2, 29.2, 41.7]
HOME = {"Kumble": (13, 10), "Shastri": (15, 12), "Dravid": (13, 9), "Gambhir": (10, 5)}; AWAY = {"Kumble": (4, 2), "Shastri": (27, 13), "Dravid": (10, 5), "Gambhir": (14, 4)}
assert [pct(w, t) for t, w in HOME.values()] == [76.9, 80.0, 69.2, 50.0] and [pct(w, t) for t, w in AWAY.values()] == [50.0, 48.1, 50.0, 28.6]
for k in COACH: assert HOME[k][0] + AWAY[k][0] + (1 if k in ("Shastri", "Dravid") else 0) == COACH[k][0], k     # the WTC finals were neutral-venue Tests
R = json.load(open("data/reference/india_test_series_cricinfo_2026-12-01.json")); N = [r["name"] for r in R]
ix = lambda s: [i for i, x in enumerate(N) if s in x][0]
S = R[ix("India in West Indies Test Series, 2016"):ix("Anthony de Mello Trophy (England in India), 2023/24") + 1]; hs = [r for r in S if r["where"] == "home"]
assert (len(hs), sum(r["winner"] == "India" for r in hs)) == (14, 14)               # every home series 2016-2024 won
K = R[ix("India in West Indies Test Series, 2016"):ix("Border-Gavaskar Trophy (Australia in India), 2016/17") + 1]
assert [sum(r["tests"] for r in K if r["where"] == w) for w in ("home", "away")] == [13, 4]
G = R[ix("Bangladesh in India Test Series, 2024/25"):]; gh = [r for r in G if r["where"] == "home"]
assert [r["season"] for r in gh if r["winner"] not in ("India", "drawn")] == ["2024/25", "2025/26"] and sum(r["tests"] for r in gh) == 10 and sum(r["w_wins"] for r in gh if r["winner"] == "India") == 5
assert [pct(c[3], c[0]) for c in COACH.values()] == [23.5, 11.6, 12.5, 20.8] and 6 + 3 + 4 == 13 and round(100 * 76 / 156, 2) == 48.72
CLIPS = [None, (16.2, 22.4, "People talk that this Test team is struggling. That is the kind of narrative people want to create."),
         (28.85, 34.7, "Tell me how many captains in the past have gone to England and come to New Zealand and drawn a series?")]
CD = "out/gambhir_clips"; FPS = 30
def cut(k, t0, t1):
    d = f"{CD}/c{k}"; shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", SRC, "-vf", f"crop=600:702:690:75,scale=760:890,fps={FPS}", "-q:v", "3", f"{d}/f%04d.jpg"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0), "-i", SRC, "-ac", "1", "-ar", "44100", f"{d}/a.wav"], check=True)
    return len([f for f in os.listdir(d) if f.endswith(".jpg")])
def clip(k, kicker, tag, chip):
    t0, t1, q = CLIPS[k]; n = cut(k, t0, t1)
    return {"vo": q, "clip": k, "scene": {"type": "vclip", "kicker": kicker, "tag": tag, "frames": f"{CD}/c{k}", "n": n, "fps": FPS, "quote": '"' + q + '"', "chip": chip}}
CTAG = "GAUTAM GAMBHIR · AFTER THE 0-0"
bar = lambda l, v, c="ink": {"label": l, "value": v, "color": c}
short = [
    clip(1, "THE NARRATIVE", CTAG, "IS THE TEST TEAM STRUGGLING?"),
    {"vo": "Is it? Nine wins, ten defeats, five draws: twenty-four Tests under गौतम गंभीर. We put him next to every India Test coach since twenty sixteen.",
     "scene": {"type": "stats", "head": {"t": "UNDER GAMBHIR", "sub": "24 TESTS · JULY 2024 ON"}, "tiles": [{"v": "9", "l": "WINS", "c": "gold"}, {"v": "10", "l": "DEFEATS", "c": "red"}, {"v": "5", "l": "DRAWS", "c": "ink"}]}},
    {"vo": "Win rate. अनिल कुंबले, seventy per cent. राहुल द्रविड़, fifty-eight. रवि शास्त्री, fifty-eight. गंभीर, thirty-seven point five.",
     "scene": {"type": "bars", "head": {"t": "TEST WIN % BY HEAD COACH", "sub": "SINCE 2016"}, "max": 75, "dec": 1, "items": [bar("KUMBLE", 70.6), bar("DRAVID", 58.3), bar("SHASTRI", 58.1), bar("GAMBHIR", 37.5, "red")]}},
    {"vo": "Defeats. One in seventeen for कुंबले. Thirteen in forty-three for शास्त्री. Seven in twenty-four for द्रविड़. And ten in twenty-four for गंभीर: forty-two per cent of his Tests.",
     "scene": {"type": "bars", "head": {"t": "TESTS LOST", "sub": "SHARE OF EACH COACH'S TESTS"}, "max": 45, "dec": 1, "items": [bar("KUMBLE", 5.9), bar("DRAVID", 29.2), bar("SHASTRI", 30.2), bar("GAMBHIR", 41.7, "red")]}},
    {"vo": "At home, the fortress. शास्त्री won eighty per cent of his home Tests. कुंबले, seventy-seven. द्रविड़, sixty-nine. गंभीर, fifty.",
     "scene": {"type": "bars", "head": {"t": "HOME TEST WIN %", "sub": "TESTS IN INDIA"}, "max": 85, "dec": 1, "items": [bar("SHASTRI", 80.0), bar("KUMBLE", 76.9), bar("DRAVID", 69.2), bar("GAMBHIR", 50.0, "red")]}},
    {"vo": "Away, the first three won about half. गंभीर: twenty-nine per cent. Four wins in fourteen Tests.",
     "scene": {"type": "bars", "head": {"t": "AWAY TEST WIN %", "sub": "KUMBLE: FOUR TESTS"}, "max": 60, "dec": 1, "items": [bar("KUMBLE", 50.0), bar("DRAVID", 50.0), bar("SHASTRI", 48.1), bar("GAMBHIR", 28.6, "red")]}},
    {"vo": "The mindset was different. रवि शास्त्री's idea: take twenty wickets, whatever the pitch. And विराट कोहली's India gave the opposition no rest. Five draws in forty-three Tests under शास्त्री: twelve per cent. Under गंभीर, five in twenty-four: twenty-one.",
     "scene": {"type": "bars", "head": {"t": "TESTS DRAWN", "sub": "TWENTY WICKETS, WHATEVER THE PITCH"}, "max": 25, "dec": 1, "items": [bar("SHASTRI", 11.6, "gold"), bar("DRAVID", 12.5), bar("GAMBHIR", 20.8, "red"), bar("KUMBLE", 23.5)]}},
    {"vo": "From twenty sixteen to twenty twenty-four, India won every home Test series: fourteen out of fourteen. Under गंभीर, they have lost two: New Zealand, nought-three, and South Africa, nought-two.",
     "scene": {"type": "stats", "head": {"t": "HOME SERIES", "sub": "2016-2024 · THEN UNDER GAMBHIR"}, "tiles": [{"v": "14/14", "l": "WON · KUMBLE TO DRAVID", "c": "gold"}, {"v": "2", "l": "LOST UNDER GAMBHIR", "c": "red"}]}},
    {"vo": "His defence is an inexperienced side. But the nought-three defeat at home in twenty twenty-four came with रोहित शर्मा, विराट कोहली and रविचंद्रन अश्विन all in the team.",
     "scene": {"type": "statement", "kicker": "THE 'INEXPERIENCED SIDE' DEFENCE", "lines": [{"t": "0-3 AT HOME."}, {"t": "ROHIT, KOHLI, ASHWIN PLAYED.", "c": "gold"}], "sub": "New Zealand in India, 2024/25"}},
    {"vo": "Under शास्त्री and द्रविड़, India reached the first two Test Championship finals. Under गंभीर, India missed the last one. Now they are fourth: five wins, four defeats, four draws.",
     "scene": {"type": "stats", "head": {"t": "WORLD TEST CHAMPIONSHIP", "sub": "INDIA'S FINALS AND NOW"}, "tiles": [{"v": "2021 · 2023", "l": "FINALS REACHED · SHASTRI, DRAVID", "c": "gold"}, {"v": "4TH", "l": "2025-27 TABLE · 48.72%", "c": "red"}]}},
    {"vo": "Credit where it is due. Under शुभमन गिल: six wins, three defeats, four draws, and drawn series away in England and New Zealand. And in white-ball cricket, the Champions Trophy and the Asia Cup in twenty twenty-five.",
     "scene": {"type": "stats", "head": {"t": "CREDIT WHERE DUE", "sub": "UNDER CAPTAIN SHUBMAN GILL"}, "tiles": [{"v": "6-3-4", "l": "13 TESTS · W-L-D", "c": "gold"}, {"v": "2-2 · 0-0", "l": "ENGLAND AND NEW ZEALAND, AWAY", "c": "ink"}]}},
    clip(2, "THE QUESTION", CTAG, "FAIR QUESTION · DRAWN BOTH: SHUBMAN GILL"),
    {"vo": "So, the lowest Test win rate of any India head coach since twenty sixteen. Should India split the coaching, one for white ball, one for Tests? Comment yes, or no.",
     "scene": {"type": "statement", "kicker": "THE VERDICT", "lines": [{"t": "LOWEST TEST WIN RATE"}, {"t": "SINCE 2016.", "c": "gold"}], "sub": "Split the coaching? Yes or no."}},
    dict(YT_CTA, vo="Subscribe, and we'll check the next claim the same way."),
]
SRCS = ["Head coaches' Test records (matches, won, lost, drawn) and home/away splits: the 1 December 2026 coverage supplied by the channel owner (Business Standard, Cricinfo), cross-checked with the owner's ESPNcricinfo list of India's Test series results; Kumble's and Gambhir's home/away Tests and the 14-of-14 home series 2016-2024 are our own counts from that list (data/reference/india_test_series_cricinfo_2026-12-01.json). Shastri's and Dravid's home/away splits are as supplied and need a second source.",
        "2025-27 World Test Championship table: ICC table (India 76 points from 13 Tests, 48.72%, fourth). WTC finals reached in 2021 and 2023: ICC. Champions Trophy and Asia Cup 2025: ICC and ACC.",
        "Press conference clips: the channel owner's file (rights confirmed by the owner); cropped to the speaker, quotations as spoken. 'Rohit, Kohli and Ashwin played' in the 2024 New Zealand series: scorecards (need a second source before upload)."]
TAGS = ["Gautam Gambhir", "India Test coach", "Gambhir Test record", "India head coach", "Rahul Dravid", "Ravi Shastri", "Anil Kumble", "World Test Championship", "India vs New Zealand", "Test cricket", "cricket analysis", "The Third Man"]
DS = "Gautam Gambhir's Test record next to Anil Kumble, Ravi Shastri and Rahul Dravid: win and loss rates, home and away, home series, the World Test Championship, and the 'inexperienced side' defence. #GautamGambhir #TestCricket #WTC"
spec = {"slug": SLUG, "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "data", "tag": "DATA STORIES", "tagsub": "GAMBHIR · THE COACHES",
        "files": {"long": "_unused", "short": "x"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "ig_cover": {"lines": [{"t": "GAMBHIR VS EVERY"}, {"t": "TEST COACH", "c": "gold"}], "sub": "SINCE 2016", "hero": "37.5%"},
        "thumb": {"kicker": "INDIA'S TEST COACHES", "lines": [{"t": "GAMBHIR VS EVERY"}, {"t": "TEST COACH", "c": "gold"}], "hero": "37.5%", "herosize": 240},
        "sources": SRCS, "short": short, "yt": {"short": {"title": "Gambhir vs Every India Test Coach Since 2016 | India vs New Zealand #Shorts", "description": DS, "tags": TAGS}}}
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

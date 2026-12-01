"""Writes specs/gambhir_reality_long.json: Data Stories Ep 19, the full Gambhir reality check (YouTube long, landscape). Combines the two Instagram reels' paragraphs (identical text, so the narration audio is re-used and re-timed, no credits) with three new connecting paragraphs.   python3 make_gambhir_long.py"""
import json, os, sys, copy, subprocess, hashlib, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from variants import YT_CTA
A = json.load(open("specs/gambhir_reality_check.json"))["short"]; B = json.load(open("specs/gambhir_coaches_check.json"))["short"]
R = json.load(open("data/reference/india_test_series_cricinfo_2026-12-01.json")); N_ = [r["name"] for r in R]
G = R[[i for i, x in enumerate(N_) if "Bangladesh in India Test Series, 2024/25" in x][0]:]
assert (len(G), sum(r["winner"] == "India" for r in G), sum(r["winner"] not in ("India", "drawn") for r in G), sum(r["winner"] == "drawn" for r in G)) == (9, 4, 3, 2)
assert round(100 * 40 / 68, 1) == 58.8 and round(100 * 9 / 24, 1) == 37.5
SRC = "/root/.claude/uploads/0e6d8023-8d7b-5fe3-9abc-6751d93064e2/1461a0f3-taJGukcV1C72-Zkh.mp4"
def pick(L, prefix, chapter=None):
    m = [e for e in L if e["vo"].startswith(prefix)]; assert len(m) == 1, prefix
    e = copy.deepcopy(m[0])
    if chapter: e["chapter"] = chapter
    return e
def new(vo, scene, chapter=None):
    e = {"vo": vo, "scene": scene}
    if chapter: e["chapter"] = chapter
    return e
long = [
    new("Gautam Gambhir, the press conference, and the argument that followed. Here is the full check: his claims, every captain India has had, every head coach since twenty sixteen.",
        {"type": "statement", "kicker": "GAMBHIR · THE REALITY CHECK", "lines": [{"t": "THE CLAIMS."}, {"t": "THE RECORD.", "c": "gold"}], "sub": "India's Test captains and coaches"}, "The press conference"),
    pick(A, "So-called great captains"),
    pick(A, "After a nil-nil"),
    pick(A, "His claims, checked", "His claims"),
    pick(A, "But India's eleven series"),
    pick(A, "Every India Test captain", "Every captain"),
    pick(A, "Of the captains with twenty"),
    pick(A, "And he did it with fire"),
    pick(A, "At home, India won every Test series in his years"),
    pick(A, "Abroad, it was mixed"),
    pick(A, "Series won by three Tests"),
    pick(B, "People talk that this Test team", "The coaches"),
    pick(B, "Is it?"),
    pick(B, "Win rate."),
    pick(B, "Defeats."),
    pick(B, "At home, the fortress."),
    pick(B, "Away, the first three"),
    pick(B, "The mindset was different"),
    pick(B, "From twenty sixteen to twenty twenty-four"),
    new("Series by series under गौतम गंभीर: Bangladesh, two-nil. New Zealand, nought-three. Australia, one-three. England, two-all. West Indies, two-nil. South Africa, nought-two. Afghanistan, one-nil. Sri Lanka, one-nil. New Zealand, nought-nought. Four won, three lost, two drawn.",
        {"type": "stats", "head": {"t": "SERIES UNDER GAMBHIR", "sub": "JULY 2024 ON · NINE SERIES"}, "tiles": [{"v": "4", "l": "WON", "c": "gold"}, {"v": "3", "l": "LOST", "c": "red"}, {"v": "2", "l": "DRAWN", "c": "ink"}]}, "His tenure"),
    pick(B, "His defence is an inexperienced side"),
    pick(B, "Under शास्त्री and द्रविड़"),
    pick(B, "Credit where it is due"),
    new("So, the reality check in one line. विराट कोहली won fifty-eight point eight per cent of his Tests as captain. गौतम गंभीर has won thirty-seven point five per cent as coach. And India won every home series for eight years.",
        {"type": "stats", "head": {"t": "THE REALITY CHECK", "sub": "IN THREE NUMBERS"}, "tiles": [{"v": "58.8%", "l": "KOHLI'S TEST WINS AS CAPTAIN", "c": "gold"}, {"v": "37.5%", "l": "GAMBHIR'S TEST WINS AS COACH", "c": "red"}, {"v": "14/14", "l": "HOME SERIES WON · 2016-2024", "c": "ink"}]}, "The verdict"),
    pick(A, "Tell me how many captains"),
    pick(A, "Is he right?"),
    dict(YT_CTA, vo="Subscribe, and we'll check the next claim the same way."),
]
for e in long: e.pop("clip", None) if False else None
SRCS = list(dict.fromkeys(json.load(open("specs/gambhir_reality_check.json"))["sources"] + json.load(open("specs/gambhir_coaches_check.json"))["sources"]))
TAGS = ["Gautam Gambhir", "Virat Kohli", "India Test coach", "India Test captains", "Gambhir press conference", "Gambhir Test record", "India vs New Zealand", "Rahul Dravid", "Ravi Shastri", "Anil Kumble", "World Test Championship", "Test cricket", "cricket analysis", "The Third Man"]
DL = ("Gautam Gambhir's press conference after the 0-0 Test series in New Zealand, checked against the record. His claims about New Zealand and the drawn series, every India Test captain (Virat Kohli, MS Dhoni, Sourav Ganguly, Rohit Sharma, Shubman Gill), the head coaches since 2016 (Kumble, Shastri, Dravid, Gambhir), home and away, the World Test Championship, and the 'inexperienced side' defence.\\n\\n"
      "CHAPTERS are listed below. YOUR CALL: harsh or fair? Should India split the coaching between white-ball and Test cricket?\\n\\nMethod: captains' and coaches' Test records and India's Test series results; home and away splits and series windows are our own counts. 'Dominated most of the sessions' is not tested here.\\n\\n#GautamGambhir #ViratKohli #TestCricket #INDvNZ")
DL = DL.replace("\\n", "\n")
spec = {"slug": "gambhir_reality_long", "theme": "lab", "theme_long": "lab", "captions": "lab", "captions_long": False, "series": "data", "tag": "DATA STORIES", "tagsub": "GAMBHIR · THE REALITY CHECK",
        "files": {"long": "x", "short": "_unused"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "thumb": {"kicker": "GAMBHIR V THE RECORD", "lines": [{"t": "THE REALITY"}, {"t": "CHECK", "c": "gold"}], "hero": "9-10-5", "herosize": 330}, "sources": SRCS, "long": long,
        "yt": {"long": {"title": "India vs New Zealand - Test Series Reality Check | Gambhir vs Every Captain and Coach", "description": DL, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/gambhir_reality_long.json", "w"), ensure_ascii=False, indent=1)
# clip audio into the long narration cache (long tempo hash)
import engine
od = "out/gambhir_reality_long/long/vo"; os.makedirs(od, exist_ok=True)
old = json.load(open(f"{od}/meta.json")) if os.path.exists(f"{od}/meta.json") else []
CL = {"So-called great captains": (0, 8.3), "People talk that this Test team": (1, 6.2), "Tell me how many captains": (2, 5.85)}
for i, e in enumerate(spec["long"]):
    if e["scene"].get("type") != "vclip": continue
    k, dur = [v for p, v in CL.items() if e["vo"].startswith(p)][0]; cd = f"out/gambhir_clips/c{k}"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{cd}/a.wav", "-b:a", "192k", f"{od}/p{i}.mp3"], check=True); shutil.copyfile(f"{cd}/a.wav", f"{od}/b{i}.wav")
    ws = e["vo"].split(); words = [{"w": w, "s": dur * j / len(ws), "e": dur * (j + 1) / len(ws)} for j, w in enumerate(ws)]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{cd}/a.wav"]))
    m = {"hash": hashlib.md5((e["vo"] + engine.VOICE + str(engine.TEMPO["long"])).encode()).hexdigest(), "dur": dur, "words": words, "bv": engine.BREATH_V, "words_raw": words, "dur_raw": dur}
    while len(old) <= i: old.append({})
    old[i] = m
json.dump(old, open(f"{od}/meta.json", "w"), ensure_ascii=False)
tot = sum(len(s["vo"].split()) for s in long); reused = sum(1 for s in long if any(s["vo"] == x["vo"] for x in A + B))
print("words", tot, "scenes", len(long), "reused paragraphs", reused, "| lint:", voice_lint.check_spec(spec, ("long",)) or "clean")

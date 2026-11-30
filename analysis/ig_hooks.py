"""Score the hook (first spoken sentence, and the YouTube title's hook part) of every Short we have built with the vendored hook scorer (tools/ig_skill/hookscore.py, MIT; the author's own test: it separates real hooks from deliberately bad ones, AUC 0.83, but barely
separates one creator's hits from misses, AUC 0.56), and compare with the views each Short has on YouTube (Data API). Correlation only: topic, age and audience size confound it.   python3 analysis/ig_hooks.py -> data/provenance/ig_hook_scores.json"""
import json, os, re, sys, glob, statistics
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [f"{R}/tools/ig_skill", f"{R}/publish", R]
import hookscore as HS, voice_lint
sm = voice_lint.show_map(); en = lambda s: " ".join(sm.get(w, w) for w in s.split())
log = json.load(open(f"{R}/publish/youtube_log.json")); ids = {}
for x in log:
    if x["fmt"] == "short": ids[x["slug"]] = x["video_id"]               # the latest upload per slug wins
stats = {}
try:
    from gauth import api
    vids = list(ids.values())
    for i in range(0, len(vids), 40):
        r = api("GET", "https://www.googleapis.com/youtube/v3/videos?part=statistics,snippet&id=" + ",".join(vids[i:i + 40]), "youtube")
        for it in r.get("items", []): stats[it["id"]] = (int(it["statistics"].get("viewCount", 0)), it["snippet"]["publishedAt"][:10])
except Exception as e: print("views unavailable:", type(e).__name__)
rows = []
for f in sorted(glob.glob(f"{R}/specs/*.json")):
    sp = json.load(open(f)); sh = sp.get("short")
    if not sh: continue
    vo = en(sh[0].get("vo", "")); first = re.split(r"(?<=[.!?])\s+", vo)[0].strip()
    t = ((sp.get("yt") or {}).get("short") or {}).get("title", ""); th = re.sub(r"#\w+", "", t).split("|")[0].strip()
    if not first: continue
    sc = sh[0].get("scene") or {}; hd = sc.get("head"); hd = hd.get("t") if isinstance(hd, dict) else (" ".join(hd) if isinstance(hd, list) else hd)
    lns = sc.get("lines", []); lns = " ".join((l.get("t", "") if isinstance(l, dict) else str(l)) for l in lns) if isinstance(lns, list) else ""
    osn = hd or sc.get("title") or lns or sc.get("kicker") or ""
    osn = osn.strip() if isinstance(osn, str) else ""; r3 = HS.run(osn.capitalize()) if osn else None
    r1 = HS.run(first); r2 = HS.run(th) if th else None
    v = stats.get(ids.get(sp["slug"], ""), (None, None))
    rows.append(dict(slug=sp["slug"], spoken=first, spoken_score=round(r1[1], 1), spoken_verdict=r1[2], spoken_flags=r1[3], onscreen=osn, onscreen_score=round(r3[1], 1) if r3 else None, title_hook=th, title_score=round(r2[1], 1) if r2 else None, views=v[0], published=v[1]))
json.dump(rows, open(f"{R}/data/provenance/ig_hook_scores.json", "w"), indent=1, ensure_ascii=False)
def rank(x): s = sorted(range(len(x)), key=lambda i: x[i]); r = [0] * len(x); [r.__setitem__(i, k) for k, i in enumerate(s)]; return r
def spearman(a, b):
    ra, rb = rank(a), rank(b); ma, mb = statistics.mean(ra), statistics.mean(rb)
    num = sum((p - ma) * (q - mb) for p, q in zip(ra, rb)); den = (sum((p - ma) ** 2 for p in ra) * sum((q - mb) ** 2 for q in rb)) ** .5
    return round(num / den, 2) if den else None
print(len(rows), "shorts scored;", sum(1 for r in rows if r["views"] is not None), "with views")
V = [r for r in rows if r["views"] is not None and r["published"] and r["published"] <= "2026-11-20"]       # at least 10 days old
print("rho spoken hook score vs views (n=%d):" % len(V), spearman([r["spoken_score"] for r in V], [r["views"] for r in V]), "| title hook:", spearman([r["title_score"] or 0 for r in V], [r["views"] for r in V]), "| on-screen hook:", spearman([r["onscreen_score"] or 0 for r in V], [r["views"] for r in V]))
print("verdicts:", {k: sum(1 for r in rows if r["spoken_verdict"] == k) for k in set(r["spoken_verdict"] for r in rows)}, "| mean spoken", round(statistics.mean(r["spoken_score"] for r in rows), 1))
for r in sorted(rows, key=lambda r: -r["spoken_score"])[:6] + sorted(rows, key=lambda r: r["spoken_score"])[:8]: print(f'{r["spoken_score"]:5} {str(r["views"]):>5} {r["slug"][:34]:34} {r["spoken"][:90]}')

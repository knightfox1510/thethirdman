"""Last-12-month men's T20I form (4 Dec 2025 - 3 Dec 2026) for every IPL 2027 pool player, from the Sportmonks cache (117 T20Is involving India, SL, SA, NZ, ENG, AUS, AFG, WI or ZIM).
Writes data/provenance/ipl2027_pool_t20i.json.   python3 analysis/ipl2027_pool_t20i.py"""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R); os.chdir(R)
import pandas as pd, stats
fx = json.load(open("data/provenance/t20i_12m_overseas_fixtures.json")); rows = []
for f in fx: rows += list(stats._rows(json.load(open(f"data/fx_{f[0]}.json")), "T20I", 0, {}))
df = stats._derive(pd.DataFrame(rows)); df = df[df.inning.isin(["S1", "S2"])]
P = json.load(open("data/provenance/ipl2027_pool_stats.json"))["pool"]; names = set(df.batter) | set(df.bowler)
import ipl2027_squads as S
byl = {}
for n in names: byl.setdefault(S.norm(n).split()[-1], []).append(n)

def strict_match(n, names, byl, norm):
    if n in names: return n
    pt = norm(n).split(); ci = [x for x in byl.get(pt[-1], [])]
    ok = []
    for x in ci:
        xt = norm(x).split()
        if xt[:-1] == pt[:-1]: ok.append(x); continue
        raw = x.split()[:-1]
        if raw and all(len(w) <= 3 and w.isupper() for w in raw) and "".join(w.lower() for w in raw) == "".join(w[0] for w in pt[:-1])[:len("".join(raw))]: ok.append(x); continue
        if len(pt) > 1 and xt[0] == pt[0]: ok.append(x)
    return ok[0] if len(ok) == 1 else None
def match(n): return strict_match(n, names, byl, S.norm)
lg = {}
for ph in ("powerplay", "middle", "death"):
    q = df[df.phase == ph]; lg[ph] = {"econ": round(q.team_runs.sum() / q.legal.sum() * 6, 2), "sr": round(q.bat_runs.sum() / q.legal.sum() * 100, 1)}
out = {"league": lg, "players": {}, "fixtures": len(fx)}
for p in P:
    m = match(p["name"])
    if not m: continue
    b = df[df.bowler == m]; a = df[(df.batter == m) & (df.legal == 1)]; o = {"sm": m, "matches": int(pd.concat([b.fixture, df[df.batter == m].fixture]).nunique()), "bowl": {}, "bat": {}}
    for ph in ("powerplay", "middle", "death"):
        q = b[b.phase == ph]; n = int(q.legal.sum())
        if n: o["bowl"][ph] = {"balls": n, "econ": round(float(q.team_runs.sum()) / n * 6, 2), "wkts": int(q.wicket.sum())}
        q = a[a.phase == ph]; n = int(q.legal.sum())
        if n: o["bat"][ph] = {"balls": n, "sr": round(float(q.bat_runs.sum()) / n * 100, 1)}
    if o["bowl"] or o["bat"]: out["players"][p["name"]] = o
json.dump(out, open("data/provenance/ipl2027_pool_t20i.json", "w"), indent=1); print(lg, len(out["players"]), "pool players with a T20I in the window")

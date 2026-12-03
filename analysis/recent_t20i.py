"""Recent T20I form for Hope, Mitchell, Jacobs from the Sportmonks cache (men's T20Is of New Zealand and West Indies, Jun 2025 - Nov 2026; fetched by the Hope/Mitchell reel work).
Innings table + windows. Writes data/provenance/recent_t20i_hope_mitchell.json.   python3 analysis/recent_t20i.py"""
import glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd, stats
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids = {o[0] for o in json.load(open("data/provenance/t20i_nz_wi_fixtures.json"))} if os.path.exists("data/provenance/t20i_nz_wi_fixtures.json") else None
rows = []
for fp in glob.glob(f"{R}/data/fx_*.json"):
    d = json.load(open(fp))
    if ids is not None and d["id"] not in ids: continue
    rows += list(stats._rows(d, "T20I", 0, {}))
df = stats._derive(pd.DataFrame(rows)); df = df[df.inning.isin(["S1", "S2"])]
out = {}
for key, name in (("hope", "Shai Hope"), ("mitchell", "Daryl Mitchell"), ("jacobs", "Bevon Jacobs")):
    b = df[df.batter == name]
    inn = b.groupby(["date", "fixture", "bowl_team"]).agg(runs=("bat_runs", "sum"), balls=("legal", "sum"), sixes=("six", "sum"), fours=("four", "sum")).reset_index().sort_values("date")
    outs = df[(df.out_id == b.batter_id.iloc[0]) & df.wicket].groupby("fixture").size() if len(b) else pd.Series(dtype=int)
    inn["out"] = inn.fixture.map(lambda f: bool(outs.get(f, 0)))
    def win(q): 
        r, bl = int(q.runs.sum()), int(q.balls.sum()); o = int(q.out.sum())
        return {"inns": len(q), "runs": r, "balls": bl, "sr": round(100 * r / bl, 1) if bl else None, "outs": o, "avg": round(r / o, 1) if o else None, "fifties": int((q.runs >= 50).sum()), "hundreds": int((q.runs >= 100).sum()), "ducks_u10": int((q.runs < 10).sum())}
    out[key] = {"name": name, "all": win(inn), "last12m": win(inn[inn.date >= "2025-12-04"]), "last10": win(inn.tail(10)), "since_oct2026": win(inn[inn.date >= "2026-09-01"]), "innings": inn.tail(14).to_dict("records")}
W0 = "2025-12-04"   # the last twelve months to 3 Dec 2026
def sr(q): return [int(len(q)), round(100 * q.bat_runs.sum() / len(q), 1) if len(q) else None]
for key in ("hope", "mitchell"):
    nm = out[key]["name"]; q = df[(df.batter == nm) & df.legal & (df.date >= W0)]; fx = set(q.fixture); allb = df[df.fixture.isin(fx) & df.legal & (df.date >= W0)]
    q = q.assign(spin=q.bowl_kind.str.contains("spin"))
    out[key]["split12m"] = {"all": sr(q), "baseline_same_matches": sr(allb), "powerplay": sr(q[q.phase == "powerplay"]), "middle": sr(q[q.phase == "middle"]), "death": sr(q[q.phase == "death"]), "pace": sr(q[~q.spin]), "spin": sr(q[q.spin]), "matches": len(fx)}
    print(key, out[key]["split12m"])
json.dump(out, open(f"{R}/data/provenance/recent_t20i_hope_mitchell.json", "w"), indent=1, default=str)
for k, v in out.items():
    print(k, "ALL", v["all"]); print("  12m", v["last12m"]); print("  last10", v["last10"]); print("  since Oct 2026", v["since_oct2026"])
    print("  last 10 innings:", [(r["date"][5:], r["bowl_team"][:3], r["runs"], r["balls"]) for r in v["innings"][-10:]])

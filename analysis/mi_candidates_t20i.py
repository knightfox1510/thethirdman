"""Last-12-month men's T20I form (4 Dec 2025 - 3 Dec 2026) for IPL 2027 auction candidates, from the Sportmonks cache.
Coverage: 117 men's T20Is involving SL, SA, NZ, ENG, AUS, AFG, WI or ZIM (fixture list in data/provenance/t20i_12m_overseas_fixtures.json).
Writes data/provenance/mi_candidates_t20i.json.   python3 analysis/mi_candidates_t20i.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd, stats
fx = json.load(open("data/provenance/t20i_12m_overseas_fixtures.json"))
rows = []
for f in fx: rows += list(stats._rows(json.load(open(f"data/fx_{f[0]}.json")), "T20I", 0, {}))
df = stats._derive(pd.DataFrame(rows)); df = df[df.inning.isin(["S1", "S2"])]
def bowl(n):
    s = df[df.bowler == n]; o = {"matches": int(s.fixture.nunique()), "last_date": str(s.date.max()) if len(s) else None}
    for k, q in (("all", s), ("since_jun26", s[s.date >= "2026-06-01"]), ("powerplay", s[s.phase == "powerplay"]), ("middle", s[s.phase == "middle"]), ("death", s[s.phase == "death"])):
        b = int(q.legal.sum()); o[k] = {"balls": b, "econ": round(float(q.team_runs.sum()) / b * 6, 2) if b else None, "wkts": int(q.wicket.sum())}
    return o
lg = df.groupby("phase").agg(r=("team_runs", "sum"), b=("legal", "sum")); lg["e"] = (lg.r / lg.b * 6).round(2)
N = ["Wanindu Hasaranga", "Matheesha Pathirana", "Anrich Nortje", "Gerald Coetzee", "Spencer Johnson", "Sonny Baker", "Mahli Beardman", "Adam Milne", "Duan Jansen", "Maheesh Theekshana", "Mujeeb Ur Rahman", "Rachin Ravindra", "Dunith Wellalage"]
out = {"league_econ": lg.e.to_dict(), "bowlers": {n: bowl(n) for n in N}, "no_t20i_in_window": ["Ben Stokes", "Trent Boult", "AM Ghazanfar", "Arab Gul"]}
json.dump(out, open("data/provenance/mi_candidates_t20i.json", "w"), indent=1)
print(out["league_econ"])

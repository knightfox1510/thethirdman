"""IPL 2027 auction 'who could go big' Short: for five names from the reported Rs 2 crore bracket, their pace/spin economy by phase in IPL 2025-26 vs the league (our Sportmonks ball-by-ball, super overs excluded),
and which franchises with a gap in that role hold the most purse. Purses/slots/gaps from data/provenance/ipl2027_needs.json. Writes data/provenance/ipl2027_big_bids.json.   python3 analysis/ipl2027_big_bids.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
from common import ipl
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
N = json.load(open(f"{R}/data/provenance/ipl2027_needs.json")); T = N["teams"]
df = ipl(); d = df[df.season >= 2025].copy(); d["pace"] = ~d.bowl_kind.astype(str).str.contains("spin", case=False, na=False); bowl = d[d.legal_bowl == 1]
POOL = {"Trent Boult": "Trent Boult", "Matheesha Pathirana": "Matheesha Pathirana", "Deepak Chahar": "Deepak Chahar", "Wanindu Hasaranga": "Wanindu Hasaranga", "Avesh Khan": "Avesh Khan"}
names = sorted(set(map(str, bowl.bowler.dropna())))
def find(n):
    c = [x for x in names if x == n] or [x for x in names if x.split()[-1] == n.split()[-1] and x[:1] == n[:1]]; return c[0] if len(c) == 1 else None
def econ(x): return round(6 * x.runs.sum() / len(x), 2) if len(x) else None
LG = {"pp": econ(bowl[(bowl.phase == "powerplay") & bowl.pace]), "death": econ(bowl[(bowl.phase == "death") & bowl.pace]), "spin_mid": econ(bowl[(bowl.phase == "middle") & ~bowl.pace])}
out = {"league": LG, "players": {}}
for n in POOL:
    f = find(n); b = bowl[bowl.bowler == f] if f else bowl.iloc[0:0]
    out["players"][n] = {"found": f, "balls": len(b), "wkts": int(((b.wicket == 1)).sum()), "econ": econ(b), "pp": [len(b[b.phase == "powerplay"]), econ(b[b.phase == "powerplay"])], "mid": [len(b[b.phase == "middle"]), econ(b[b.phase == "middle"])], "death": [len(b[b.phase == "death"]), econ(b[b.phase == "death"])], "seasons": sorted(map(int, b.season.unique()))}
def ceiling(t): return round(T[t]["purse_cr"] - 0.30 * (T[t]["slots"] - 1), 2)
out["ceiling"] = {t: ceiling(t) for t in T}
json.dump(out, open(f"{R}/data/provenance/ipl2027_big_bids.json", "w"), indent=1)
print(LG); [print(k, v) for k, v in out["players"].items()]; print(out["ceiling"])

# ---- batters (Part 2 folded in): strike rate by phase, IPL 2025-26, vs the league in the same phase
bat = d[d.legal == 1]; LGB = {ph: round(100 * bat[bat.phase == ph].bat_runs.sum() / len(bat[bat.phase == ph]), 2) for ph in ("powerplay", "middle", "death")}
bnames = sorted(set(map(str, df.batter.dropna())))
def bfind(n):
    c = [x for x in bnames if x == n] or [x for x in bnames if x.split()[-1] == n.split()[-1] and x[:1] == n[:1]]; return c[0] if len(c) == 1 else None
def sr(q): return [len(q), round(100 * q.bat_runs.sum() / len(q), 1) if len(q) else None, int(q.bat_runs.sum())]
OB = {"league": LGB, "players": {}}
for n in ("Ben Stokes", "Shahrukh Khan", "Pathum Nissanka", "Nitish Rana", "Shimron Hetmyer"):
    f = bfind(n); allb = df[df.batter == f] if f else df.iloc[0:0]; q = bat[bat.batter == f] if f else bat.iloc[0:0]
    OB["players"][n] = {"found": f, "last_season": int(allb.season.max()) if len(allb) else None, "pp": sr(q[q.phase == "powerplay"]), "mid": sr(q[q.phase == "middle"]), "death": sr(q[q.phase == "death"]), "all": sr(q)}
out["bat"] = OB
json.dump(out, open(f"{R}/data/provenance/ipl2027_big_bids.json", "w"), indent=1, default=float)
print("BAT league", LGB); [print(k, v) for k, v in OB["players"].items()]

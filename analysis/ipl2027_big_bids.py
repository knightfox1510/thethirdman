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

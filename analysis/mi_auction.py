"""Mumbai Indians IPL 2027 auction preview: numbers from the Sportmonks ball cache (IPL 2026 for MI's own season, 2024-26 for players).
Writes data/provenance/mi_auction.json.   python3 analysis/mi_auction.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
d = pd.read_pickle("data/ipl_balls.pkl"); d = d[d.inning.isin(["S1", "S2"])]
MI = "Mumbai Indians"; m = d[d.season == 2026]; out = {}
def rate(df, col):
    g = df.groupby([col, "phase"]).agg(r=("team_runs", "sum"), b=("legal", "sum")); g["e"] = g.r / g.b * 6; return g.e.unstack()
bw = rate(m, "bowl_team"); bt = rate(m, "bat_team")
out["bowl"] = {ph: {"mi": round(float(bw.loc[MI, ph]), 2), "rank": int(bw[ph].rank().loc[MI]), "lg": round(float(m[m.phase == ph].team_runs.sum() / m[m.phase == ph].legal.sum() * 6), 2)} for ph in ("powerplay", "middle", "death")}
out["bat"] = {ph: {"mi": round(float(bt.loc[MI, ph]), 2), "rank": int(bt[ph].rank(ascending=False).loc[MI])} for ph in ("powerplay", "middle", "death")}
GONE = {"Deepak Chahar", "AM Ghazanfar", "Hardik Pandya", "Trent Boult"}
mb = m[m.bowl_team == MI]; out["who"] = {}
for ph in ("powerplay", "death"):
    s = mb[mb.phase == ph]; tot = int(s.legal.sum()); g = s.groupby("bowler").agg(b=("legal", "sum"), r=("team_runs", "sum"), w=("wicket", "sum")).sort_values("b", ascending=False)
    out["who"][ph] = {"balls": tot, "rows": [{"n": n, "b": int(r.b), "e": round(r.r / r.b * 6, 2), "w": int(r.w), "gone": n in GONE} for n, r in g.head(8).iterrows()]}
out["balls_total"] = int(mb.legal.sum()); out["balls_gone"] = int(mb[mb.bowler.isin(GONE)].legal.sum())
out["balls_gone_pct"] = round(100 * out["balls_gone"] / out["balls_total"], 1)
sp = m[(m.legal == 1) & m.bowl_kind.isin(["off-spin", "leg-spin", "left-arm spin"])]; g = sp.groupby("bat_team").agg(r=("bat_runs", "sum"), b=("legal", "sum")); g["sr"] = g.r / g.b * 100
out["vs_spin"] = {"mi": round(float(g.sr.loc[MI]), 1), "rank": int(g.sr.rank(ascending=False).loc[MI]), "best": round(float(g.sr.max()), 1), "lg": round(float(sp.bat_runs.sum() / len(sp) * 100), 1)}
pc = m[(m.legal == 1) & m.bowl_kind.isin(["right-arm pace", "left-arm pace"])]; g = pc.groupby("bat_team").agg(r=("bat_runs", "sum"), b=("legal", "sum")); g["sr"] = g.r / g.b * 100
out["vs_pace"] = {"mi": round(float(g.sr.loc[MI]), 1), "rank": int(g.sr.rank(ascending=False).loc[MI]), "lg": round(float(pc.bat_runs.sum() / len(pc) * 100), 1)}
a = d[d.season >= 2024]; dd = {}
for n in ("Hardik Pandya", "Naman Dhir", "Tilak Varma"):
    q = a[(a.batter == n) & (a.legal == 1) & (a.phase == "death")]; dd[n] = [round(float(q.bat_runs.sum() / q.legal.sum() * 100), 1), int(q.legal.sum())]
out["death_sr"] = dd
def bowl(n, since=2024):
    s = a[a.bowler == n]; o = {}
    for ph in ("powerplay", "middle", "death"):
        p = s[s.phase == ph]; b = int(p.legal.sum()); o[ph] = [b, round(float(p.team_runs.sum()) / b * 6, 2) if b else None, int(p.wicket.sum())]
    return o
L = d[d.season >= 2024]; out["league_econ_2024_26"] = {ph: round(float(L[L.phase == ph].team_runs.sum() / L[L.phase == ph].legal.sum() * 6), 2) for ph in ("powerplay", "middle", "death")}
out["players"] = {n: bowl(n) for n in ("Jasprit Bumrah", "Arshdeep Singh", "Trent Boult", "Matheesha Pathirana", "Tushar Deshpande", "Deepak Chahar", "Gerald Coetzee", "Avesh Khan")}
h = d[d.bowler == "Wanindu Hasaranga"]; hh = {}
for ph in ("powerplay", "middle", "death"):
    p = h[h.phase == ph]; b = int(p.legal.sum()); hh[ph] = [b, round(float(p.team_runs.sum()) / b * 6, 2), int(p.wicket.sum())]
out["hasaranga_ipl_2021_25"] = hh; out["hasaranga_seasons"] = sorted(int(x) for x in h.season.unique())
st = d[d.batter == "Ben Stokes"]; sb = d[d.bowler == "Ben Stokes"]
out["stokes_ipl"] = {"bat_balls": int(st.legal.sum()), "bat_sr": round(float(st.bat_runs.sum() / st.legal.sum() * 100), 1), "bowl_balls": int(sb.legal.sum()), "bowl_econ": round(float(sb.team_runs.sum() / sb.legal.sum() * 6), 2), "wkts": int(sb.wicket.sum()), "last_season": int(max(st.season.max(), sb.season.max()))}
json.dump(out, open("data/provenance/mi_auction.json", "w"), indent=1); print(json.dumps(out)[:1500])

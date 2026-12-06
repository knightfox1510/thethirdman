"""Generic IPL 2027 auction-preview numbers for one franchise (generalises mi_auction.py). IPL 2026 for the team's own season, 2024-26 for players; Sportmonks cache, super overs excluded.
Departed = bowled/batted for the team in 2026 and not in data/ipl2027/squads.json for 2027 (name_map applied).
python3 analysis/team_auction.py LSG  -> data/provenance/<team>_auction.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pandas as pd
FULL = {"LSG": "Lucknow Super Giants", "MI": "Mumbai Indians", "KKR": "Kolkata Knight Riders", "SRH": "Sunrisers Hyderabad", "DC": "Delhi Capitals", "CSK": "Chennai Super Kings", "PBKS": "Punjab Kings", "GT": "Gujarat Titans", "RR": "Rajasthan Royals", "RCB": "Royal Challengers Bengaluru"}
code = sys.argv[1]; TEAM = FULL[code]
d = pd.read_pickle("data/ipl_balls.pkl"); d = d[d.inning.isin(["S1", "S2"])]; m = d[d.season == 2026]; out = {"team": code}
SQ = json.load(open("data/ipl2027/squads.json")); keep = set(SQ["teams"][code]); nm = SQ["name_map"]; keep |= {nm.get(x, x) for x in keep}
def rate(df, col):
    g = df.groupby([col, "phase"]).agg(r=("team_runs", "sum"), b=("legal", "sum")); g["e"] = g.r / g.b * 6; return g.e.unstack()
PH = ("powerplay", "middle", "death"); bw = rate(m, "bowl_team"); bt = rate(m, "bat_team")
out["bowl"] = {ph: {"mi": round(float(bw.loc[TEAM, ph]), 2), "rank": int(bw[ph].rank().loc[TEAM]), "lg": round(float(m[m.phase == ph].team_runs.sum() / m[m.phase == ph].legal.sum() * 6), 2)} for ph in PH}
out["bat"] = {ph: {"mi": round(float(bt.loc[TEAM, ph]), 2), "rank": int(bt[ph].rank(ascending=False).loc[TEAM])} for ph in PH}
mb = m[m.bowl_team == TEAM]; GONE = {n for n in mb.bowler.unique() if n not in keep}; out["gone"] = sorted(GONE); out["who"] = {}
for ph in ("powerplay", "death"):
    s = mb[mb.phase == ph]; tot = int(s.legal.sum()); g = s.groupby("bowler").agg(b=("legal", "sum"), r=("team_runs", "sum"), w=("wicket", "sum")).sort_values("b", ascending=False)
    out["who"][ph] = {"balls": tot, "rows": [{"n": n, "b": int(r.b), "e": round(r.r / r.b * 6, 2), "w": int(r.w), "gone": n in GONE} for n, r in g.head(8).iterrows()]}
    out["who"][ph]["gone_pct"] = round(100 * float(s[s.bowler.isin(GONE)].legal.sum()) / tot, 1)
out["balls_total"] = int(mb.legal.sum()); out["balls_gone"] = int(mb[mb.bowler.isin(GONE)].legal.sum()); out["balls_gone_pct"] = round(100 * out["balls_gone"] / out["balls_total"], 1)
def vs(kinds, col):
    sp = m[(m.legal == 1) & m.bowl_kind.isin(kinds)]; g = sp.groupby("bat_team").agg(r=("bat_runs", "sum"), b=("legal", "sum")); g["sr"] = g.r / g.b * 100
    return {"mi": round(float(g.sr.loc[TEAM]), 1), "rank": int(g.sr.rank(ascending=False).loc[TEAM]), "lg": round(float(sp.bat_runs.sum() / len(sp) * 100), 1)}
out["vs_spin"] = vs(["off-spin", "leg-spin", "left-arm spin"], 0); out["vs_pace"] = vs(["right-arm pace", "left-arm pace"], 0)
a = d[d.season >= 2024]
mbat = m[m.bat_team == TEAM]; bg = mbat[(mbat.legal == 1) & (mbat.phase == "death")].groupby("batter").agg(b=("legal", "sum"), r=("bat_runs", "sum")).sort_values("b", ascending=False)
out["death_bat_2026"] = [{"n": n, "b": int(r.b), "sr": round(r.r / r.b * 100, 1), "gone": n not in keep} for n, r in bg.head(6).iterrows()]
out["bat_who"] = {}
for ph in PH:
    s_ = mbat[(mbat.phase == ph) & (mbat.legal == 1)]; tot = len(s_); g = s_.groupby("batter").agg(b=("legal", "sum"), r=("bat_runs", "sum")).sort_values("b", ascending=False)
    out["bat_who"][ph] = {"balls": tot, "gone_pct": round(100 * float(s_[~s_.batter.isin(keep)].shape[0]) / tot, 1), "rows": [{"n": n, "b": int(r.b), "e": round(r.r / r.b * 100, 1), "gone": n not in keep} for n, r in g.head(8).iterrows()]}
def bowl(n):
    s = a[a.bowler == n]; o = {}
    for ph in PH:
        p = s[s.phase == ph]; b = int(p.legal.sum()); o[ph] = [b, round(float(p.team_runs.sum()) / b * 6, 2) if b else None, int(p.wicket.sum())]
    return o
def bat(n):
    s = a[(a.batter == n) & (a.legal == 1)]; o = {}
    for ph in PH:
        p = s[s.phase == ph]; b = int(p.legal.sum()); o[ph] = [b, round(float(p.bat_runs.sum()) / b * 100, 1) if b else None]
    return o
L = d[d.season >= 2024]; out["league_econ_2024_26"] = {ph: round(float(L[L.phase == ph].team_runs.sum() / L[L.phase == ph].legal.sum() * 6), 2) for ph in PH}
out["league_sr_2024_26"] = {ph: round(float(L[(L.phase == ph) & (L.legal == 1)].bat_runs.sum() / L[(L.phase == ph) & (L.legal == 1)].legal.sum() * 100), 1) for ph in PH}
cand_b = sys.argv[2].split(",") if len(sys.argv) > 2 else []; cand_t = sys.argv[3].split(",") if len(sys.argv) > 3 else []
out["players"] = {n: bowl(n) for n in cand_b}; out["players_bat"] = {n: bat(n) for n in cand_t}
json.dump(out, open(f"data/provenance/{code.lower()}_auction.json", "w"), indent=1); print(json.dumps(out)[:2500])

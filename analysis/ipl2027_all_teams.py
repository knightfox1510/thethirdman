"""IPL 2027 auction: needs, departures, trades and pool fit for all ten teams (IPL ball data from Sportmonks, super overs excluded).
Writes data/provenance/ipl2027_all_teams.json.   python3 analysis/ipl2027_all_teams.py"""
import json, os, re, sys, pandas as pd, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, R); sys.path.insert(0, f"{R}/analysis")
import ipl2027_squads as S
d = pd.read_pickle(f"{R}/data/ipl_balls.pkl"); d = d[d.inning.isin(["S1", "S2"])]
SQD = json.load(open(f"{R}/data/ipl2027/squads.json")); SQ = SQD["teams"]; MP = SQD["name_map"]; OPEN = SQD["open"]
POOL = json.load(open(f"{R}/data/ipl2027/pool.json"))
TEAMN = {"CSK": "Chennai Super Kings", "MI": "Mumbai Indians", "RCB": "Royal Challengers Bengaluru", "KKR": "Kolkata Knight Riders", "SRH": "Sunrisers Hyderabad", "RR": "Rajasthan Royals", "DC": "Delhi Capitals", "PBKS": "Punjab Kings", "GT": "Gujarat Titans", "LSG": "Lucknow Super Giants"}
PACE = ["right-arm pace", "left-arm pace"]; SPIN = ["off-spin", "leg-spin", "left-arm spin"]
r2 = d[d.season >= 2025]; r3 = d[d.season >= 2024]
def bat(df, who, ph):
    q = df[(df.batter == who) & (df.legal == 1) & (df.phase == ph)]; return (int(q.legal.sum()), round(q.bat_runs.sum() / q.legal.sum() * 100, 1) if len(q) else None)
def bowl(df, who, ph, kinds):
    q = df[(df.bowler == who) & (df.phase == ph) & df.bowl_kind.isin(kinds)]; b = int(q.legal.sum()); return (b, round(q.team_runs.sum() / b * 6, 2) if b else None, int(q.wicket.sum()))
ROLES = {"bat_pp": ("bat", "powerplay"), "bat_mid": ("bat", "middle"), "bat_death": ("bat", "death"), "pace_pp": ("bowl", "powerplay", PACE), "spin_mid": ("bowl", "middle", SPIN), "pace_death": ("bowl", "death", PACE)}
def role_tbl(df):
    t = {}
    for k, v in ROLES.items():
        if v[0] == "bat": g = df[(df.legal == 1) & (df.phase == v[1])].groupby("batter").agg(b=("legal", "sum"), r=("bat_runs", "sum")); g["q"] = g.r / g.b * 100
        else: g = df[(df.phase == v[1]) & df.bowl_kind.isin(v[2])].groupby("bowler").agg(b=("legal", "sum"), r=("team_runs", "sum")); g["q"] = g.r / g.b * 6
        t[k] = g
    return t
T2 = role_tbl(r2); T3 = role_tbl(r3)
LG = {k: (g.b.sum() / 10, g.r.sum() / g.b.sum() * (100 if ROLES[k][0] == "bat" else 6)) for k, g in T2.items()}
def cap(players):
    o = {}
    for k, g in T2.items():
        ns = [MP[p] for p in players if p in MP and MP[p] in g.index]; b = g.loc[ns].b.sum() if ns else 0; r = g.loc[ns].r.sum() if ns else 0
        q = r / b * (100 if ROLES[k][0] == "bat" else 6) if b else None
        o[k] = {"idx": round(b / LG[k][0], 2), "q": round(q, 1 if ROLES[k][0] == "bat" else 2) if q else None, "lg_q": round(LG[k][1], 1 if ROLES[k][0] == "bat" else 2)}
    return o
m26 = d[d.season == 2026]
def rank(col, ph, asc):
    g = m26[m26.phase == ph].groupby(col).agg(r=("team_runs", "sum"), b=("legal", "sum")); e = g.r / g.b * 6; return e.rank(ascending=asc), e
TR = {}
for k, nm in TEAMN.items():
    TR[k] = {}
    for ph in ("powerplay", "middle", "death"):
        rb, eb = rank("bowl_team", ph, True); rt, et = rank("bat_team", ph, False)
        TR[k][ph] = {"bowl_econ": round(float(eb[nm]), 2), "bowl_rank": int(rb[nm]), "bat_rr": round(float(et[nm]), 2), "bat_rank": int(rt[nm])}
OUT = {"league": {k: {"balls_per_team": round(v[0]), "q": round(v[1], 2)} for k, v in LG.items()}, "teams": {}}
for k, nm in TEAMN.items():
    mine = set(MP[p] for p in SQ[k] if p in MP); t26 = m26[m26.bowl_team == nm]
    # 2026 workload that has left (players on this team's 2026 rosters who are no longer in the squad)
    out = {}
    for ph, kinds, lab in (("powerplay", None, "pp_bowl"), ("death", None, "death_bowl")):
        s = t26[t26.phase == ph]; tot = s.legal.sum(); gone = s[~s.bowler.isin(mine)]; g = gone.groupby("bowler").legal.sum().sort_values(ascending=False)
        out[lab] = {"gone_pct": round(100 * gone.legal.sum() / tot, 1), "top_gone": {n: int(b) for n, b in g.head(4).items()}}
    tb = m26[(m26.bat_team == nm) & (m26.legal == 1)]
    for ph, lab in (("powerplay", "pp_bat"), ("middle", "mid_bat"), ("death", "death_bat")):
        s = tb[tb.phase == ph]; gone = s[~s.batter.isin(mine)]; g = gone.groupby("batter").size().sort_values(ascending=False)
        out[lab] = {"gone_pct": round(100 * len(gone) / len(s), 1), "top_gone": {n: int(b) for n, b in g.head(3).items()}}
    OUT["teams"][k] = {"open": OPEN[k], "squad": SQ[k], "rank2026": TR[k], "left": out, "cap": cap(SQ[k]), "no_ipl_data": [p for p in SQ[k] if p not in MP]}
# pool stats
def mpool(n):
    names = set(d.batter) | set(d.bowler)
    if n in names: return n
    return S.build.__globals__.get("_x", {}).get(n)
allnames = sorted(set(d.batter) | set(d.bowler)); byl = {}
for n in allnames: byl.setdefault(S.norm(n).split()[-1], []).append(n)
OVR = {"Lokesh Rahul": None, "Tejasvi Dahiya": "Tejasvi Singh Dahiya", "Tejasvi Singh Dahiya": None, "Mukul Choudhary": None}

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
def match(n): return strict_match(n, set(allnames), byl, S.norm)
for p in POOL:
    m = match(p["name"]); p["sm"] = m; p["stats"] = {}
    if m:
        for k, v in ROLES.items():
            g = T3[k]
            if m in g.index and g.loc[m].b >= 12: p["stats"][k] = {"b": int(g.loc[m].b), "q": round(float(g.loc[m].q), 1 if v[0] == "bat" else 2)}
        p["ipl_balls_24_26"] = int(d[(d.season >= 2024) & ((d.batter == m) | (d.bowler == m))].shape[0])
json.dump({"pool": POOL}, open(f"{R}/data/provenance/ipl2027_pool_stats.json", "w"), indent=1, ensure_ascii=False)
json.dump(OUT, open(f"{R}/data/provenance/ipl2027_all_teams.json", "w"), indent=1, ensure_ascii=False, default=str)
print("pool matched to ball data:", sum(1 for p in POOL if p["sm"]), "of", len(POOL))
for k, v in OUT["teams"].items():
    c = v["cap"]; print(f"\n{k} purse {v['open']['purse_cr']} slots {v['open']['slots']} ov {v['open']['overseas_slots']}")
    print("  2026 ranks (bowl pp/mid/death, bat pp/mid/death):", [v['rank2026'][p]['bowl_rank'] for p in ('powerplay','middle','death')], [v['rank2026'][p]['bat_rank'] for p in ('powerplay','middle','death')])
    print("  cap idx:", {r: c[r]['idx'] for r in c}, "| q vs lg:", {r: (c[r]['q'], c[r]['lg_q']) for r in c})
    print("  left: pp_bowl %s death_bowl %s | bat pp %s mid %s death %s" % (v['left']['pp_bowl']['gone_pct'], v['left']['death_bowl']['gone_pct'], v['left']['pp_bat']['gone_pct'], v['left']['mid_bat']['gone_pct'], v['left']['death_bat']['gone_pct']), "| no data:", v['no_ipl_data'])

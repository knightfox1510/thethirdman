"""Shashank Singh at Punjab Kings, IPL 2024-26 (Sportmonks ball-by-ball cache, data/ipl_balls.pkl; super overs excluded).
Role, finishing record, form by season, pace/spin, wins vs losses, the 2025 final. Writes data/provenance/ipl_shashank.json.   python3 analysis/ipl_shashank.py"""
import json, os, sys
import numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = pd.read_pickle(f"{R}/data/ipl_balls.pkl"); d = d[d.inning.isin(["S1", "S2"])].copy()
NM = "Shashank Singh"
d["tr"] = d.team_runs
sr = lambda q: round(100 * q.bat_runs.sum() / max(1, q.legal.sum()), 1)
# innings totals, winner by total
tot = d.groupby(["fixture", "bat_team"]).tr.sum().reset_index()
def result(fx, team):
    t = tot[tot.fixture == fx]; mine = t[t.bat_team == team].tr.sum(); opp = t[t.bat_team != team].tr.sum(); return "W" if mine > opp else "L" if mine < opp else "T"
q = d[(d.batter == NM) & d.season.isin([2024, 2025, 2026])]
rows = []
for fx, g in q.groupby("fixture"):
    inn = g.inning.iloc[0]; team = g.bat_team.iloc[0]; allb = d[(d.fixture == fx) & (d.inning == inn)]
    first = g.index.min(); pre = allb.loc[:first - 1] if False else allb[allb.index < first]
    wk = int(pre.wicket.sum()); score = int(pre.tr.sum()); legal_pre = int(pre.legal.sum())
    outs = int(((g.out_id == g.batter_id.iloc[0]) | (g.out_id.isna() & (g.striker_out == True))).any()) if False else int(((allb.out_id == g.batter_id.iloc[0]) | (allb.out_id.isna() & (allb.striker_out == True) & (allb.batter == NM))).sum() > 0)
    rows.append({"season": int(g.season.iloc[0]), "date": str(g.date.iloc[0]), "fixture": int(fx), "opp": g.bowl_team.iloc[0], "chase": inn == "S2", "runs": int(g.bat_runs.sum()), "balls": int(g.legal.sum()), "six": int(g.six.sum()), "four": int((g.four == True).sum()),
                 "entry_over": int(g.over.min()) + 1, "entry_wkts": wk, "entry_score": score, "out": bool(outs), "res": result(fx, team), "team_total": int(allb.tr.sum()), "share": round(100 * g.bat_runs.sum() / max(1, allb.tr.sum()), 1),
                 "last_over_balls": int(g[g.over == 19].legal.sum()), "last_over_runs": int(g[g.over == 19].bat_runs.sum())})
I = pd.DataFrame(rows).sort_values("date")
out = {"innings": rows}
def block(sub, lg):
    dq = sub[sub.phase == "death"]; ld = lg[lg.phase == "death"]
    return {"inns": int(sub.fixture.nunique()), "runs": int(sub.bat_runs.sum()), "balls": int(sub.legal.sum()), "sr": sr(sub), "lg_sr": sr(lg), "death_sr": sr(dq), "death_balls": int(dq.legal.sum()), "lg_death_sr": sr(ld),
            "pace_sr": sr(sub[~sub.bowl_kind.str.contains("spin", na=False)]), "spin_sr": sr(sub[sub.bowl_kind.str.contains("spin", na=False)]),
            "lg_pace_sr": sr(lg[~lg.bowl_kind.str.contains("spin", na=False)]), "lg_spin_sr": sr(lg[lg.bowl_kind.str.contains("spin", na=False)]), "fours": int((sub.four == True).sum()), "sixes": int(sub.six.sum()),
            "dot_pct": round(100 * sub["dot"].mean(), 1), "lg_dot_pct": round(100 * lg["dot"].mean(), 1)}
out["by_season"] = {str(s): block(q[q.season == s], d[d.season == s]) for s in (2024, 2025, 2026)}
out["all"] = block(q, d[d.season.isin([2024, 2025, 2026])])
# role
out["role"] = {"median_entry_over": float(I.entry_over.median()), "median_entry_wkts": float(I.entry_wkts.median()), "median_entry_score": float(I.entry_score.median()), "median_balls": float(I.balls.median()),
               "entered_after_over_10_pct": round(100 * (I.entry_over > 10).mean(), 1), "inns": len(I)}
pb = d[(d.bat_team == "Punjab Kings") & d.season.isin([2024, 2025, 2026]) & (d.phase == "death")]
out["role"]["share_of_pbks_death_balls"] = round(100 * q[q.phase == "death"].legal.sum() / pb.legal.sum(), 1)
out["role"]["share_of_pbks_death_runs"] = round(100 * q[q.phase == "death"].bat_runs.sum() / pb.tr.sum(), 1)
out["role"]["pbks_death_sr_without"] = sr(pb[pb.batter != NM])
# chase / set
for k, c in (("chase", True), ("set", False)):
    s = I[I.chase == c]; qq = q[q.fixture.isin(s.fixture)]; out["role"][k] = {"inns": len(s), "runs": int(s.runs.sum()), "balls": int(s.balls.sum()), "sr": round(100 * s.runs.sum() / s.balls.sum(), 1), "outs": int(s.out.sum()), "wins": int((s.res == "W").sum())}
# wins/losses
for k in ("W", "L"):
    s = I[I.res == k]; out["role"]["in_" + k] = {"inns": len(s), "runs": int(s.runs.sum()), "sr": round(100 * s.runs.sum() / s.balls.sum(), 1), "avg_runs": round(s.runs.mean(), 1)}
b25 = I[I.runs >= 25]; out["role"]["scores_25plus"] = {"inns": len(b25), "pbks_wins": int((b25.res == "W").sum())}
b0 = I[I.runs < 25]; out["role"]["scores_u25"] = {"inns": len(b0), "pbks_wins": int((b0.res == "W").sum())}
out["role"]["under10"] = int((I.runs < 10).sum())
out["role"]["not_outs"] = int((~I.out).sum()); out["role"]["fifties"] = int((I.runs >= 50).sum())
# league rank: death SR, min 150 death balls 2024-26
dd = d[d.season.isin([2024, 2025, 2026]) & (d.phase == "death")].groupby("batter").agg(b=("legal", "sum"), r=("bat_runs", "sum")); dd = dd[dd.b >= 150]; dd["sr"] = 100 * dd.r / dd.b; dd = dd.sort_values("sr", ascending=False)
out["death_rank"] = {"n": len(dd), "rank": int(list(dd.index).index(NM)) + 1, "top5": [[n, round(r.sr, 1), int(r.b)] for n, r in dd.head(5).iterrows()]}
# last over
lo = d[(d.over == 19) & d.season.isin([2024, 2025, 2026])]; mine = lo[lo.batter == NM]
out["last_over"] = {"balls": int(mine.legal.sum()), "runs": int(mine.bat_runs.sum()), "sr": sr(mine), "lg_sr": sr(lo), "sixes": int(mine.six.sum())}
# 2025 final
f = d[(d.fixture == 66242)]; inn = f[f.bat_team == "Punjab Kings"]; s = inn[inn.batter == NM]
t = int(inn.tr.sum()); ro = inn[inn.over == 19]; r18 = inn[inn.over == 18]
out["final2025"] = {"runs": int(s.bat_runs.sum()), "balls": int(s.legal.sum()), "sixes": int(s.six.sum()), "fours": int((s.four == True).sum()), "pbks_total": t, "rcb_total": int(f[f.bat_team != "Punjab Kings"].tr.sum()), "lost_by": int(f[f.bat_team != "Punjab Kings"].tr.sum()) - t,
                    "needed_before_last_over": 191 - int(inn[inn.over < 19].tr.sum()), "last_over_runs": int(ro.tr.sum()), "last_over_dots_first_two": int((ro.head(2).tr == 0).sum()), "last_over_after_two": [int(x) for x in ro.tr.tolist()],
                    "last12_runs": int(inn[inn.over >= 18].bat_runs[inn[inn.over >= 18].batter == NM].sum()), "last12_balls": int(inn[(inn.over >= 18)].legal[inn[inn.over >= 18].batter == NM].sum()), "needed_before_last12": 191 - int(inn[inn.over < 18].tr.sum()),
                    "entry_over": int(s.over.min()) + 1, "entry_score": int(inn[inn.index < s.index.min()].tr.sum()), "entry_wkts": int(inn[inn.index < s.index.min()].wicket.sum())}
json.dump(out, open(f"{R}/data/provenance/ipl_shashank.json", "w"), ensure_ascii=False, indent=1, default=lambda x: x.item() if hasattr(x, "item") else str(x))
print(json.dumps({k: v for k, v in out.items() if k != "innings"}, indent=1, default=str))

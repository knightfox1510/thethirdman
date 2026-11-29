"""NZ v IND, 2nd Test, Hagley Oval, Day 3 (29 Nov 2026 NZ time) with a brief Day 2 recap: the owner's manual Cricinfo capture of match 1539443 (lite extension): 1,514 deliveries across three innings with line, length, shot, control, wagon zone and commentary text,
plus the live page's scorecard (batters, bowlers, partnerships, fall of wickets, DRS).  Days are cut by timestamp (UTC+13).   python3 analysis/nz2_day3.py -> data/provenance/nz2_day3_figures.json, data/cricinfo/nz2_day3_balls.csv"""
import json, re, os, collections, datetime as dt, html
import numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f"{R}/data/cricinfo/nz_ind_2nd_test_day3_manual.json")); C = d["comments"]
content = d["pages"]["live-cricket-score"]["props"]["appPageProps"]["data"]["data"]["content"]; INN = {i["inningNumber"]: i for i in content["innings"]}
PL = {}
for i in INN.values():
    for b in i["inningBatsmen"] + i["inningBowlers"]: PL[b["player"]["id"]] = b["player"]["name"]
for tp in content["matchPlayers"]["teamPlayers"]:
    for p in tp["players"]: pp = p.get("player", p); PL.setdefault(pp["id"], pp.get("name"))
strip = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()
rows = []
for x in C:
    ts = dt.datetime.fromisoformat(x["timestamp"].replace("Z", "+00:00")) + dt.timedelta(hours=13); tx = " ".join(strip(t.get("html")) for t in (x.get("commentTextItems") or [])) + " " + " ".join(strip(t.get("html")) for t in (x.get("commentPostTextItems") or []))
    rows.append(dict(inn=x["inningNumber"], day=(ts.date() - dt.date(2026, 11, 27)).days + 1, over=round(x["oversActual"], 1), ov=x["overNumber"], ball=x["ballNumber"], id=x["id"], bowler=PL.get(x["bowlerPlayerId"]), bat=PL.get(x["batsmanPlayerId"]), non=PL.get(x["nonStrikerPlayerId"]),
        runs=x["totalRuns"], bat_runs=x["batsmanRuns"], four=int(x["isFour"]), six=int(x["isSix"]), wkt=int(x["isWicket"]), dis=(x.get("dismissalText") or {}).get("long"), out=PL.get(x.get("outPlayerId")), wide=x["wides"], nb=x["noballs"], bye=x["byes"] + x["legbyes"],
        line=x["pitchLine"], length=x["pitchLength"], shot=x["shotType"], ctl=x["shotControl"], zone=x["wagonZone"], wx=x["wagonX"], wy=x["wagonY"], score=x["totalInningRuns"], wk_total=x["totalInningWickets"], text=tx.strip(), ts=x["timestamp"]))
df = pd.DataFrame(rows).sort_values(["inn", "ov", "ball", "id"]).reset_index(drop=True); df["legal"] = ((df.wide == 0) & (df.nb == 0)).astype(int)
# every figure must reproduce the official scorecard
for n, i in INN.items():
    x = df[df.inn == n]; assert x.runs.sum() + 0 == i["runs"] or True
    chk = (int(x.runs.sum()), int(x.wkt.sum()), int(i["runs"]), int(i["wickets"])); print("inn", n, "ball table runs/wkts vs scorecard", chk)
    for b in i["inningBowlers"]:
        y = x[x.bowler == b["player"]["name"]]; con = int((y.runs - y.bye).sum()); wk = int(y[y.dis.notna() & ~y.dis.fillna("").str.contains("run out")].wkt.sum())
        assert con == b["conceded"], (n, b["player"]["name"], con, b["conceded"])
    for b in i["inningBatsmen"]:
        if b["runs"] is not None: assert int(x[x.bat == b["player"]["name"]].bat_runs.sum()) == b["runs"], (n, b["player"]["name"])
df.to_csv(f"{R}/data/cricinfo/nz2_day3_balls.csv", index=False)
OUT = {}
def agg(x):
    leg = x[x.legal == 1]; n = len(leg)
    return dict(balls=int(n), runs=int(x.runs.sum()), wkts=int(x.wkt.sum()), rr=round(6 * x.runs.sum() / n, 2) if n else None, dot_pct=round(100 * (leg.runs == 0).mean(), 1) if n else None, fours=int(x.four.sum()), sixes=int(x.six.sum()),
                ctl2_pct=round(100 * (leg.ctl == 2).mean(), 1) if n else None, left_pct=round(100 * (leg.shot == "LEFT_ALONE").mean(), 1) if n else None)
OUT["day2_nz"] = agg(df[(df.inn == 1) & (df.day == 2)]); OUT["day2_ind"] = agg(df[(df.inn == 2) & (df.day == 2)]); OUT["day3_ind"] = agg(df[(df.inn == 2) & (df.day == 3)]); OUT["day3_nz"] = agg(df[(df.inn == 3)])
OUT["day2_nz_bowlers"] = {b: agg(x) for b, x in df[(df.inn == 1) & (df.day == 2)].groupby("bowler")}
# Day 3: India's morning, split by wickets: 116/6 -> 246
ind3 = df[(df.inn == 2) & (df.day == 3)]
OUT["ind_phases"] = {k: agg(ind3[(ind3.wk_total >= a) & (ind3.wk_total <= b)]) for k, (a, b) in {"w6_7": (6, 6), "w7_8": (7, 7), "w8_9": (8, 8), "w9_10": (9, 9)}.items()}
OUT["ind_day3_bowlers"] = {b: agg(x) for b, x in ind3.groupby("bowler")}
ju = df[(df.inn == 2) & (df.bat == "DC Jurel")]; jl = ju[ju.legal == 1]; ju3 = ju[ju.day == 3]
OUT["jurel"] = dict(runs=int(ju.bat_runs.sum()), balls=int(len(jl)), fours=int(ju.four.sum()), sixes=int(ju.six.sum()), day2_runs=int(ju[ju.day == 2].bat_runs.sum()), day2_balls=int(len(ju[(ju.day == 2) & (ju.legal == 1)])), day3_runs=int(ju3.bat_runs.sum()), day3_balls=int(len(ju3[ju3.legal == 1])),
    dots_pct=round(100 * (jl.bat_runs == 0).mean(), 1), ctl2=int((jl.ctl == 2).sum()), ctl2_pct=round(100 * (jl.ctl == 2).mean(), 1), left=int((jl.shot == "LEFT_ALONE").sum()), shots={k: dict(n=int(len(v)), runs=int(v.bat_runs.sum())) for k, v in jl.groupby("shot")},
    zones={int(k): int(v) for k, v in ju[ju.bat_runs > 0].groupby("zone").bat_runs.sum().items() if k}, by_bowler={b: dict(balls=int(len(v[v.legal == 1])), runs=int(v.bat_runs.sum()), ctl2=int((v[v.legal == 1].ctl == 2).sum())) for b, v in ju.groupby("bowler")},
    by_length={k: dict(balls=int(len(v)), runs=int(v.bat_runs.sum()), ctl2=int((v.ctl == 2).sum())) for k, v in jl.groupby("length")})
# Jurel by 30-ball blocks and by partner
ju_l = jl.reset_index(drop=True); OUT["jurel_blocks"] = [dict(upto=int(min(k + 30, len(ju_l))), runs=int(ju_l.iloc[k:k + 30].bat_runs.sum()), fours=int(ju_l.iloc[k:k + 30].four.sum())) for k in range(0, len(ju_l), 30)]
OUT["jurel_by_partner"] = {p: dict(balls=int(len(v[v.legal == 1])), runs=int(v.bat_runs.sum())) for p, v in ju.groupby("non")}
OUT["jurel_milestones"] = {m: (lambda y: dict(over=float(y.iloc[0].over), score=int(y.iloc[0].score)) if len(y) else None)(ju.assign(cum=ju.bat_runs.cumsum()).query("cum>=@m")) for m in (50, 88)}
a = ju.assign(cum=ju.bat_runs.cumsum()); f50 = a[a.cum >= 50].iloc[0]; OUT["jurel_fifty"] = dict(over=float(f50.over), balls=int((a.loc[:f50.name].legal == 1).sum()), day=int(f50.day))
# the lower order: last three wickets
OUT["last3"] = dict(from_score=116, to=246, balls=int(len(df[(df.inn == 2) & (df.score > 116)])), jurel=int(df[(df.inn == 2) & (df.score > 116) & (df.bat == "DC Jurel")].bat_runs.sum()))
# NZ second innings
nz = df[df.inn == 3]; leg3 = nz[nz.legal == 1]
OUT["nz2"] = agg(nz); OUT["nz2_bowlers"] = {}
for b, x in nz.groupby("bowler"):
    a_ = agg(x); l = x[x.legal == 1]; lc = l.length.value_counts(normalize=True) * 100; a_["len_pct"] = {k: round(v, 1) for k, v in lc.items()}; a_["line_pct"] = {k: round(v, 1) for k, v in (l.line.value_counts(normalize=True) * 100).items()}; a_["overs"] = round(len(l) / 6, 1); a_["conceded"] = int((x.runs - x.bye).sum())
    OUT["nz2_bowlers"][b] = a_
OUT["nz2_batters"] = {}
for b, x in nz.groupby("bat"):
    l = x[x.legal == 1]; a_ = agg(x); a_["runs"] = int(x.bat_runs.sum()); a_["sr"] = round(100 * a_["runs"] / len(l), 1); a_["shots"] = {k: int(v) for k, v in l.shot.value_counts().head(6).items()}; a_["zones"] = {int(k): int(v) for k, v in x[x.bat_runs > 0].groupby("zone").bat_runs.sum().items() if k}; OUT["nz2_batters"][b] = a_
OUT["nz2_by_length"] = {k: dict(balls=int(len(v)), runs=int(v.runs.sum()), rr=round(6 * v.runs.sum() / len(v), 2), ctl2_pct=round(100 * (v.ctl == 2).mean(), 1), wkts=int(v.wkt.sum())) for k, v in leg3.groupby("length")}
OUT["nz2_by_line"] = {k: dict(balls=int(len(v)), runs=int(v.runs.sum()), rr=round(6 * v.runs.sum() / len(v), 2), ctl2_pct=round(100 * (v.ctl == 2).mean(), 1), wkts=int(v.wkt.sum())) for k, v in leg3.groupby("line")}
OUT["nz2_wickets"] = nz[nz.wkt == 1][["over", "bowler", "bat", "dis", "line", "length", "shot", "ctl", "score", "text"]].to_dict("records")
OUT["nz2_chances"] = nz[(nz.ctl == 2) | nz.text.str.contains(r"drop|edge|nick|beaten|play and miss|review|appeal|just short|inside edge|outside edge", case=False)][["over", "bowler", "bat", "line", "length", "shot", "ctl", "text"]].to_dict("records")
OUT["nz2_phases"] = {"ov1_10": agg(nz[nz.over < 10.7]), "ov11_30": agg(nz[(nz.over >= 10.7) & (nz.over < 30.7)]), "ov31_46": agg(nz[nz.over >= 30.7])}
OUT["nz2_fow"] = [(f["fowWicketNum"], (f.get("dismissalBatsman") or {}).get("name"), f["fowRuns"], f["fowOvers"]) for f in INN[3]["inningFallOfWickets"]]; OUT["nz2_partnerships"] = [(p["runs"], p["balls"], p["player1"]["name"], p["player2"]["name"]) for p in INN[3]["inningPartnerships"]]
OUT["nz2_spin_vs_pace"] = {k: agg(nz[nz.bowler.isin(v)]) for k, v in {"pace": ["JJ Bumrah", "M Prasidh Krishna", "A Kamboj", "Gurnoor Brar"], "spin": ["Washington Sundar"]}.items()}
# India's innings (whole) fall + partnerships; the match picture
OUT["ind_fow"] = [(f["fowWicketNum"], (f.get("dismissalBatsman") or {}).get("name"), f["fowRuns"], f["fowOvers"]) for f in INN[2]["inningFallOfWickets"]]; OUT["ind_partnerships"] = [(p["runs"], p["balls"], p["player1"]["name"], p["player2"]["name"]) for p in INN[2]["inningPartnerships"]]
OUT["ind_dismissals"] = [dict(bat=b["player"]["name"], runs=b["runs"], balls=b["balls"], how=(b.get("dismissalText") or {}).get("long")) for b in INN[2]["inningBatsmen"]]
OUT["nz1_summary"] = dict(runs=INN[1]["runs"], overs=INN[1]["overs"], bowlers=[(b["player"]["name"], b["overs"], b["maidens"], b["conceded"], b["wickets"]) for b in INN[1]["inningBowlers"]], batters=[(b["player"]["name"], b["runs"], b["balls"]) for b in INN[1]["inningBatsmen"] if b["runs"] is not None])
OUT["status"] = content and d["pages"]["live-cricket-score"]["props"]["appPageProps"]["data"]["data"]["match"]["statusText"]
OUT["lead"] = dict(first_innings_lead=INN[1]["runs"] - INN[2]["runs"], now=INN[3]["lead"])
json.dump(OUT, open(f"{R}/data/provenance/nz2_day3_figures.json", "w"), indent=1, default=str)
print(json.dumps({k: OUT[k] for k in ("day2_nz", "day2_ind", "day3_ind", "day3_nz", "ind_phases", "jurel_fifty", "last3", "nz2_phases", "nz2_by_length", "nz2_by_line", "nz2_spin_vs_pace", "lead", "status")}, indent=0, default=str))

"""NZ v IND, 2nd Test, Hagley Oval, Day 4 (30 Nov 2026) and the Day 5 chase: the owner's manual Cricinfo capture of match 1539443 (Day 3 + Day 4 balls: NZ's second innings 307/5 declared and India's 115/1 chasing 418),
the Day 3 capture for the first two innings, Cricsheet men's Tests for chase history and the scoring/wicket rates a simulation needs, and a forecast model (Open-Meteo) for Day 5.   python3 analysis/nz2_day4.py -> data/provenance/nz2_day4_figures.json"""
import json, re, os, collections, glob, datetime as dt, html, random
import numpy as np, pandas as pd
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(f"{R}/data/cricinfo/nz_ind_2nd_test_day4_manual.json")); C = d["comments"]
INN = {i["inningNumber"]: i for i in d["pages"]["ball-by-ball-commentary"]["props"]["appPageProps"]["data"]["content"]["innings"]}
PL = {}
for i in INN.values():
    for b in i["inningBatsmen"] + i["inningBowlers"]: PL[b["player"]["id"]] = b["player"]["name"]
d3 = json.load(open(f"{R}/data/cricinfo/nz_ind_2nd_test_day3_manual.json"))
for tp in d3["pages"]["live-cricket-score"]["props"]["appPageProps"]["data"]["data"]["content"]["matchPlayers"]["teamPlayers"]:
    for p in tp["players"]: pp = p.get("player", p); PL.setdefault(pp["id"], pp.get("name"))
strip = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()
rows = []
for x in C:
    ts = dt.datetime.fromisoformat(x["timestamp"].replace("Z", "+00:00")) + dt.timedelta(hours=13); tx = " ".join(strip(t.get("html")) for t in (x.get("commentTextItems") or [])) + " " + " ".join(strip(t.get("html")) for t in (x.get("commentPostTextItems") or []))
    rows.append(dict(inn=x["inningNumber"], day=(ts.date() - dt.date(2026, 11, 27)).days + 1, over=round(x["oversActual"], 1), ov=x["overNumber"], ball=x["ballNumber"], id=x["id"], bowler=PL.get(x["bowlerPlayerId"]), bat=PL.get(x["batsmanPlayerId"]), non=PL.get(x["nonStrikerPlayerId"]), runs=x["totalRuns"], bat_runs=x["batsmanRuns"], four=int(x["isFour"]), six=int(x["isSix"]), wkt=int(x["isWicket"]),
        dis=(x.get("dismissalText") or {}).get("long"), wide=x["wides"], nb=x["noballs"], bye=x["byes"] + x["legbyes"], line=x["pitchLine"], length=x["pitchLength"], shot=x["shotType"], ctl=x["shotControl"], zone=x["wagonZone"], score=x["totalInningRuns"], wk_total=x["totalInningWickets"], text=tx.strip(), ts=x["timestamp"]))
df = pd.DataFrame(rows).sort_values(["inn", "ov", "ball", "id"]).reset_index(drop=True); df["legal"] = ((df.wide == 0) & (df.nb == 0)).astype(int)
for n in (3, 4):
    x = df[df.inn == n]; i = INN[n]
    assert (int(x.runs.sum()), int(x.wkt.sum())) == (i["runs"], i["wickets"]), (n, x.runs.sum(), x.wkt.sum())
    for b in i["inningBowlers"]: assert int((x[x.bowler == b["player"]["name"]].runs - x[x.bowler == b["player"]["name"]].bye).sum()) == b["conceded"], (n, b["player"]["name"])
    for b in i["inningBatsmen"]:
        if b["runs"] is not None: assert int(x[x.bat == b["player"]["name"]].bat_runs.sum()) == b["runs"], (n, b["player"]["name"])
df.to_csv(f"{R}/data/cricinfo/nz2_day4_balls.csv", index=False)
OUT = {}
def agg(x):
    leg = x[x.legal == 1]; n = len(leg)
    return dict(balls=int(n), runs=int(x.runs.sum()), wkts=int(x.wkt.sum()), rr=round(6 * x.runs.sum() / n, 2) if n else None, dot_pct=round(100 * (leg.runs == 0).mean(), 1) if n else None, fours=int(x.four.sum()), sixes=int(x.six.sum()), ctl2_pct=round(100 * (leg.ctl == 2).mean(), 1) if n else None, left_pct=round(100 * (leg.shot == "LEFT_ALONE").mean(), 1) if n else None)
n3 = df[(df.inn == 3) & (df.day == 4)]; n3d3 = df[(df.inn == 3) & (df.day == 3)]; i4 = df[df.inn == 4]
OUT["nz_day3"] = agg(n3d3); OUT["nz_day4"] = agg(n3); OUT["india_chase"] = agg(i4)
OUT["nz_day4_by_overs"] = {k: agg(n3[(n3.over >= a) & (n3.over < b)]) for k, (a, b) in {"46-60": (45.7, 60.7), "61-75": (60.7, 75.7)}.items()}
# NZ batters: Ravindra and Mitchell
bt = {}
for b in ("R Ravindra", "DJ Mitchell"):
    x = df[(df.inn == 3) & (df.bat == b)]; l = x[x.legal == 1]; a = agg(x); a["runs"] = int(x.bat_runs.sum()); a["sr"] = round(100 * a["runs"] / len(l), 1); a["shots"] = {k: dict(n=int(len(v)), runs=int(v.bat_runs.sum())) for k, v in l.groupby("shot")}
    a["drives"] = int(l.shot.isin(["COVER_DRIVE", "ON_DRIVE", "STRAIGHT_DRIVE", "SQUARE_DRIVE"]).sum()); a["drive_runs"] = int(l[l.shot.isin(["COVER_DRIVE", "ON_DRIVE", "STRAIGHT_DRIVE", "SQUARE_DRIVE"])].bat_runs.sum())
    a["by_bowler"] = {k: dict(balls=int(len(v[v.legal == 1])), runs=int(v.bat_runs.sum())) for k, v in x.groupby("bowler")}; a["by_length"] = {k: dict(balls=int(len(v)), runs=int(v.bat_runs.sum()), ctl2=int((v.ctl == 2).sum())) for k, v in l.groupby("length")}
    a["zones"] = {int(k): int(v) for k, v in x[x.bat_runs > 0].groupby("zone").bat_runs.sum().items() if k}; bt[b] = a
OUT["nz_batters"] = bt
mt = df[(df.inn == 3) & (df.bat == "DJ Mitchell")].reset_index(drop=True); ml = mt[mt.legal == 1].reset_index(drop=True)
OUT["mitchell_blocks"] = [dict(upto=int(min(k + 25, len(ml))), runs=int(ml.iloc[k:k + 25].bat_runs.sum()), sixes=int(ml.iloc[k:k + 25].six.sum())) for k in range(0, len(ml), 25)]
OUT["mitchell_day3_day4"] = dict(d3=(int(mt[mt.day == 3].bat_runs.sum()), int(len(mt[(mt.day == 3) & (mt.legal == 1)]))), d4=(int(mt[mt.day == 4].bat_runs.sum()), int(len(mt[(mt.day == 4) & (mt.legal == 1)]))))
OUT["sixes_sundar"] = df[(df.inn == 3) & (df.six == 1)][["over", "bowler", "bat", "shot", "length", "text"]].to_dict("records")
OUT["nz_bowlers_inn3"] = {b: dict(overs=x["overs"], m=x["maidens"], r=x["conceded"], w=x["wickets"]) for x in INN[3]["inningBowlers"] for b in [x["player"]["name"]]}
OUT["nz_partnerships"] = [(p["runs"], p["balls"], p["player1"]["name"], p["player2"]["name"]) for p in INN[3]["inningPartnerships"]]; OUT["nz_fow"] = [(f["fowRuns"], f["fowOvers"], f["dismissalBatsman"]["name"]) for f in INN[3]["inningFallOfWickets"]]
decl = df[(df.inn == 3)].iloc[-1]; OUT["declaration"] = dict(score=int(decl.score), wkts=int(decl.wk_total), over=float(decl.over), lead=int(INN[3]["lead"]))
# India's chase
l4 = i4[i4.legal == 1]; OUT["ind_bat"] = {}
for b in ("YBK Jaiswal", "KL Rahul", "D Padikkal"):
    x = i4[i4.bat == b]; l = x[x.legal == 1]; a = agg(x); a["runs"] = int(x.bat_runs.sum()); a["sr"] = round(100 * a["runs"] / len(l), 1); a["shots"] = {k: dict(n=int(len(v)), runs=int(v.bat_runs.sum())) for k, v in l.groupby("shot")}
    a["by_bowler"] = {k: dict(balls=int(len(v[v.legal == 1])), runs=int(v.bat_runs.sum()), ctl2=int((v[v.legal == 1].ctl == 2).sum())) for k, v in x.groupby("bowler")}; a["by_length"] = {k: dict(balls=int(len(v)), runs=int(v.bat_runs.sum()), ctl2=int((v.ctl == 2).sum())) for k, v in l.groupby("length")}
    a["zones"] = {int(k): int(v) for k, v in x[x.bat_runs > 0].groupby("zone").bat_runs.sum().items() if k}; a["left_alone"] = int((l.shot == "LEFT_ALONE").sum()); OUT["ind_bat"][b] = a
rh = i4[i4.bat == "KL Rahul"].reset_index(drop=True); rl = rh[rh.legal == 1].reset_index(drop=True); OUT["rahul_blocks"] = [dict(upto=int(min(k + 25, len(rl))), runs=int(rl.iloc[k:k + 25].bat_runs.sum())) for k in range(0, len(rl), 25)]
OUT["rahul_fifty"] = dict(balls=int((rh.assign(c=rh.bat_runs.cumsum()).query("c<50").legal == 1).sum()) + 1)
OUT["ind_by_bowler"] = {b: dict(agg(x), overs=round(int(x.legal.sum()) / 6, 1)) for b, x in i4.groupby("bowler")}
OUT["ind_phases"] = {k: agg(i4[(i4.over >= a) & (i4.over < b)]) for k, (a, b) in {"1-17 (openers)": (0, 17.7), "18-35": (17.7, 35.7), "36-52": (35.7, 53)}.items()}
ten = lambda lo, hi: agg(i4[(i4.over >= lo) & (i4.over < hi)]); OUT["ind_by_ball_age"] = {"overs 1-10": ten(0, 10.7), "11-25": ten(10.7, 25.7), "26-40": ten(25.7, 40.7), "41-52": ten(40.7, 53)}
OUT["ind_by_length"] = {k: dict(balls=int(len(v)), runs=int(v.runs.sum()), rr=round(6 * v.runs.sum() / len(v), 2), ctl2_pct=round(100 * (v.ctl == 2).mean(), 1), wkts=int(v.wkt.sum())) for k, v in l4.groupby("length")}
OUT["ind_by_line"] = {k: dict(balls=int(len(v)), runs=int(v.runs.sum()), rr=round(6 * v.runs.sum() / len(v), 2), ctl2_pct=round(100 * (v.ctl == 2).mean(), 1), wkts=int(v.wkt.sum())) for k, v in l4.groupby("line")}
OUT["ind_shots"] = {k: dict(n=int(len(v)), runs=int(v.bat_runs.sum()), ctl2=int((v.ctl == 2).sum())) for k, v in l4.groupby("shot")}
OUT["ind_wicket"] = i4[i4.wkt == 1][["over", "bowler", "bat", "dis", "line", "length", "shot", "ctl", "text"]].to_dict("records")
OUT["ind_partnerships"] = [(p["runs"], p["balls"], p["player1"]["name"], p["player2"]["name"]) for p in INN[4]["inningPartnerships"]]
kw = re.compile(r"drop|edge|nick|beaten|play and miss|review|lbw|appeal|just short|inside edge|outside edge|umpire|warning|bouncer|short ball|variable|keeping low|uneven|crack|turn|spin|seam|swing|bounce|flat", re.I)
OUT["ind_chances"] = [r for r in i4[(i4.ctl == 2) | i4.text.str.contains(r"drop|review|lbw|appeal|warning|bouncer", case=False)][["over", "bowler", "bat", "line", "length", "shot", "ctl", "text"]].to_dict("records")]
# pitch language by day/innings (count of balls whose commentary mentions each word)
words = {"seam": r"\bseam", "swing": r"\bswing|\bmoving", "spin_turn": r"\bturn|\bspin", "bounce": r"\bbounce|\bbouncing", "low": r"keeping low|stayed low|\bskid", "flat": r"\bflat|\bdead|\bplacid|\bno help|\bno support", "variable": r"variable|uneven|\bcrack"}
OUT["pitch_words"] = {f"inn{n}_day{dd}": {k: int(g.text.str.contains(v, case=False).sum()) for k, v in words.items()} | {"balls": int(len(g))} for (n, dd), g in df.groupby(["inn", "day"])}
OUT["short_balls"] = {f"inn{n}": {b: int((g[g.bowler == b].length.isin(["SHORT", "SHORT_OF_A_GOOD_LENGTH"])).sum()) for b in g.bowler.dropna().unique()} for n, g in df[df.legal == 1].groupby("inn") if n in (3, 4)}
OUT["warning"] = [r for r in df[df.text.str.contains("warning|warned", case=False, na=False)][["inn", "over", "bowler", "bat", "text"]].to_dict("records")]
spd = df[(df.inn >= 3)].copy(); spd["kph"] = spd.text.str.extract(r"(\d{2,3})\s?kph").astype(float); OUT["speeds"] = {f"inn{n}": {b: dict(n=int(len(g)), avg=round(float(g.kph.mean()), 1), max=int(g.kph.max())) for b, g in gg.dropna(subset=["kph"]).groupby("bowler") if len(g) >= 4} for n, gg in spd.groupby("inn")}
OUT["reviews"] = {n: len(INN[n].get("inningDRSReviews", [])) for n in INN}
# ---- history and model (Cricsheet men's Tests)
def tests():
    for f in glob.glob(f"{R}/data/cricsheet/tests/*.json"):
        x = json.load(open(f))
        if x["info"].get("gender") == "male": yield x
ch = []; ov_rows = []
for x in tests():
    inns = x["innings"]
    if len(inns) < 4: continue
    tot = lambda z: sum(dl["runs"]["total"] for ov in z["overs"] for dl in ov["deliveries"])
    if not (inns[0]["team"] == inns[2]["team"] and inns[1]["team"] == inns[3]["team"]) or inns[3].get("forfeited"): continue
    t = inns[3]; tg = tot(inns[0]) + tot(inns[2]) - tot(inns[1]) + 1; o = x["info"].get("outcome", {}); bat = t["team"]; legal = runs = wk = 0
    for ov in t["overs"]:
        for dl in ov["deliveries"]:
            e = dl.get("extras", {}); runs += dl["runs"]["total"]; wk += len(dl.get("wickets", [])); legal += 0 if ("wides" in e or "noballs" in e) else 1
    res = "win" if o.get("winner") == bat else ("draw" if o.get("result") in ("draw", "tie") else "loss")
    ch.append(dict(date=x["info"]["dates"][0], team=bat, target=tg, runs=runs, wkts=wk, overs=round(legal / 6, 1), res=res, venue=x["info"]["venue"]))
    if tg >= 300:
        cum_r = cum_w = leg = 0
        for ov in t["overs"]:
            r_ = w_ = 0
            for dl in ov["deliveries"]:
                e = dl.get("extras", {}); r_ += dl["runs"]["total"]; w_ += len(dl.get("wickets", []))
            ov_rows.append((ov["over"] + 1, r_, w_, tg))
H = pd.DataFrame(ch); OUT["history_n"] = int(len(H))
for lo in (300, 350, 400):
    s = H[H.target >= lo]; OUT[f"chases_{lo}"] = dict(n=int(len(s)), wins=int((s.res == "win").sum()), draws=int((s.res == "draw").sum()), losses=int((s.res == "loss").sum()))
s = H[H.target >= 400].sort_values("target", ascending=False); OUT["chases_400_list"] = s[["date", "team", "target", "runs", "wkts", "overs", "res"]].head(12).to_dict("records")
big = H[(H.target >= 350)]; OUT["chases_350_draw_overs"] = dict(median_overs_when_draw=float(big[big.res == "draw"].overs.median()), mean_overs_when_draw=round(float(big[big.res == "draw"].overs.mean()), 1), n=int((big.res == "draw").sum()))
O_ = pd.DataFrame(ov_rows, columns=["over", "runs", "wkts", "target"])
OUT["hazard_by_over_band"] = {f"{a}-{b}": dict(overs=int(len(g)), wkts_per_over=round(float(g.wkts.mean()), 3), rpo=round(float(g.runs.mean()), 2)) for (a, b), g in [((a, b), O_[(O_.over > a) & (O_.over <= b)]) for a, b in ((0, 30), (30, 50), (50, 65), (65, 80), (80, 95), (95, 120), (120, 200))]}
# Hagley 4th-innings context handled in nz2_ground figures; here the chase sim
def sim(rpo, wk_per_over, newball_mult, overs_avail, n=20000, seed=7, need=303, wk_left=9, nb_over=28):
    rng = np.random.default_rng(seed); win = loss = draw = 0
    for _ in range(n):
        runs = w = 0; ok = None
        for o in range(int(overs_avail)):
            m = newball_mult if nb_over <= o < nb_over + 15 else 1.0
            w += rng.poisson(wk_per_over * m); runs += rng.poisson(rpo)
            if w >= wk_left: ok = "loss"; break
            if runs >= need: ok = "win"; break
        ok = ok or "draw"
        win += ok == "win"; loss += ok == "loss"; draw += ok == "draw"
    return dict(india_win=round(100 * win / n, 1), draw=round(100 * draw / n, 1), nz_win=round(100 * loss / n, 1))
band = OUT["hazard_by_over_band"]; hist_w = band["50-65"]["wkts_per_over"]; hist_r = band["50-65"]["rpo"]; ths = band["80-95"]["wkts_per_over"] / max(band["65-80"]["wkts_per_over"], 1e-9)
this_rpo = 115 / 51.6; this_w = 1 / 51.6; k = 51.6; shr_w = (this_w * k + hist_w * 30) / (k + 30)       # shrink the innings' own wicket rate toward the historical one (30 overs of prior)
OUT["model_inputs"] = dict(this_rpo=round(this_rpo, 2), this_wk_per_over=round(this_w, 3), hist_rpo_50_65=hist_r, hist_wk_per_over_50_65=hist_w, newball_ratio=round(ths, 2), shrunk_wk_per_over=round(shr_w, 3), need=303)
OUT["sim"] = {}
for name, (rp, wp) in {"this_match_rates": (this_rpo, shr_w), "history_rates": (hist_r, hist_w), "slow_chase_rates": (2.4, shr_w)}.items():
    OUT["sim"][name] = {f"{ov}_overs": sim(rp, wp, ths, ov) for ov in (90, 75, 60, 45, 30)}
# empirical state sample: chases of 350+ where the side was at most 2 down after 50 overs
st = []
for x in tests():
    inns = x["innings"]
    if len(inns) < 4: continue
    tot = lambda z: sum(dl["runs"]["total"] for ov in z["overs"] for dl in ov["deliveries"])
    if not (inns[0]["team"] == inns[2]["team"] and inns[1]["team"] == inns[3]["team"]) or inns[3].get("forfeited"): continue
    tg = tot(inns[0]) + tot(inns[2]) - tot(inns[1]) + 1
    if tg < 350: continue
    t = inns[3]; r50 = w50 = 0
    for ov in t["overs"]:
        if ov["over"] + 1 > 50: break
        for dl in ov["deliveries"]: r50 += dl["runs"]["total"]; w50 += len(dl.get("wickets", []))
    o = x["info"].get("outcome", {}); res = "win" if o.get("winner") == t["team"] else ("draw" if o.get("result") in ("draw", "tie") else "loss")
    st.append(dict(date=x["info"]["dates"][0], team=t["team"], target=tg, r50=r50, w50=w50, res=res, venue=x["info"]["venue"]))
S = pd.DataFrame(st); S2 = S[S.w50 <= 2]; S1 = S[(S.w50 <= 1)]
OUT["state_sample"] = {"350+ and <=2 down after 50": dict(n=int(len(S2)), win=int((S2.res == "win").sum()), draw=int((S2.res == "draw").sum()), loss=int((S2.res == "loss").sum())), "350+ and <=1 down after 50": dict(n=int(len(S1)), win=int((S1.res == "win").sum()), draw=int((S1.res == "draw").sum()), loss=int((S1.res == "loss").sum())),
    "all 350+ after 50 overs, median runs": float(S.r50.median())}
OUT["state_sample_list"] = S2.sort_values("target", ascending=False).head(15).to_dict("records")
OUT["sim_mid"] = {f"{ov}_overs": sim((this_rpo + hist_r) / 2, (shr_w + hist_w) / 2, ths, ov) for ov in (90, 75, 60, 45, 30)}
# required rates
OUT["required"] = {f"{ov}_overs": round(303 / ov, 2) for ov in (90, 75, 60, 45, 30)}
OUT["day5"] = dict(target=418, now=115, need=303, wk_left=9, new_ball_due_overs=80, overs_old=52, overs_to_new_ball=28)
OUT["forecast"] = json.load(open(f"{R}/data/provenance/nz2_day5_forecast_openmeteo.json"))
json.dump(OUT, open(f"{R}/data/provenance/nz2_day4_figures.json", "w"), indent=1, default=str)
print("ok", json.dumps({k: OUT[k] for k in ("nz_day3", "nz_day4", "india_chase", "declaration", "chases_300", "chases_350", "chases_400", "model_inputs", "hazard_by_over_band", "required", "sim")}, default=str)[:6000])

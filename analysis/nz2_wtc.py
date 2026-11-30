"""WTC 2025-27 impact of the NZ v IND 2nd Test and the 'go all in?' question. Table as of 25 Nov 2026 (includes the 1st Test draw; the 2nd Test not yet): points = 12 W + 4 D - deductions, PCT = points / (12 x matches).
Fixtures remaining: India (NZ 2nd Test + 5 v Australia at home), NZ (this + 4 at Australia + 2 v Sri Lanka at home + 2 at Pakistan), Australia (4 v NZ at home + 5 at India), South Africa (3 v England at home + 2 at Sri Lanka), England (3 at SA + 2 at Bangladesh), Sri Lanka (2 v SA home + 2 v NZ away), Bangladesh (2 v England home), Pakistan (2 v NZ home).
Illustrative model, not a forecast.   python3 analysis/nz2_wtc.py -> data/provenance/nz2_wtc_figures.json"""
import json, os, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = {"SA": (9, 84), "AUS": (13, 108), "NZ": (7, 56), "IND": (12, 72), "ENG": (16, 74), "BAN": (10, 44), "WI": (14, 46), "SL": (8, 13), "PAK": (11, 16)}      # matches, points (as of 25 Nov 2026)
for k, (m, p) in T.items(): pass
pct = lambda m, p: round(100 * p / (12 * m), 2)
OUT = {"table": {k: dict(m=m, pts=p, pct=pct(m, p)) for k, (m, p) in T.items()}}
# the 2nd Test's effect on the two teams
i_m, i_p = T["IND"]; n_m, n_p = T["NZ"]
OUT["this_test"] = {"IND": {r: dict(pts=i_p + x, pct=pct(i_m + 1, i_p + x)) for r, x in (("win", 12), ("draw", 4), ("loss", 0))}, "NZ": {r: dict(pts=n_p + x, pct=pct(n_m + 1, n_p + x)) for r, x in (("NZ win", 12), ("draw", 4), ("NZ loss", 0))}}
# India's ceiling after each result (win all 5 v Australia) and with one draw
for r, x in (("win", 12), ("draw", 4), ("loss", 0)):
    OUT["this_test"]["IND"][r]["ceiling_5_0"] = pct(i_m + 6, i_p + x + 60); OUT["this_test"]["IND"][r]["after_4_1"] = pct(i_m + 6, i_p + x + 48 + 0); OUT["this_test"]["IND"][r]["after_3_2"] = pct(i_m + 6, i_p + x + 36); OUT["this_test"]["IND"][r]["after_3_1_1d"] = pct(i_m + 6, i_p + x + 36 + 4)
# remaining fixtures: (home, away, n_tests)
FIX = [("NZ", "IND", 1), ("AUS", "NZ", 4), ("NZ", "SL", 2), ("PAK", "NZ", 2), ("IND", "AUS", 5), ("SA", "ENG", 3), ("SL", "SA", 2), ("BAN", "ENG", 2)]
# strength: PCT-to-date shrunk toward 50% (120 points-contested of prior); home edge and a 1.2 slope; draw share from the cycle's history (about 20-25%)
s = {k: (p + 60) / (12 * m + 120) for k, (m, p) in T.items()}
def probs(h, a, hom=0.07):
    d = s[h] - s[a]; w = min(max(0.30 + 1.2 * d + hom, 0.05), 0.85); l = min(max(0.30 - 1.2 * d - hom, 0.05), 0.85); dr = max(1 - w - l, 0.05); z = w + l + dr; return w / z, dr / z, l / z
rng = np.random.default_rng(11)
def cycle(first_result=None, n=20000, force=None):
    top2 = {k: 0 for k in T}; ind_pct = []
    for _ in range(n):
        pts = {k: p for k, (m, p) in T.items()}; mt = {k: m for k, (m, p) in T.items()}
        for h, a, k in FIX:
            for t in range(k):
                if (h, a) == ("NZ", "IND") and first_result:
                    r = first_result
                elif force and (h, a) == force[0]:
                    r = force[1]
                else:
                    pw, pd, pl = probs(h, a); u = rng.random(); r = "H" if u < pw else ("D" if u < pw + pd else "A")
                if (h, a) == ("NZ", "IND") and first_result: r = {"win": "A", "draw": "D", "loss": "H"}[first_result]
                mt[h] += 1; mt[a] += 1
                if r == "H": pts[h] += 12
                elif r == "A": pts[a] += 12
                else: pts[h] += 4; pts[a] += 4
        P = {k: pts[k] / (12 * mt[k]) for k in T}; order = sorted(P, key=lambda k: -P[k])
        for k in order[:2]: top2[k] += 1
        ind_pct.append(P["IND"])
    return {k: round(100 * v / n, 1) for k, v in top2.items() if k in ("SA", "AUS", "NZ", "IND", "ENG")}, round(100 * float(np.mean(ind_pct)), 1)
OUT["cycle"] = {}
for r in ("win", "draw", "loss"):
    t2, mp = cycle(first_result=r); OUT["cycle"][f"IND_{r}"] = dict(top2=t2, ind_mean_pct=mp)
t2, mp = cycle(); OUT["cycle"]["unconditional"] = dict(top2=t2, ind_mean_pct=mp)
t2, mp = cycle(first_result="draw", force=(("IND", "AUS"), "H")); OUT["cycle"]["IND_draw_then_5_0"] = dict(top2=t2, ind_mean_pct=mp)
t2, mp = cycle(first_result="loss", force=(("IND", "AUS"), "H")); OUT["cycle"]["IND_loss_then_5_0"] = dict(top2=t2, ind_mean_pct=mp)
t2, mp = cycle(first_result="win", force=(("IND", "AUS"), "H")); OUT["cycle"]["IND_win_then_5_0"] = dict(top2=t2, ind_mean_pct=mp)
OUT["strength"] = {k: round(v, 3) for k, v in s.items()}
# the all-in decision: expected points for India in this Test (win 12, draw 4, loss 0) by strategy and overs available
def play(rpo, wk, nbm, overs, n=20000, need=303, switch=None, seed=3):
    r_ = np.random.default_rng(seed); W = D = L = 0
    for _ in range(n):
        runs = w = 0; res = "D"
        for o in range(int(overs)):
            m = nbm if 28 <= o < 43 else 1.0; rp, wp = rpo, wk
            if switch:                                        # attack only while the chase is alive (required rate <= switch and 5+ wickets in hand); otherwise bat for the draw
                reqr = (need - runs) / max(1, overs - o)
                if reqr > switch or (9 - w) < 5: rp, wp = 2.2, wk * .8
                else: rp, wp = max(rpo, reqr + .3), wk * 1.8
            w += r_.poisson(wp * m); runs += r_.poisson(rp)
            if w >= 9: res = "L"; break
            if runs >= need: res = "W"; break
        W += res == "W"; D += res == "D"; L += res == "L"
    return dict(win=round(100 * W / n, 1), draw=round(100 * D / n, 1), loss=round(100 * L / n, 1), exp_pts=round((12 * W + 4 * D) / n, 2))
mid_w = 0.083; OUT["allin"] = {}
for overs in (45, 60, 75, 90):
    OUT["allin"][f"{overs}_overs"] = {"bat_for_time (2.2 an over)": play(2.2, mid_w, 1.5, overs), "all_in_from_ball_one (3.8 an over, wickets x2.2)": play(3.8, mid_w * 2.2, 1.5, overs), "attack_only_if_alive (adaptive)": play(2.2, mid_w, 1.5, overs, switch=4.6)}
w = {45: .2, 60: .4, 75: .25, 90: .15}      # rough weather weights: rain from midday, heavier late
OUT["weather_weights"] = w; OUT["allin_weighted"] = {k: round(sum(w[int(o.split("_")[0])] * OUT["allin"][o][k]["exp_pts"] for o in OUT["allin"]), 2) for k in OUT["allin"]["60_overs"]}
OUT["allin_weighted_outcomes"] = {k: {x: round(sum(w[int(o.split("_")[0])] * OUT["allin"][o][k][x] for o in OUT["allin"]), 1) for x in ("win", "draw", "loss")} for k in OUT["allin"]["60_overs"]}
json.dump(OUT, open(f"{R}/data/provenance/nz2_wtc_figures.json", "w"), indent=1)
print(json.dumps({k: OUT[k] for k in ("table", "this_test", "cycle", "allin_weighted", "allin_weighted_outcomes")}, indent=0)[:5000])

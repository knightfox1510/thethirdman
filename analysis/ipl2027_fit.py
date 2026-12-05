"""Pool candidates per team need (IPL 2024-26 quality vs league, official list availability). Prints/saves data/provenance/ipl2027_fit.json."""
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(f"{R}/data/provenance/ipl2027_all_teams.json")); P = json.load(open(f"{R}/data/provenance/ipl2027_pool_stats.json"))["pool"]
LAB = {"bat_pp": "opener / powerplay bat", "bat_mid": "middle-order bat", "bat_death": "finisher", "pace_pp": "new-ball pace", "spin_mid": "middle-overs spin", "pace_death": "death pace"}
MINB = {"bat_pp": 60, "bat_mid": 80, "bat_death": 40, "pace_pp": 48, "spin_mid": 60, "pace_death": 36}
LGQ = {k: v["q"] for k, v in A["league"].items()}
def edge(role, q): return (q - LGQ[role]) / LGQ[role] * (1 if role.startswith("bat") else -1)
res = {}
for t, v in A["teams"].items():
    needs = sorted(((r, c["idx"]) for r, c in v["cap"].items()), key=lambda x: x[1])[:3]
    needs = [(r, i) for r, i in needs if i < 0.9]
    ov = v["open"]["overseas_slots"]; res[t] = {"needs": [(r, i) for r, i in needs], "cands": {}}
    for r, i in needs:
        cs = []
        for p in P:
            s = p["stats"].get(r)
            if not s or s["b"] < MINB[r]: continue
            if p["name"] in sum(([x] for x in v["squad"]), []): continue
            e = edge(r, s["q"]); cs.append((round(e, 3), p["name"], p["country"], p["spec"], p["base_lakh"], s["b"], s["q"], p["team26"], p["m26"], p["caps"]))
        cs.sort(reverse=True); res[t]["cands"][r] = cs[:7]
json.dump(res, open(f"{R}/data/provenance/ipl2027_fit.json", "w"), indent=1, ensure_ascii=False)
for t, v in res.items():
    print(f"\n== {t} (purse {A['teams'][t]['open']['purse_cr']}, slots {A['teams'][t]['open']['slots']}, ov {A['teams'][t]['open']['overseas_slots']}) needs:", [(LAB[r], i) for r, i in v["needs"]])
    for r, cs in v["cands"].items():
        print(" ", LAB[r], "(league", LGQ[r], ")")
        for c in cs: print("    %-22s %-12s %s base %.2fcr  %d balls  q=%s  26:%s/%s %s" % (c[1], c[2], c[3][:4], c[4]/100, c[5], c[6], c[7] or "-", c[8], c[9]))

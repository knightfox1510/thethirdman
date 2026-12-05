"""Parse the official TATA IPL 2027 auction list (3 Dec 2026, 282 players) into data/ipl2027/pool.json."""
import re, json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CTRY = ["New Zealand", "South Africa", "Sri Lanka", "West Indies", "United States", "USA", "Hong Kong", "United Arab Emirates", "Papua New Guinea", "Afghanistan", "Australia", "Bangladesh", "England", "India", "Ireland", "Namibia", "Nepal", "Netherlands", "Oman", "Scotland", "Zimbabwe", "Canada", "Italy", "Jersey", "Uganda", "Pakistan", "Singapore", "Denmark", "Germany"]
TEAMS = {"CSK", "MI", "RCB", "KKR", "SRH", "RR", "DC", "PBKS", "GT", "LSG"}
out = []
for ln in open(f"{R}/data/ipl2027/auction_list_3dec.txt", errors="ignore"):
    t = ln.split()
    if len(t) < 12 or not (t[0].isdigit() and t[1].isdigit() and re.match(r"[A-Z]{2,3}\d", t[2])): continue
    ci = next((i for i in range(3, len(t)) if " ".join(t[i:i + 2]) in CTRY or t[i] in CTRY), None)
    if ci is None: print("no country", ln[:80]); continue
    cl = 2 if " ".join(t[ci:ci + 2]) in CTRY else 1
    name = " ".join(t[3:ci]); rest = t[ci + cl:]
    cua = next((i for i, x in enumerate(rest) if x in ("Capped", "Uncapped", "Associate")), None)
    if cua is None: print("no cua", ln[:80]); continue
    price = int(rest[cua + 1]); spec = next((x for x in rest if x in ("BATTER", "BOWLER", "ALL-ROUNDER", "WICKETKEEPER")), "")
    team = next((x for x in rest[:cua] if x in TEAMS), ""); tm = rest.index(team) if team else None
    m26 = int(rest[tm + 1]) if team and tm + 1 < cua and rest[tm + 1].isdigit() else None
    pre = rest[:tm if team else cua]; nums = [int(x) for x in pre if x.isdigit()]
    age = int(rest[next(i for i, x in enumerate(rest) if re.match(r"\d\d$", x))]) if any(re.match(r"\d\d$", x) for x in rest) else None
    hand = next((x for x in rest if x in ("RHB", "LHB")), ""); style = " ".join(x for x in rest[:cua] if x.isupper() and x not in ("RHB", "LHB", "BATTER", "BOWLER", "ALL-ROUNDER", "WICKETKEEPER") and x not in TEAMS)
    out.append({"sr": int(t[0]), "set": int(t[1]), "code": t[2], "name": name, "country": " ".join(t[ci:ci + cl]), "spec": spec, "hand": hand, "caps": rest[cua], "base_lakh": price, "team26": team, "m26": m26, "style": style, "line": " ".join(t)})
json.dump(out, open(f"{R}/data/ipl2027/pool.json", "w"), indent=1, ensure_ascii=False); print(len(out), "players")

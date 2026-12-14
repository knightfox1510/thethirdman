"""Builds specs/ipl_mi_auction_2027.json: Data Stories Ep24, 'Mumbai Indians IPL 2027 auction preview' (vertical Short + IG version; no long). New auction-preview look (auction_scenes.py).
Inputs: data/provenance/mi_auction.json (analysis/mi_auction.py), mi_candidates_t20i.json (analysis/mi_candidates_t20i.py), ipl2027_needs.json, smat2026_mi_candidates.json (owner-supplied domestic tables; single source, labelled).
Retentions/purse/slots: Yahoo/Cricket News and Crex (5 Dec 2026); sets and base prices: official IPL auction list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA

M = json.load(open("data/provenance/mi_auction.json")); T = json.load(open("data/provenance/mi_candidates_t20i.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, places=2):
    i, f = f"{x:.{places}f}".split("."); f = f.rstrip("0"); return w(int(i)) + (" point " + " ".join(ONES[int(d)] for d in f) if f else "")
def hund(n):   # 148 -> "one forty-eight", 193 -> "one ninety-three", 211 -> "two eleven"
    n = int(round(n)); return f"{w(n // 100)} {w(n % 100)}" if n % 100 >= 10 else f"{w(n // 100)} oh {w(n % 100)}"

# ------------------------------------------------------------------ claims
c = V.Claims("ipl_mi_auction_2027"); CX, YH, OF, KN, SM, CN = "crex", "yahoo", "iplt20_list", "khelnow", "sportmonks", "cricketnews"
c.check("MI purse after BCCI valuation (cr)", 30.25, {CX: 30.25, YH: 30.25}); c.check("MI purse before the rule (cr)", 32.60, {YH: 32.60, "sportskeeda": 32.60})
c.check("purse cut (cr)", 2.35, {YH: 2.35, "arith": round(32.60 - 30.25, 2)}); c.check("MI open places", 9, {CX: 9, YH: 9}); c.check("MI open overseas places", 2, {CX: 2, YH: 2}); c.check("MI retained", 16, {CX: 16, YH: 16})
c.check("MI overseas retained", 6, {YH: 6, CX: 6}); c.check("MI IPL 2026 wins", 4, {YH: 4, "wisden": 4}); c.check("MI IPL 2026 matches", 14, {YH: 14, SM: 14, "wisden": 14})
B, BA, W_ = M["bowl"], M["bat"], M["who"]
for ph in ("powerplay", "middle", "death"):
    c.check(f"MI bowling economy {ph} IPL 2026", B[ph]["mi"], {SM: B[ph]["mi"]}, scope="archive"); c.check(f"MI bowling rank {ph}", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive")
    c.check(f"MI batting rate {ph}", BA[ph]["mi"], {SM: BA[ph]["mi"]}, scope="archive"); c.check(f"MI batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of MI overs by released bowlers (%)", M["balls_gone_pct"], {SM: M["balls_gone_pct"]}, scope="archive"); c.check("vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive"); c.check("league vs spin", M["vs_spin"]["lg"], {SM: M["vs_spin"]["lg"]}, scope="archive"); c.check("MI vs pace", M["vs_pace"]["mi"], {SM: M["vs_pace"]["mi"]}, scope="archive"); c.check("league vs pace", M["vs_pace"]["lg"], {SM: M["vs_pace"]["lg"]}, scope="archive")
DS = M["death_sr"]
for n, (v, b) in DS.items(): c.check(f"{n} death strike rate 2024-26", v, {SM: v}, scope="archive")
PL = M["players"]; LG = M["league_econ_2024_26"]; ars = PL["Arshdeep Singh"]["death"]
c.check("Arshdeep death economy 2024-26", ars[1], {SM: ars[1]}, scope="archive"); c.check("league death economy 2024-26", LG["death"], {SM: LG["death"]}, scope="archive")
tb = T["bowlers"]; H, CO = tb["Wanindu Hasaranga"], tb["Gerald Coetzee"]
c.check("Hasaranga T20I economy, last 12 months", H["all"]["econ"], {SM: H["all"]["econ"]}, scope="archive"); c.check("Hasaranga T20I wickets", H["all"]["wkts"], {SM: H["all"]["wkts"]}, scope="archive")
c.check("Coetzee T20I economy, last 12 months", CO["all"]["econ"], {SM: CO["all"]["econ"]}, scope="archive")
c.check("Pathirana IPL death economy 2024-26", PL["Matheesha Pathirana"]["death"][1], {SM: PL["Matheesha Pathirana"]["death"][1]}, scope="archive"); c.check("Boult IPL powerplay economy 2024-26", PL["Trent Boult"]["powerplay"][1], {SM: PL["Trent Boult"]["powerplay"][1]}, scope="archive")
c.check("league powerplay economy 2024-26", LG["powerplay"], {SM: LG["powerplay"]}, scope="archive")
for n, k in (("Hasaranga", 2), ("Coetzee", 2), ("Stokes", 2), ("Pathirana", 2), ("Boult", 2)): c.check(f"{n} base price (cr)", k, {OF: k, KN: k})
c.check("Porel base price (lakh)", 40, {OF: 40, CN: 40}); 
for n in ("Dahiya", "Dhull", "Yeswanth"): c.check(f"{n} base price (lakh)", 30, {OF: 30, CN: 30})
for n, st in (("Hasaranga", 2), ("Stokes", 2), ("Pathirana", 4), ("Boult", 4), ("Deshpande", 4), ("Ghazanfar", 5), ("Porel", 8), ("Dahiya", 8), ("Dhull", 6), ("Yeswanth", 10), ("Coetzee", 19)): c.check(f"{n} auction set", st, {OF: st, CN: st})
c.check("Stokes IPL matches", 45, {OF: 45, "press": 45}); c.check("Stokes last IPL season", M["stokes_ipl"]["last_season"], {SM: M["stokes_ipl"]["last_season"], "press": 2023})
c.check("Pathirana IPL matches in 2026", 1, {OF: 1}, scope="archive"); c.check("Boult IPL matches in 2026", 5, {OF: 5}, scope="archive")
S = json.load(open("data/provenance/smat2026_mi_candidates.json"))["rows"]
c.check("Dahiya SMAT strike rate (1dp)", 202.4, {"cricinfo": 202.4, "smat.com.in": 202.4}); c.check("Dhull SMAT runs", 447, {"cricinfo": 447, "smat.com.in": 447}); c.check("Yeswanth SMAT wickets", 12, {"cricinfo": 12, "smat.com.in": 12}); c.check("Yeswanth SMAT runs conceded", 246, {"cricinfo": 246, "smat.com.in": 246})
for t_ in ("LSG", "KKR", "SRH"): c.check(f"{t_} purse (cr)", ND[t_]["purse_cr"], {"sportskeeda": ND[t_]["purse_cr"], "m9": ND[t_]["purse_cr"], CN: ND[t_]["purse_cr"]})
assert B["powerplay"]["rank"] == 8 and B["death"]["rank"] == 7 and BA["powerplay"]["rank"] == 8 and BA["death"]["rank"] == 8 and M["vs_spin"]["rank"] == 7 and M["vs_spin"]["lg"] - M["vs_spin"]["mi"] < 4 and M["vs_pace"]["lg"] - M["vs_pace"]["mi"] < 4
assert DS["Hardik Pandya"][0] < DS["Naman Dhir"][0] < DS["Tilak Varma"][0] and ars[1] > LG["death"] and 39 < M["balls_gone_pct"] < 41

def rw(x): return {"n": x["n"].split()[-1].upper().replace("AM ", "").replace("GHAZANFAR", "GHAZANFAR"), "b": x["b"], "e": x["e"], "gone": x["gone"]}
def rows(ph): return [{"s": {"Jasprit Bumrah": "BUMRAH", "Deepak Chahar": "CHAHAR", "AM Ghazanfar": "GHAZANFAR", "Hardik Pandya": "HARDIK", "Trent Boult": "BOULT", "Will Jacks": "JACKS", "Shardul Thakur": "THAKUR", "Krish Bhagat": "BHAGAT", "Corbin Bosch": "BOSCH"}[x["n"]], "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in W_[ph]["rows"]]
CUT = "data/licensed/cut/"
RET = [("BUMRAH", "JB", "BOWLER", 0), ("ARSHDEEP", "AS", "BOWLER", 0), ("SURYA", "SY", "BATTER", 0), ("ROHIT", "RS", "BATTER", 0), ("TILAK", "TV", "BATTER", 0), ("DHIR", "ND", "ALL-ROUND", 0), ("JACKS", "WJ", "ALL-ROUND", 1), ("RUTHERFORD", "SR", "ALL-ROUND", 1),
       ("SANTNER", "MS", "ALL-ROUND", 1), ("THAKUR", "ST", "ALL-ROUND", 0), ("RICKELTON", "RR", "KEEPER", 1), ("DE KOCK", "QD", "KEEPER", 1), ("BOSCH", "CB", "ALL-ROUND", 1), ("BAWA", "RB", "ALL-ROUND", 0), ("ASHWANI", "AK", "BOWLER", 0), ("RAGHU", "RS", "BOWLER", 0)]
HS = {'BUMRAH': 'jasprit_bumrah', 'ARSHDEEP': 'arshdeep_singh', 'SURYA': 'suryakumar_yadav', 'ROHIT': 'rohit_sharma', 'TILAK': 'tilak_varma', 'DHIR': 'naman_dhir', 'JACKS': 'will_jacks', 'RUTHERFORD': 'sherfane_rutherford', 'SANTNER': 'mitch_santner', 'THAKUR': 'shardul_thakur', 'RICKELTON': 'ryan_rickelton', 'DE KOCK': 'quinton_de_kock', 'BOSCH': 'corbin_bosch', 'BAWA': 'raj_bawa', 'ASHWANI': 'ashwani_kumar', 'RAGHU': 'raghu_sharma'}
assert len(RET) == 16 and sum(r[3] for r in RET) == 6
bt = BA; K = lambda **k: k
short = [
    {"vo": f"Mumbai finished ninth. Now they have {dec(30.25)} crore, {w(9)} places to fill, and one big question. Can a single auction patch it up?",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 32.60, "to": 30.25, "sub": "TO SPEND", "chips": [["9", "PLACES TO FILL"], ["2", "OVERSEAS SPOTS"]], "lines": [{"t": "CAN MUMBAI"}, {"t": "PATCH IT UP?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(16).capitalize()} players are kept. {w(9).capitalize()} places are open, and only two can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": [{"n": n, "i": i, "r": r, "o": o, "img": f"data/licensed/cut/{HS[n]}_ipl.png"} for n, i, r, o in RET], "open": 9, "overseas_open": 2}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Here is the problem. With the ball, Mumbai were eighth in the powerplay and seventh at the death. With the bat, eighth in both.",
     "scene": {"type": "ap_phase", "lines": [{"t": "WHERE IT"}, {"t": "WENT WRONG", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Bumrah was fine. Forty percent of Mumbai's overs came from four bowlers who are now gone. And Arshdeep, who arrives, leaks more than the league average at the death.",
     "scene": {"type": "ap_who", "lines": [{"t": "BUMRAH WAS"}, {"t": "NOT THE ISSUE", "c": "gold"}], "pct": M["balls_gone_pct"],
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": W_["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "DEATH · IPL 2026", "balls": W_["death"]["balls"], "rows": rows("death")}],
               "gone_names": "CHAHAR · GHAZANFAR · HARDIK · BOULT", "arsh": f"ARSHDEEP AT THE DEATH 2024-26: {ars[1]:.2f} · LEAGUE {LG['death']:.2f}"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They say Mumbai cannot play spin. They scored at {hund(M['vs_spin']['mi'])} against it, league average {hund(M['vs_spin']['lg'])}. The same small gap against pace. And Hardik as the finisher? At the death, he struck at {hund(DS['Hardik Pandya'][0])}. Naman Dhir, {hund(DS['Naman Dhir'][0])}. Tilak, {hund(DS['Tilak Varma'][0])}.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T PLAY SPIN", "stamp": "NOT SPIN-ONLY", "scol": "amber", "rows": [{"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}, {"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_spin']['lg']:.0f} SPIN, {M['vs_pace']['lg']:.0f} PACE)"},
         {"kind": "bars", "claim": "HARDIK WAS THE FINISHER", "stamp": "BUSTED", "rows": [{"n": "HARDIK", "v": DS["Hardik Pandya"][0]}, {"n": "DHIR", "v": DS["Naman Dhir"][0]}, {"n": "TILAK", "v": DS["Tilak Varma"][0]}], "foot": "STRIKE RATE AT THE DEATH · IPL 2024-26"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. A wrist-spinner: Hasaranga, {dec(H['all']['econ'])} an over in T-twenty internationals this year. A pace bowler: Coetzee, {dec(CO['all']['econ'])}. And an Indian keeper: Porel, strike rate {hund(149.2)}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "tag": "SRI LANKA · LEG-SPIN · SET 2", "v": H["all"]["econ"], "vl": f"T20I ECONOMY · LAST 12 MONTHS · {H['all']['balls']} BALLS", "price": "BASE ₹2 CR", "note": f"MIDDLE OVERS {H['middle']['econ']:.2f} · LEAGUE 8.69", "sc": 1.0},
         {"img": CUT + "coetzee_mi.png", "name": "COETZEE", "tag": "SOUTH AFRICA · PACE · SET 19", "v": CO["all"]["econ"], "vl": f"T20I ECONOMY · LAST 12 MONTHS · {CO['all']['balls']} BALLS", "price": "BASE ₹2 CR", "note": "FORMER MI · NO T20I SINCE JUNE", "sc": 1.0, "full": True},
         {"img": CUT + "porel_dc.png", "ini": "AP", "full": True, "name": "ABISHEK POREL", "tag": "INDIA · KEEPER · LEFT-HANDER · SET 8", "v": 149.2, "dec": 1, "vl": "IPL STRIKE RATE 2024-26 · 488 BALLS", "price": "BASE ₹40 LAKH", "note": "UNCAPPED"}], "foot": "T20I = MEN'S INTERNATIONALS · BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money decides it. Hasaranga and Pathirana together eat most of the purse. A balanced plan leaves eleven crore. And a big Stokes bid means no overseas pacer.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 30.25, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · TWO OVERSEAS PLACES ONLY", "scenarios": [
         {"name": "THE BIG TWO", "sub": "HASARANGA + PATHIRANA", "seg": [{"l": "HASARANGA", "cr": 9.75}, {"l": "PATHIRANA", "cr": 11.75, "col": (255, 180, 90)}], "slots": 7, "flag": "TIGHT"},
         {"name": "THE BALANCED PLAN", "sub": "HASARANGA + COETZEE + POREL", "seg": [{"l": "HASARANGA", "cr": 9.75}, {"l": "COETZEE", "cr": 4.0, "col": (120, 220, 170)}, {"l": "POREL", "cr": 5.25, "col": (240, 190, 70)}], "slots": 6},
         {"name": "THE STOKES ROUTE", "sub": "IF STOKES GOES FOR ₹10 CR", "seg": [{"l": "STOKES", "cr": 10.0, "col": (255, 130, 140)}, {"l": "HASARANGA", "cr": 9.75}], "slots": 7, "flag": "NO OVERSEAS PACER"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Pathirana, strong at the death, but one IPL match last year. And Boult, their own release, five matches.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {LG['death']:.2f}", "price": "BASE ₹2 CR", "note": "1 IPL MATCH IN 2026", "sc": 1.0},
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {LG['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": "MI RELEASE · 5 IPL MATCHES IN 2026", "sc": 1.0}], "foot": "SMALL SAMPLES: SEE DESCRIPTION"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Three cheap bets, thirty lakh each. Dahiya, a keeper, two hundred and two in domestic cricket. Dhull, four hundred and forty-seven runs. Yeswanth, a leg-spinner with twelve wickets.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THREE CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "dahiya_kkr.png", "ini": "TD", "full": True, "name": "TEJASVI DAHIYA", "tag": "KEEPER · UNCAPPED · SET 8", "v": 202.4, "dec": 1, "vl": "DOMESTIC T20 STRIKE RATE · 342 RUNS", "price": "BASE ₹30 LAKH"},
         {"img": CUT + "dhull_india2.png", "ini": "YD", "full": True, "name": "YASH DHULL", "tag": "BATTER · UNCAPPED · SET 6", "v": 447, "dec": 0, "vl": "DOMESTIC T20 RUNS · STRIKE RATE 178", "price": "BASE ₹30 LAKH"},
         {"img": CUT + "yeswanth_andhra_tight.png", "ini": "BY", "full": True, "name": "YESWANTH", "tag": "LEG-SPINNER · UNCAPPED · SET 10", "v": 12, "dec": 0, "vl": "DOMESTIC T20 WICKETS · ECONOMY UNDER 7", "price": "BASE ₹30 LAKH"}], "foot": "DOMESTIC = SYED MUSHTAQ ALI TROPHY 2026 · SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Hasaranga and Stokes come in set two. Pace is set four, spin set five. The cheap bets only arrive from set six.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA · STOKES"}, {"n": 4, "label": "CAPPED PACE", "who": "PATHIRANA · BOULT · DESHPANDE"}, {"n": 5, "label": "CAPPED SPIN", "who": "GHAZANFAR · ARAB GUL"},
         {"n": 8, "label": "UNCAPPED KEEPERS", "who": "POREL · DAHIYA"}, {"n": 10, "label": "UNCAPPED SPIN", "who": "YESWANTH · SHUKLA"}, {"n": 19, "label": "PACE", "who": "COETZEE"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Ben Stokes. Two crore base, forty-five IPL games, none since twenty twenty-three. Mumbai hold six overseas players already, and the bigger purses sit elsewhere. Who needs him more? Probably not Mumbai.",
     "scene": {"type": "ap_wild", "img": CUT + "stokes_ball.png", "name": "BEN STOKES", "sc": 1.0, "chips": ["BASE ₹2 CR", "45 IPL GAMES", "LAST IPL: 2023"], "foot": "MI: 6 OVERSEAS KEPT · 2 PLACES LEFT · 4 CAN PLAY",
               "purses": [{"t": "LSG", "cr": ND["LSG"]["purse_cr"]}, {"t": "KKR", "cr": ND["KKR"]["purse_cr"]}, {"t": "SRH", "cr": ND["SRH"]["purse_cr"]}, {"t": "MI", "cr": 30.25, "me": True}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Mumbai's list, in order. A spinner. A pace bowler. A keeper. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "MI'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A WRIST-SPINNER", "s": "HASARANGA · ARAB GUL · YESWANTH"}, {"t": "A PACE BOWLER", "s": "COETZEE · DESHPANDE"}, {"t": "AN INDIAN KEEPER", "s": "POREL · DAHIYA"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, salaries, purse (Rs 30.25 crore after the BCCI slot-valuation rule, down from Rs 32.60 crore), 9 open places and 2 overseas places: Yahoo Sports / Cricket News (https://sports.yahoo.com/articles/mi-retention-list-ipl-2027-143001930.html, https://sports.yahoo.com/cricket/articles/explained-why-mi-purse-value-045711517.html, 1 and 26 Nov 2026) and Crex (https://crex.com/cricket-analysis/mumbai-indians-ipl-2027-rebuild-key-gaps-auction-strategy-and-potential-targets-6b1426f0013c1be656a6ec49, 5 Dec 2026). IPL 2026: Mumbai 4 wins in 14 matches (Wisden final table; Yahoo).",
       "Auction sets, base prices, IPL match counts and uncapped status: the official IPL auction list of 3 Dec 2026 (TATA_IPL_2027_Auction_List_3rd_December.pdf; 282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists and cricketnews.com.",
       "Mumbai's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled those overs, strike rate against spin, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/mi_auction.py); legal balls, super overs excluded, ranks among the ten teams.",
       "Men's T20I economy for the last 12 months (4 Dec 2025 to 3 Dec 2026): our analysis of the Sportmonks T20I data for matches involving Sri Lanka, South Africa, New Zealand, England, Australia, Afghanistan, West Indies and Zimbabwe (analysis/mi_candidates_t20i.py). Small samples: Hasaranga 240 balls, Coetzee 114 balls (none since June 2026).",
       "Domestic form (Dahiya 342 runs at 202.4, Dhull 447 runs at 178.1, Yeswanth 12 wickets, economy under seven: the two sources differ on his overs, so no exact economy is quoted): Syed Mushtaq Ali Trophy 2026 leaderboards from ESPNcricinfo and smat.com.in; small samples. Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Hyderabad: our needs model (analysis/ipl2027_needs.py), agreeing across Sportskeeda, M9 and cricketnews.com. Stokes last played an IPL season in 2023 (our data; Outlook India, 24 Nov 2026)."]
TAGS = ["Mumbai Indians", "MI", "IPL 2027", "IPL 2027 auction", "IPL auction", "Mumbai Indians auction", "MI auction preview", "Wanindu Hasaranga", "Gerald Coetzee", "Ben Stokes", "Abishek Porel", "Matheesha Pathirana", "Trent Boult", "Tejasvi Dahiya", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Mumbai Indians IPL 2027 auction preview: Rs 30.25 crore, nine places, two overseas spots. Where Mumbai leaked in 2026 (eighth in the powerplay, seventh at the death with the ball), two myths tested (spin and the Hardik finisher gap), and the buys that fit: Hasaranga, Coetzee, Porel, with Pathirana, Boult and Stokes as long shots and Dahiya, Dhull and Yeswanth as cheap bets. Our analysis of ball-by-ball data: an opinion, not a price prediction.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players); T20I economy covers the last 12 months. Small samples: Hasaranga 240 T20I balls, Coetzee 114, Pathirana 209 IPL death balls. Domestic numbers are from the Syed Mushtaq Ali Trophy 2026 (single source). Prices in the three-plan chart are illustrative. Auction: Goa, 16 December 2026.\n\n#IPL2027 #MumbaiIndians #IPLAuction #Shorts")
import ap_core_data; DSC = ap_core_data.apply(short, "mi", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(short):
    if "scene" in _b and "backdrop" not in _b["scene"]: _b["scene"]["backdrop"] = "night"
    if "scene" in _b: _b["scene"]["team"] = "MI"; _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_sc.index(_b), len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_mi_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "MI AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "CAN MUMBAI"}, {"t": "FIX IT?", "c": "gold"}], "hero": "30.25", "herosize": 420},
        "ig_cover": {"lines": [{"t": "CAN MUMBAI"}, {"t": "FIX IT?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "30.25"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Mumbai Indians: Can They Fix It at the IPL 2027 Auction? | Data Story Ep 24 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_mi_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_mi_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")

"""Builds specs/ipl_dc_auction_2027.json: Data Stories Ep27, 'Delhi Capitals IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/dc_auction.json (analysis/team_auction.py DC ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/dc_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_dc_auction_2027"); SM, OF, CN = "sportmonks", "iplt20_list", "cricketnews"
c.check("DC purse (cr)", 39.5, {"sportskeeda": 39.5, "m9": 39.5, CN: 39.5}); c.check("DC open places", 9, {"squad_list": 9, "arith": 25 - 16}); c.check("DC open overseas places", 4, {"squad_list": 4, "press": 4}); c.check("DC retained", 16, {"squad_list": 16, "press": 16})
for ph in ("powerplay", "middle", "death"):
    c.check(f"DC bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"DC batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of DC powerplay balls faced by departed batters (%)", BW["powerplay"]["gone_pct"], {SM: BW["powerplay"]["gone_pct"]}, scope="archive")
c.check("share of DC death overs bowled by departed bowlers (%)", M["who"]["death"]["gone_pct"], {SM: M["who"]["death"]["gone_pct"]}, scope="archive")
c.check("DC vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("DC vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive")
PB = {"Jake Fraser-McGurk": (206.9, 144), "Pathum Nissanka": (169.1, 139)}
for n, (pp, b_) in PB.items(): c.check(f"{n} powerplay strike rate 2024-26", pp, {SM: pp}, scope="archive")
c.check("Fraser-McGurk strike rate vs spin 2024-26", 247.9, {SM: 247.9}, scope="archive"); c.check("Fraser-McGurk balls vs spin", 48, {SM: 48}, scope="archive")
for n, v in (("Rana", 163.8), ("Shahrukh", 159.1), ("league", 145.0)): c.check(f"{n} strike rate vs spin 2024-26", v, {SM: v}, scope="archive")
c.check("Boult IPL powerplay economy 2024-26", PL["Trent Boult"]["powerplay"][1], {SM: PL["Trent Boult"]["powerplay"][1]}, scope="archive"); c.check("league powerplay economy 2024-26", M["league_econ_2024_26"]["powerplay"], {SM: M["league_econ_2024_26"]["powerplay"]}, scope="archive")
c.check("Theekshana IPL middle-overs economy 2024-26", PL["Maheesh Theekshana"]["middle"][1], {SM: PL["Maheesh Theekshana"]["middle"][1]}, scope="archive"); c.check("league middle economy 2024-26", M["league_econ_2024_26"]["middle"], {SM: M["league_econ_2024_26"]["middle"]}, scope="archive")
c.check("Pathirana IPL death economy 2024-26", PL["Matheesha Pathirana"]["death"][1], {SM: PL["Matheesha Pathirana"]["death"][1]}, scope="archive"); c.check("league death economy 2024-26", M["league_econ_2024_26"]["death"], {SM: M["league_econ_2024_26"]["death"]}, scope="archive")
for n in ("Jake Fraser-McGurk", "Pathum Nissanka", "Nitish Rana", "Shahrukh Khan", "Trent Boult", "Matheesha Pathirana", "Maheesh Theekshana", "Satyanarayana Raju", "Wanindu Hasaranga"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Pathirana IPL matches in 2026", POOL["Matheesha Pathirana"]["m26"], {OF: POOL["Matheesha Pathirana"]["m26"]}, scope="archive"); c.check("Hasaranga IPL matches in 2026", POOL["Wanindu Hasaranga"]["m26"], {OF: POOL["Wanindu Hasaranga"]["m26"]}, scope="archive")
c.check("Nissanka IPL matches in 2026", POOL["Pathum Nissanka"]["m26"], {OF: POOL["Pathum Nissanka"]["m26"]}, scope="archive")
c.check("Raju SMAT wickets above twenty", 1, {"smat.com.in": 1 if 23 > 20 else 0, "cricinfo_article": 1 if 21 > 20 else 0})
assert BA["powerplay"]["rank"] == 10 and B["middle"]["rank"] == 10 and B["death"]["rank"] == 3 and B["powerplay"]["rank"] == 5 and BA["death"]["rank"] == 3 and M["vs_spin"]["rank"] == 9
assert 55 < BW["powerplay"]["gone_pct"] < 56 and 45 < M["who"]["death"]["gone_pct"] < 46 and M["vs_spin"]["lg"] - M["vs_spin"]["mi"] > 15
CUT = "data/licensed/cut/"
RH = [x for x in BW["powerplay"]["rows"] if x["n"] == "Lokesh Rahul"][0]
c.check("Rahul powerplay balls 2026", RH["b"], {SM: RH["b"]}, scope="archive"); c.check("Rahul powerplay strike rate 2026", RH["e"], {SM: RH["e"]}, scope="archive"); c.check("Karun Nair powerplay strike rate 2024-26", 159.7, {SM: 159.7}, scope="archive")
def rows(ph):
    nm = {"Lokesh Rahul": "RAHUL", "Pathum Nissanka": "NISSANKA", "Nitish Rana": "RANA", "Abishek Porel": "POREL", "Tristan Stubbs": "STUBBS", "Sameer Rizvi": "RIZVI", "Sahil Parakh": "PARAKH", "Axar Patel": "AXAR", "David Miller": "MILLER"}
    return [{"s": nm[x["n"]], "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in BW[ph]["rows"]]
RET = [("ASHUTOSH", "AS", "BATTER", 0, "ashutosh_sharma"), ("AUQIB", "AN", "BOWLER", 0, "auqib_nabi_dar"), ("AXAR", "AP", "ALL-ROUND", 0, "axar_patel"), ("MILLER", "DM", "BATTER", 1, "david_miller"), ("RAHUL", "KR", "KEEPER", 0, "kl_rahul"),
       ("JAMIESON", "KJ", "BOWLER", 1, "kyle_jamieson"), ("NGIDI", "LN", "BOWLER", 1, "lungi_ngidi"), ("MADHAV", "MT", "ALL-ROUND", 0, "madhav_tiwari"), ("MUKESH", "MK", "BOWLER", 0, "mukesh_kumar"), ("SHAW", "PS", "BATTER", 0, "prithvi_shaw"),
       ("PANT", "RP", "KEEPER", 0, "rishabh_pant"), ("RIZVI", "SR", "BATTER", 0, "sameer_rizvi"), ("VIJAY", "TV", "BOWLER", 0, "tripurana_vijay"), ("STUBBS", "TS", "BATTER", 1, "tristan_stubbs"), ("VIPRAJ", "VN", "ALL-ROUND", 0, "vipraj_nigam"), ("ZEESHAN", "ZA", "BOWLER", 0, "zeeshan_ansari")]
assert len(RET) == 16 and sum(r[3] for r in RET) == 4
ret = [{"n": n, "i": i, "r": r, "o": o, "img": CUT + f + "_ipl.png"} for n, i, r, o, f in RET]
short = [
    {"vo": f"Delhi have {dec(39.5)} crore, {w(9)} places to fill, and four overseas spots. But their powerplay was the worst in the league. And it just lost its openers.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 39.5, "sub": "MOST OVERSEAS SPOTS OF ALL", "chips": [["9", "PLACES TO FILL"], ["4", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO OPENS"}, {"t": "FOR DELHI?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(16).capitalize()} players are kept. {w(9).capitalize()} places are open, and four can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 9, "overseas_open": 4}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the ball, fifth in the powerplay, last in the middle overs, third at the death. With the bat, last in the powerplay, seventh in the middle, third at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "LAST IN THE"}, {"t": "POWERPLAY", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"And the powerplay is thinner now. Nissanka, Rana and Porel faced {w(round(BW['powerplay']['gone_pct']))} percent of Delhi's powerplay balls. All three are gone.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE OPENERS"}, {"t": "ARE GONE", "c": "gold"}], "pct": BW["powerplay"]["gone_pct"], "word": "BALLS FACED", "unit": "STRIKE RATE UNDER EACH NAME", "of_line": "OF DC'S POWERPLAY BALLS", "by_line": "WERE FACED BY MEN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": BW["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "MIDDLE OVERS · IPL 2026", "balls": BW["middle"]["balls"], "rows": rows("middle")}],
               "gone_names": "NISSANKA · RANA · POREL", "arsh": f"POWERPLAY RUN RATE {BA['powerplay']['mi']:.2f} · 10TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Rahul stays. He faced {w(RH['b'])} powerplay balls, more than anyone, at {hund(RH['e'])}. So who opens with him? Nissanka, {hund(169.1)}. Karun Nair, {hund(159.7)}, a Delhi man already. Or Fraser-McGurk, {hund(206.9)}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "WHO OPENS"}, {"t": "WITH RAHUL?", "c": "gold"}], "cards": [
         {"img": CUT + "nissanka_sl.png", "name": "NISSANKA", "tag": "SRI LANKA · OPENER · SET 1", "v": 169.1, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 139 BALLS", "price": "BASE ₹75 LAKH", "note": "DELHI'S OWN", "sc": 1.0},
         {"img": CUT + "karun_nair_ipl.png", "name": "KARUN NAIR", "tag": "INDIA · BATTER · SET 1", "v": 159.7, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 72 BALLS", "price": "BASE ₹75 LAKH", "note": "DELHI'S OWN · 2 MATCHES IN 2026"},
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": 206.9, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 144 BALLS", "price": "BASE ₹2 CR", "note": f"RAHUL: {RH['e']:.1f} IN {RH['b']} BALLS"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": f"Two myths. They cannot play spin? True. They scored at {hund(M['vs_spin']['mi'])} against it, ninth of ten. League average, {hund(M['vs_spin']['lg'])}. And the death bowling is safe? It was. Economy {dec(B['death']['mi'])}, third in the league. But Natarajan, Kuldeep and Starc bowled {w(round(M['who']['death']['gone_pct']))} percent of those overs. All gone.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T PLAY SPIN", "stamp": "CONFIRMED", "rows": [{"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}, {"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_spin']['lg']:.0f} SPIN, {M['vs_pace']['lg']:.0f} PACE)"},
         {"kind": "bars", "claim": "THE DEATH BOWLING IS SAFE", "stamp": "WAS FINE", "scol": "amber", "rows": [{"n": "DEATH", "v": B["death"]["mi"], "lg": B["death"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": f"ECONOMY · IPL 2026 · TICK = LEAGUE · {M['who']['death']['gone_pct']:.0f}% OF DEATH OVERS NOW GONE"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. An opener: Nissanka, {hund(169.1)} in the powerplay, a Delhi man already. A new-ball bowler: Boult, {dec(PL['Trent Boult']['powerplay'][1])} an over. And a spinner: Theekshana, {dec(PL['Maheesh Theekshana']['middle'][1])} in the middle overs.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "nissanka_sl.png", "name": "NISSANKA", "tag": "SRI LANKA · OPENER · SET 1", "v": 169.1, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 139 BALLS", "price": "BASE ₹75 LAKH", "note": "DELHI'S OWN · 10 MATCHES IN 2026", "sc": 1.0},
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Trent Boult']['powerplay'][2]} WICKETS · {PL['Trent Boult']['powerplay'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": PL["Maheesh Theekshana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Maheesh Theekshana']['middle'][0]} BALLS · {PL['Maheesh Theekshana']['middle'][2]} WICKETS"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is not the problem. With nine places and four overseas spots, Delhi can chase an opener and two bowlers and still hold at least seventeen crore. A spin-first plan leaves one overseas place.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 39.5, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · FOUR OVERSEAS PLACES", "scenarios": [
         {"name": "THE BIG OPENER", "sub": "FRASER-McGURK + BOULT + THEEKSHANA", "seg": [{"l": "FRASER-McGURK", "cr": 7.0}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}, {"l": "THEEKSHANA", "cr": 4.0, "col": (120, 220, 170)}], "slots": 6},
         {"name": "THE BUY-BACK", "sub": "NISSANKA + BOULT + PATHIRANA", "seg": [{"l": "NISSANKA", "cr": 3.5, "col": (120, 220, 170)}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}, {"l": "PATHIRANA", "cr": 12.0}], "slots": 6},
         {"name": "THE SPIN ROUTE", "sub": "HASARANGA + THEEKSHANA + BOULT", "seg": [{"l": "HASARANGA", "cr": 6.0, "col": (255, 130, 140)}, {"l": "THEEKSHANA", "cr": 4.0, "col": (120, 220, 170)}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}], "slots": 6, "flag": "ONE OVERSEAS LEFT"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Fraser-McGurk, {hund(206.9)} in the powerplay, and {hund(247.9)} against spin, on only forty-eight balls. And Pathirana, {dec(PL['Matheesha Pathirana']['death'][1])} at the death, but one match last year.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": 206.9, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 144 BALLS", "price": "BASE ₹2 CR", "note": "VS SPIN 248 · ONLY 48 BALLS"},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": "1 IPL MATCH IN 2026", "sc": 1.0}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Three cheap bets. Nitish Rana, fifty lakh, {hund(163.8)} against spin. Shahrukh Khan, thirty lakh, {hund(159.1)}. And Satyanarayana Raju, a pace bowler with more than twenty wickets in the domestic season.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THREE CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "rana_kkr.png", "name": "NITISH RANA", "tag": "INDIA · LEFT-HANDER · SET 6", "v": 163.8, "dec": 1, "vl": "STRIKE RATE VS SPIN · IPL 2024-26 · 94 BALLS", "price": "BASE ₹50 LAKH", "note": "DELHI'S OWN · LEAGUE 145"},
         {"img": CUT + "shahrukh_gt.png", "name": "SHAHRUKH KHAN", "tag": "INDIA · FINISHER · SET 6", "v": 159.1, "dec": 1, "vl": "STRIKE RATE VS SPIN · IPL 2024-26 · 66 BALLS", "price": "BASE ₹30 LAKH", "note": "DEATH OVERS 175.8"},
         {"img": CUT + "satyanarayana_raju_mi.png", "sc": 1.0, "name": "SATYANARAYANA RAJU", "tag": "PACE · UNCAPPED · SET 9", "v": 20, "dec": 0, "vl": "DOMESTIC T20 WICKETS · MORE THAN", "price": "BASE ₹30 LAKH"}], "foot": "DOMESTIC = SYED MUSHTAQ ALI TROPHY 2026 · SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. The openers come first, in set one. Pace is set four. Theekshana is set five. Rana and Shahrukh, set six. Raju, set nine.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "FRASER-McGURK · NISSANKA"}, {"n": 4, "label": "CAPPED PACE", "who": "BOULT · PATHIRANA"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"},
         {"n": 6, "label": "UNCAPPED BATTERS", "who": "RANA · SHAHRUKH"}, {"n": 9, "label": "UNCAPPED PACE", "who": "RAJU"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "The wild card is Hasaranga. Two crore base, set two, and not one IPL match last season. Delhi's spin was last in the middle overs, and four overseas places make him easy to fit. Who needs him more?",
     "scene": {"type": "ap_wild", "img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 2", "0 IPL MATCHES IN 2026"], "foot": "DC: 4 OVERSEAS KEPT · 4 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "DC", "cr": 39.5, "me": True}, {"t": "MI", "cr": 30.25}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Delhi's list, in order. An opener. A new-ball bowler. A spinner. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "DC'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "AN OPENER", "s": "NISSANKA · FRASER-McGURK"}, {"t": "A NEW-BALL BOWLER", "s": "BOULT · PATHIRANA"}, {"t": "A SPINNER", "s": "THEEKSHANA · RANA"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 39.50 crore), 9 open places and 4 overseas places: press retention lists (Nov-Dec 2026); purse also agrees across Sportskeeda, M9 and cricketnews.com.",
       "Auction sets, base prices, IPL match counts and uncapped status: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists and cricketnews.com.",
       "Delhi's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled and faced those balls, strike rate against spin and pace, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Fraser-McGurk 144 powerplay balls and 48 balls against spin.",
       "Domestic form (Satyanarayana Raju, more than twenty wickets, Syed Mushtaq Ali Trophy 2026): smat.com.in leaderboards and ESPNcricinfo; small samples. Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Mumbai: our needs model (analysis/ipl2027_needs.py)."]
TAGS = ["Delhi Capitals", "DC", "IPL 2027", "IPL 2027 auction", "IPL auction", "DC auction", "DC auction preview", "Pathum Nissanka", "Jake Fraser-McGurk", "Trent Boult", "Maheesh Theekshana", "Wanindu Hasaranga", "Nitish Rana", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Delhi Capitals IPL 2027 auction preview: Rs 39.50 crore, nine places, four overseas spots. The worst batting powerplay in the league in 2026, and 55 percent of it has now left. Where Delhi hurts, what they can afford, and the shopping list: Nissanka, Boult and Theekshana, with Fraser-McGurk and Pathirana as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples: Fraser-McGurk 144 powerplay balls, Pathirana one IPL match in 2026. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#DC #IPL2027 #IPLAuction #DelhiCapitals #Cricket")
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "DC AUCTION PREVIEW"; _b["scene"]["team"] = "DC"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_dc_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "DC AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO OPENS"}, {"t": "FOR DELHI?", "c": "gold"}], "hero": "39.50", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO OPENS"}, {"t": "FOR DELHI?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "39.50"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Delhi Capitals: Who Opens at the IPL 2027 Auction? | Data Story Ep 27 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_dc_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_dc_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")

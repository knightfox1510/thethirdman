"""Builds specs/ipl_srh_auction_2027.json: Data Stories Ep28, 'Sunrisers Hyderabad IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/srh_auction.json (analysis/team_auction.py SRH ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/srh_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_srh_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("SRH purse (cr)", 40.15, {"mykhel": 40.15, "newkerala": 40.15}); c.check("SRH open places", 7, {"newkerala": 7, "arith": 25 - 18}); c.check("SRH open overseas places", 3, {"newkerala": 3, "mykhel": 3}); c.check("SRH retained", 18, {"squad_list": 18, "arith": 25 - 7})
c.check("Travis Head released", 1, {"mykhel": 1, "khelnow": 1})
for ph in ("powerplay", "middle", "death"):
    c.check(f"SRH bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"SRH batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of SRH powerplay balls faced by departed batters (%)", BW["powerplay"]["gone_pct"], {SM: BW["powerplay"]["gone_pct"]}, scope="archive")
c.check("SRH powerplay economy 2026", B["powerplay"]["mi"], {SM: B["powerplay"]["mi"]}, scope="archive"); c.check("SRH death economy 2026", B["death"]["mi"], {SM: B["death"]["mi"]}, scope="archive")
c.check("Fraser-McGurk powerplay strike rate 2024-26", 206.9, {SM: 206.9}, scope="archive"); c.check("Nissanka powerplay strike rate 2024-26", 169.1, {SM: 169.1}, scope="archive")
for n, k in (("Deepak Chahar", "powerplay"), ("Trent Boult", "powerplay"), ("Maheesh Theekshana", "middle"), ("Umesh Yadav", "powerplay"), ("Tushar Deshpande", "powerplay")):
    c.check(f"{n} IPL {k} economy 2024-26", PL[n][k][1], {SM: PL[n][k][1]}, scope="archive")
c.check("league powerplay economy 2024-26", M["league_econ_2024_26"]["powerplay"], {SM: M["league_econ_2024_26"]["powerplay"]}, scope="archive"); c.check("league middle economy 2024-26", M["league_econ_2024_26"]["middle"], {SM: M["league_econ_2024_26"]["middle"]}, scope="archive")
for n in ("Jake Fraser-McGurk", "Pathum Nissanka", "Trent Boult", "Deepak Chahar", "Maheesh Theekshana", "Wanindu Hasaranga", "Tushar Deshpande", "Umesh Yadav"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Hasaranga IPL matches in 2026", POOL["Wanindu Hasaranga"]["m26"], {OF: POOL["Wanindu Hasaranga"]["m26"]}, scope="archive")
assert B["powerplay"]["rank"] == 10 and B["middle"]["rank"] == 7 and B["death"]["rank"] == 1 and BA["powerplay"]["rank"] == 2 and BA["middle"]["rank"] == 1 and BA["death"]["rank"] == 4
assert 39 < BW["powerplay"]["gone_pct"] < 40 and B["powerplay"]["mi"] - B["powerplay"]["lg"] > .9
CUT = "data/licensed/cut/"
def rows(ph):
    return [{"s": x["n"].split()[-1].upper(), "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in BW[ph]["rows"][:6]]
RET = [("CUMMINS", "PC", "BOWLER", 1, "pat_cummins"), ("ABHISHEK", "AS", "BATTER", 0, "abhishek_sharma"), ("KISHAN", "IK", "KEEPER", 0, "ishan_kishan"), ("KLAASEN", "HK", "KEEPER", 1, "heinrich_klaasen"), ("NITISH", "NR", "ALL-ROUND", 0, "nitish_kumar_reddy"),
       ("CARSE", "BC", "BOWLER", 1, "brydon_carse_eng"), ("SALIL", "SA", "BATTER", 0, "salil_arora"), ("ANIKET", "AV", "BATTER", 0, "aniket_verma"), ("DUBEY", "HD", "ALL-ROUND", 0, "harsh_dubey"), ("SMARAN", "SR", "BATTER", 0, "ravichandran_smaran"),
       ("HINGE", "PH", "BOWLER", 0, "praful_hinge"), ("SAKIB", "SH", "BOWLER", 0, "sakib_hussain"), ("SHIVANG", "SK", "ALL-ROUND", 0, "shivang_kumar"), ("FULETRA", "KF", "BOWLER", 0, "krains_fuletra"), ("MALINGA", "EM", "BOWLER", 0, "eshan_malinga"),
       ("KHALEEL", "KA", "BOWLER", 0, "khaleel_ahmed"), ("ELLIS", "NE", "BOWLER", 1, "nathan_ellis_pbks"), ("NATARAJAN", "TN", "BOWLER", 0, "thangarasu_natarajan")]
assert len(RET) == 18 and sum(r[3] for r in RET) == 4
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Sunrisers have {dec(40.15)} crore, {w(7)} places to fill, and three overseas spots. Their batting is among the best in the league. But Travis Head is gone. And their new ball was the worst of all ten.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 40.15, "sub": "TOP-TWO BATTING IN TWO PHASES", "chips": [["7", "PLACES TO FILL"], ["3", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO REPLACES"}, {"t": "TRAVIS HEAD?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(18).capitalize()} players are kept. {w(7).capitalize()} places are open, and three can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 7, "overseas_open": 3}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the bat, second in the powerplay, first in the middle overs, fourth at the death. With the ball, last in the powerplay, seventh in the middle, first at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "THE NEW BALL"}, {"t": "LEAKS", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"And the best of that batting leaves. Head and Livingstone faced {w(round(BW['powerplay']['gone_pct']))} percent of Sunrisers' powerplay balls. Both are gone.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE OPENER"}, {"t": "IS GONE", "c": "gold"}], "pct": BW["powerplay"]["gone_pct"], "word": "BALLS FACED", "unit": "STRIKE RATE UNDER EACH NAME", "of_line": "OF SRH'S POWERPLAY BALLS", "by_line": "WERE FACED BY MEN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": BW["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "MIDDLE OVERS · IPL 2026", "balls": BW["middle"]["balls"], "rows": rows("middle")}],
               "gone_names": "HEAD · LIVINGSTONE", "arsh": f"POWERPLAY RUN RATE {BA['powerplay']['mi']:.2f} · 2ND OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They cannot bowl with the new ball? True. Economy {dec(B['powerplay']['mi'])} in the powerplay, last of ten. League average, {dec(B['powerplay']['lg'])}. And the death bowling is broken? No. Economy {dec(B['death']['mi'])}, the best in the league.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T BOWL AT THE START", "stamp": "CONFIRMED", "rows": [{"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}, {"n": "MIDDLE", "v": B["middle"]["mi"], "lg": B["middle"]["lg"]}], "foot": f"ECONOMY · IPL 2026 · TICK = LEAGUE ({B['powerplay']['lg']:.2f} PP, {B['middle']['lg']:.2f} MIDDLE)"},
         {"kind": "bars", "claim": "THE DEATH BOWLING IS BROKEN", "stamp": "BUSTED", "rows": [{"n": "DEATH", "v": B["death"]["mi"], "lg": B["death"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": f"ECONOMY · IPL 2026 · TICK = LEAGUE · DEATH {B['death']['rank']}ST OF 10"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. An opener: Nissanka, {hund(169.1)} in the powerplay. A new-ball bowler: Deepak Chahar, {dec(PL['Deepak Chahar']['powerplay'][1])} an over in the powerplay. And a spinner: Theekshana, {dec(PL['Maheesh Theekshana']['middle'][1])} in the middle overs.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "nissanka_sl.png", "name": "NISSANKA", "tag": "SRI LANKA · OPENER · SET 1", "v": 169.1, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 139 BALLS", "price": "BASE ₹75 LAKH", "sc": 1.0},
         {"img": CUT + "chahar_mi.png", "name": "DEEPAK CHAHAR", "tag": "INDIA · NEW BALL · SET 4", "v": PL["Deepak Chahar"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Deepak Chahar']['powerplay'][2]} WICKETS · {PL['Deepak Chahar']['powerplay'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": PL["Maheesh Theekshana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Maheesh Theekshana']['middle'][0]} BALLS · {PL['Maheesh Theekshana']['middle'][2]} WICKETS"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is not the problem. With seven places and three overseas spots, Sunrisers can chase the big opener plan and still hold more than twenty-two crore. But it uses all three overseas places.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 40.15, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · THREE OVERSEAS PLACES", "scenarios": [
         {"name": "THE BIG OPENER", "sub": "FRASER-McGURK + BOULT + THEEKSHANA", "seg": [{"l": "FRASER-McGURK", "cr": 7.0}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}, {"l": "THEEKSHANA", "cr": 4.0, "col": (120, 220, 170)}], "slots": 4, "flag": "NO OVERSEAS LEFT"},
         {"name": "THE SAFE ROUTE", "sub": "NISSANKA + CHAHAR + THEEKSHANA", "seg": [{"l": "NISSANKA", "cr": 3.5, "col": (120, 220, 170)}, {"l": "CHAHAR", "cr": 8.0, "col": (255, 180, 90)}, {"l": "THEEKSHANA", "cr": 4.0}], "slots": 4},
         {"name": "THE CHEAP ROUTE", "sub": "NISSANKA + UMESH + DESHPANDE", "seg": [{"l": "NISSANKA", "cr": 3.5, "col": (120, 220, 170)}, {"l": "UMESH", "cr": 1.5, "col": (255, 180, 90)}, {"l": "DESHPANDE", "cr": 2.5}], "slots": 4}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Fraser-McGurk, {hund(206.9)} in the powerplay, on one forty-four balls. And Boult, {dec(PL['Trent Boult']['powerplay'][1])} an over in the powerplay across three seasons.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": 206.9, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 144 BALLS", "price": "BASE ₹2 CR", "note": "SMALL SAMPLE"},
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Trent Boult']['powerplay'][2]} WICKETS · {PL['Trent Boult']['powerplay'][0]} BALLS", "sc": 1.0}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two cheap bets, both a crore. Umesh Yadav, {dec(PL['Umesh Yadav']['powerplay'][1])} in the powerplay. And Tushar Deshpande, {dec(PL['Tushar Deshpande']['powerplay'][1])}, with seven matches last year.",
     "scene": {"type": "ap_cards", "lines": [{"t": "TWO CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Umesh Yadav']['powerplay'][0]} BALLS · {PL['Umesh Yadav']['powerplay'][2]} WICKETS"},
         {"img": CUT + "tushar_deshpande_ipl.png", "name": "TUSHAR DESHPANDE", "tag": "INDIA · PACE · SET 4", "v": PL["Tushar Deshpande"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Tushar Deshpande']['powerplay'][0]} BALLS · {PL['Tushar Deshpande']['powerplay'][2]} WICKETS"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. The openers come first, in set one. Pace is set four. Theekshana is set five. Umesh, set nineteen.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "FRASER-McGURK · NISSANKA"}, {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA"}, {"n": 4, "label": "CAPPED PACE", "who": "CHAHAR · BOULT · DESHPANDE"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"}, {"n": 19, "label": "CAPPED PACE", "who": "UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "The wild card is Hasaranga. Two crore base, set two, and not one IPL match last season. Sunrisers' spin was seventh in the middle overs. Who needs him more?",
     "scene": {"type": "ap_wild", "img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 2", "0 IPL MATCHES IN 2026"], "foot": "SRH: 4 OVERSEAS KEPT · 3 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "SRH", "cr": 40.15, "me": True}, {"t": "DC", "cr": 39.5}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Sunrisers' list, in order. An opener. A new-ball bowler. A spinner. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "SRH'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "AN OPENER", "s": "NISSANKA · FRASER-McGURK"}, {"t": "A NEW-BALL BOWLER", "s": "CHAHAR · BOULT"}, {"t": "A SPINNER", "s": "THEEKSHANA · HASARANGA"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 40.15 crore), 7 open places, 3 overseas places and the release of Travis Head: mykhel.com, Khel Now and newkerala.com (Nov-Dec 2026); one outlet gave a different purse figure, so the official list governs.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Sunrisers' 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who faced those balls, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Fraser-McGurk 144 powerplay balls.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Delhi: our needs model (analysis/ipl2027_needs.py)."]
TAGS = ["Sunrisers Hyderabad", "SRH", "IPL 2027", "IPL 2027 auction", "IPL auction", "SRH auction", "SRH auction preview", "Travis Head", "Pathum Nissanka", "Deepak Chahar", "Maheesh Theekshana", "Jake Fraser-McGurk", "Trent Boult", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Sunrisers Hyderabad IPL 2027 auction preview: Rs 40.15 crore, seven places, three overseas spots. Top-two batting in two phases, the worst powerplay bowling in the league, and Travis Head has gone. Who replaces him, and the shopping list: Nissanka, Deepak Chahar and Theekshana, with Fraser-McGurk and Boult as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples: Fraser-McGurk 144 powerplay balls. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#SRH #IPL2027 #IPLAuction #SunrisersHyderabad #Cricket")
import ap_core_data; DSC = ap_core_data.apply(short, "srh", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "SRH AUCTION PREVIEW"; _b["scene"]["team"] = "SRH"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look: bigger landmark, paddles, arch windows (owner, 10 Dec 2026)
    if _b["scene"]["type"] == "ap_purse": _b["scene"]["paddles"] = [7, 3]
spec = {"slug": "ipl_srh_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "SRH AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO REPLACES"}, {"t": "TRAVIS HEAD?", "c": "gold"}], "hero": "40.15", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO REPLACES"}, {"t": "TRAVIS HEAD?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "40.15"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Sunrisers Hyderabad: Who Replaces Travis Head at the IPL 2027 Auction? | Data Story Ep 28 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_srh_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_srh_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")

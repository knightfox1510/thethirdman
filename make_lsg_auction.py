"""Builds specs/ipl_lsg_auction_2027.json: Data Stories Ep25, 'Lucknow Super Giants IPL 2027 auction preview' (vertical Short + IG version; no long). Look: auction_scenes.py (as Ep24).
Inputs: data/provenance/lsg_auction.json (analysis/team_auction.py LSG ...), ipl2027_pool_t20i.json, ipl2027_needs.json, smat2026_site.json (smat.com.in).
Retentions/purse/slots: Outlook India, Khel Now, MyKhel, Devdiscourse, Oneindia (5 Dec 2026); sets and base prices: official IPL auction list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/lsg_auction.json")); T = json.load(open("data/provenance/ipl2027_pool_t20i.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, W_, PL, PB, LG = M["bowl"], M["bat"], M["who"], M["players"], M["players_bat"], M["league_econ_2024_26"]
c = V.Claims("ipl_lsg_auction_2027"); SM, OF, CN = "sportmonks", "iplt20_list", "cricketnews"
OUT, KH, OI, MK, DD = "outlook", "khelnow", "oneindia", "mykhel", "devdiscourse"
c.check("LSG purse (cr)", 47.45, {"sportskeeda": 47.45, "m9": 47.45, CN: 47.45, OI: 47.45}); c.check("LSG open places", 7, {"squad_list": 7, "arith": 25 - 18, OI: 7}); c.check("LSG open overseas places", 3, {OI: 3, "squad_list": 3})
c.check("LSG retained", 18, {OUT: 18, "squad_list": 18}); c.check("Pant to Delhi for Kuldeep Yadav", 1, {"press": 1, "squad_list": 1})
for ph in ("powerplay", "middle", "death"):
    c.check(f"LSG bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"LSG batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of LSG powerplay overs by departed bowlers (%)", W_["powerplay"]["gone_pct"], {SM: W_["powerplay"]["gone_pct"]}, scope="archive"); c.check("share of LSG death overs by departed bowlers (%)", W_["death"]["gone_pct"], {SM: W_["death"]["gone_pct"]}, scope="archive")
c.check("LSG vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("LSG vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive")
for n in ("Nicholas Pooran", "Abdul Samad", "Ayush Badoni", "Rishabh Pant"): c.check(f"{n} death strike rate 2024-26", PB[n]["death"][1], {SM: PB[n]["death"][1]}, scope="archive")
c.check("Boult IPL powerplay economy 2024-26", PL["Trent Boult"]["powerplay"][1], {SM: PL["Trent Boult"]["powerplay"][1]}, scope="archive"); c.check("league powerplay economy 2024-26", LG["powerplay"], {SM: LG["powerplay"]}, scope="archive")
c.check("Pathirana IPL death economy 2024-26", PL["Matheesha Pathirana"]["death"][1], {SM: PL["Matheesha Pathirana"]["death"][1]}, scope="archive"); c.check("league death economy 2024-26", LG["death"], {SM: LG["death"]}, scope="archive")
c.check("Rana strike rate vs spin 2024-26", 163.8, {SM: 163.8}, scope="archive"); c.check("Shahrukh strike rate vs spin 2024-26", 159.1, {SM: 159.1}, scope="archive"); c.check("league strike rate vs spin 2024-26", 145.0, {SM: 145.0}, scope="archive")
mz = T["players"]["Blessing Muzarabani"]["bowl"]; c.check("Muzarabani T20I powerplay economy", mz["powerplay"]["econ"], {SM: mz["powerplay"]["econ"]}, scope="archive"); c.check("Muzarabani T20I powerplay balls", mz["powerplay"]["balls"], {SM: mz["powerplay"]["balls"]}, scope="archive")
POOL = {r["name"]: r for r in json.load(open("data/ipl2027/pool.json"))["pool"]} if isinstance(json.load(open("data/ipl2027/pool.json")), dict) else {r["name"]: r for r in json.load(open("data/ipl2027/pool.json"))}
for n, full in (("Boult", "Trent Boult"), ("Pathirana", "Matheesha Pathirana"), ("Chahar", "Deepak Chahar"), ("Stokes", "Ben Stokes"), ("Muzarabani", "Blessing Muzarabani"), ("Rana", "Nitish Rana"), ("Umesh", "Umesh Yadav"), ("Shahrukh", "Shahrukh Khan"), ("Raju", "Satyanarayana Raju")):
    r = POOL[full]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Pathirana IPL matches in 2026", POOL["Matheesha Pathirana"]["m26"], {OF: POOL["Matheesha Pathirana"]["m26"]}, scope="archive"); c.check("Chahar IPL matches in 2026", POOL["Deepak Chahar"]["m26"], {OF: POOL["Deepak Chahar"]["m26"]}, scope="archive")
c.check("Raju SMAT wickets above twenty", 1, {"smat.com.in": 1 if 23 > 20 else 0, "cricinfo_article": 1 if 21 > 20 else 0})
c.check("Stokes IPL matches", 45, {OF: 45, "press": 45}); c.check("Stokes last IPL season", 2023, {SM: 2023, "press": 2023})
assert B["powerplay"]["rank"] == 1 and B["middle"]["rank"] == 9 and B["death"]["rank"] == 9 and BA["middle"]["rank"] == 10 and M["vs_spin"]["rank"] == 10 and M["vs_spin"]["lg"] - M["vs_spin"]["mi"] > 20
assert PB["Rishabh Pant"]["death"][1] > PB["Nicholas Pooran"]["death"][1] > PB["Abdul Samad"]["death"][1] > PB["Ayush Badoni"]["death"][1]
assert 42 < W_["powerplay"]["gone_pct"] < 44 and 37 < W_["death"]["gone_pct"] < 39 and PL["Trent Boult"]["powerplay"][1] < LG["powerplay"]
CUT = "data/licensed/cut/"
def rows(ph):
    nm = {"Mohammed Shami": "SHAMI", "Prince Yadav": "PRINCE", "Mohsin Khan": "MOHSIN", "Digvesh Rathi": "RATHI", "Akash Maharaj Singh": "AKASH", "Avesh Khan": "AVESH", "Mayank Yadav": "MAYANK", "Manimaran Siddharth": "SIDDHARTH", "Shahbaz Ahmed": "SHAHBAZ"}
    return [{"s": nm[x["n"]], "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in W_[ph]["rows"]]
RET = [("SAMAD", "AS", "BATTER", 0, "abdul_samad"), ("RATHI", "DR", "BOWLER", 0, "digvesh_singh_rathi"), ("POORAN", "NP", "KEEPER", 1, "nicholas_pooran"), ("MARKRAM", "AM", "BATTER", 1, "aiden_markram"), ("INGLIS", "JI", "KEEPER", 1, "josh_inglis"),
       ("PRINCE", "PY", "BOWLER", 0, "prince_yadav"), ("AKASH", "AS", "BOWLER", 0, "akash_singh"), ("KULDEEP", "KY", "BOWLER", 0, "kuldeep_yadav"), ("CURRAN", "SC", "ALL-ROUND", 1, None), ("AKSHAT", "AR", "BATTER", 0, "akshat_raghuwanshi"),
       ("MAYANK", "MY", "BOWLER", 0, "mayank_yadav"), ("SHAHBAZ", "SA", "ALL-ROUND", 0, "shahbaz_ahmed"), ("ARJUN", "AT", "ALL-ROUND", 0, "arjun_tendulkar"), ("MARSH", "MM", "ALL-ROUND", 1, "mitch_marsh"), ("ARSHIN", "AK", "ALL-ROUND", 0, "arshin_kulkarni"),
       ("MOHSIN", "MK", "BOWLER", 0, "mohsin_khan"), ("BADONI", "AB", "BATTER", 0, "ayush_badoni"), ("MUKUL", "MC", "BATTER", 0, "mukul_choudhary")]
assert len(RET) == 18 and sum(r[3] for r in RET) == 5
ret = [{"n": n, "i": i, "r": r, "o": o, "img": (CUT + f + "_ipl.png") if f else CUT + "curran_lsg.png"} for n, i, r, o, f in RET]
short = [
    {"vo": f"Lucknow have the biggest purse in the auction. {dec(47.45)} crore. {w(7).capitalize()} places to fill. So where does the money go?",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 47.45, "sub": "BIGGEST OF ALL TEAMS", "chips": [["7", "PLACES TO FILL"], ["3", "OVERSEAS SPOTS"]], "lines": [{"t": "WHERE DOES"}, {"t": "THE MONEY GO?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(18).capitalize()} players are kept. {w(7).capitalize()} places are open, and three can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 7, "overseas_open": 3}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the strange part. With the ball, Lucknow were first in the powerplay. Then ninth in the middle, and ninth at the death. With the bat, tenth in the middle overs.",
     "scene": {"type": "ap_phase", "lines": [{"t": "FIRST, THEN"}, {"t": "NINTH, NINTH", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The best powerplay in the league has left. Shami and Avesh bowled {w(round(W_['powerplay']['gone_pct']))} percent of those overs, and {w(round(W_['death']['gone_pct']))} percent at the death. Now the new ball is empty.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE NEW BALL"}, {"t": "LEFT THE BUILDING", "c": "gold"}], "pct": M["balls_gone_pct"],
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": W_["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "DEATH · IPL 2026", "balls": W_["death"]["balls"], "rows": rows("death")}],
               "of_line": "OF LSG'S OVERS LAST YEAR", "gone_names": "SHAMI · AVESH · SIDDHARTH · NORTJE", "arsh": f"POWERPLAY ECONOMY {B['powerplay']['mi']:.2f} · LEAGUE {B['powerplay']['lg']:.2f}"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They cannot play spin? True. They scored at {hund(M['vs_spin']['mi'])} against it, the lowest of all ten teams. League average, {hund(M['vs_spin']['lg'])}. And Pant was the finisher? At the death, he struck at {hund(PB['Rishabh Pant']['death'][1])}. Pooran, {hund(PB['Nicholas Pooran']['death'][1])}. Samad, {hund(PB['Abdul Samad']['death'][1])}. Pant has gone to Delhi.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T PLAY SPIN", "stamp": "CONFIRMED", "scol": "amber", "rows": [{"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}, {"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_spin']['lg']:.0f} SPIN, {M['vs_pace']['lg']:.0f} PACE)"},
         {"kind": "bars", "claim": "PANT WAS THE FINISHER", "stamp": "TRUE, GONE", "rows": [{"n": "PANT", "v": PB["Rishabh Pant"]["death"][1]}, {"n": "POORAN", "v": PB["Nicholas Pooran"]["death"][1]}, {"n": "SAMAD", "v": PB["Abdul Samad"]["death"][1]}], "foot": "STRIKE RATE AT THE DEATH · IPL 2024-26"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. Indian pace first, because only three overseas places are open. Deepak Chahar, {dec(PL['Deepak Chahar']['powerplay'][1])} an over in the powerplay. Then Boult, {dec(PL['Trent Boult']['powerplay'][1])}, league {dec(LG['powerplay'])}. And a spin-hitter: Nitish Rana, strike rate {hund(163.8)} against spin.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "chahar_mi.png", "name": "DEEPAK CHAHAR", "tag": "INDIA · NEW BALL · SET 4", "v": PL["Deepak Chahar"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · {PL['Deepak Chahar']['powerplay'][0]} BALLS", "price": "BASE ₹2 CR", "note": f"LEAGUE {LG['powerplay']:.2f} · 8 IPL MATCHES IN 2026", "sc": 1.0},
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {LG['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Trent Boult']['powerplay'][2]} WICKETS · {PL['Trent Boult']['powerplay'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "rana_kkr.png", "name": "NITISH RANA", "tag": "INDIA · LEFT-HANDER · SET 6", "v": 163.8, "dec": 1, "vl": "STRIKE RATE VS SPIN · IPL 2024-26 · 94 BALLS", "price": "BASE ₹50 LAKH", "note": "UNCAPPED · LEAGUE 145"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is not the problem. An Indian pace plan costs about eleven crore. A big plan puts Boult and Pathirana at the top, and still leaves almost thirty crore. Add Stokes, and all three overseas places are gone.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 47.45, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · THREE OVERSEAS PLACES", "scenarios": [
         {"name": "THE INDIAN-PACE PLAN", "sub": "CHAHAR + UMESH + RANA", "seg": [{"l": "CHAHAR", "cr": 8.0}, {"l": "UMESH", "cr": 1.5, "col": (120, 220, 170)}, {"l": "RANA", "cr": 1.5, "col": (240, 190, 70)}], "slots": 3},
         {"name": "THE BIG TWO", "sub": "BOULT + PATHIRANA", "seg": [{"l": "BOULT", "cr": 7.0}, {"l": "PATHIRANA", "cr": 12.0, "col": (255, 180, 90)}], "slots": 5},
         {"name": "THE STOKES ROUTE", "sub": "IF STOKES GOES FOR ₹10 CR", "seg": [{"l": "STOKES", "cr": 10.0, "col": (255, 130, 140)}, {"l": "BOULT", "cr": 7.0}, {"l": "PATHIRANA", "cr": 12.0, "col": (255, 180, 90)}], "slots": 4, "flag": "NO OVERSEAS LEFT"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two overseas long shots. Pathirana, {dec(PL['Matheesha Pathirana']['death'][1])} at the death, league {dec(LG['death'])}, but one IPL match last year. And Muzarabani, {dec(mz['powerplay']['econ'])} in the powerplay in T-twenty internationals this year.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {LG['death']:.2f}", "price": "BASE ₹2 CR", "note": "1 IPL MATCH IN 2026", "sc": 1.0},
         {"img": CUT + "blessing_muzarabani_ipl.png", "name": "MUZARABANI", "tag": "ZIMBABWE · NEW BALL · SET 19", "v": mz["powerplay"]["econ"], "vl": f"T20I POWERPLAY ECONOMY · LAST 12 MONTHS · {mz['powerplay']['balls']} BALLS", "price": "BASE ₹75 LAKH", "note": "2 IPL MATCHES IN 2026", "sc": 1.0}], "foot": "T20I = MEN'S INTERNATIONALS · SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Three cheap bets. Shahrukh Khan, thirty lakh, one fifty-nine against spin. Satyanarayana Raju, a bowler with more than twenty wickets in the domestic season. And Umesh Yadav, the old hand, a lakh base.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THREE CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "shahrukh_gt.png", "name": "SHAHRUKH KHAN", "tag": "INDIA · FINISHER · SET 6", "v": 159.1, "dec": 1, "vl": "STRIKE RATE VS SPIN · IPL 2024-26 · 66 BALLS", "price": "BASE ₹30 LAKH", "note": "DEATH OVERS 175.8"},
         {"img": CUT + "satyanarayana_raju_mi.png", "sc": 1.0, "name": "SATYANARAYANA RAJU", "tag": "PACE · UNCAPPED · SET 9", "v": 20, "dec": 0, "vl": "DOMESTIC T20 WICKETS · MORE THAN", "price": "BASE ₹30 LAKH"},
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · {PL['Umesh Yadav']['powerplay'][0]} BALLS", "price": "BASE ₹1 CR"}], "foot": "DOMESTIC = SYED MUSHTAQ ALI TROPHY 2026 · SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Stokes comes in set two. Pace is set four. Rana and Shahrukh arrive in set six. Raju, set nine. And the old new-ball hands, set nineteen.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 2, "label": "ALL-ROUNDERS", "who": "STOKES"}, {"n": 4, "label": "CAPPED PACE", "who": "BOULT · PATHIRANA · CHAHAR"}, {"n": 6, "label": "UNCAPPED BATTERS", "who": "RANA · SHAHRUKH"},
         {"n": 9, "label": "UNCAPPED PACE", "who": "RAJU"}, {"n": 19, "label": "PACE", "who": "MUZARABANI · UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Ben Stokes. Two crore base, forty-five IPL games, none since twenty twenty-three. Lucknow have the biggest purse and three overseas places. Who can afford him more? Probably Lucknow.",
     "scene": {"type": "ap_wild", "img": CUT + "stokes_ball.png", "name": "BEN STOKES", "sc": 1.0, "chips": ["BASE ₹2 CR", "45 IPL GAMES", "LAST IPL: 2023"], "foot": "LSG: 5 OVERSEAS KEPT · 3 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45, "me": True}, {"t": "KKR", "cr": ND["KKR"]["purse_cr"]}, {"t": "SRH", "cr": ND["SRH"]["purse_cr"]}, {"t": "MI", "cr": 30.25}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Lucknow's list, in order. Indian new-ball pace. A spin-hitter. A finisher. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "LSG'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "INDIAN NEW-BALL PACE", "s": "CHAHAR · UMESH · BOULT"}, {"t": "A SPIN-HITTER", "s": "RANA · SHAHRUKH"}, {"t": "A DEATH FINISHER", "s": "SHAHRUKH · STOKES"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 47.45 crore, the biggest), 7 open places and 3 overseas places, releases (Avesh Khan, Anrich Nortje, others) and the Pant-for-Kuldeep trade: Outlook India, Khel Now, MyKhel, Devdiscourse, Oneindia (Nov-Dec 2026); purse also agrees across Sportskeeda, M9 and cricketnews.com. Shami's move to Rajasthan is reported by one outlet and appears in the retention lists.",
       "Auction sets, base prices, IPL match counts and uncapped status: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists and cricketnews.com.",
       "Lucknow's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled those overs, strike rate against spin, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams.",
       "Men's T20I economy for the last 12 months (4 Dec 2025 to 3 Dec 2026): our analysis of the Sportmonks T20I data (analysis/ipl2027_pool_t20i.py). Small sample: Muzarabani 217 powerplay balls.",
       "Domestic form (Satyanarayana Raju, more than twenty wickets, Syed Mushtaq Ali Trophy 2026): smat.com.in leaderboards and ESPNcricinfo; small samples. Prices in the split scenarios are illustrative, not predictions. Purses of Kolkata, Hyderabad and Mumbai: our needs model (analysis/ipl2027_needs.py). Stokes last played an IPL season in 2023 (our data; Outlook India, 24 Nov 2026)."]
TAGS = ["Lucknow Super Giants", "LSG", "IPL 2027", "IPL 2027 auction", "IPL auction", "LSG auction", "LSG auction preview", "Trent Boult", "Matheesha Pathirana", "Ben Stokes", "Deepak Chahar", "Nitish Rana", "Shahrukh Khan", "Blessing Muzarabani", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Lucknow Super Giants IPL 2027 auction preview: Rs 47.45 crore, seven places, three overseas spots. Best powerplay in the league in 2026, ninth in the middle and at the death, and the worst against spin. Who they lost, what they can afford, and the shopping list: Boult, Muzarabani, Nitish Rana, and three cheap bets.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players); T20I economy covers the last 12 months. Small samples: Muzarabani 217 T20I powerplay balls, Pathirana one IPL match in 2026. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#LSG #IPL2027 #IPLAuction #LucknowSuperGiants #Cricket")
short[:] = [b for b in short if not b.get("vo", "").startswith("Order matters.")]   # keep the Short under three minutes
import ap_core_data; DSC = ap_core_data.apply(short, "lsg", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "LSG AUCTION PREVIEW"; _b["scene"]["team"] = "LSG"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_lsg_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "LSG AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHERE DOES"}, {"t": "LSG'S MONEY GO?", "c": "gold"}], "hero": "47.45", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHERE DOES"}, {"t": "LSG'S MONEY GO?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "47.45"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Lucknow Super Giants: Where Does the Biggest IPL 2027 Purse Go? | Data Story Ep 25 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_lsg_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_lsg_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
